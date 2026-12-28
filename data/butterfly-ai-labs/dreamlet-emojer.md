# butterfly-ai-labs/Dreamlet-Emojer

## Resumen
Dreamlet-Emojer (DiT Emojer 1.0) es un modelo de difusion de tipo Diffusion Transformer (CustomDiT) de 53,69 millones de parametros disenado especificamente para la generacion text-to-image de emojis sobre fondo blanco solido. Lo desarrolla Butterfly AI Labs y se distribuye en Hugging Face bajo licencia Apache 2.0. El modelo emplea formulacion Rectified Flow / Flow Matching y una arquitectura transformer de 12 capas con atencion cruzada sobre embeddings de texto.

Resuelve un caso concreto y acotado: generar iconos de emoji consistentes, con estructura de capitulo controlada, a baja resolucion (256x256) y con requisitos de computo minimos. Incluye un modulo auxiliar, Smart Prompt (PromptExpander), de 5,23 millones de parametros, que expande prompts cortos de 1 a 9 palabras al formato exacto de 8 ranuras con el que fue entrenado.

Su relevancia radica en que demuestra que un modelo especializado de menos de 60 millones de parametros puede entrenarse desde cero en menos de 11 horas de computo y ejecutarse en una GPU de portatil de 6 GB de VRAM (aproximadamente 0,35 GB en inferencia a bfloat16) en poco mas de un segundo por imagen.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (CustomDiT) con Rectified Flow / Flow Matching; latent size 32, patch size 2 (256 tokens), dim 512, depth 12, num_heads 8, SwiGLU con mlp_ratio 8/3 (hidden 1408), 2D RoPE en 4 cuartos |
| Parametros totales | 53.690.896 en CustomDiT (mas 5,23 M de PromptExpander) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; condicionamiento de texto con max_length=64 tokens |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en); el vocabulario nativo del PromptExpander tiene 349 tokens / 344 palabras unicas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16); integracion diffsers con DiTEmojerPipeline |
| Resolucion de salida | 256x256 (latente 32x32x4 decodificado con sd-vae-ft-mse) |
| Text encoder | google-t5/t5-small (T5EncoderModel, 64x512) |
| VAE | stabilityai/sd-vae-ft-mse (AutoencoderKL) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
CustomDiT es un transformer de difusion que opera en el espacio latente del VAE de Stable Diffusion 1.5 (`vae-ft-mse`). Procesa latentes de 32x32x4, los divide en parches de 2x2 (256 tokens), los proyecta a dimension 512 y aplica 12 bloques con atencion de 8 cabezas, 2D RoPE dividido en cuatro cuartos y MLP SwiGLU con ratio 8/3. La condicion textual proviene de un T5-small con `max_length=64` que alimenta una capa de atencion cruzada, con mascara `context_mask` y un embedding incondicional (`UNCOND_EMB`) calculado a partir de la cadena vacia. El muestreo es de tipo Rectified Flow, integrando `t` de 0,0 a 1,0 con Euler o Heun; el modelo recomienda 15 pasos (rapido), 25 (calidad) o 40 (ultra), y CFG 4,0 como valor de referencia en el ejemplo de la model card.

El entrenamiento arranca de cero sobre 50.000 pares emoji-caption sinteticos generados programaticamente por el autor, sobre fondo `#FFFFFF`, con un vocabulario de 344 palabras unicas. Se completo en 60.000 pasos con un peso EMA aplicado en el paso 60.000, en cuatro tramos: 0-25.000 en TPU v5e-1 con TorchTPU (~1,08 it/s, lote 32x4, 6 h 40 min), 25.000-27.400 en T4 16 GB con fp16 y GradScaler (0,48 it/s, 64x2, 1 h 23 min), 27.400-42.000 en L40S 48 GB en bf16 con F.rms_norm y SDPA (2,60 it/s, 128x1, 1 h 34 min) y 42.000-60.000 en A100-SXM4-40GB en bf16 (3,77 it/s, 128x1, 1 h 20 min). El computo total suma unas 10 h 57 min. PromptExpander se entreno aparte en 8 epocas sobre una RTX 3050 de 6 GB en bfloat16, en 246,2 segundos. No se indica en la ficha el uso de RLHF, DPO ni preferencias humanas: el entrenamiento es exclusivamente de difusion con datos sinteticos.

## Capacidades
- Generacion text-to-image de emojis a 256x256 en estilo consistente y sobre fondo blanco solido.
- Expasion automatica de prompts cortos (1 a 9 palabras) al formato nativo de 8 ranuras (textura, color, forma, estilo, boca/expresion, ojos, accesorios, iluminacion) mediante PromptExpander, en aproximadamente 15 ms.
- Control fino mediante CFG y numero de pasos (15, 25, 40) con integradores Euler o Heun.
- Conjunto limitado de 14 formas base conocidas, mas accesorios, texturas y expresiones presentes en el dataset.
- Capacidad multilingue: no, solo ingles.
- Tool calling, agentes, razonamiento multi-paso, vision o audio: no aplica, es un modelo de generacion de imagenes.
- Despliegue via diffsers (DiTEmojerPipeline), CLI (`inference.py`) y aplicacion Gradio (`app_gradio.py`, con `run.bat` en Windows).

