# IteraCompute/IteraCoder-4B-v2-FP8

## Resumen

IteraCoder-4B-v2-FP8 es la version cuantizada en FP8 de IteraCoder-4B-v2, un modelo de lenguage multimodal (texto e imagen) de 4.660 millones de parametros desarrollado por IteraCompute sobre la base de Qwen/Qwen3.5-4B. Emplea una cuantizacion dinamica FineGrainedFP8 con bloques de 128x128 en formato E4M3, reduciendo el checkpoint de 8,68 GiB en BF16 a 5,36 GiB (-38,24 %) con un SQNR medio de reconstruccion de pesos de 31,55 dB.

El modelo esta orientado a tareas de programacion y uso de herramientas (tool calling) en modo agente, con un pipeline declarado image-text-to-text que le permite procesar imagenes ademas de texto. Su relevancia practica radica en que cabe en una unica GPU de 8 GB (RTX 4060, L4) con vLLM o SGLang, manteniendo en BF16 nativo los modulos sensibles a la precision: embeddings, lm_head, los 297 tensores del codificador de vision, los 15 tensores MTP y las puertas de estado de DeltaNet.

La ficha describe la version FP8; el modelo padre en BF16 y la variante GGUF se publican en repositorios separados de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con capas DeltaNet (estado recurrente) y atencion, mas MTP (multi-token prediction) y codificador de vision; derivada de Qwen3.5-4B |
| Parametros totales | 4.659.865.088 (4,66 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | FineGrainedFP8 [128x128] E4M3 (pesos FP8, modulos criticos en BF16 nativo); el modelo padre dispone tambien de GGUF Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP8 + BF16 mixto), 2 shards, 5,36 GiB |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3.5-4B e incorpora capas DeltaNet, un mecanismo de atencion con estado recurrente lineal que reduce el coste de contexto largo frente a la atencion cuadratica clasica. El modelo incluye un codificador de vision (297 tensores) para entrada image-text-to-text y cabezas de multi-token prediction (MTP, 15 tensores) que permiten decodificacion especulativa y aceleran la generacion. La cuantizacion FP8 se aplica con granularidad de bloque 128x128 en formato E4M3, dejando en BF16 los embeddings atados, el lm_head, el codificador de vision, los tensores MTP, las puertas de estado de DeltaNet y las normalizaciones.

El entrenamiento del modelo padre se realizo con RLVR (reinforcement learning with verifiable rewards) sobre tareas de codigo y uso de herramientas, segun las etiquetas y la model card. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni la existencia de fases de RLHF o DPO. La model card reporta que el modelo padre reduce el numero medio de tokens de razonamiento (etiquetas think) en un 73,54 % respecto a la base Qwen3.5-4B (de 455,1 a 120,4 tokens) y mejora la tasa de cierre limpio de esas etiquetas del 69,44 % al 97,22 %, lo que indica un ajuste especifico para razonamiento conciso.

## Capacidades

- Generacion de texto y razonamiento en modo conciso, con etiquetas think de cierre controlado (97,22 % de cierre limpio en la evaluacion del padre).
- Generacion y edicion de codigo, con enfasis en Python ejecutable y tareas de tipo SWE.
- Razonamiento matematico y algoritmico (66,67 % en el bloque de matematicas algoritmicas y de sistemas del benchmark del padre).
- Tool calling y function calling estructurado (12/12 en el bloque de tool-use estructurado del benchmark del padre).
- Uso en modo agente y razonamiento multi-paso, con parsers dedicados en vLLM (`qwen3_coder` para tool calls y `qwen3` para razonamiento).
- Entrada multimodal image-text-to-text mediante codificador de vision en BF16 nativo.
- Multilingue limitado a ingles y chino.
- Decodificacion especulativa mediante cabezas MTP nativas.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con 5,36 GiB de pesos cabe en una RTX 4060 de 8 GB y permite autocompletado, generacion de funciones y refactorizacion sin enviar codigo a la nube, util en entornos con requisitos de confidencialidad.
- Agente de tool calling en produccion: el 100 % de acierto en el bloque de tool-use estructurado y los parsers nativos de vLLM (`--enable-auto-tool-choice --tool-call-parser qwen3_coder`) lo hacen adecuado para orquestar APIs, consultas a bases de datos y pipelines de automatizacion.
- Generacion de codigo en CI/CD: puede integrarse en pipelines para generar tests, parchear fallos detectados por linters o proponer correcciones a partir de logs de error, con latencia media de 12,71 s por tarea en el benchmark del padre.
- Atencion al cliente tecnica multilingue (ingles y chino): gestiona conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos e inclusion de documentacion.
- Analisis de capturas y diagramas: al aceptar entrada de imagen, puede extraer texto de capturas de error, interpretar diagramas de arquitectura o revisar interfaces para generar codigo asociado.
- Razonamiento matematico y algoritmico asistido: con un 66,67 % en tareas de matematicas algoritmicas y de sistemas del benchmark del padre, sirve para resolver problemas de complejidad, diseno de algoritmos y verificacion de formulas.
- Servicio de inferencia de alta concurrencia en GPU L4: el formato FP8 aprovecha los Tensor Cores FP8 de arquitecturas Ada y Hopper, reduciendo el coste por token frente al BF16 en despliegues cloud.

