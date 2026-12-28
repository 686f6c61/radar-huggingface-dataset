# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit es una conversion a formato MLX en cuantizacion de 4 bits del modelo multimodal allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026, realizada por el usuario divinetribe (Matt Macosko, tambien autor del repositorio claude-code-local en GitHub). El modelo base es un modelo de 9,7B parametros de la familia Qwen3.5 con arquitectura Qwen3_5ForConditionalGeneration, disenado para tareas de razonamiento agentico y conversacion en un solo turno, y esta afinado con SFT.

La conversion preserva el vision tower intacto, de modo que el modelo mantiene capacidad multimodal imagen-texto tras cuantizar. El objetivo de esta variante concreta es ofrecer una version ejecutable en Apple Silicon con tan solo 16 GB de memoria unificada, reduciendo el peso del repositorio a 6,0 GB repartidos en dos shards y 1260 tensores.

Su relevancia practica radica en que permite llevar a un Mac con M1 o posterior un modelo de 9,7B con vision usando el motor MLX via mlx-vlm o LM Studio, con velocidades reportadas de 101-102 tokens por segundo y un pico de memoria de 6,9 GB en un MacBook Pro M5 de 128 GB. Para Windows, Linux, Nvidia o AMD el autor recomienda la build GGUF equivalente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (qwen3_5), multimodal con vision tower |
| Parametros totales | 9,7B (segun model card; alcance del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (group size 64) en formato MLX |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 6,0 GB |

## Arquitectura y entrenamiento

El modelo base es Qwen3_5ForConditionalGeneration, un transformer multimodal de 9,7B parametros con un vision tower integrado que se conserva intacto en esta conversion. El sufijo "Single-SFT" del nombre indica un ajuste fino supervisado (SFT) orientado a tareas agenticas en un solo paso; el detalle del pipeline de entrenamiento, volumen de tokens y datos no esta disponible en la informacion proporcionada.

Esta variante ha sido cuantizada a 4 bits con group size 64 mediante mlx 0.32.5, mlx-vlm 0.8.4 y mlx-lm 0.32.3.dev26, con transformers 5.24.1 y huggingface_hub 1.33.0. No se reportan innovaciones tecnicas adicionales ni tecnicas de RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto: verificado por el autor con una multiplicacion aritmetica (17 x 23 = 391, correcta).
- Vision y comprension imagen-texto: verificado con una imagen que contiene un circulo rojo, un cuadrado azul y texto; el modelo describio correctamente las formas, colores y texto, aunque con una pequena lectura erronea del texto de la imagen ("MX42" en lugar de "MLX 42").
- Conversacion multimodal mediante chat template de mlx-vlm.
- Uso en modo solo texto (num_images=0 sin argumento image).
- Razonamiento aritmetico basico.
- Capacidades de tool calling, agentes, multi-turno, thinking mode o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Analisis de imagenes en local en un Mac: el modelo puede describir fotografias, capturas de pantalla o diagramas directamente con mlx-vlm, sin depender de servicios en la nube, gracias a la conservacion del vision tower en la cuantizacion.
- Prototipado de asistentes visuales en un MacBook: con un pico de 6,9 GB de memoria y 101,6 tokens/s con imagen, es viable prototipar pipelines de imagen-a-texto en un Mac de 16 GB o mas sin GPU dedicada.
- Automatizacion personal en Apple Silicon: integrable en scripts Python con mlx-vlm para tareas como describir imagenes de forma automatica o extraer texto de capturas.
- Despliegue en LM Studio para flujos de trabajo sin codigo: el motor MLX de LM Studio permite usar el modelo en Mac con interfaz grafica.
- Evaluacion de modelos agenticos en local: util como banco de pruebas de un modelo SFT de 9,7B para evaluar comportamiento agentico antes de pasar a versiones GGUF en hardware Nvidia o Linux.
- Uso en entornos con restricciones de conectividad o privacidad: al ejecutarse integramente en local en Apple Silicon, las imagenes y prompts no salen del equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El autor reporta una prueba manual de velocidad en un MacBook Pro M5 de 128 GB con mlx-vlm y decodificacion greedy: 102,5 tokens/s en texto, 101,6 tokens/s con imagen, y un pico de memoria de 6,9 GB.

## Requisitos de hardware

- Equipo requerido segun el autor: Apple Silicon Mac (M1 o posterior) con 16 GB o mas de memoria unificada.
- Memoria pico reportada en inferencia: 6,9 GB en MacBook Pro M5 de 128 GB.
- Peso del repositorio: 6,0 GB en dos shards safetensors (4-bit, group size 64).
- No cabe ni esta pensado para GPUs Nvidia/AMD en este formato; para Windows, Linux, Nvidia o AMD el autor remite a la build GGUF (divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF).
- Opciones de despliegue: mlx-vlm (Python) o LM Studio con motor MLX en Mac. No aplica a vLLM, llama.cpp, Ollama o TGI en este formato.
- Throughput medido: ~102 tokens/s (texto) y ~101,6 tokens/s (imagen) en M5.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Cuantizacion | Plataforma | Licencia |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B-MLX-4bit (este) | 9,7B | MLX safetensors | 4-bit | Apple Silicon | other |
| LitAgent-Single-SFT-9B (allenai, base) | 9,7B | no disponible | no disponible | no disponible | other |
| LitAgent-Single-SFT-9B-GGUF (divinetribe) | 9,7B | GGUF | no disponible | Windows/Linux/Nvidia/AMD | other |

El formato base de allenai sigue la licencia `other`, igual que las variantes de este repositorio. No se dispone de datos de rendimiento ni de contexto para establecer comparaciones tecnicas mas alla del formato y la plataforma.

## Limitaciones y advertencias

- La licencia es `other`, heredada del modelo base de allenai; las condiciones exactas de uso comercial no estan disponibles en la informacion proporcionada y deben verificarse en el repositorio base antes de su uso en produccion.
- En la prueba de vision el modelo cometio una pequena alucinacion/lectura erronea de texto ("MX42" en lugar de "MLX 42"), lo que advierte sobre la fiabilidad en OCR fino en cuantizacion 4-bit.
- La cuantizacion 4-bit (group size 64) puede degradar la calidad respecto al modelo original de allenai; no se publican metricas comparativas.
- El alcance del recuento de parametros figura como no verificado en los metadatos de Hugging Face.
- Solo es ejecutable en Apple Silicon con mlx-vlm o LM Studio (MLX); no hay soporte directo para CUDA en este formato.
- Idiomas soportados y longitud de contexto no disponibles.
- El modelo esta orientado a interacciones "Single" (un solo turno segun el nombre); el comportamiento multi-turno no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-4bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
