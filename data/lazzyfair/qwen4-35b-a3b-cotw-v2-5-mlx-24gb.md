# lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB

## Resumen

`lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB` es una cuantizacion de 3 bits en formato MLX del modelo multimodal `Qwen/Qwen4-35B-A3B` (revision `c93e56b`), publicada por el usuario lazzyfair bajo el proyecto COTW. Su objetivo es hacer viable la inferencia local del modelo original, que segun la model card requiere 113,7 GB de memoria, en Macs con Apple Silicon y 24 GB de memoria unificada. La cuantizacion se ha calibrado con GPTQ sobre 1.048.576 tokens disjuntos, sin dividir expertos MoE, y mantiene los controles internos de enrutamiento en precision completa.

El modelo base es un transformer MoE multimodal con vision y OCR, tool calling nativo y control de modo de razonamiento (etiquetas think). Esta version anade un runtime MLX propio con decodificacion especulativa adaptativa basada en la cabeza MTP del modelo base, ordenacion de expertos en `SwitchGLU` y kernels Metal especificos para `gated_delta`. Segun el autor, el modelo ocupa 14,15 GB de RAM de GPU en carga (16,17 GB de pico con un prompt de 12,5K tokens) y 25,0 GB en disco, con una tabla de lookup de 10,88 GB que se lee desde SSD mediante `F_NOCACHE`.

