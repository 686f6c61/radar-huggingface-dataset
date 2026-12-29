# DevQuasar/PrimeIntellect.INTELLECT-4-GGUF

## Resumen
INTELLECT-4 es un modelo de lenguaje de gran escala desarrollado por PrimeIntellect, distribuido en formato GGUF por el usuario DevQuasar para su uso con llama.cpp y servidores compatibles. Con 284.334.567.511 parámetros totales, el modelo está orientado a generación de texto conversacional, razonamiento y código, e incorpora un modo de pensamiento configurable mediante el parámetro `reasoning_effort` (valores `low`, `high` y `max`). Su arquitectura corresponde a la familia DeepSeek-V4-Flash, según se deduce del modelo base del que se derivó la capa MTP incluida en este repositorio.

La principal novedad técnica de esta publicación es la capa opcional de Multi-Token Prediction (MTP) para decodificación especulativa, que acelera la generación de texto entre un 25% y un 56% según la configuración, y que funciona con todas las cuantizaciones del repositorio. El modelo está pensado para ser desplegado con llama-server y expone una API compatible con `/v1/chat/completions`, separando el contenido de pensamiento de la respuesta final.

El repositorio tiene un tamaño de 1241,4 GB y acumula 2020 descargas en Hugging Face, con una licencia no disponible y sin información declarada sobre idiomas soportados. La versión base de PrimeIntellect/INTELLECT-4 y la modelo base de la MTP (`deepseek-ai/DeepSeek-V4-Flash-Base`) se declaran conjuntamente como licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inferida del linaje DeepSeek-V4-Flash (transformer MoE, según la referencia al modelo base de la MTP); no confirmada en la model card |
| Parametros totales | 284.334.567.511 |
| Parametros activos | no disponible (la denominación "284B-A13B" sugiere 13B activos, pero no se confirma en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q4_K_M y otras cuantizaciones compatibles con llama.cpp |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio (la model card cita MIT para la base y el modelo origen de la MTP) |
| Formato de pesos | GGUF; capa MTP opcional en GGUF (`mtp-PrimeIntellect.INTELLECT-4.*.gguf`) |

## Arquitectura y entrenamiento
No se dispone de información directa sobre la arquitectura ni el proceso de entrenamiento de INTELLECT-4 en la model card proporcionada. Los únicos indicios son el modelo base declarado por DevQuasar (PrimeIntellect/INTELLECT-4) y la referencia a `deepseek-ai/DeepSeek-V4-Flash-Base` como base a partir de la cual se destiló la capa MTP. Esta última sugiere una arquitectura de tipo Mixture of Experts con proyecciones de experto compartido, pero no hay datos confirmados sobre número de tokens de entrenamiento, composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica más destacable es la incorporación de un módulo opcional de Multi-Token Prediction (MTP) construido por MrKingLollipop a partir de los pesos base, con proyecciones y expertos compartidos destilados para INTELLECT-4. Esta capa actúa como draft model en la decodificación especulativa de llama.cpp y permite predecir hasta 3 tokens por paso, aunque el rendimiento óptimo se obtiene con 2 tokens anticipados. El uso de la MTP requiere compilar llama.cpp desde el PR #36026 de ggml-org o aplicar un parche manual en `src/models/deepseek4.cpp`.

## Capacidades
- Generación de texto conversacional con formato de chat integrado en los ficheros GGUF.
- Modo de razonamiento configurable mediante `reasoning_effort` (`low`, `high`, `max`), útil para cachear distintas profundidades de pensamiento.
- Separación de contenido de pensamiento y respuesta final en llama-server (API `/v1/chat/completions`).
- Razonamiento multi-paso y matemáticas dentro del modo de pensamiento (según la evaluación agregada de prosa, código, matemáticas y JSON de la model card).
- Generación de código y respuestas estructuradas en JSON.
- Tool calling: los llamados se generan como texto plano; llama.cpp todavía no los parsea.
- Decodificación especulativa opcional mediante capa MTP para acelerar la generación.
- Capacidades multilingües: no declaradas.

## Casos de uso
- Asistente conversacional con razonamiento ajustable: usar `reasoning_effort=low` para respuestas rápidas y `high` o `max` para consultas técnicas complejas, usando el endpoint `/v1/chat/completions` de llama-server.
- Servicio de generación de código en entornos on-premise: aunque no hay tool calling nativo, la salida de código y JSON se puede integrar en pipelines que validen la salida por esquema.
- Razonamiento matemático y problemas multipaso: el modo pensamiento ampliado (`max`) está diseñado para tareas que requieren cadenas de razonamiento largas.
- Extracción estructurada de datos (JSON): la model card menciona explícitamente JSON dentro del benchmark interno de DevQuasar, por lo que es un escenario esperado.
- Aplicaciones de razonamiento con presupuesto de latencia estricto: combinando cuantización Q4_K_M y la capa MTP se alcanzan 40 tok/s en una RTX PRO 6000, apto para respuestas interactivas.
- Despliegue en clúster con offload de expertos: el ejemplo de DevQuasar reparte expertos de 26 capas en memoria del sistema, lo que permite ejecutar 284B parámetros en una GPU única de 96 GB.
- Experimentación en investigación con cuantizaciones mixtas: el repositorio incluye varias cuantizaciones GGUF y la capa MTP en Q4_K_M y Q8_0 para comparar latencias.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

La única medición cuantitativa del repositorio corresponde al rendimiento de la decodificación especulativa MTP con Q4_K_M en una RTX PRO 6000 (96 GB), con expertos de 26 capas en memoria del sistema y un solo usuario, sobre una media de prosa, código, matemáticas y JSON:

| Configuración | Velocidad | Tokens aceptados del borrador |
|---|---:|---:|
| Sin MTP | 31,9 tok/s | – |
| 1 token borrador | 39,5 tok/s | 79% |
| 2 tokens borrador | 40,1 tok/s | 66% |
| 3 tokens borrador | 38,1 tok/s | 50% |

## Requisitos de hardware
- VRAM estimada: con 284B parámetros, incluso Q4_K_M exigiría ~150 GB en disco y más de ~80-90 GB de VRAM si se mantienen todos los expertos en GPU; el ejemplo de DevQuasar muestra Q4_K_M funcionando en 96 GB con expertos de 26 capas en memoria del sistema, por lo que el offload es imprescindible.
- GPU recomendadas: RTX PRO 6000 (96 GB) para Q4_K_M con offload; esta es la única configuración verificada. Para cuantizaciones mayores o carga completa se necesitan nodos con múltiples GPU.
- No cabe en GPUs de consumo (RTX 4090, 5090, etc.): 284B parámetros no se pueden alojar ni siquiera con Q4_K_M en 24-32 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-server con `/v1/chat/completions`), y cualquier cliente compatible con el endpoint estándar de llama.cpp. El endpoint `/v1/chat/completions` se anuncia como compatible con `endpoints_compatible`.
- Latencia y throughput: 31,9 tok/s sin MTP y 40,1 tok/s con 2 tokens de borrador en la configuración descrita.
- Capa MTP: añade 5,0 GB (Q4_K_M) o 8,2 GB (Q8_0) sobre la cuantización principal.

