# divinetribe/AesCode-32B-abliterated-MLX-4bit

## Resumen

AesCode-32B-abliterated-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct especializado en generar HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe, que aplica una ablacion direccional de rechazo (tecnica de Arditi et al. 2024) sobre la torre de lenguaje, manteniendo la torre de vision intacta y en bfloat16. El resultado es un modelo multimodal de 33.357.390.064 parametros que ocupa unos 19,6 GB en disco y se ejecuta de forma nativa y offline en Macs con Apple Silicon mediante mlx-vlm.

El modelo base resuelve un problema concreto: reconstruir interfaces visuales (slides, posters, dashboards, paginas de producto) como codigo HTML/CSS fiel a una imagen de referencia. La variante abliterated elimina la direccion de rechazo del modelo, lo que reduce las negativas a generar contenido, pero tambien elimina buena parte de sus salvaguardas. La cuantizacion a 4 bits reduce el peso aproximadamente a una cuarta parte respecto a bf16, a costa de cierta perdida de precision en el razonamiento de la torre de lenguaje.

Es relevante ahora porque permite ejecutar un modelo multimodal de 32B en hardware de consumo Apple sin cloud ni telemetria, con la torre de vision en precision completa para conservar la calidad del camino de imagen. La licencia Apache 2.0 facilita su uso comercial, aunque el autor advierte que la abliteracion no anade conocimiento y que la responsabilidad del uso recae en quien lo despliega.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en la torre de lenguaje; torre de vision en bf16 (351 tensores vision_tower.*) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base AesCode-32B es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal que combina una torre de vision con un modelo de lenguaje. AesCode lo especializa en generacion de codigo estetico: recibe una imagen de referencia y produce HTML y CSS que la recrean. El paper del modelo, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el entrenamiento con recompensas multimodales desacopladas, orientadas tanto a la correccion en el seguimiento de reglas como a la calidad visual del resultado.

Sobre esa base, esta build aplica dos transformaciones. Primero, una ablacion direccional de rechazo segun Arditi et al. 2024, calculando la direccion a partir de la capa 44 de 64 y aplicandola solo a la torre de lenguaje; la torre de vision queda intacta. Segundo, una cuantizacion a 4 bits limitada a la torre de lenguaje, mientras los 351 tensores de vision_tower.* se conservan en bfloat16 para preservar la calidad del procesamiento de imagen. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el finetune original.

## Capacidades

- Generacion de codigo HTML y CSS a partir de capturas de pantalla, con foco en slides, posters, dashboards y paginas de producto.
- Comprension de imagenes mediante la torre de vision en bf16, que conserva la ruta de imagen a precision completa.
- Generacion de texto conversacional en ingles.
- Auditoria de paginas web: el autor documenta que el modelo identifica elementos reales de una pagina (layout, botones, badges, breadcrumbs) y produce texto alternativo utilizable.
- Capacidad multimodal image-text-to-text (pipeline declarado).
- Comportamiento abliterated: reduccion de la direccion de rechazo, lo que disminuye las negativas a generar contenido.
- Soporte de tool calling, function calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Recreacion de interfaces a partir de capturas: dado un screenshot de un dashboard o una pagina de producto, el modelo genera un unico archivo HTML con CSS inline que reproduce el layout, util para prototipado rapido de front-end.
- Auditoria de accesibilidad y SEO: se le puede pasar la captura de una pagina real y pedirle un analisis de marketing, SEO y accesibilidad, ademas de texto alternativo para imagenes, como documenta el autor con ineedhemp.com.
- Generacion de slides y posters: el modelo esta entrenado especificamente en muestras de estilo infografico, por lo que encaja en la produccion de maquetas visuales convertibles a codigo.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm sin cloud, API keys ni telemetria, es adecuado para equipos que no pueden enviar capturas de producto a servicios externos.
- Integracion en flujos de diseno a codigo: dentro de un pipeline que reciba mockups y devuelva HTML/CSS como primer borrador para revision humana.
- Prototipado de paginas de producto para e-commerce: reconstruccion de fichas de producto con precios, selectores de cantidad, badges y llamadas a la accion a partir de una referencia visual.
- Experimentacion con modelos abliterated: util para investigacion sobre alineacion y direcciones de rechazo, comparando el comportamiento con la version no abliterated.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo base, evaluados sobre 300 muestras de estilo infografico con imagen de referencia, puntuando seguimiento de reglas y calidad visual. Corresponden al modelo original, no a esta cuantizacion.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos para esta build cuantizada a 4 bits en la informacion disponible. El autor indica que la unica evaluacion que cubre el modelo es la del paper de AesCode y que no existe un leaderboard publico independiente que liste AesCode.

## Requisitos de hardware

- VRAM o memoria unificada estimada: unos 19,6 GB de repo; en Apple Silicon se necesita memoria unificada suficiente para cargar el modelo (aproximadamente 18 GB en disco segun el autor, mas overhead de ejecucion).
- Hardware objetivo: Macs con Apple Silicon (series M). El modelo esta pensado para ejecutarse nativamente con mlx-vlm.
- GPU NVIDIA: no disponible; esta build es especifica de MLX y no se distribuye en formato compatible con CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada suficiente; no se documenta soporte para GPUs de consumo NVIDIA en esta build.
- Opciones de despliegue: mlx-vlm (comando `python -m mlx_vlm.generate`). vLLM, llama.cpp, Ollama y TGI no estan soportados para este formato MLX segun la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-4bit | 33.357.390.064 | no disponible | Imagen a HTML/CSS, abliterated, 4 bits MLX | apache-2.0 | Hugging Face (divinetribe) |
| microsoft/AesCode-32B | no disponible | no disponible | Imagen a HTML/CSS | no disponible | Hugging Face (Microsoft) |
| Qwen/Qwen3-VL-32B-Instruct | no disponible | no disponible | Vision-lenguaje general | no disponible | Hugging Face (Qwen) |
| divinetribe/AesCode-32B-abliterated-MLX-bf16 | no disponible | no disponible | Igual, precision completa | apache-2.0 | Hugging Face (divinetribe) |

La comparativa directa con alternativas de la misma categoria (modelos de imagen a codigo) no esta disponible en la informacion proporcionada. El modelo base reporta mejores puntuaciones que Claude Opus 4.8 y GPT-5.5 en su benchmark propio, aunque estas comparaciones son sin imagen de referencia para los modelos cerrados y deben tomarse con cautela.

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo del modelo, lo que suprime salvaguardas y puede facilitar la generacion de contenido que el modelo original rechazaria. El autor lo advierte explicitamente.
- La cuantizacion a 4 bits reduce la precision y no anade conocimiento; puede degradar el razonamiento y la fidelidad del codigo generado respecto a bf16.
- Riesgo de alucinacion: el autor senala que la cuantizacion no hace que la salida sea correcta; el HTML/CSS generado debe revisarse.
- Solo se declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- La longitud de contexto no esta disponible, lo que limita la planificacion de casos con entradas largas.
- Especifica para Apple Silicon y MLX; no es portable a CUDA, vLLM, llama.cpp ni Ollama en este formato.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal y etica del contenido generado recae en quien despliega el modelo.
- Los benchmarks disponibles son del modelo base, no de esta cuantizacion, y provienen del propio autor del modelo, sin validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper de AesCode: https://arxiv.org/abs/2610.18860
- Paper de ablacion de rechazo (Arditi et al.): https://arxiv.org/abs/2406.11717
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Version 8 bits: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
