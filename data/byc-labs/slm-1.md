# byc-labs/slm-1

## Resumen

SLM-1 es un modelo de clasificación de tokens (token classification) de 32 millones de parámetros desarrollado por BYC Labs, diseñado para detectar y enmascarar información personal (PII) y secretos en texto filipino, incluyendo inglés, tagalo y taglish. Se presenta como una alternativa "CPU-first": el modelo está pensado para ejecutarse en CPU sin GPU, con una versión cuantizada a INT8 de apenas 46,8 MB que procesa documentos en unos 7,5 ms de mediana.

El modelo se construye sobre una arquitectura encoder tipo ModernBERT (heredada de `jhu-clsp/ettin-encoder-32m` a través de `AgnostAI/agnost-pii`), con etiquetado BIOES para ocho categorías de entidades: `NAME`, `EMAIL`, `PHONE`, `ADDRESS`, `ID_NUMBER`, `SECRET`, `ONLINE_ID` y `DOB`. Su relevancia actual reside en que cubre normativa filipina de protección de datos (RA 10173, RA 11166, RA 11036) y reglas específicas para identificadores locales como PhilHealth, TIN, SSS, Pag-IBIG, PhilSys, UMID, pasaporte, LTO y PRC, lo que lo convierte en una herramienta práctica de privacidad en entornos con recursos limitados.

La ficha se basa exclusivamente en la información pública del repositorio de Hugging Face y de la model card; los apartados sin datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo ModernBERT (base: `jhu-clsp/ettin-encoder-32m` vía `AgnostAI/agnost-pii`) |
| Parametros totales | 32.043.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de 512 tokens con solapamiento (procesado por ventanas) |
| Tipos de cuantizacion | FP32 (122,5 MB) e INT8 (46,8 MB) |
| Idiomas soportados | tl (tagalo), en (inglés); taglish en la práctica |
| Licencia | MIT |
| Formato de pesos | ONNX (`model.onnx`, `model.int8.onnx`) y safetensors |
| Tarea (pipeline) | token-classification |
| Etiquetas | BIOES para NAME, EMAIL, PHONE, ADDRESS, ID_NUMBER, SECRET, ONLINE_ID, DOB |
| Libreria | onnx |
| Tamano del repo | 0,3 GB |
| Modelo base | AgnostAI/agnost-pii |

## Arquitectura y entrenamiento

SLM-1 es un modelo encoder de 32 millones de parámetros derivado de `AgnostAI/agnost-pii`, que a su vez se afina desde `jhu-clsp/ettin-encoder-32m`. La arquitectura sigue el patrón ModernBERT, orientada a clasificación de tokens y a inferencia eficiente en CPU. El modelo produce etiquetas BIOES por token para ocho categorías de PII y secretos, y se acompaña de umbrales por categoría (`thresholds.json`) y un tokenizador compartido entre las variantes FP32 e INT8.

El ajuste fino propio de SLM-1 utilizó ejemplos sintéticos filipinos junto con datos de replay en inglés procedentes de `nvidia/Nemotron-PII` (CC-BY-4.0) y `gretelai/gretel-pii-masking-en-v1` (Apache-2.0). Los datos de entrenamiento upstream de `agnost-pii` incluyen conjuntos de terceros bajo sus propias licencias. No se especifica en la información disponible el número total de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO (en un modelo de clasificación de tokens normalmente no aplica; no disponible como dato explícito). El SDK asociado añade reglas deterministas específicas de Filipinas para números de identificación, teléfonos y secretos etiquetados, que se combinan con la salida del modelo.

## Capacidades

- Detección y enmascarado de PII en texto en inglés, tagalo y taglish.
- Clasificación de tokens con etiquetado BIOES para ocho categorías: nombre, correo electrónico, teléfono, dirección, número de identificación, secreto, identificador en línea y fecha de nacimiento.
- Reconocimiento de identificadores filipinos específicos mediante reglas del SDK: PhilHealth, TIN, SSS, Pag-IBIG, PhilSys, UMID, pasaporte, LTO y PRC.
- Inferencia en CPU con ONNX Runtime, Tokenizers y NumPy, sin dependencia de PyTorch.
- Procesado por ventanas de 512 tokens con solapamiento para documentos largos.
- Función de redacción (`redact`) que devuelve el texto enmascarado y los spans detectados.
- Análisis de contextos sensibles para revisión (`analyze_dpa()` en el SDK), sin bloqueo automático de transferencias.
- No es un modelo generativo: no realiza razonamiento, generación de texto, código, matemáticas, visión ni tool calling.

