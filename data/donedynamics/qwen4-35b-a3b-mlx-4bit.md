# donedynamics/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una conversión cuantizada a 4 bits del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba. La conversión la publica el usuario donedynamics y está específicamente optimizada para Apple Silicon mediante la librería MLX. El modelo base cuenta con 35 000 millones de parámetros, de los cuales 3 000 millones se activan por token, y una ventana de contexto de 1 048 576 tokens.

El interés de esta ficha radica en que no se trata de una cuantización uniforme estándar: el autor documenta que un `mlx_lm.convert -q` convencional degrada la perplejidad en aproximadamente un tercio en esta arquitectura, por lo que aplica una receta mixta que preserva en bf16 los mezcladores de hiperconexión y sube a 8 bits los embeddings y el `lm_head`. El resultado mantiene una perplejidad de 8.926 frente a los 8.913 del modelo en bf16, con un tamaño en disco de 35,7 GB.

Es relevante para desarrolladores que quieran ejecutar un MoE de 35B con contexto de un millón de tokens en hardware Apple de gama alta, algo imposible con los pesos originales en bf16 (111,1 GB). La licencia Apache-2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida lineal/dispersa (familia qwen4_moe) |
| Parametros totales | 55.518.000.128 (según safetensors); el autor indica 35B en la nomenclatura del modelo |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | 4 bits mixto (4,5 bits por peso de media): mezcladores de hiperconexión en bf16, embeddings y lm_head a 8 bits, resto con group size 32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 35,7 GB en disco |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con atención híbrida que combina mecanismos lineales y dispersos, diseñado para sostener contextos de hasta 1 048 576 tokens. La arquitectura introduce lo que el autor denomina mezcladores de hiperconexión, que combinan cuatro flujos residuales del modelo; estos módulos son pequeños y, al cuantizarlos a 4 bits, concentran la mayor parte de la degradación de calidad. El modelo activa 3 000 millones de parámetros por token sobre un total nominal de 35 000 millones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en la información proporcionada. La conversión a MLX no incluye la cabeza de predicción multi-token (MTP): los 31 tensores correspondientes se han omitido, por lo que no es posible la decodificación especulativa usando la propia cabeza del modelo. Las tablas de embeddings de n-gramas se conservan y se cuantizan junto con el resto de pesos.

## Capacidades

- Generación de texto conversacional y de un solo turno, con plantilla de chat propia.
- Modo de razonamiento (thinking mode) activado por defecto en la plantilla de chat; puede desactivarse con `enable_thinking=False`.
- Razonamiento multi-paso y aritmética básica (validado en las pruebas de sanidad del autor con prompts de aritmética).
- Generación de código y salida estructurada en JSON (incluido en las pruebas de sanidad).
- Capacidad multilingüe parcial: las pruebas de sanidad incluyen prompts en turco y ruso, superados en 6 de 6 casos.
- Seguimiento de instrucciones.
- No soporta visión en esta build; el autor remite a la variante VL para imágenes.
- No se documenta soporte de tool calling ni de function calling en la información disponible.

## Casos de uso

- Procesamiento de documentos largos: con 1 048 576 tokens de contexto, el modelo puede ingerir libros completos, expedientes o bases de código extensas en una sola pasada sin técnicas de recuperación externa, lo que simplifica pipelines de análisis documental.
- Asistente de programación local en Mac: la build de 35,7 GB cabe en un Mac Studio con 512 GB de memoria unificada y ofrece 61,3 tok/s de decodificación, suficiente para autocompletado interactivo y generación de funciones en un entorno sin GPU dedicada.
- Análisis de repositorios completos: la ventana de un millón de tokens permite cargar árboles de código de tamaño medio y realizar tareas de revisión, refactorización o explicación con contexto global del proyecto.
- Generación de JSON estructurado para integración en backends: el modelo produce salidas JSON válidas (verificado en las pruebas de sanidad), lo que lo hace apto para extracción de datos y rellenado de formularios en pipelines automatizados.
- Atención al cliente multilingüe: el soporte demostrado de turco y ruso, junto con el contexto largo, permite gestionar conversaciones multi-turno con historial extenso en varios idiomas.
- Razonamiento matemático y resolución de problemas paso a paso: el modo de razonamiento permite obtener cadenas de pensamiento detalladas para tareas de aritmética y lógica, útil en entornos educativos o de verificación.
- Prototipado e investigación en local: al ser una conversión MLX con receta reproducible (script `convert_qwen4.py` publicado), sirve para experimentar con MoE de gran tamaño en hardware de consumo profesional sin infraestructura de servidor.

## Benchmarks y rendimiento

