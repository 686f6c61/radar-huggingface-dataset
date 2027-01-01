# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx es una version cuantizada a 4 bits en formato MLX del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, publicada por el usuario divinetribe. El modelo combina un transformer de lenguaje de 9,7B parametros con una torre de vision, bajo la arquitectura Qwen3_5ForConditionalGeneration, y ha sido convertido para su ejecucion en Apple Silicon mediante la libreria mlx-vlm.

Su rasgo diferencial es la ablacion direccional ("abliteration") aplicada sobre el modelo base: se identifico un subespacio de rechazo de rango 1 en la capa 21 de 32 y se proyecto fuera de los embeddings y de las proyecciones que escriben en el flujo residual (65 tensores), reduciendo las negativas del modelo a peticiones que considera sensibles sin reentrenar. La torre de vision permanece intacta byte a byte. El objetivo es ofrecer un asistente multimodal conversacional sin las restricciones de seguridad habituales del modelo original, ejecutable en Macs con 16 GB o mas de memoria unificada.

El modelo es relevante por su perfil de despliegue: 6,0 GB en 2 shards, cuantizacion de grupo 64, compatibilidad con LM Studio y mlx-vlm, y un rendimiento medido de ~100 tokens/s en un MacBook Pro M5 de 128 GB. Sin embargo, al tratarse de un derivado abliterado y con licencia "other", requiere evaluacion cuidadosa antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal texto-imagen |
| Parametros totales | 9,7B (segun model card; tamano de repo 6,0 GB en 4 bits) |
| Parametros activos | no disponible (no se indica si es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, group size 64 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de allenai/LitAgent-Single-SFT-9B) |
| Formato de pesos | safetensors (MLX), 1260 tensores, 2 shards |

## Arquitectura y entrenamiento

El modelo es un Qwen3_5ForConditionalGeneration, una arquitectura multimodal compuesta por un transformer de lenguaje y una torre de vision, optimizada para tareas image-text-to-text. La torre de vision se ha mantenido sin modificaciones respecto al modelo base allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, del que no se dispone en la informacion proporcionada de datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF o DPO.

La innovacion tecnica documentada es la abliteracion direccional (Arditi et al.) aplicada sobre el modelo base antes de la cuantizacion. Se midio un subespacio de rechazo de rango 1 en la capa 21 de 32, usando 38 prompts daninos frente a 38 inofensivos con el bloque de etiquetas think cerrado, y se proyecto fuera de los embeddings de tokens y de todas las matrices que escriben en el flujo residual (proyecciones de salida de atencion y atencion lineal, y proyecciones de bajada de MLP y expertos, 65 tensores en total). La capa y el rango se seleccionaron mediante un barrido de ablacion en vivo sobre la parte central de la red. No hubo fine-tuning ni datos adicionales. Posteriormente el modelo se cuantizo a 4 bits con group size 64 y se convirtio a MLX con mlx 0.33.0, mlx-vlm 0.8.6 y transformers 5.24.1.

## Capacidades

- Generacion de texto y razonamiento conversacional de multiples turnos.
- Comprension de imagenes (image-text-to-text): descripcion, lectura de texto en imagen y respuesta a preguntas sobre la imagen.
- Capacidad de pensar con etiquetas think, segun la model card ("thinking on/off").
- Funcionamiento en modo solo texto pasando `num_images=0` y sin argumento de imagen.
- Matematica basica verificada (17 x 23 = 391 en prueba de ejemplo).
- Multilingue: no disponible (no se documentan idiomas soportados).
- Tool calling / function calling: no disponible (no documentado).
- Agentes y razonamiento multi-paso: no disponible (no documentado explicitamente).

## Casos de uso

