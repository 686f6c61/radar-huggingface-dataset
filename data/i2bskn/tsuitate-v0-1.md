# i2bskn/tsuitate-v0.1

## Resumen

Tsuitate (衝立) v0.1 es un modelo de clasificación de tokens en japonés desarrollado por i2bskn que detecta información personal (PII) en texto para enmascararla antes de enviarla a modelos de lenguaje externos. Está construido sobre sbintuitions/modernbert-ja-70m, un encoder ModernBERT de aproximadamente 70 millones de parámetros, y se distribuye bajo licencia Apache 2.0.

El modelo resuelve un problema concreto de privacidad: filtrar datos sensibles en prompts y conversaciones antes de que salgan hacia servicios de terceros. Detecta 19 categorías (15 principales más ORGANIZATION, SECRET, ACCOUNT_HANDLE e IP_ADDRESS), incluyendo nombres, direcciones, números de teléfono, correo, tarjetas, cuentas bancarias, My Number, pasaporte, licencia de conducir, seguro médico, pensión, tarjeta de residencia y identificadores de miembro.

Su relevancia radica en que funciona en CPU con una latencia media de unos 13 ms por documento, lo que lo hace viable como capa de preprocesado en pipelines locales sin depender de GPU ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 70.165.671 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (ventana deslizante de 256 tokens para textos mas largos) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base ocupa 281 MB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Modelo base | sbintuitions/modernbert-ja-70m (MIT) |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un encoder ModernBERT afinado para clasificación de tokens (NER), heredado de sbintuitions/modernbert-ja-70m. La salida son etiquetas BIO a nivel de token que el paquete tsuitate convierte en spans a nivel de carácter con inicio, fin y categoría. La inferencia aplica dos postprocesados: extender spans cortados en medio de secuencias numéricas hasta el final del número, y unir spans de la misma categoría separados únicamente por espacios.

El entrenamiento usó 163.436 ejemplos, todos sintéticos o de fuentes públicas, sin datos reales de personas. La composición es: 30.000 ejemplos derivados de nvidia/Nemotron-PII-Japan convertidos a las categorías del modelo; 30.000 variantes de esos mismos documentos con formatos alternativos (números en ancho completo, tratamientos honoríficos, nombres en kana o romaji); 73.463 ejemplos generados con plantillas (instrucciones cortas, chat, código, logs y negativos); y 29.973 fragmentos de aozorabunko-clean con PII insertada. Se entrenaron tres ejecuciones con distinta semilla desde la misma inicialización y se promediaron los pesos.

## Capacidades

- Detección de PII a nivel de carácter en texto japonés con 19 categorías (PERSON, ADDRESS, POSTAL_CODE, DATE_OF_BIRTH, PHONE_NUMBER, EMAIL_ADDRESS, CREDIT_CARD_NUMBER, BANK_ACCOUNT_NUMBER, MY_NUMBER, PASSPORT_NUMBER, DRIVERS_LICENSE_NUMBER, HEALTH_INSURANCE_NUMBER, PENSION_NUMBER, RESIDENCE_CARD_NUMBER, MEMBER_ID, ORGANIZATION, SECRET, ACCOUNT_HANDLE, IP_ADDRESS).
- Enmascarado directo mediante `detector.mask(text)` con plantilla configurable (`[{label}]` por defecto).
- Manejo de textos largos mediante ventana deslizante de 256 tokens con solapamiento sobre el límite de 512 tokens.
- Funciona sobre entradas heterogéneas: instrucciones cortas, documentos pegados, tablas, código y logs.
- Inferencia en CPU sin GPU, con latencia media de 13 ms por documento en el conjunto de evaluación del autor.

## Casos de uso

- Filtrado previo de prompts hacia LLM externos: el modelo enmascara nombres, direcciones y teléfonos antes de enviar la petición a un proveedor de API, evitando la fuga de datos personales en la fase de entrada.
- Sanitización de logs de aplicación: se procesan logs que contienen correos, IPs y números de cuenta antes de almacenarlos o enviarlos a sistemas de observabilidad, aprovechando la detección de IP_ADDRESS y EMAIL_ADDRESS.
- Cumplimiento de normativa de privacidad en Japón: el modelo cubre categorías específicas del marco legal japonés (My Number, tarjeta de residencia, seguro médico, pensión), útil en flujos de tratamiento de datos sujetos a la ley de protección de información personal.
- Enmascarado en herramientas de soporte al cliente: se procesan transcripciones o correos entrantes antes de pasarlos a un asistente conversacional, reduciendo el riesgo de exponer datos de clientes en el contexto del modelo.
- Preprocesado en pipelines de datos para entrenamiento: se eliminan identificadores personales de corpus japoneses antes de usarlos en ajuste fino o análisis, con detección a nivel de carácter que permite reemplazos consistentes.
- Anonimización de documentos pegados en interfaces de chat: la ventana deslizante de 256 tokens permite procesar correos, actas y tablas extensas sin truncar, manteniendo la detección a lo largo de todo el documento.
- Auditoría de contenido en repositorios de código: detecta SECRET, ACCOUNT_HANDLE e IP_ADDRESS en fragmentos de código y logs, útil como paso previo a la publicación de artefactos.

## Benchmarks y rendimiento

Evaluación sobre conjunto sintético de 150 ejemplos no visto durante el ajuste (los valores de Tsuitate incluyen el postprocesado del paquete tsuitate):

