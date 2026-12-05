# LukasKunhardt/pii-filter-small

## Resumen

pii-filter-small es un modelo de clasificación de tokens especializado en la detección de información personal identificable (PII) en texto multilingüe. Lo desarrolla Lukas Kunhardt, investigador independiente, y se distribuye bajo licencia MIT. El modelo es una destilación de openai/privacy-filter: reproduce exactamente las 33 etiquetas de ese modelo, de modo que el código que funciona con privacy-filter a través de `transformers` es compatible con este, pero con 141 millones de parámetros en lugar de 1.400 millones.

La arquitectura es ModernBERT small, construida sobre el modelo base jhu-clsp/mmBERT-small, un encoder multilingüe con atención de contexto largo. El modelo resuelve un problema concreto: la detección y anonimización de datos personales en pipelines de procesamiento de texto, con un coste computacional muy inferior al de su modelo profesor. En CPU, el archivo int8 de 268 MB es aproximadamente seis veces más rápido que privacy-filter a través de `transformers` (202 ms frente a 1.281 ms por cada 1.000 caracteres).

Es relevante ahora porque ofrece una alternativa ligera y desplegable en navegador (transformers.js) o en CPU para tareas de privacidad y cumplimiento normativo, con 24 idiomas soportados y compatibilidad directa con Presidio y LLM Guard. El modelo fue creado el 22 de noviembre de 2026 y actualizado al día siguiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), destilado de openai/privacy-filter |
| Parametros totales | 140.654.241 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana de entrenamiento y prueba; textos largos se procesan en ventanas de 512 tokens) |
| Tipos de cuantizacion | int8 (solo la tabla de embeddings en `onnx/model_quantized.onnx`), fp32 (`onnx/model.onnx`), PyTorch nativo |
| Idiomas soportados | en, de, fr, es, it, nl, pt, sv, da, no, fi, pl, cs, ro, tr, ru, ar, hi, ja, zh, ko, id (24 idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |
| Modelo base | jhu-clsp/mmBERT-small |
| Pipeline | token-classification |
| Etiquetas | 33 etiquetas BIOES en 8 categorias: account_number, private_address, private_date, private_email, private_person, private_phone, private_url, secret |
| Tamano del repo | 1.9 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer ModernBERT de 141 millones de parámetros, destilado del modelo profesor openai/privacy-filter (1.400 millones de parámetros). Emplea un esquema de etiquetado BIOES (Begin, Inside, End, Single) con 33 etiquetas que cubren ocho categorías de PII: números de cuenta (bancarios, tarjetas, identificadores, pasaportes y números fiscales), direcciones privadas, fechas privadas, correos electrónicos, personas (incluidos nombres de usuario), teléfonos, URLs (incluidas direcciones IP) y secretos (contraseñas, claves de API). Desde la versión 1.0.4, el `config.json` renombra las clases E- y S- como I- y B- para que el pipeline devuelva entidades completas; los nombres originales se conservan en `bioes_id2label`.

El entrenamiento se realizó mediante destilación a partir de openai/privacy-filter, usando los conjuntos de datos nvidia/Nemotron-PII, gretelai/synthetic_pii_finance_multilingual, DataikuNLP/kiji-pii-training-data, ai4privacy/pii-masking-300k y piimb/pii-masking-benchmark. Los textos se procesan en ventanas de 512 tokens, tanto en entrenamiento como en prueba. No se dispone de información sobre el número exacto de tokens de entrenamiento ni sobre el uso de RLHF o DPO. La exportación ONNX cuantizada a int8 aplica la cuantización únicamente a la tabla de embeddings; en 242 textos de desarrollo, las salidas PyTorch y ONNX coinciden en el 100 % y el 99,93 % de los tokens respectivamente.

## Capacidades

- Detección de información personal identificable en texto multilingüe con 33 etiquetas BIOES.
- Clasificación de tokens con fronteras de entidad a nivel de carácter (inicio y fin).
- Soporte de 24 idiomas, incluidos inglés, alemán, francés, español, italiano, neerlandés, portugués, sueco, danés, noruego, finés, polaco, checo, rumano, turco, ruso, árabe, hindi, japonés, chino, coreano e indonesio.
- Compatibilidad directa con el pipeline `token-classification` de `transformers`.
- Exportación ONNX para inferencia en CPU y en navegador mediante transformers.js (`dtype: "q8"`).
- Integración con Presidio como modelo NER para inglés, alemán, francés y español.
- Integración probada como reconocedor del escáner Anonymize de LLM Guard (PyTorch y ONNX).
- Procesamiento de textos largos mediante ventanas de 512 tokens con la función `read()` del código auxiliar.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido; es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Anonimización en pipelines de cumplimiento (RGPD): el modelo detecta nombres, correos, teléfonos y direcciones en textos multilingües y permite sustituirlos por marcadores antes de almacenar o enviar datos a terceros. Su ventana de 512 tokens y el procesamiento por ventanas permiten tratar documentos completos.
- Integración con Presidio para redacción automática: mediante el archivo `presidio/pii_filter_small.yaml`, el modelo actúa como NER de Presidio para inglés, alemán, francés y español, combinándose con los reconocedores regex propios de Presidio para cubrir patrones estructurados.
- Filtrado de PII en registros de aplicaciones y logs: al ser un modelo de 141 millones de parámetros con versión int8 de 268 MB, puede ejecutarse en CPU junto al servicio de logging para eliminar datos personales antes de persistirlos.
- Protección de datos en el navegador: con transformers.js y `dtype: "q8"`, el modelo se ejecuta del lado del cliente para detectar PII en formularios o textos antes de enviarlos al servidor, sin coste de infraestructura.
- Preprocesamiento para entrenamiento de modelos: limpieza de datasets que contienen información personal antes de usarlos en ajuste fino, reduciendo el riesgo de memorización de datos sensibles.
- Detección de secretos en repositorios y documentación: la categoría `secret` cubre contraseñas y claves de API, lo que permite integrar el modelo en revisiones de código o pipelines de CI para alertar sobre credenciales expuestas.
- Moderación y revisión de contenido generado: verificación de que las salidas de un LLM no incluyen datos personales reales antes de mostrarlas al usuario.

## Benchmarks y rendimiento

Datos de la model card sobre cuatro conjuntos de prueba públicos (4.150 documentos en 8 idiomas): validación de ai4privacy/pii-masking-300k y splits de test de Nemotron-PII, Kiji y Gretel finance. La F1 de carácter evalúa cada carácter como personal o no, independientemente de la categoría; la F1 de span exige coincidencia de inicio, fin y categoría.

| Modelo | ai4privacy | Nemotron | Kiji | Gretel | F1 caracter medio | F1 span medio |
|---|---|---|---|---|---|---|
| pii-filter-small, PyTorch (semilla 43) | 0,929 | 0,817 | 0,830 | **0,661** | 0,809 | 0,538 |
| pii-filter-small, `onnx/model_quantized.onnx` | 0,924 | **0,823** | **0,844** | 0,649 | 0,810 | 0,530 |
| privacy-filter, decodificador oficial `opf` | **0,952** | **0,823** | 0,832 | 0,637 | **0,811** | **0,601** |
| privacy-filter vía `transformers` (argmax) | 0,868 | 0,696 | 0,737 | 0,606 | 0,726 | 0,471 |

Tiempo de CPU en 50 documentos Nemotron con 3 hilos, en ms por 1.000 caracteres: int8 202, `onnx/model.onnx` 231, PyTorch 225. El modelo no supera a privacy-filter en términos globales: gana en Gretel, pierde en ai4privacy y sus fronteras de span son peores en todos los conjuntos.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 para los 141 millones de parámetros; el archivo ONNX int8 ocupa 268 MB y el fp32 563 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090, A100 o H100, aunque su diseño está optimizado para CPU.
- Cabe en cualquier GPU consumer e incluso en CPU sin GPU dedicada; el caso de uso principal es la inferencia en CPU.
- Opciones de despliegue: `transformers` (pipeline de token-classification), ONNX Runtime, transformers.js en navegador, Presidio, LLM Guard.
- Latencia y throughput: 202 ms por 1.000 caracteres en CPU con int8 y 3 hilos; 225 ms en PyTorch; 231 ms con ONNX fp32. Aproximadamente seis veces más rápido que privacy-filter vía `transformers` en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 caracter medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pii-filter-small | 141 M | 512 tokens | 0,809 | MIT | Hugging Face, ONNX, transformers.js |
| openai/privacy-filter | 1.400 M | no disponible | 0,811 (decodificador `opf`) | no disponible en la informacion | Hugging Face, paquete `opf` |
| jhu-clsp/mmBERT-small (base) | 141 M | no disponible | no aplica (modelo base) | no disponible en la informacion | Hugging Face |

La comparación principal es con openai/privacy-filter: pii-filter-small iguala prácticamente la F1 de carácter media (0,809 frente a 0,811) con una décima parte de los parámetros, pero obtiene peor F1 de span (0,538 frente a 0,601), lo que indica fronteras de entidad menos precisas. Frente a privacy-filter leído por argmax en `transformers`, el modelo pequeño es claramente superior (0,809 frente a 0,726), aunque la comparación justa es con el decodificador Viterbi oficial de privacy-filter.

## Limitaciones y advertencias

- No es un modelo de OpenAI ni está afiliado a OpenAI; es una destilación independiente de openai/privacy-filter.
- Las fronteras de span son menos precisas que las del modelo profesor (F1 de span 0,538 frente a 0,601), lo que puede provocar que se incluyan palabras vecinas o el punto final en una entidad.
- En la integración con Presidio, los spans pueden crecer por alineación con tokens de spaCy; el autor solo verificó una frase por idioma.
- El rendimiento varía según el dominio: es peor que privacy-filter en ai4privacy y mejor en Gretel, por lo que conviene evaluarlo en el dominio objetivo antes de producción.
- Riesgo de alucinación y falsos positivos en la clasificación de entidades, especialmente en textos con formatos atípicos o idiomas con menos representación en los datos de entrenamiento.
- La ventana de contexto es de 512 tokens; los textos más largos requieren segmentación en ventanas, lo que puede partir entidades en los límites.
- No se han publicado datos sobre sesgos demográficos o lingüísticos específicos; el comportamiento en variedades dialectales o jerga no está documentado.
- La licencia MIT permite uso comercial, pero el modelo se distribuye sin garantías y el autor no ofrece soporte ni compromiso de mantenimiento.
- El modelo no realiza anonimización por sí mismo: solo detecta entidades; la sustitución o redacción debe implementarse con Presidio, LLM Guard u otra herramienta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LukasKunhardt/pii-filter-small
- Repositorio de código en GitHub: https://github.com/lukaskunhardt/pii-filter-small
- Modelo profesor openai/privacy-filter: https://huggingface.co/openai/privacy-filter
- Modelo base jhu-clsp/mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Documentación de transformers.js: https://huggingface.co/docs/transformers.js
- Presidio: https://github.com/data-privacy-stack/presidio
- Dataset nvidia/Nemotron-PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- Dataset gretelai/synthetic_pii_finance_multilingual: https://huggingface.co/datasets/gretelai/synthetic_pii_finance_multilingual
- Dataset DataikuNLP/kiji-pii-training-data: https://huggingface.co/datasets/DataikuNLP/kiji-pii-training-data
- Dataset ai4privacy/pii-masking-300k: https://huggingface.co/datasets/ai4privacy/pii-masking-300k
- Dataset piimb/pii-masking-benchmark: https://huggingface.co/datasets/piimb/pii-masking-benchmark
