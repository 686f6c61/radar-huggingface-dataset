# bolwang/Riemann-RUA-27B

## Resumen
Riemann-RUA-27B es un checkpoint de politica vision-lenguaje (vision-language policy) congelado en BF16, publicado por el usuario bolwang en Hugging Face, orientado a robotica y IA encarnada (embodied AI). El modelo se presenta como la politica de referencia para la tarea Riemann-RUA dentro del benchmark RoboDojo, con configuracion `arx_x5`, `action_type=joint`, sin profundidad (`depth=false`), sin skills y sin ladder, usando `motion=v1`. El pipeline declarado en el Hub es `robotics`.

El modelo cuenta con 27.356.728.560 parametros (aproximadamente 27,36 mil millones) almacenados en 18 shards safetensors que ocupan unos 54,7 GB en el repositorio, lo que concuerda con pesos en BF16 (unos 51 GB de pesos puros). La arquitectura base esta etiquetada como `qwen3_5`, lo que sugiere una familia derivada de Qwen3.5 adaptada como vision-language model para control robotico.

Su relevancia actual radica en que publica resultados de referencia medibles sobre 42 tareas canonicas y 2.100 episodios del benchmark RoboDojo, junto con un manifiesto de integridad SHA-256 y una receta de despliegue con vLLM (>= 0.19.0) que preserva la resolucion nativa 640x480 sin reescalado. La licencia es Apache 2.0, lo que facilita su uso y evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basada en la familia `qwen3_5` (transformer multimodal); detalles internos no disponibles |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 65.536 tokens (segun `--max-model-len 65536` en la receta de vLLM) |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (18 shards, BF16, ~51 GB de pesos; repo de 54,7 GB) |

## Arquitectura y entrenamiento
La model card identifica el modelo como un vision-language model puro-RGB (`pure-RGB`), es decir, consume imagenes RGB sin canal de profundidad (`depth=false`), y se etiqueta con la arquitectura `qwen3_5`. El checkpoint se describe como "frozen BF16", lo que indica que se distribuye como pesos congelados listos para inferencia, no como un proceso de entrenamiento abierto. No se proporcionan en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO.

Los detalles tecnicos destacables que si aparecen son operativos: el modelo se sirve con vLLM >= 0.19.0 configurando `--mm-processor-kwargs '{"min_pixels":65536,"max_pixels":327680}'` para que los fotogramas RoboDojo de 640x480 se mapeen a una rejilla exacta de parches de 30x40 sin reescalado (`Native 640x480 Zero-Downscaling`). La receta tambien habilita `--reasoning-parser qwen3`, `--tool-call-parser qwen3_coder` y `--default-chat-template-kwargs '{"enable_thinking":true}'`, lo que indica soporte de modo de razonamiento (etiquetas think) y de tool calling con parser especifico de Qwen3. No se mencionan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades
- Vision-lenguaje para robotica: procesa observaciones RGB (640x480) y genera acciones conjuntas (`action_type=joint`) para el entorno RoboDojo con el robot `arx_x5`.
- Razonamiento con modo thinking: la receta de vLLM activa `enable_thinking` y usa el parser de razonamiento `qwen3`, lo que implica soporte de cadenas de razonamiento (etiquetas think).
- Tool calling / function calling: se habilita `--enable-auto-tool-choice` con `--tool-call-parser qwen3_coder`.
- Procesamiento multimodal con limite configurable: `--limit-mm-per-prompt '{"image":16,"video":0}'` permite hasta 16 imagenes por prompt y desactiva video.
- Contexto largo: ventana de hasta 65.536 tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Otras capacidades (audio, generacion de codigo general, matematicas): no disponibles; el pipeline declarado es `robotics`.

