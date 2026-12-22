# divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit

## Resumen

LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit es una conversion cuantizada en formato MLX de 6 bits del modelo multimodal `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, realizada por el usuario divinetribe. El modelo original pertenece a la familia Qwen3.5 (`Qwen3_5ForConditionalGeneration`) y esta disenado para tareas de image-text-to-text, es decir, responder preguntas y generar texto a partir de imagenes y texto. La conversion mantiene intacta la torre de vision y reduce el peso a 8,2 GB en dos shards, lo que permite ejecutarlo en Macs con Apple Silicon y 16 GB o mas de memoria unificada.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de 9,7B parametros con capacidades multimodales en hardware de consumo Apple, sin necesidad de GPUs dedicadas. El modelo base procede de allenai (AI2) y esta etiquetado como SFT (supervised fine-tuning), orientado a tareas de agente. La cuantizacion a 6 bits con group size 64 busca un equilibrio entre calidad cercana a 8 bits y una reduccion de tamano de aproximadamente un cuarto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (`qwen3_5`), multimodal vision-language |
| Parametros totales | 9,7B (segun model card; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (formato MLX); existe build GGUF del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base allenai) |
| Formato de pesos | safetensors (MLX), 1260 tensores en 2 shards, 8,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura `Qwen3_5ForConditionalGeneration`, un transformer multimodal con torre de vision que procesa imagenes y texto conjuntamente. El modelo base es `allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026`, un checkpoint de 9,7B parametros afinado mediante SFT (supervised fine-tuning) por AI2, orientado a tareas de agente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica de este repositorio concreto es la conversion a MLX con cuantizacion de 6 bits (group size 64), realizada con mlx 0.32.5, mlx-vlm 0.8.4, mlx-lm 0.32.3.dev26 y transformers 5.24.1. La torre de vision se mantiene intacta durante la cuantizacion, lo que preserva las capacidades multimodales. El autor indica que la calidad a 6 bits es cercana a 8 bits con un tamano aproximadamente un cuarto menor.

## Capacidades

- Generacion de texto y razonamiento basico: el autor verifico un calculo aritmetico (17 x 23 = 391) con decodificacion greedy.
- Comprension de imagenes (vision): descripcion de formas, colores y texto presente en una imagen de prueba.
- Pipeline image-text-to-text: entrada conjunta de imagen y texto, con soporte de modo solo texto mediante `num_images=0`.
- Conversacional: etiquetado como `conversational`, con plantilla de chat aplicable via `apply_chat_template`.
- Orientacion a agentes: el modelo base es un SFT de LitAgent, aunque no se detallan capacidades especificas de tool calling o multi-step reasoning en la informacion disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente multimodal local en Mac: ejecutar un modelo vision-language en un MacBook con Apple Silicon y 16 GB de memoria unificada para responder preguntas sobre imagenes sin conexion a la nube, usando `mlx-vlm` o LM Studio.
- Analisis de capturas y documentos: procesar capturas de pantalla o imagenes de documentos para extraer texto y descripciones, aprovechando la torre de vision intacta.
- Prototipado de agentes en local: emplear el modelo base orientado a agentes (LitAgent SFT) para experimentar con flujos de agente en hardware de consumo antes de escalar a infraestructura mayor.
- Desarrollo de aplicaciones de escritorio para macOS: integrar el modelo mediante la libreria `mlx-vlm` en apps nativas de Apple Silicon con requisitos de privacidad (procesamiento 100% local).
- Evaluacion comparativa de cuantizaciones: usar este build de 6 bits frente a la version GGUF o al modelo base para medir el impacto de la cuantizacion en tareas de vision y texto.
- Tareas de razonamiento aritmetico y QA visual: preguntas cortas sobre imagenes o calculos simples, con la latencia medida de aproximadamente 75 tokens/s en un M5 de 128 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta pruebas cualitativas (una multiplicacion y una descripcion de imagen) y metricas de velocidad: 75,2 tokens/s en texto, 75,1 tokens/s con imagen, y pico de memoria de 9,1 GB en un MacBook Pro M5 de 128 GB con decodificacion greedy.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 8,2 GB de pesos; el autor reporta un pico de 9,1 GB de memoria durante la inferencia.
- Hardware recomendado: Mac con Apple Silicon (M1 o superior) y 16 GB o mas de memoria unificada. Probado en un M5 con 128 GB.
- GPU consumer: no aplica a GPUs NVIDIA/AMD en este formato; para esos entornos el autor ofrece un build GGUF (`divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF`).
- Opciones de despliegue: `mlx-vlm` (Python) o LM Studio con motor MLX en Mac.
- Latencia y throughput: 75,2 tokens/s (texto) y 75,1 tokens/s (con imagen) en M5, decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LitAgent-Single-SFT-9B MLX 6bit (este) | 9,7B | no disponible | MLX safetensors | other | Hugging Face, Apple Silicon |
| LitAgent-Single-SFT-9B (base allenai) | 9,7B | no disponible | safetensors | other | Hugging Face |
| LitAgent-Single-SFT-9B GGUF (mismo autor) | 9,7B | no disponible | GGUF | other | Hugging Face, Windows/Linux/NVIDIA/AMD |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `other` heredada de allenai: es necesario revisar los terminos del modelo base antes de cualquier uso comercial.
- El recuento de parametros (9,7B) no esta verificado por la plataforma; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La cuantizacion a 6 bits puede introducir degradacion en tareas complejas frente al modelo base en precision completa; solo se han publicado pruebas cualitativas minimas.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto.
- El formato MLX esta restringido a Apple Silicon; en otras plataformas debe usarse el build GGUF.
- El modelo esta orientado a tareas de agente (SFT), pero no se documentan capacidades especificas de tool calling ni de razonamiento multi-paso.
- Las pruebas del autor se realizaron con decodificacion greedy y prompts muy cortos; el rendimiento en produccion con prompts largos o conversaciones multi-turno no esta caracterizado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-MLX-6bit
- Modelo base: https://huggingface.co/allenai/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026
- Build GGUF del mismo autor: https://huggingface.co/divinetribe/LitAgent-Single-SFT-9B-lgb6a0-2n-12-04-2026-GGUF
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Repositorio GitHub del autor: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
