# DanieleGammelli/g1-agentic-qwen35-9b-r0

## Resumen

g1-agentic-qwen35-9b-r0 es un ajuste fino (SFT) de parametros completos del modelo multimodal Qwen/Qwen3.5-9B, desarrollado por DanieleGammelli, orientado a control agentico de robots humanoides. Concretamente, se entrena sobre 256 demostraciones "golden" de tipo agente con entradas RGB-D para el robot Unitree G1, extraidas de los entornos de simulacion HumanoidDojo y RoboCasa365. El modelo resuelve el problema de convertir observaciones visuales y de profundidad en trayectorias de accion multi-turno con llamadas a herramientas (tool calling) dentro de un bucle cerrado de control robotico.

El entrenamiento se realizo con PyTorch FSDP1 (`FULL_SHARD`) sobre 4 GPU NVIDIA B200, con trayectorias de un solo paso de hasta 98.304 tokens y sin eliminar imagenes intermedias. Se congelaron los bloques ViT, los embeddings y el `lm_head` (2,45 B parametros), mientras que se entrenaron el tronco y el `visual.merger` (6,96 B parametros). El autor advierte explicitamente de que el checkpoint recomendado es `epoch03/`, ya que `final/` (epoch 6) sobreajusta y empeora las metricas held-out.

