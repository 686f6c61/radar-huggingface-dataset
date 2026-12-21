# jesdga/DeepSeek-V4.1-Flash-1214-Basalt

## Resumen

DeepSeek-V4.1-Flash-1214-Basalt es un paquete de pesos cuantizados del modelo DeepSeek-V4.1-Flash-1214 de DeepSeek, preparado por el usuario jesdga para su uso con Basalt, un motor de inferencia local orientado a GPU NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. No es un modelo nuevo, sino una distribucion optimizada del modelo base en dos formatos: un pack UD-IQ1_M de 260 GB (cuantizacion agresiva de 1 bit con tabla Engram IQ4_NL) y un pack Native MXFP4 de 511 GB que conserva los pesos liberados por DeepSeek sin recuantizar.

El modelo es de tipo MoE (mixture of experts) y soporta vision, tool calling, modo de razonamiento con etiquetas think y una ventana de contexto de hasta 1.048.576 tokens. Incluye un drafter DSpark para decodificacion especulativa, de modo que los tokens redactados se verifican y la salida final es la del propio modelo.

Su relevancia practica radica en que permite ejecutar un modelo de gran escala en una o dos tarjetas Blackwell domesticas (RTX 5090 y RTX 5060 Ti) mas RAM del sistema, con tasas de decodificacion de entre 92 y 243 tokens por segundo segun el tipo de tarea, algo que no es posible con los pesos nativos sin cuantizar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion transformer; incluye proyector de vision y drafter DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`) |
| Tipos de cuantizacion | UD-IQ1_M (pesos IQ1_M + tabla Engram IQ4_NL); Native MXFP4 (expertos MXFP4, proyecciones MXFP8, embedding y head BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` (formato propietario del motor Basalt; no GGUF ni safetensors) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1214, una arquitectura MoE de DeepSeek. En el pack Native MXFP4 se conservan los pesos liberados originalmente: los expertos enrutados usan MXFP4, las proyecciones FP8 se convierten a MXFP8 y el embedding y la cabeza de salida permanecen en BF16. El pack UD-IQ1_M deriva de los GGUF de Unsloth en cuantizacion IQ1_M, con tabla Engram IQ4_NL, drafter DSpark de la release de DeepSeek y proyector de vision BF16 de Unsloth.

El paquete incorpora tres componentes adicionales al modelo base: una tabla Engram (que Basalt lee de disco por defecto), un drafter DSpark para decodificacion especulativa (los tokens redactados se verifican, por lo que la salida es la del modelo) y un proyector de vision que el motor codifica internamente desde el fichero. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable (etiquetas think) que el motor lee del propio fichero.
- Soporte de vision: imagenes procesadas mediante el proyector incluido con `--vision dynamic`.
- Tool calling y function calling: el motor lee la sintaxis de llamadas a herramientas del fichero del modelo.
- Soporte de agentes y razonamiento multi-paso, con contexto de hasta 1.048.576 tokens.
- Decodificacion especulativa con drafter DSpark, desactivable con `--spec 0`.
- Ejecucion en modo peer con dos tarjetas GPU, repartiendo expertos entre VRAM y RAM del sistema.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con hasta 1.048.576 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y la sintaxis de llamadas leidas del fichero permiten integrarlo en pipelines de CI/CD o asistentes de IDE con API compatible con OpenAI.
- Analisis de documentos largos con vision: el proyector de vision combinado con el contexto de un millon de tokens permite procesar informes, contratos o expedientes con imagenes intercaladas.
- Agentes autonomos multi-paso: el modo de razonamiento con etiquetas think y el soporte de herramientas lo hacen adecuado para tareas que requieren planificacion y ejecucion iterativa.
- Despliegue local en estacion de trabajo: con el pack UD-IQ1_M de 260 GB y una RTX 5090 mas 121 GiB de RAM se obtienen entre 92 y 243 tokens por segundo, suficiente para uso interactivo en local sin depender de la nube.
- Generacion de salida estructurada: el benchmark de structured output alcanza 243,5 tokens por segundo, lo que lo hace viable para extraccion de datos y rellenado de formularios en lotes.
- Investigacion y evaluacion de modelos: el pack Native MXFP4 conserva los pesos de DeepSeek sin recuantizar, util para reproducir resultados del modelo original en hardware Blackwell.