Es relevante porque demuestra que un MoE multimodal de gran tamano puede ejecutarse en hardware de consumo Apple con velocidades de decodificacion superiores a 100 tok/s en generacion greedy, algo poco habitual en cuantizaciones de 3 bits de modelos de esta escala. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque el formato MLX limita el despliegue a macOS arm64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP para decodificacion especulativa; 40 capas y 10.240 expertos segun la model card |
| Parametros totales | 56,8B en el modelo base segun la model card; el identificador del repo indica 35B-A3B, dato no verificado |
| Parametros activos | No disponible (el identificador sugiere A3B, es decir, ~3B activos, pero no se confirma en la informacion proporcionada) |
| Longitud de contexto | No disponible de forma explicita; la model card menciona pruebas con prompts de 12,5K tokens y chat de ~3,1K tokens |
| Tipos de cuantizacion | 3 bits GPTQ calibrado (B2-C6); KV cache en int8 mencionado en pruebas de chat |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`); no se menciona GGUF |

## Arquitectura y entrenamiento

El modelo base `Qwen/Qwen4-35B-A3B` es un transformer con mezcla de expertos (MoE) de 40 capas y 10.240 expertos, con capacidad multimodal de entrada imagen-texto y salida de texto. Incluye una cabeza MTP (multi-token prediction) que el runtime de esta cuantizacion aprovecha para decodificacion especulativa con profundidad adaptativa `K ∈ [1..4]` y umbral `τ = 0.72`, gateada por confianza. El runtime tambien aplica ordenacion de expertos en `SwitchGLU` para `L ≥ 2` (de 64 a 16), un kernel Metal de verificacion `gated_delta` de un solo dispatch y warmup de shaders de verificacion al arrancar y despertar.

La cuantizacion `B2-C6` se calibro con GPTQ sobre 1.048.576 tokens disjuntos sin dividir expertos MoE, manteniendo los controles de enrutamiento en precision completa. Segun el autor, recupera el 61,6% de la brecha de perplejidad en prosa y el 47,2% combinada respecto al modelo BF16 completo, iguala la perplejidad en codigo (2,779 frente a 2,788) y obtiene 24/24 en Trivia no vista. Como contrapartida, la KL teacher-forced en etiquetas think es un 12,2% mayor que en la version v1 (0,0665 frente a 0,0593) y el consumo de RAM al arrancar aumenta 0,39 GB. No se detalla la composicion del dataset de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles con modo de razonamiento controlable (etiquetas think).
- Comprension de imagen y OCR: la model card reporta 4/4 en pruebas de Vision y OCR.
- Tool calling nativo con decodificacion XML booleana, segun las mejoras integradas en el runtime.
- Soporte de agentes y razonamiento multi-paso mediante tool calling y modo de razonamiento.
- Generacion de codigo, con velocidades medidas en tareas de programacion en Python.
- Decodificacion especulativa adaptativa integrada en el runtime MLX.
- Servidor compatible con la API de OpenAI incluido en el paquete.
- Multilingue: solo ingles declarado en la model card.

## Casos de uso

- Asistente de programacion local en Mac: el modelo genera codigo Python a 109,8 tok/s en frio y 110,9 tok/s en caliente en modo greedy, lo que permite usarlo como copiloto interactivo sin conexion en un Mac de 24 GB.
- Procesamiento de documentos con OCR: la capacidad de vision y OCR (4/4 en las pruebas del autor) permite extraer texto de imagenes y capturas dentro de un flujo local, sin enviar datos a la nube.
- Agentes con tool calling: el soporte nativo de tool calling con decodificacion XML booleana facilita integrar el modelo en bucles de agente que invocan funciones externas, con el servidor compatible con OpenAI como punto de entrada.
- Chat conversacional con contexto medio: el runtime maneja prompts de ~3,1K tokens con KV cache int8 y decodificacion muestreada a 58,2 tok/s, adecuado para sesiones multi-turno en local.
- Analisis de prompts largos: el prefill alcanza 632 tok/s en frio a 12,5K tokens (0,23 s en cache caliente), util para resumir o consultar documentos extensos.
- Prototipado de investigacion en Apple Silicon: al estar en formato MLX con runtime abierto y pesos safetensors, sirve para experimentar con decodificacion especulativa, cuantizacion GPTQ y kernels Metal en hardware de consumo.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse completamente en local y dormir a 0,00 GB de RAM en reposo (despertando en 5,31 s), encaja en estaciones de trabajo donde los datos no pueden salir del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card incluye metricas internas de calidad y velocidad:

| Metrica | Valor reportado |
|---|---|
| Perplejidad en codigo (cuantizado vs BF16) | 2,779 vs 2,788 |
| Brecha de perplejidad recuperada (prosa) | 61,6% |
| Brecha de perplejidad recuperada (combinada) | 47,2% |
| Trivia no vista | 24/24 |
| KL teacher-forced en etiquetas think (v2 vs v1) | 0,0665 vs 0,0593 (+12,2%) |
| Vision y OCR | 4/4 PASS |
| Verificaciones totales | 22/22 PASS |
| Prefill a 12,5K tokens (frio) | 632 tok/s (0,23 s en cache caliente) |
| Decodificacion greedy en codigo Python | 109,8 tok/s frio / 110,9 tok/s caliente |
| Decodificacion muestreada (temp=0,7, LRUCache) | 76,8 tok/s |
| Chat muestreado con repetition_penalty=1,12 | 58,2 tok/s |
| RAM de GPU en carga | 14,15 GB |
| Pico de RAM con prompt de 12,5K tokens | 16,17 GB |
| Tamano en disco | 25,0 GB |
| Despertar desde reposo | 5,31 s |

## Requisitos de hardware

- Memoria unificada: minimo 24 GB en Mac con Apple Silicon (M1, M2, M3 o M4, macOS arm64), segun la model card.
- Espacio en disco: aproximadamente 25 GB libres; el repo en Hugging Face ocupa 38,2 GB.
- VRAM/RAM de GPU estimada: 14,15 GB en carga y 16,17 GB de pico con un prompt de 12,5K tokens, dentro del limite wired de macOS de 17,16 GB.
- GPU recomendadas: exclusivamente Apple Silicon; no hay soporte documentado para GPUs NVIDIA o AMD en esta publicacion.
- Cabe en GPU de consumo: si, en Macs de 24 GB o mas de memoria unificada.
- Opciones de despliegue: runtime MLX propio del autor con servidor compatible con OpenAI; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 632 tok/s a 12,5K tokens en frio; decodificacion de 109,8 a 110,9 tok/s en greedy y 58,2 tok/s en chat muestreado; despertar desde reposo en 5,31 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-COTW-v2.5-MLX-24GB | 56,8B segun model card (35B-A3B en el ID, no verificado) | No disponible | MLX safetensors 3 bits | Apache 2.0 | Hugging Face, 1.031 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B segun model card | No disponible | Safetensors BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-COTW v1 (B1_Hot64) | Mismo base | No disponible | MLX safetensors | Apache 2.0 | Etiqueta `v1-b1-hot64` del mismo repo |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; no hay evidencia de capacidades multilingues.
- La cuantizacion de 3 bits introduce perdida de calidad: se recupera el 47,2% de la brecha de perplejidad combinada respecto al BF16, y la KL en etiquetas think empeora un 12,2% respecto a la version v1.
- Exclusivo de Apple Silicon con MLX; no es desplegable en GPUs NVIDIA ni en servidores Linux convencionales sin conversion adicional.
- Requiere al menos 24 GB de memoria unificada y ~25 GB de disco; en Macs de 16 GB no cabe.
- El recuento de parametros del identificador (35B-A3B) no coincide con los 56,8B citados en la model card; el propio Hugging Face marca el recuento como no verificado.
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones de seguridad ni de sesgos en la informacion disponible.
- La tabla de lookup de 10,88 GB se lee desde SSD, por lo que el rendimiento depende de la velocidad del almacenamiento.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base y del runtime del autor antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-v2.5-MLX-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Etiqueta de respaldo v1: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/tree/v1-b1-hot64
- Datasheet PDF: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/assets/COTW-Qwen4-35B-A3B-B2-C6-Datasheet.pdf
- Informe de cuantizacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/evals/b2-c6-quantization-report.md
- Registro de verificacion: https://huggingface.co/lazzyfair/Qwen4-35B-A3B-COTW-MLX-24GB/blob/main/evals/standalone-verification-log.md
- Dispatch 01 (vision general): https://research.cotw-comp.com/posts/qwen4-35b-a3b-mlx-24gb/
- Dispatch 02 (analisis en profundidad): https://research.cotw-comp.com/posts/qwen4-56b-on-24gb-macbook/
- Dispatch 03 (historia del proyecto): https://research.cotw-comp.com/posts/i-never-meant-to-build-a-local-model/
- Actualizaciones del proyecto: https://research.cotw-comp.com/updates/
- Sitio del autor: https://thecodeofthewest.us
- Discusion mlx-lm relacionada: https://github.com/ml-explore/mlx-lm/discussions/2151