Es relevante ahora porque ejemplifica un patron emergente: reutilizar un VLM generalista de 9 B como politica agentica para robots humanoides mediante SFT de trayectorias largas, con evaluacion centrada en NLL por componente (razonamiento, nombre de herramienta, argumentos) en lugar de benchmarks academicos clasicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3_5ForConditionalGeneration): tronco de lenguaje + vision encoder ViT con `visual.merger` |
| Parametros totales | 9 B (aproximado; 2,45 B congelados + 6,96 B entrenables = 9,41 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 98.304 tokens (longitud maxima de secuencia de entrenamiento, single-pass) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` en su variante `Qwen3_5ForConditionalGeneration`, que combina un tronco de lenguaje con un encoder visual ViT y un modulo `visual.merger` para proyectar caracteristicas visuales al espacio del modelo. Durante el SFT se congelaron los bloques ViT, los embeddings y el `lm_head` (2,45 B parametros) y se actualizaron el tronco y el `visual.merger` (6,96 B parametros) en precision FP32 con AdamW y computo BF16, usando atencion SDPA.

El entrenamiento se realizo sobre 256 episodios de entrenamiento y 36 de validacion, con 96 pasos totales (6 epochs x 16), batch global de 16 trayectorias (4 GPU x 4 de acumulacion) y secuencias de hasta 98.304 tokens en modo append-only single-pass, sin eliminar imagenes. La perdida de entrenamiento bajo de 0,5433 a 0,1101 (verificada tras recarga en 0,0972). El pico de VRAM fue de 91,24 GB sobre 183 GB por B200. Cada checkpoint incluye `chat_template.jinja`, `g1_context_policy.json`, `processor_config.json` y ficheros de tokenizer para paridad con vLLM/SGLang en el entorno g1-eval. La procedencia esta fijada a `sft_qwen38 @ 7ccac7e`, `policy_sha256=1aeba0d6b4ce1f9c` y dataset `mjf-su/g1-agentic-sft256`.

## Capacidades

- Generacion de acciones agenticas multi-turno para control de robot humanoide Unitree G1 a partir de observaciones RGB-D.
- Razonamiento explicito en modo "thinking" (etiquetas think) antes de emitir llamadas a herramientas.
- Tool calling estructurado: genera nombre de herramienta, argumentos y estructura valida, con metricas especificas de NLL por componente.
- Procesamiento multimodal: integra imagenes RGB y mapas de profundidad (RGB-D) en la misma trayectoria de contexto.
- Razonamiento multi-paso en bucle cerrado: el modelo opera como politica que recibe observaciones sucesivas y emite acciones encadenadas.
- Capacidades multilingues: no disponible (no documentadas en la model card).
- Capacidades especiales: modo de razonamiento think, integracion con el entorno de evaluacion g1-eval y compatibilidad con vLLM/SGLang.

## Casos de uso

- Control de robot humanoide Unitree G1 en simulacion: el modelo actua como politica agentica que recibe observaciones RGB-D y emite llamadas a herramientas para manipular objetos o navegar en HumanoidDojo y RoboCasa365, aprovechando su contexto de 98.304 tokens para mantener el historial completo del episodio sin recortes.
- Investigacion en SFT de trayectorias largas: sirve como referencia reproducible para estudiar como el ajuste fino de parametros completos sobre pocos episodios (256) afecta al sobreajuste y a la calibracion de argumentos de herramienta, gracias a las metricas desglosadas por componente.
- Evaluacion de politicas en bucle cerrado: al incluir `g1_context_policy.json` y configuracion de procesador, se integra directamente en pipelines de evaluacion tipo g1-eval para medir exito de tarea en rollouts reales.
- Generacion de planes de accion con razonamiento explicito: el modo think permite inspeccionar la cadena de razonamiento previa a cada accion, util para depurar fallos en tareas de manipulacion.
- Prototipado de agentes roboticos con tool calling: el modelo puede conectarse a un conjunto de herramientas de control de bajo nivel y ser evaluado con vLLM o SGLang para medir latencia y throughput en entornos de simulacion.
- Estudio de calibracion y sobreajuste en modelos agenticos: la comparativa entre epochs (NLL total, think, tool_args, tool_name, tool_struct, entropy_args) permite analizar el fenomeno de "mas confianza y menos precision" en politicas cerradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card proporciona metricas de validacion por componente (NLL) a lo largo de los epochs:

| Epoch | val_nll_total | think | tool_args | tool_name | tool_struct | entropy_args |
|---|---|---|---|---|---|---|
| 0 (base) | 0,5866 | 1,9116 | 0,8576 | 0,1294 | 0,0124 | 0,7565 |
| 1 | 0,3815 | 1,1733 | 0,6724 | 0,0502 | 0,0088 | 0,6762 |
| 2 | 0,3500 | 1,0599 | 0,6415 | 0,0525 | 0,0083 | 0,6499 |
| 3 (recomendado) | 0,3488 | 1,0617 | 0,6288 | 0,0582 | 0,0085 | 0,6264 |
| 4 | 0,3654 | 1,1307 | 0,6326 | 0,0552 | 0,0083 | 0,6007 |
| 5 | 0,3957 | 1,2472 | 0,6486 | 0,0622 | 0,0088 | 0,5806 |
| 6 (final) | 0,4128 | 1,3148 | 0,6565 | 0,0672 | 0,0086 | 0,5702 |

El epoch 3 mejora el NLL total held-out un 40 % respecto a la base (0,5866 -> 0,3488) y el NLL de razonamiento un 44 % (1,9116 -> 1,0617). Estas cifras miden ajuste sobre un split de semillas disjuntas de las mismas 71 tareas de entrenamiento, no generalizacion entre tareas (`val_nll_unseen_task` es `null`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 9 B parametros en BF16 se situa en torno a 18-20 GB para pesos, mas el coste de las imagenes RGB-D y el contexto largo (hasta 98.304 tokens), que puede elevar el consumo de KV cache de forma significativa.
- GPU recomendadas: el entrenamiento se realizo en 4x NVIDIA B200 (sm_100) con un pico de 91,24 GB por GPU; para inferencia se recomienda al menos una GPU con 24-48 GB (A100, H100, L40S) si se usa el contexto completo.
- Cabe en GPU consumer: no disponible con certeza; con cuantizacion agresiva (no documentada) podria intentarse en RTX 4090 (24 GB), pero el contexto de 98.304 tokens y las entradas visuales lo hacen poco viable sin cuantizacion y recorte de contexto.
- Opciones de despliegue: vLLM y SGLang (paridad documentada con g1-eval via `chat_template.jinja`, `processor_config.json` y tokenizer); llama.cpp/Ollama no documentados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos equivalentes de control agentico para humanoides. Como referencia estructural, el modelo base Qwen/Qwen3.5-9B comparte arquitectura y tamano, pero carece del ajuste especifico para Unitree G1 y trayectorias RGB-D.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| g1-agentic-qwen35-9b-r0 | ~9,4 B | 98.304 | SFT agentico multimodal para Unitree G1 | other | Hugging Face |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | VLM generalista | no disponible | Hugging Face |
| Alternativas roboticas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sobreajuste severo: `final/` (epoch 6) es el peor checkpoint en datos held-out; el autor recomienda usar `epoch03/`. La entropia de argumentos cae monotonicamente mientras el NLL sube, indicando un modelo "mas confiado y menos preciso".
- Los numeros de validacion miden ajuste sobre un split de semillas disjuntas de las mismas 71 tareas, no generalizacion entre tareas; `val_nll_unseen_task` es `null`. La capacidad real debe medirse en bucle cerrado.
- En rollouts cerrados, los argumentos de herramienta erroneos pero confiados no se autocorrigen y los errores se acumulan a lo largo de episodios largos.
- Licencia "other": es necesario revisar los terminos completos antes de cualquier uso comercial; no se especifican restricciones concretas en la model card.
- Idiomas soportados no documentados; no se garantiza cobertura multilingue.
- Riesgo de alucinacion en la generacion de argumentos de herramienta y estructuras de accion, especialmente fuera de la distribucion de tareas de entrenamiento (HumanoidDojo y RoboCasa365).
- Sesgos conocidos: no disponibles.
- Dependencia de la configuracion de contexto (`g1_context_policy.json`) y del entorno g1-eval para reproducir el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/DanieleGammelli/g1-agentic-qwen35-9b-r0
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset: `mjf-su/g1-agentic-sft256` (referenciado en la model card, sin URL directa proporcionada)
- Entornos de simulacion: HumanoidDojo y RoboCasa365 (referenciados en la model card, sin URL directa proporcionada)
- Paper, blog, repositorio y demo: no disponibles en la informacion proporcionada.