| Metrica | Tsuitate | pii-ja-ner-onnx | Sumi | Privacy Filter |
|---|---|---|---|---|
| Fuga en `pasted` | 1,3% (11/850) | 10,4% (84/805) | 22,6% (180/798) | 38,8% (330/850) |
| Fuga en `short` | 0% (0/25) | 4,0% (1/25) | 32,0% (8/25) | 64,0% (16/25) |
| Falsos positivos en `short` | 0% (0/23) | 13,0% (3/23) | 21,7% (5/23) | 0% (0/23) |
| Falsos positivos en `confusable` | 10,0% (2/20) | 85,0% (17/20) | 45,0% (9/20) | 45,0% (9/20) |
| Fuga en PERSON | 0,2% (1/421) | 5,9% (25/421) | 15,2% (64/421) | 61,0% (257/421) |
| Fuga en MEMBER_ID | 4,5% (3/67) | 41,8% (28/67) | 80,6% (54/67) | 32,8% (22/67) |
| Tasa de sobremascarado | 3,0% | 21,6% | 8,8% | 11,2% |
| Latencia por documento (CPU) | 13 ms | 26 ms | 19 ms | 194 ms |

Sobre el corpus público de Sumi (no usado en entrenamiento):

| Metrica | Tsuitate | Sumi | pii-ja-ner-onnx | Privacy Filter |
|---|---|---|---|---|
| Fuga en test (2.000) | 1,5% (272/17.899) | 7,4% (1.327/17.899) | 14,0% (2.389/17.005) | 36,5% (6.539/17.899) |
| Fuga en OOD (520) | 4,4% (87/1.964) | 8,6% (168/1.964) | 15,5% (274/1.767) | 24,3% (477/1.964) |
| Falsos positivos en negativos (2.000) | 9,5% (190/2.000) | 0,8% (15/2.000) | 92,8% (1.856/2.000) | 32,7% (654/2.000) |

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo base ocupa 281 MB y el repo completo 0,3 GB, por lo que cabe en memoria RAM convencional.
- GPU recomendadas: no aplica; el diseño está orientado a CPU. Cualquier GPU moderna puede ejecutarlo con latencias inferiores a las reportadas en CPU.
- Compatibilidad con GPU de consumo: sí, cabe en cualquier GPU consumer por tamaño, aunque no es el escenario objetivo.
- Opciones de despliegue: librería `transformers` (pipeline token-classification) y el paquete `tsuitate` (`pip install tsuitate`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 13 ms por documento en CPU (Apple M6, PyTorch) sobre el conjunto de evaluación; el resto de comparativas en la misma máquina oscilan entre 19 y 194 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Fuga (test Sumi) | Falsos positivos (negativos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tsuitate v0.1 | ~70 M | NER japonés, 19 categorías | 1,5% | 9,5% | Apache 2.0 | Hugging Face, paquete `tsuitate` |
| NagaYu/sumi-ja-pii | no disponible | NER japonés con ONNX INT8 y capa de reglas | 7,4% | 0,8% | no disponible | Hugging Face |
| ssl-jp/pii-ja-ner-onnx | no disponible | NER japonés en ONNX fp32 | 14,0% | 92,8% | no disponible | Hugging Face |
| openai/privacy-filter | no disponible | Filtro de privacidad con decodificación Viterbi | 36,5% | 32,7% | no disponible | Hugging Face |

Tsuitate tiene la menor tasa de fuga en las comparativas publicadas, con un coste de falsos positivos superior al de Sumi en textos sin PII. Sumi es preferible cuando la prioridad es minimizar sobremascarado; Tsuitate, cuando la prioridad es no dejar datos personales sin ocultar.

## Limitaciones y advertencias

- Los conjuntos de evaluación son sintéticos; el rendimiento en prompts reales no está medido.
- Los identificadores de miembro (MEMBER_ID) varían por organización; formatos no presentes en los datos de entrenamiento tienden a escaparse (4,5% de fuga en la evaluación).
- El honorífico japonés «さん» puede incluirse dentro del span de PERSON cuando el tokenizador lo agrupa con el nombre: ocurrió en 18 de 183 ocurrencias en el conjunto de 500 ejemplos.
- La fuga residual no es cero en ninguna categoría; para casos donde una fuga es inaceptable debe combinarse con reglas y revisión humana.
- El modelo está entrenado solo para japonés; no se garantiza comportamiento en otros idiomas.
- La evaluación publicada depende del postprocesado del paquete `tsuitate`; usar solo el pipeline de `transformers` produce resultados distintos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base (MIT) y los datasets (CC BY 4.0) tienen sus propias obligaciones de atribución recogidas en el archivo NOTICE.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/i2bskn/tsuitate-v0.1
- Repositorio del paquete tsuitate: https://github.com/i2bskn/tsuitate
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-70m
- Dataset Nemotron-PII-Japan: https://huggingface.co/datasets/nvidia/Nemotron-PII-Japan
- Dataset aozorabunko-clean: https://huggingface.co/datasets/globis-university/aozorabunko-clean
- Modelo comparado Sumi: https://huggingface.co/NagaYu/sumi-ja-pii
- Corpus de evaluación de Sumi: https://huggingface.co/datasets/NagaYu/sumi-ja-pii-corpus
- Modelo comparado pii-ja-ner-onnx: https://huggingface.co/ssl-jp/pii-ja-ner-onnx
- Modelo comparado Privacy Filter: https://huggingface.co/openai/privacy-filter