## Casos de uso
- Manipulacion robotica en simulacion RoboDojo: el modelo actua como politica de control que, a partir de fotogramas RGB de 640x480, predice acciones conjuntas para el robot `arx_x5`; es adecuado porque el checkpoint esta calibrado para esa configuracion exacta (`action_type=joint`, `motion=v1`).
- Evaluacion comparativa de politicas embodied: sirve como linea base reproducible con resultados de referencia sobre 42 tareas y 2.100 episodios (Strict SR 52,08 %, Valid SR 52,60 %, Score 61,09), util para medir nuevas politicas contra un punto fijo.
- Investigacion en tareas de largo horizonte y memoria: el modelo reporta metricas especificas de Long-Horizon (34,50 Strict SR) y Memory (67,00 Strict SR), por lo que es util como referencia en experimentos que aíslan esas dimensiones.
- Despliegue en servidor con vLLM: la receta proporcionada permite levantar un endpoint compatible con OpenAI (`--chat-template-content-format openai`) con hasta 8 secuencias concurrentes (`--max-num-seqs 8`) y 88 % de utilizacion de memoria GPU, adecuado para entornos de evaluacion por lotes.
- Integracion en pipelines de agentes con tool calling: al soportar `qwen3_coder` como parser de llamadas a herramientas, puede integrarse en flujos donde el modelo decide invocar funciones de control o consulta antes de emitir una accion.
- Analisis de generalizacion (Std / Rand): con resultados separados para condiciones estandar y aleatorizadas (48,67 % frente a 37,67 %), es util para estudiar robustez ante variaciones del entorno.
- Prototipado en investigacion academica: la licencia Apache 2.0 y los manifiestos SHA-256 facilitan la reproducibilidad y la verificacion de integridad en publicaciones.

## Benchmarks y rendimiento
Resultados de referencia publicados en la model card (RoboDojo Seed-0, 42 tareas canonicas, 2.100 episodios):

| Metrica | Strict SR (%) | Valid SR (%) | Score |
|---|---:|---:|---:|
| Media 5-Dim (todas las 42 tareas) | 52,08 | 52,60 | 61,09 |
| Media 4-Dim (sin Open, 34 tareas) | 52,92 | 53,54 | 61,99 |
| Generalizacion (Std / Rand) | 43,17 (48,67 / 37,67) | — | 50,52 |
| Precision | 67,00 | — | 73,88 |
| Long-Horizon | 34,50 | — | 54,72 |
| Memory | 67,00 | — | 68,82 |
| Open | 48,75 | — | 57,52 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos en BF16 ocupan unos 51 GB, por lo que se necesita al menos ~55-60 GB de VRAM para cargar el modelo con cache KV adicional; la receta usa `--gpu-memory-utilization 0.88`.
- GPU recomendadas: la model card menciona explicitamente GPUs de 32 GB como 4x RTX 5090 con `--tensor-parallel-size 4`; para tensor-parallel-size 1 se requiere una GPU con memoria suficiente (por encima de ~60 GB, p. ej. A100 80 GB o H100).
- Cabe en consumer GPU: no en una sola unidad; si en configuracion multi-GPU de 4x RTX 5090 (32 GB cada una) segun la propia documentacion.
- Opciones de despliegue: vLLM >= 0.19.0 (receta oficial proporcionada). No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La configuracion sugiere hasta 8 secuencias concurrentes (`--max-num-seqs 8`) y desactiva prefix caching (`--no-enable-prefix-caching`).

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos sobre modelos comparables de la misma categoria (politicas vision-lenguaje para robotica) ni de sus parametros, contexto, rendimiento o licencia. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias
- Especializacion estrecha: es una politica robotica para RoboDojo con configuracion concreta (`arx_x5`, `action_type=joint`, `depth=false`, `skills=false`, `ladder=false`, `motion=v1`); fuera de ese entorno su comportamiento no esta documentado.
- Entrada puro-RGB: no usa profundidad (`depth=false`), lo que limita tareas que requieran informacion 3D explicita.
- Sin video: la receta desactiva video (`"video":0`) y limita a 16 imagenes por prompt.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no se documenta evaluacion especifica; al ser un modelo de lenguaje multimodal subyacente, existe riesgo en generacion de texto libre, aunque su uso principal es predictivo de acciones.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; no obstante, el checkpoint se distribuye como pesos congelados sin documentar el dataset de entrenamiento, lo que puede afectar a la trazabilidad.
- Caveats de produccion: requiere vLLM >= 0.19.0 y configuracion exacta del procesador multimodal para evitar reescalado; el manifiesto SHA-256 debe verificarse antes de desplegar. El numero de descargas (89) y likes (0) indica adopcion muy limitada, por lo que la validacion comunitaria es escasa.

## Enlaces
- Hugging Face: https://huggingface.co/bolwang/Riemann-RUA-27B
- Repositorio de codigo y adaptador de inferencia: https://github.com/bl-wang1/Riemann-RUA