## Benchmarks y rendimiento

Mediciones de decodificacion del pack UD-IQ1_M con `basalt-bench` en frio, RTX 5090 (400 W), RTX 5060 Ti (180 W), 121 GiB de RAM, modo peer, KV en FP8, drafting por defecto y semilla 1. Cada capa coloca 37 expertos en la 5090, 45 en la 5060 Ti y 302 en RAM, sin lecturas de expertos desde disco.

| Fixture | Tokens generados | Tokens/s |
|---|---:|---:|
| Conversation | 844 | 92,4 |
| Structured output | 8.192 | 243,5 |
| Prose | 1.200 | 95,0 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM y almacenamiento: el pack UD-IQ1_M ocupa 260 GB en disco; el pack Native MXFP4 ocupa 511 GB repartido en dos ficheros (289 GB y 222 GB). El repositorio completo suma 770,7 GB.
- GPU recomendadas: NVIDIA Blackwell (sm_120), en concreto RTX 5090 y RTX 5060 Ti en la medicion publicada. El motor esta disenado para una tarjeta Blackwell, opcionalmente una segunda como nivel peer de expertos.
- RAM del sistema: en la prueba con dos tarjetas se usaron 121 GiB de RAM; los expertos que no caben en VRAM se colocan en RAM.
- No cabe en GPU de consumo convencional sin el esquema de reparto entre VRAM y RAM descrito; el propio motor exige arquitectura Blackwell.
- Opciones de despliegue: exclusivamente el motor Basalt (version 0.8.0 o posterior para el pack Native MXFP4), con API compatible con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: entre 92,4 y 243,5 tokens por segundo segun el fixture en la configuracion medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | no disponible | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-GGUF (Unsloth) | no disponible | no disponible | MIT | GGUF | Hugging Face (unsloth) |
| DeepSeek-V4.1-Flash-1214-Basalt | no disponible | 1.048.576 tokens | MIT | `.basalt` | Hugging Face (jesdga) |

No se dispone de datos de parametros ni de benchmarks de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El formato `.basalt` solo lo lee el motor Basalt; no es compatible con llama.cpp, vLLM ni otras herramientas habituales.
- El motor requiere GPU NVIDIA Blackwell (sm_120); no funciona en generaciones anteriores.
- El pack Native MXFP4 exige Basalt 0.8.0 o posterior y que ambos ficheros permanezcan en el mismo directorio, abriendo la parte 1.
- El pack UD-IQ1_M usa cuantizacion IQ1_M, agresiva en bits, con la perdida de calidad que ello implica frente a los pesos nativos.
- El rendimiento medido depende de la colocacion de expertos entre VRAM y RAM; con menos RAM o una sola tarjeta las tasas caeran.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni idiomas soportados.
- La licencia MIT permite uso comercial, pero el modelo base y los componentes derivados (drafter, proyector) provienen de terceros y conviene verificar sus terminos.
- El repositorio tiene 770,7 GB; la descarga y el almacenamiento requieren planificacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/jesdga/DeepSeek-V4.1-Flash-1214-Basalt
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Unsloth: https://huggingface.co/unsloth/DeepSeek-V4.1-Flash-1214-GGUF
- Motor Basalt (GitHub): https://github.com/jesdga95/basalt
- Documentacion de DeepSeek-V4.1 en Basalt: https://github.com/jesdga95/basalt/blob/main/docs/models/deepseek41.md
- Documentacion de modelos y router: https://github.com/jesdga95/basalt/blob/main/docs/configuration/models.md
- Web de Basalt: https://basaltllm.com