## Comparativa con modelos similares
No se dispone de benchmarks ni de datos técnicos de los modelos indicados en la información proporcionada, por lo que la comparativa se limita a lo declarado en el repositorio.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| PrimeIntellect/INTELLECT-4 (base GGUF, esta ficha) | 284,3B | no disponible | no disponible | GGUF | Incluye opción MTP |
| deepseek-ai/DeepSeek-V4-Flash-Base | no disponible | no disponible | MIT | no disponible | Base declarada de la MTP |
| PrimeIntellect/INTELLECT-4 (modelo original) | no disponible | no disponible | MIT (según la model card) | safetensors (presumible) | Versión sin cuantizar de la que deriva este GGUF |

## Limitaciones y advertencias
- Licencia: no disponible en este repositorio; hay que consultar la licencia del modelo original PrimeIntellect/INTELLECT-4 antes de cualquier uso comercial. La model card cita MIT para el modelo base de la MTP, pero no para el modelo completo alojado aquí.
- Tool calling parcial: los llamados a herramientas llegan como texto plano porque llama.cpp no los parsea todavía, lo que obliga a postprocesar la salida o a mantener prompts que fijen el formato.
- MTP requiere compilar llama.cpp desde un PR no fusionado (ggml-org/llama.cpp#36026) o aplicar un parche manual en `src/models/deepseek4.cpp`. No es una función estable de serie.
- Despliegue complejo: 1241,4 GB de tamaño total del repositorio y 284B parámetros hacen que el modelo no sea viable en hardware de consumo; la única configuración verificada usa una GPU de 96 GB con offload de expertos a RAM.
- Idiomas: no se declara el conjunto de idiomas soportados, por lo que no se puede asumir cobertura multilingüe.
- Contexto: no se declara la longitud de ventana, lo que impide garantizar el comportamiento con entradas largas.
- Riesgo de alucinación: no hay evaluación publicada de factibilidad ni de tasas de alucinación en la model card.
- Etiquetas think: el formato de chat separa contenido de pensamiento y respuesta, pero el número de tokens de pensamiento no está documentado; en `reasoning_effort=max` (valor por defecto) la latencia puede crecer mucho.

## Enlaces
- Repositorio GGUF: https://huggingface.co/DevQuasar/PrimeIntellect.INTELLECT-4-GGUF
- Modelo base: https://huggingface.co/PrimeIntellect/INTELLECT-4
- Modelo base de la MTP: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-Base
- Capa MTP destilada: https://huggingface.co/MrKingLollipop/INTELLECT-4-284B-A13B-MLX-oQ2.5e-MTP
- PR de llama.cpp requerido: https://github.com/ggml-org/llama.cpp/pull/36026
- Web de DevQuasar: https://devquasar.com
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