## Casos de uso

- **Redacción de PII antes de almacenar o enviar datos**: el modelo detecta y enmascara nombres, correos, teléfonos e identificadores en documentos filipinos antes de persistirlos o compartirlos con terceros, ejecutándose en CPU con latencias de milisegundos.
- **Cumplimiento de la normativa filipina de protección de datos**: sirve como control técnico alineado con RA 10173, RA 11166, RA 11036 y avisos de la NPC, aplicando reglas locales para identificadores como TIN, SSS, PhilHealth o PhilSys que los detectores genéricos no cubren.
- **Anonimización en pipelines de análisis de datos**: integrable en procesos ETL o de logging para eliminar PII de registros antes de alimentar sistemas analíticos o de machine learning, gracias a su formato ONNX y su bajo consumo de recursos.
- **Preprocesado para atención al cliente**: en conversaciones multi-turno en taglish o inglés, el modelo puede enmascarar datos personales antes de que los textos se almacenen o se procesen por otros sistemas, reduciendo la exposición en logs.
- **Protección de secretos en texto libre**: la etiqueta `SECRET` permite detectar credenciales o tokens etiquetados en documentos y chats, complementando el enmascarado de PII.
- **Despliegue en entornos sin GPU**: al ejecutarse con ONNX Runtime en CPU (por ejemplo, en servidores modestos o portátiles), es adecuado para organizaciones con infraestructura limitada que necesitan controles de privacidad locales.
- **Revisión previa a transferencias de datos**: la función `analyze_dpa()` del SDK señala contextos sensibles para revisión humana antes de compartir información, como paso previo en flujos de cumplimiento.

## Benchmarks y rendimiento

La evaluación se realizó sobre cuatro suites públicas con 459 documentos, 1.630 entidades etiquetadas y 127 documentos limpios, en un Apple M2 con cuatro hilos y ONNX Runtime 1.32.0.

| Metrica | FP32 (solo pesos) | FP32 (pesos + SDK) | INT8 (solo pesos) | INT8 (pesos + SDK) |
|---|---:|---:|---:|---:|
| Character F2 | 0,9706 | 0,9766 | 0,9704 | 0,9765 |
| Strict entity recall | 91,72% | 93,44% | 91,53% | 93,31% |
| Cobertura >= 95% | 92,82% | 94,48% | 92,58% | 94,29% |
| Fugas parciales de dígitos finales | 4 | 1 | 4 | 0 |
| Documentos limpios marcados | 12/127 | 14/127 | 12/127 | 14/127 |
| Tiempo mediano de detección | 9,929 ms | 10,223 ms | 7,491 ms | 7,964 ms |

En una reproducción en Intel Core i7-10750H se coincidió en todas las cifras de precisión FP32 y en las dos cifras de strict recall INT8; tres métricas INT8 difirieron ligeramente (cobertura >= 95%: 92,70% solo pesos y 94,42% con SDK; Character F2 solo pesos: 0,9703; fugas parciales INT8 solo pesos: 3), atribuido a diferencias de redondeo de los kernels INT8 según la arquitectura de CPU.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no aplica en el modo previsto (CPU); en GPU, el modelo FP32 ocupa unos 122,5 MB de pesos y el INT8 unos 46,8 MB, por lo que la memoria necesaria es mínima.
- **GPU recomendadas**: no se especifican; el modelo está diseñado para CPU y no requiere GPU. Cualquier GPU consumer podría ejecutarlo, pero no es el escenario objetivo.
- **Cabe en consumer GPU**: sí, con amplio margen (menos de 0,2 GB de pesos).
- **Opciones de despliegue**: ONNX Runtime con Tokenizers y NumPy (SDK oficial `byc-labs/slm-1`), sin PyTorch. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no disponibles para este tipo de modelo).
- **Latencia y throughput estimados**: mediana de ~9,9 ms (FP32) y ~7,5 ms (INT8) por documento en Apple M2 con cuatro hilos; ~10,2 ms y ~8,0 ms respectivamente con las reglas del SDK. El throughput no se especifica.

