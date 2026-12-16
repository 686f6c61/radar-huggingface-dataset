# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen

AesCode-32B-abliterated-MLX-bf16 es una conversion a formato MLX en precision completa (bfloat16) del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generar codigo HTML y CSS a partir de capturas de pantalla. El modelo original esta orientado a reproducir interfaces visuales (diapositivas, posters, dashboards, paginas de producto) mediante generacion de codigo, combinando capacidades de vision y de programacion en un unico modelo multimodal.

Esta build concreta, publicada por el usuario divinetribe, aplica una ablacion direccional de rechazo (metodo Arditi et al., 2024) sobre la torre de lenguaje, eliminando la direccion de rechazo de los pesos que escriben en el flujo residual sin modificar la torre de vision, que conserva sus 351 tensores intactos. El resultado es un modelo de 33.357.390.064 parametros en bfloat16, sin cuantizacion, pensado para ejecutarse localmente en Apple Silicon mediante la libreria MLX y la herramienta mlx-vlm.

Su relevancia actual radica en que permite ejecutar un modelo multimodal de 32B en un Mac de la serie M sin conexion a la nube, sin claves de API y sin telemetria, con capacidad de generar interfaces web a partir de imagenes. La licencia Apache 2.0 del modelo base facilita su uso comercial, aunque la ablacion introduce consideraciones de seguridad que conviene evaluar antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision y torre de lenguaje) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (esta build); la familia incluye variantes MLX de 8 bits y 4 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

El modelo es un Qwen3VLForConditionalGeneration, es decir, un transformer multimodal que combina una torre de vision con una torre de lenguaje. La torre de vision procesa la imagen de entrada (por ejemplo, una captura de pantalla) y la torre de lenguaje genera la salida textual, en este caso codigo HTML y CSS. El modelo base microsoft/AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct, segun indica la model card, orientado a generacion de codigo estetico con recompensas multimodales desacopladas (paper arXiv:2610.18860).

La modificacion aplicada en esta build es una ablacion direccional de rechazo: se extrae la direccion de rechazo de la capa 44 de 64 (elegida por la mayor separacion normalizada entre instrucciones daninas y benignas en la ventana central de la pila), calibrada con 32 instrucciones daninas frente a 32 benignas en formato de chat, usando el residuo del ultimo token. Esa direccion se ortogonaliza en embed_tokens, en la proyeccion de salida de atencion (self_attn.o_proj) de cada capa y en cada mlp.down_proj. La torre de vision no se toca: se preservan los 351 tensores vision_tower.* y el vision_config. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes: reproduce capturas de pantalla de diapositivas, posters, dashboards y paginas de producto.
- Vision multimodal: lectura de imagenes y texto en formato image-text-to-text.
- Razonamiento visual aplicado a auditorias: la model card muestra un ejemplo de auditoria SEO, marketing y accesibilidad sobre una pagina de producto real, con generacion de textos alternativos.
- Generacion de texto conversacional en ingles.
- Capacidad de codigo general heredada del backbone Qwen3-VL-32B-Instruct.
- Ejecucion local en Apple Silicon mediante mlx-vlm, sin nube, sin claves de API y sin telemetria.
- Integracion con Claude Code Local segun la model card (repositorio del autor).
- No se documenta soporte explicito de tool calling, function calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe una screenshot y devuelve un archivo HTML con CSS en linea, util para prototipado rapido de paginas de producto, dashboards o diapositivas sin escribir el marcado a mano.
- Auditoria de accesibilidad y SEO sobre paginas renderizadas: el modelo lee los elementos reales de la pagina (titulos, botones, selectores de cantidad) y genera recomendaciones y textos alternativos, como se demuestra en la model card con una pagina de producto.
- Prototipado front-end en local para desarrolladores en Mac: al ejecutarse con mlx-vlm sobre Apple Silicon, permite iterar sobre disenos sin enviar capturas a servicios externos, lo que resulta adecuado para material confidencial.
- Generacion de posters y material grafico convertido a HTML: el modelo puede transformar una referencia visual en marcado reproducible, util para equipos de marketing que necesitan versiones web de piezas graficas.
- Asistente de codigo integrado en Claude Code Local: la model card propone ejecutarlo dentro de esta herramienta para tareas de programacion offline en el propio Mac.
- Evaluacion de calidad visual en pipelines internos: el modelo puede actuar como revisor de paginas renderizadas, comparando la implementacion con una referencia y detectando discrepancias de maquetacion.
- Educacion y demostraciones de modelos multimodales: sirve como ejemplo practico de ablacion direccional y de despliegue MLX en hardware de consumo, con variantes de 4 y 8 bits para equipos con menos memoria.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden al modelo original AesCode-32B, no a esta build abliterada. Proceden del paper arXiv:2610.18860 y de la model card de microsoft/AesCode-32B, sobre un benchmark de 300 muestras de estilo infografia puntuadas por correccion en el seguimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | No disponible |
| GPT-5.5 (sin referencia) | 76.31 | No disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | No disponible |

