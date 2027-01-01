# mradermacher/lfm3-1.7b-zorai-GGUF

## Resumen

`mradermacher/lfm3-1.7b-zorai-GGUF` es la distribucion en formato GGUF de los pesos cuantizados del modelo `mkurman/lfm3-1.7b-zorai`, una variante de 1.728 millones de parametros derivada de la familia LFM3 (Liquid Foundation Model 3) de Liquid AI y especializada en uso agentico y llamada a herramientas. El modelo original se etiqueta como "backprop-free", lo que indica que su entrenamiento o ajuste no depende exclusivamente de retropropagacion clasica, un enfoque poco frecuente en la literatura abierta. El paquete GGUF permite ejecutar el modelo en CPU, GPU consumer y entornos con poca VRAM sin necesidad de infraestructura de servidor.

La relevancia de esta ficha radica en que agrupa en un unico repositorio doce niveles de cuantizacion, desde Q2_K (0,9 GB) hasta f16 (3,6 GB), pensados para equipos con memorias muy dispares y para pipelines de agentes que necesitan modelos pequenos con soporte de tool calling. El autor de la cuantizacion es `mradermacher` y el modelo base es `mkurman/lfm3-1.7b-zorai`.

Conviene advertir que la model card disponible es la del repositorio de cuantizacion, no la del modelo original: no incluye datos de entrenamiento, longitud de contexto, benchmarks ni idomas distintos del ingles. Todo lo que no aparece en la informacion proporcionada se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `lfm3`/`liquid`, familia Liquid Foundation Model 3) |
| Parametros totales | 1.728.801.600 (1,7 B, segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 y f16 (12 variantes) |
| Idiomas soportados | ingles (`en`) |
| Licencia | other (licencia no estandar; consultar terminos del modelo base) |
| Formato de pesos | GGUF (cuantizacion estatica, `quantize_version: 2`, `output_tensor_quantised: 1`) |

## Arquitectura y entrenamiento

No se dispone de la arquitectura del modelo en la informacion proporcionada. La model card solo incluye etiquetas (`lfm3`, `liquid`, `zorai`, `agentic`, `tool-use`, `reasoning`, `backprop-free`, `vllm`) y metadatos de la cuantizacion. El identificador LFM3 y la etiqueta `liquid` apuntan a la familia Liquid Foundation Model 3 de Liquid AI, pero no se detalla en el repositorio si la arquitectura es un transformer puro, una red neuronal liquida (LNN) o un hibrido, ni si emplea atencion lineal o mecanismos recurrentes.

Tampoco se especifican datos de entrenamiento: numero de tokens, composicion del dataset, si hubo RLHF o DPO, ni el procedimiento exacto que justifica la etiqueta "backprop-free". El repositorio es exclusivamente un artefacto de cuantizacion producido por `mradermacher` sobre `mkurman/lfm3-1.7b-zorai`, y no incluye documentacion sobre el proceso de entrenamiento del modelo original.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational`).
- Razonamiento y uso agentico, segun las etiquetas `agentic`, `reasoning` y `tool-use`.
- Llamada a herramientas y function calling (etiqueta `tool-use`).
- Capacidad declarada de integrarse con `vllm` y estar en `endpoints_compatible` (compatible con endpoints tipo servidor).
- Soporte de un unico idioma: ingles.
- Nivel de soporte de codigo, matematicas, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Agentes de llamada a herramientas en entornos ligeros: el modelo esta etiquetado como `tool-use` y `agentic`, por lo que puede encajar en pipelines que orquestan funciones externas (APIs, busquedas, calculadoras) cuando el presupuesto de VRAM es limitado y basta la cuantizacion Q4_K_M (1,2 GB).
- Ejecucion local en portatiles y estaciones sin GPU dedicada: la disponibilidad de cuantizaciones Q2_K a Q8_0 permite correr el modelo en CPU con llama.cpp u Ollama, util para prototipos o herramientas internas de desarrollo.
- Clasificacion y enrutado de conversaciones en ingles: para agentes que deciden que herramienta o ruta invocar en un flujo multietapa, un modelo de 1,7 B reduce coste y latencia frente a alternativas mas grandes.
- Asistentes conversacionales de baja latencia: la variante Q4_K_M indicada como "fast, recommended" y la Q8_0 indicada como "fast, best quality" son adecuadas para respuestas interactivas en entornos con requisitos de rendimiento estrictos.
- Prototipado rapido de aplicaciones de IA generativa: usar la cuantizacion f16 o Q8_0 durante desarrollo para evaluar calidad y luego bajar a Q4_K_S/Q4_K_M en produccion, manteniendo el mismo codigo de inferencia en llama.cpp o vLLM.
- Integracion en endpoints autoalojados: la etiqueta `endpoints_compatible` y el soporte de `vllm` permiten desplegar el modelo detras de una API compatible con OpenAI en una sola GPU consumer.
- Extraccion y resumen de informacion en ingles dentro de un pipeline automatizado: idoneo cuando el coste por inferencia importa y la tarea es acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de cuantizacion no incluye MMLU, HumanEval, GSM8K, ARC ni ninguna otra metrica; solo referencia una grafica externa de perplejidad de cuantizaciones de ikawrakow y un gist de Artefact2 sobre calidad relativa de tipos de cuantizacion. Esos enlaces no aportan resultados numericos del modelo concreto.

## Requisitos de hardware

- VRAM estimada: desde aproximadamente 0,9 GB para Q2_K hasta 3,6 GB para f16, segun los tamanos de fichero publicados en la model card (Q4_K_M = 1,2 GB; Q8_0 = 1,9 GB). La memoria real en ejecucion sera algo mayor por el contexto KV.
- GPU recomendadas: no se especifican en la informacion disponible; cualquier GPU consumer moderna (por ejemplo, una RTX 4090) sobra para Q8_0, mientras que para f16 se necesita alrededor de 4 GB de VRAM. Para servidores no hay requisitos publicados.
- GPU consumer: si, cabe en practicamente cualquier GPU consumer y tambien en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp y Ollama por el formato GGUF; `vllm` aparece en las etiquetas; tambien la etiqueta `endpoints_compatible` indica compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato incluido en esta ficha |
|---|---|---|---|---|---|
| lfm3-1.7b-zorai (GGUF de mradermacher) | 1,7 B | no disponible | en | other | GGUF |
| Modelos de 1-3 B tipo Qwen, Llama y SmolLM en GGUF | 1-3 B | no disponible en esta ficha | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada para establecer una comparativa cuantitativa con modelos equivalentes de 1,7 B. Cualquier comparacion seria sin numeros de benchmark verificados.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan en la model card.
- Riesgo de alucinacion: inherente a un modelo de 1,7 B y no evaluado en la informacion disponible.
- Idioma: solo ingles; no se garantiza buen rendimiento en castellano ni en otros idiomas.
- Licencia `other`: no es una licencia estandar tipo Apache 2.0 o MIT; es obligatorio revisar los terminos del modelo base `mkurman/lfm3-1.7b-zorai` antes de uso comercial.
- Contexto: no se conoce la longitud de contexto soportada, lo que impide planificar casos de uso que requieran ventanas largas.
- Cuantizacion: la cuantizacion Q3_K_M esta marcada como "lower quality" y la f16 como "overkill"; las cuantizaciones Q2_K y Q3 pierden calidad de forma notable.
- Los pesos pesados (repo de 15,9 GB) incluyen todas las variantes; descargar solo el fichero GGUF necesario.
- No se indican pesos con imatrix ni ponderados por el autor de la cuantizacion: los cuantizados ponderados "seem not to be available (by me) at this time".

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/lfm3-1.7b-zorai-GGUF
- Modelo base: https://huggingface.co/mkurman/lfm3-1.7b-zorai
- Pagina de descargas y vision general del autor: https://hf.tst.eu/model#lfm3-1.7b-zorai-GGUF
- Referencia sobre uso de ficheros GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de perplejidad de cuantizaciones de ikawrakow: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Empresa del autor de la cuantizacion: https://www.nethype.de/