## Comparativa con modelos similares

No se dispone de resultados de benchmark de otros sistemas en la información proporcionada. La model card indica explícitamente que no incluye puntuaciones de otros sistemas. Como referencia estructural, se puede comparar con su modelo base y con el encoder del que deriva:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SLM-1 | 32,0 M | 512 tokens por ventana | Token classification (PII filipina) | MIT | Hugging Face + SDK GitHub |
| AgnostAI/agnost-pii | no disponible | no disponible | Token classification (PII) | MIT | Hugging Face |
| jhu-clsp/ettin-encoder-32m | 32 M (aprox.) | no disponible | Encoder base | MIT | Hugging Face |

No se han publicado comparativas de rendimiento frente a estos modelos en la información disponible.

## Limitaciones y advertencias

- **Falsos negativos**: con el SDK, aproximadamente el 6,7% de las entidades etiquetadas no quedan totalmente cubiertas (109 entidades en INT8). Un enmascarado parcial puede dejar visible parte de un identificador; se recomienda revisar la salida antes de que salga del control del usuario.
- **Falsos positivos**: 14 de 127 documentos limpios tuvieron al menos un carácter marcado.
- **Dependencia del dominio**: el recall varió ~0,1 puntos al cambiar el dominio de los correos de prueba. Una de las cuatro suites también se usó como conjunto de desarrollo en rondas de entrenamiento anteriores, y las suites generadas por IA no fueron reetiquetadas completamente por personas. Es necesario evaluar el modelo con datos propios antes de confiar en él.
- **Ofuscación simple evade la detección**: con un espacio de ancho cero dentro de cada valor, la cobertura completa cayó del 94,4% al 2,3%; dígitos espaciados o de ancho completo reducen la cobertura a menos de la mitad. Se recomienda normalizar el texto (Unicode NFKC, eliminar caracteres invisibles) antes de la detección.
- **Ventanas de 512 tokens**: una entidad que cruza el límite de una ventana puede quedar dividida pese al solapamiento.
- **Alcance del SDK**: `analyze_dpa()` señala contextos sensibles para revisión, pero no bloquea transferencias.
- **Registro de datos**: nunca se debe registrar el texto de entrada, los valores detectados ni la salida.
- **Licencia y cumplimiento**: la licencia es MIT, pero el modelo no confiere cumplimiento legal automático ni certificación de la NPC; es un control técnico entre varios y está fuera de alcance para determinaciones legales o de cumplimiento, identificación o perfilado de personas, o como única salvaguarda de información personal sensible.
- **Datos de terceros**: los datos de entrenamiento upstream incluyen conjuntos de terceros bajo sus propias licencias; conviene revisar `THIRD_PARTY_LICENSES.md` del modelo base y el `NOTICE` del repositorio.

## Enlaces

- [Modelo en Hugging Face: byc-labs/slm-1](https://huggingface.co/byc-labs/slm-1)
- [Repositorio y SDK en GitHub: byc-labs/slm-1](https://github.com/byc-labs/slm-1)
- [Documento de limitaciones (docs/LIMITATIONS.md)](https://github.com/byc-labs/slm-1/blob/main/docs/LIMITATIONS.md)
- [Modelo base: AgnostAI/agnost-pii](https://huggingface.co/AgnostAI/agnost-pii)
- [Licencias de terceros de AgnostAI/agnost-pii](https://github.com/AgnostAI/agnost-pii/blob/main/THIRD_PARTY_LICENSES.md)
- [Encoder base: jhu-clsp/ettin-encoder-32m](https://huggingface.co/jhu-clsp/ettin-encoder-32m)
- [Paper de referencia (arXiv:2507.11412)](https://arxiv.org/abs/2507.11412)