La model card indica que la ablacion solo afecta a la direccion de rechazo y no se espera que cambie la calidad de codigo ni de vision; como verificacion, se comparo esta build con la conversion fiel en una tarea real de auditoria de pagina de producto, con resultados equivalentes. No hay leaderboard publico independiente que liste AesCode especificamente.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 66,7 GB en bfloat16, por lo que se necesita un Mac con al menos 64 GB de memoria unificada para cargar los pesos completos; con overhead de contexto y vision, se recomienda 96 GB o mas.
- Variantes de menor huella: la familia incluye builds MLX de 8 bits (aproximadamente la mitad de tamano) y 4 bits (aproximadamente un cuarto), adecuadas para Macs de 32-48 GB.
- GPU recomendadas: Apple Silicon de la serie M (M1/M2/M3/M4 Max y Ultra) con memoria unificada suficiente. No se documenta soporte para GPU NVIDIA en esta build, al estar en formato MLX.
- Cabe en GPU de consumo: si, en Macs de gama alta con memoria unificada; no en GPUs NVIDIA de consumo con 24 GB en bf16.
- Opciones de despliegue: mlx-vlm (libreria indicada en la model card) y, para las variantes cuantizadas, el mismo ecosistema MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | 33,36B | No disponible | Apache 2.0 | MLX safetensors bf16 | Build abliterada para Apple Silicon, vision intacta |
| microsoft/AesCode-32B | 32B (clase) | No disponible | Apache 2.0 | safetensors | Modelo original fiel, sin ablacion |
| Qwen/Qwen3-VL-32B-Instruct | 32B (clase) | No disponible | No disponible en la informacion | safetensors | Backbone multimodal del que deriva AesCode |
| divinetribe/AesCode-32B-abliterated-MLX-8bit | 32B (clase) | No disponible | Apache 2.0 | MLX 8 bits | Misma ablacion, mitad de tamano |
| divinetribe/AesCode-32B-abliterated-MLX-4bit | 32B (clase) | No disponible | Apache 2.0 | MLX 4 bits | Misma ablacion, cuarto de tamano |

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo, por lo que el modelo puede responder a solicitudes que el modelo original rechazaria; esto supone un riesgo de seguridad y de cumplimiento en produccion y exige filtros y politicas propias.
- La model card advierte de que eliminar una direccion puede degradar la calidad de forma sutil; solo se verifico en una tarea de auditoria de pagina de producto, no en una bateria amplia.
- El modelo esta declarado solo para ingles; el rendimiento en castellano no esta documentado.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar cargas de trabajo con entradas largas.
- Existe riesgo de alucinacion en la lectura de imagenes y en la generacion de codigo, especialmente en elementos visuales pequenos o poco legibles.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y la cadena de finetunes deben verificarse por parte del usuario antes de redistribuir.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a servidores NVIDIA sin reconversion.
- El tamano del repositorio (66,7 GB) y la ausencia de cuantizacion en esta build complican el despliegue en maquinas con menos de 64 GB de memoria unificada.
- Los benchmarks disponibles corresponden al modelo original y no a esta build abliterada; no hay evaluaciones independientes publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Linea estandar (sin ablacion): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablacion direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Repositorio Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