## Casos de uso
- Generacion de packs de emojis para aplicaciones de mensajeria: el modelo produce iconos de 256x256 con fondo blanco limpio y estilo consistente, ideales para sets de stickers o reacciones en chats.
- Creacion de iconos para interfaces y badges: con prompts estructurados de 8 ranuras se pueden generar variantes controladas (color, materiales, iluminacion) para botones o notificaciones.
- Prototipado rapido de assets de marca: un disenador puede iterar con prompts cortos de tres a cinco palabras en menos de dos segundos por imagen en GPU de consumo.
- Generacion por lotes en pipelines de diseno: gracias al bajo consumo de VRAM (0,35 GB a bf16), puede ejecutarse en paralelo con otros modelos en tarjetas de 6 GB.
- Experimentacion educativa con difusion: el modelo incluido en diffsers sirve como referencia compacta para estudiar Rectified Flow y Diffusion Transformers con un presupuesto computacional trivial.
- Herramientas locales sin conexion: el peso del repositorio es de 0,1 GB, lo que permite integraciones offline en aplicaciones de escritorio o plugins con GPU modesta.
- Investigacion sobre Smart Prompt: PromptExpander puede reutilizarse para analizar tecnicas de expansion de prompts en otros pipelines de difusion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible (no hay metricas FID, CLIP Score, MMLU ni similares en la model card). Como referencia operativa, la model card reporta tiempos medidos en una RTX 3050 de 6 GB en un portatil, a bfloat16 puro: aproximadamente 1,07 segundos por imagen en total, con T5 en 0,00 s (cacheado), DiT en 0,85 s, VAE en 0,19 s y guardado en 0,03 s, usando 0,35 GB de VRAM.

## Requisitos de hardware
- Inferencia cabe en una GPU de consumo: probado en RTX 3050 de 6 GB a bfloat16 usando 0,35 GB de VRAM.
- Tarjeta grafica recomendada: cualquier GPU con soporte bfloat16 o fp16 y al menos 2 GB de VRAM; A100, L40S, T4 y RTX 30/40 funcionan sin problemas.
- Tambien funciona en CPU, segun el Quick Start del repositorio.
- Opciones de despliegue: diffsers (DiTEmojerPipeline), script CLI `inference.py` y interfaz Gradio `app_gradio.py`; el README no menciona vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje y no aplican).
- Latencia esperada: 1,07 segundos por imagen en RTX 3050 6 GB; en A100 o L40S sera menor, pero no se publican numeros exactos.
- Espacio en disco: aproximadamente 0,1 GB de pesos en bfloat16.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / resolucion | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dreamlet-Emojer (este) | ~58,9 M (53,7 M DiT + 5,23 M PromptExpander) | 256x256, 64 tokens de texto | Emojis text-to-image | Apache 2.0 | Hugging Face, diffsers |
| SDXL-Turbo / SD 1.5 | 860 M / 1,3 B | 512-1024 px | Generacion general | CreativeML OpenRAIL / otras | Hugging Face, diffsers |
| Stable Diffusion 3 Medium | ~2 B | 1024 px | Generacion general | Stability Community | Hugging Face, diffsers |
| Kandinsky 2.2 | ~1,2 B | 1024 px | Generacion general | Apache 2.0 | Hugging Face |

La ventaja clave de Dreamlet-Emojer frente a estos modelos es el tamano reducido y el consumo ridiculo de VRAM, asi como su especializacion en emojis de fondo blanco. En cambio, no compite en generalidad: los modelos de difusion generales pueden generar emojis, pero no garantizan el formato de 8 ranuras ni el estilo consistente del dataset, y requieren hardware notablemente superior.

## Limitaciones y advertencias
- Conocimiento limitado al dataset sintetico de 50.000 pares: solo 14 formas base y un vocabulario de 344 palabras unicas. Prompts fuera de ese dominio produciran resultados pobres o irrelevantes.
- Sesgo de estilo y composicion: todos los datos son sinteticos y proceden de generacion programatica del autor, por lo que el modelo puede mostrar un estilo plano y repetitivo.
- No multilingue: el prompt debe escribirse en ingles y sin la palabra "emoji" ni comas; escribir en castellano u otros idiomas reducira la calidad.
- Limitacion de resolucion: 256x256; no esta pensado para imagenes de alta resolucion.
- Riesgo de alucinacion: como todo modelo de difusion, puede generar detalles incoherentes o artifactuales cuando el prompt excede su dominio de entrenamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, la model card no publica evaluacion de seguridad frente a contenidos inapropiados ni filtros; para despliegue en produccion es recomendable acompanarlo de filtros propios.
- No se han publicado resultados de benchmarks estandar (FID, CLIP Score) que permitan comparaciones cuantitativas objetivas con otros modelos de generacion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/butterfly-ai-labs/Dreamlet-Emojer
- T5-small (text encoder): https://huggingface.co/google-t5/t5-small
- sd-vae-ft-mse (VAE): https://huggingface.co/stabilityai/sd-vae-ft-mse
- Banner del modelo: https://huggingface.co/butterfly-ai-labs/Dreamlet-Emojer/resolve/main/banner.png
- Galeria de muestras: https://huggingface.co/butterfly-ai-labs/Dreamlet-Emojer/resolve/main/samples/sample_1.png (hasta sample_6.png)