## Benchmarks y rendimiento

Los datos disponibles corresponden al modelo padre en BF16 nativo (evaluacion `IteraCoder-36-Deterministic-Eval-v1`, `do_sample=False`, `max_new_tokens=768`). No se han publicado resultados especificos de la version FP8 en la informacion disponible, aunque el SQNR de reconstruccion de pesos es de 31,55 dB.

| Metrica (36 tareas) | Qwen3.5-4B base | IteraCoder-4B-v2 | Delta |
|---|---|---|---|
| Overall Pass@1 | 55,56 % | 69,44 % | +13,88 pp |
| Python ejecutable / SWE (12 tareas) | 25,00 % | 41,67 % | +16,67 pp |
| Matematicas algoritmicas / sistemas (12 tareas) | 41,67 % | 66,67 % | +25,00 pp |
| Tool-use estructurado (12 tareas) | 100,00 % | 100,00 % | +0,00 pp |
| Precision tier rapido (14 tareas) | 78,57 % | 92,86 % | +14,29 pp |
| Precision tier profundo (22 tareas) | 40,91 % | 54,55 % | +13,64 pp |
| Tasa de cierre limpio de etiquetas think | 69,44 % | 97,22 % | +27,78 pp |
| Tokens think medios (36 tareas) | 455,1 | 120,4 | -73,54 % |
| Latencia media (BF16 fusionado) | 32,75 s | 12,71 s | 2,58x mas rapido |

## Requisitos de hardware

- VRAM para inferencia: 5,36 GiB de pesos en FP8; con overhead de KV cache y activaciones, el autor indica que cabe en una GPU de 8 GB con `--gpu-memory-utilization 0.90` y contexto de 32.768 tokens.
- GPU recomendadas: RTX 4060 (8 GB), NVIDIA L4 (24 GB, con Tensor Cores FP8), y cualquier GPU Ada o Hopper con soporte FP8; tambien funciona en RTX 3060 12 GB o 4060 Ti 16 GB con holgura.
- Cabe en GPU de consumo: si, en RTX 4060 de 8 GB; la variante GGUF Q4_K_M (2,62 GiB) llega a GPUs de 4 GB y a Apple Silicon de 8 GB.
- Opciones de despliegue: vLLM y SGLang (recomendados para FP8), Transformers; la variante GGUF con Ollama, LM Studio y llama.cpp.
- Latencia y throughput: la model card cita una latencia media de 12,71 s por tarea en el benchmark del padre en BF16 fusionado y una aceleracion de 2,58x respecto a la base; no se publican cifras de throughput (tokens/s) para la version FP8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-4B-v2-FP8 | 4,66 B | 32.768 | FP8, 5,36 GiB | Apache 2.0 | Especializado en codigo y agentes, multimodal, MTP |
| IteraCoder-4B-v2 (BF16) | 4,66 B | 32.768 | BF16, 8,68 GiB | Apache 2.0 | Version de referencia, misma precision que el benchmark |
| IteraCoder-4B-v2-GGUF | 4,66 B | 32.768 | Q4_K_M 2,62 GiB | Apache 2.0 | Para Ollama, llama.cpp y equipos de 4 GB |
| Qwen3.5-4B | 4 B | No disponible | BF16 | Apache 2.0 | Modelo base; 55,56 % Pass@1 en el benchmark de 36 tareas |

No se dispone en la informacion proporcionada de comparativas frente a otros modelos de codigo de tamano similar (por ejemplo, familias de 3-7 B), por lo que la comparacion se limita a las variantes de la propia familia y al modelo base.

## Limitaciones y advertencias

- La cuantizacion FP8 introduce un error de reconstruccion de pesos con SQNR medio de 31,55 dB (RMSE equivalente del 2,646 %); no hay evaluacion publicada del impacto de esa perdida en las tareas del benchmark.
- El modelo solo declara soporte para ingles y chino; el rendimiento en castellano no esta verificado.
- La ventana de contexto declarada en el ejemplo de despliegue es de 32.768 tokens; no se especifica si el modelo soporta extensiones mayores.
- El bloque de Python ejecutable y SWE obtiene un 41,67 % de acierto, por lo que no es fiable para tareas de ingenieria de software complejas sin supervision humana.
- Riesgo de alucinacion en generacion de codigo y llamadas a herramientas: el 100 % de tool-use estructurado se refiere a la correccion de formato, no a la validez semantica de los argumentos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-4B y conviene revisar las condiciones del modelo base.
- Las cabezas MTP y el codificador de vision permanecen en BF16, por lo que el ahorro de VRAM en FP8 es menor en despliegues con vision activa.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin historial de uso en produccion.

## Enlaces

- Hugging Face (modelo FP8): https://huggingface.co/IteraCompute/IteraCoder-4B-v2-FP8
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-4B-v2
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-4B-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