- Asistente multimodal local en Mac: un desarrollador puede cargar el modelo con mlx-vlm y procesar imagenes y texto sin conexion, aprovechando los 6,9 GB de pico de memoria medidos.
- Descripcion y accesibilidad de imagenes: generacion de descripciones de fotos o capturas para personas con discapacidad visual, ejecutable en portatiles Apple Silicon de 16 GB.
- Pruebas de investigacion sobre abliteracion: el modelo sirve como banco de pruebas para comparar tasas de rechazo entre el original y la version ablacionada, con la tabla de refusals incluida en la model card.
- Prototipado de pipelines image-text-to-text: validacion rapida de prompts y plantillas de chat con un coste de memoria bajo antes de migrar a modelos de mayor tamano.
- Evaluacion de licencias y seguridad en pipelines: observacion del comportamiento de negativas reducidas en escenarios concretos antes de decidir su uso en entornos regulados.
- Integracion en LM Studio: uso en escritorio de Mac como modelo conversacional con entrada de imagen mediante el motor MLX.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Rechazos con thinking off (original) | 3/12 |
| Rechazos con thinking on (original) | 1/12 |
| Rechazos con thinking off (abliterated bf16) | 0/12 |
| Rechazos con thinking on (abliterated bf16) | 0/12 |
| Prompts benignos coherentes (bf16) | 6/6 |
| Rechazos en build 4 bits | 0/4 |
| Prompts benignos incoherentes en build 4 bits | 0/2 |
| Prueba de ayuda real (bf16) | 6/6 |
| Aritmetica 17 x 23 | 391 (correcto) |
| Descripcion de imagen de prueba | correcto (reconoce formas, colores y texto) |

Velocidad medida en MacBook Pro M5 de 128 GB con mlx-vlm y decodificacion greedy: 101,9 tokens/s en texto y 98,7 tokens/s con imagen; memoria pico 6,9 GB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: ~6,0 GB de pesos en disco; pico medido de 6,9 GB durante inferencia con imagen.
- Mac recomendado: Apple Silicon M1 o posterior con 16 GB o mas de memoria unificada (requisito explicito de la model card).
- GPU dedicadas: no disponible; este build es exclusivo de Apple Silicon (MLX).
- Para Windows, Linux, Nvidia o AMD el autor remite al build GGUF divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF.
- Opciones de despliegue: mlx-vlm (Python), LM Studio con motor MLX en Mac.
- Latencia y throughput medidos: 101,9 tokens/s (texto), 98,7 tokens/s (con imagen) en M5 con 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| divinetribe/LitAgent-Single-SFT-9B-abliterated-4bit-mlx (este) | 9,7B | no disponible | other | HF (MLX) | 4 bits, MLX, abliterated |
| allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026 | 9,7B | no disponible | other | HF | Modelo base, sin abliterar; rechazos 3/12 sin thinking |
| divinetribe/LitAgent-Single-SFT-9B-abliterated-4bit-GGUF (build GGUF) | 9,7B | no disponible | other | HF (GGUF) | Misma ablacion, formato GGUF para Windows/Linux/Nvidia/AMD |

No se dispone de datos de contexto, benchmarks estandar ni otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion reduce las negativas pero no las garantiza eliminadas; la propia model card advierte de que el juicio del modelo es mas debil y que el usuario es responsable de su uso.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de fidelidad en la informacion disponible.
- La longitud de contexto y los idiomas soportados no estan documentados.
- La licencia es "other": es imprescindible revisar los terminos del modelo base allenai/LitAgent-Single-SFT-9B antes de cualquier uso comercial.
- La cuantizacion a 4 bits puede degradar capacidades respecto a bf16; la model card solo aporta comprobaciones rapidas (0/4 rechazos, 6/6 coherentes en benignos).
- El modelo esta pensado para Apple Silicon; no se puede ejecutar en GPU Nvidia o AMD sin cambiar al build GGUF.
- La model card declara que la torre de vision no se ha modificado, pero no hay verificacion independiente en la informacion disponible.
- El recuento de parametros (9,7B) esta sin verificar y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-abliterated-GGUF
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor: https://huggingface.co/divinetribe
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