El autor publica mediciones de perplejidad y velocidad de inferencia en un Mac Studio con Apple M3 Ultra y 512 GB de memoria. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Build | Tamano | Decode | Decode @16K | Prefill @16K | Memoria pico | Perplejidad | Sanity |
|---|---|---|---|---|---|---|---|
| 4bit (esta build) | 35,7 GB | 61,3 tok/s | 55,2 tok/s | 2608,9 tok/s | 38,3 GB | 8,926 (+0,013) | 6/6 |
| 6bit | 45,2 GB | 53,4 tok/s | 48,4 tok/s | 2485,2 tok/s | 47,8 GB | 8,923 (+0,010) | 6/6 |
| 8bit | 59,0 GB | 52,3 tok/s | 47,7 tok/s | 2606,3 tok/s | 61,6 GB | 8,920 (+0,007) | 6/6 |
| bf16 | 111,1 GB | 47,2 tok/s | 43,0 tok/s | 2605,9 tok/s | 113,6 GB | 8,913 (+0,000) | 6/6 |

La perplejidad se mide sobre 64 muestras fijas de 512 tokens; el bf16 de referencia es 8,913 ± 0,151, por lo que diferencias inferiores a un error estándar se consideran ruido. La prueba de sanidad consiste en seis prompts cortos (aritmética, turco, ruso, código, JSON e instrucciones) verificados por subcadena.

## Requisitos de hardware

- Memoria: 38,3 GB de pico a 16K de contexto; el tamaño en disco es de 35,7 GB.
- Hardware medido: Mac Studio con Apple M3 Ultra y 512 GB de memoria unificada, macOS 26.5.2, mlx 0.32.5.
- Cabe en equipos Apple Silicon con al menos 48 GB de memoria unificada para contextos moderados; para aprovechar la ventana completa de 1M tokens se necesita bastante más memoria.
- No está pensado para GPU NVIDIA ni CUDA; el formato es MLX y requiere Apple Silicon.
- Despliegue: `mlx-lm` con la rama `qwen4-moe` (PR abierto ml-explore/mlx-lm#2140), instalada vía `pip install "git+https://github.com/jundot/mlx-lm@7b35ab57159442082a64f0a8282ea61b4940cd17" tiktoken xgrammar`. La versión publicada de `mlx-lm` (0.32.2) no reconoce la arquitectura `qwen4_moe`.
- El tokenizador es código remoto: es necesario pasar `trust_remote_code`.
- Rendimiento medido: 61,3 tok/s de decodificación y 2608,9 tok/s de prefill a 16K de contexto.
- No compatible con vLLM, llama.cpp, Ollama ni TGI en su forma actual, al depender de MLX y de una rama no fusionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-4bit (esta build) | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Hugging Face, MLX | 35,7 GB, 61,3 tok/s en M3 Ultra |
| Qwen4-35B-A3B-MLX-6bit | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Hugging Face, MLX | 45,2 GB, 53,4 tok/s, perplejidad 8,923 |
| Qwen4-35B-A3B-MLX-8bit | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Hugging Face, MLX | 59,0 GB, 52,3 tok/s, perplejidad 8,920 |
| Qwen4-35B-A3B (bf16 original) | 35B MoE (3B activos) | 1.048.576 | Apache-2.0 | Hugging Face | 111,1 GB, 47,2 tok/s en MLX, perplejidad 8,913 |

No se dispone de datos de benchmarks estándar para comparar con modelos de otros fabricantes; la comparación se limita a las distintas cuantizaciones del mismo modelo base publicadas por el mismo autor.

## Limitaciones y advertencias

- Depende de una rama no fusionada de `mlx-lm` (PR #2140); el comportamiento puede cambiar cuando se integre en la versión principal.
- No incluye la cabeza MTP, por lo que no se puede usar decodificación especulativa con la propia cabeza del modelo.
- Ausencia de soporte de visión en esta build; para imágenes hay que recurrir a la variante VL.
- El modo de razonamiento está activado por defecto: con `max_tokens` bajo se puede devolver solo el razonamiento sin respuesta final; es necesario pasar `enable_thinking=False` para respuestas directas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de robustez en la información disponible.
- Idiomas soportados no documentados oficialmente; solo se han verificado turco y ruso en pruebas de sanidad.
- La build está limitada a Apple Silicon; no es desplegable en infraestructura NVIDIA estándar.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial, pero conviene revisar los términos del modelo original Qwen4-35B-A3B.
- Las mediciones de rendimiento provienen de una sola máquina y una sola ejecución por build; el autor las describe como orientativas, no como suite de benchmarks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 6bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-6bit
- Build 8bit: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-8bit
- Build bf16: https://huggingface.co/donedynamics/Qwen4-35B-A3B-MLX-bf16
- Pull request de soporte en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2140
- Rama de mlx-lm usada: https://github.com/jundot/mlx-lm/tree/qwen4-moe
- Script de conversión: https://github.com/devrim-1283/qwen-mlx-builds/blob/main/scripts/convert_qwen4.py
- Scripts de evaluación: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/scripts
- Resultados en bruto: https://github.com/devrim-1283/qwen-mlx-builds/tree/main/results
