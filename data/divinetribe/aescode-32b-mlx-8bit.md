# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion en 8 bits del modelo microsoft/AesCode-32B, publicada por el usuario divinetribe, especificamente empaquetada para su ejecucion nativa en Apple Silicon mediante la libreria MLX. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct, desarrollado por el equipo de Microsoft, especializado en generacion de codigo estetico: recibe una captura de pantalla o imagen de referencia y produce el HTML y CSS necesarios para recrearla (presentaciones, posters, dashboards, paginas de producto).

El modelo conserva la torre de vision completa en bfloat16 (los 351 tensores `vision_tower.*` sin cuantizar) mientras que solo la torre de lenguaje se comprime a 8 bits, de modo que la ruta multimodal mantiene su calidad. El resultado ocupa aproximadamente 34 GB en disco, frente a los ~68 GB de la version bf16, lo que lo hace viable en Macs de gama alta con memoria unificada amplia.

La relevancia de esta build radica en que permite ejecutar un modelo multimodal de 33.357.390.064 parametros de forma totalmente local y offline en hardware de consumo Apple, sin claves de API ni telemetria. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3VLForConditionalGeneration), vision tower + language tower |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (torre de lenguaje); bf16 (torre de vision, 351 tensores) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen3VLForConditionalGeneration, un transformer multimodal que combina una torre de vision con una torre de lenguaje. Sobre esta base, el equipo de Microsoft realizo un finetune (AesCode-32B) orientado a la generacion de codigo estetico, descrito en el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). El entrenamiento emplea recompensas multimodales desacopladas, una innovacion que separa la senal de correccion en el seguimiento de reglas (rule-following) de la senal de calidad visual, segun se detalla en el paper de los autores.

Esta build concreta no anade entrenamiento: es una cuantizacion post-entrenamiento en 8 bits de la torre de lenguaje, manteniendo intacta la torre de vision en bfloat16. El autor indica que cada tamano de la familia pasa una prueba de validacion visual antes de publicarse, consistente en alimentar una captura real de una pagina de producto y solicitar una auditoria SEO, de marketing y de accesibilidad, ademas de texto alternativo para imagenes; la build de 8 bits supero dicha prueba.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen o captura de pantalla de referencia (image-to-code).
- Recreacion de interfaces: slides, posters, dashboards y paginas de producto.
- Comprension de imagenes (vision) con la torre visual intacta en bf16.
- Auditoria de paginas: analisis SEO, marketing y accesibilidad a partir de una captura.
- Generacion de texto alternativo (alt-text) para imagenes.
- Conversacion multimodal multi-turno (pipeline image-text-to-text).
- Capacidades de la torre de lenguaje heredadas de Qwen3-VL-32B-Instruct (razonamiento y generacion de codigo general).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Recreacion de mockups a codigo: a partir de una captura de diseno, el modelo genera un unico archivo HTML con CSS inline, adecuado para prototipado rapido de interfaces.
- Generacion de paginas de producto: dada una imagen de referencia de una pagina comercial, produce el marcado y los estilos correspondientes, incluyendo jerarquia de encabezados y elementos de confianza (badges, botones de compra).
- Auditoria SEO y de accesibilidad: se le pasa una captura de una pagina en produccion y devuelve observaciones sobre el H1, estructura de contenidos y textos alternativos, util para revisiones rapidas de calidad web.
- Creacion de dashboards y presentaciones: convierte bocetos o referencias visuales en maquetas HTML/CSS listas para integrar en herramientas internas.
- Generacion de alt-text a escala: procesa lotes de imagenes para producir descripciones accesibles, aprovechando la torre de vision en bf16.
- Desarrollo local y privado en Mac: al ejecutarse con mlx-vlm sin conexion ni telemetria, es adecuado para equipos que manejan material visual sensible y no pueden enviar imagenes a servicios en la nube.
- Integracion en flujos de trabajo de desarrollo asistido: la model card lo vincula a Claude Code Local para su uso dentro de un entorno de codigo local en el propio Mac.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y la model card del modelo original (microsoft/AesCode-32B), no de esta cuantizacion. El benchmark consta de 300 muestras de estilo infografico, puntuadas por correccion en el seguimiento de reglas y calidad visual.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

No se han publicado resultados de benchmarks especificos para la version MLX 8-bit en la informacion disponible; el autor solo confirma que supero la prueba visual de validacion descrita.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 34 GB en disco para los pesos de 8 bits; se requiere memoria unificada suficiente para cargar el modelo completo mas el overhead de inferencia (orientativo: 40 GB o mas).
- Hardware objetivo: Apple Silicon (series M). La model card indica que se ejecuta en un Mac de la serie M; no especifica el chip minimo.
- GPU CUDA: no aplicable; esta build es exclusiva de MLX y no esta pensada para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no en GPU discretas; si en Macs con memoria unificada amplia (por ejemplo, configuraciones de 64 GB o superiores).
- Opciones de despliegue: mlx-vlm (libreria oficial de ejecucion); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit (esta build) | 33.357.390.064 | no disponible | Image-to-code (HTML/CSS) | apache-2.0 | Hugging Face, MLX |
| AesCode-32B-MLX-bf16 | 33.357.390.064 | no disponible | Image-to-code (HTML/CSS) | apache-2.0 | Hugging Face, MLX |
| AesCode-32B-MLX-4bit | 33.357.390.064 | no disponible | Image-to-code (HTML/CSS) | apache-2.0 | Hugging Face, MLX |
| microsoft/AesCode-32B | 33.357.390.064 | no disponible | Image-to-code (HTML/CSS) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | no disponible | no disponible | Vision-lenguaje general | no disponible | Hugging Face |

Las alternativas mas directas son las otras dos cuantizaciones de la misma familia (bf16 y 4 bits), que difieren en tamano y fidelidad. Frente a Qwen3-VL-32B-Instruct, el modelo base general, AesCode obtiene 85.89 frente a 61.10 en el benchmark especifico de generacion de codigo estetico, lo que justifica su uso para esa tarea concreta.

## Limitaciones y advertencias

- La cuantizacion en 8 bits introduce perdida de precision: el autor advierte explicitamente que no anade conocimiento ni garantiza la correccion de la salida.
- Modelo especializado en generacion de codigo estetico (HTML/CSS a partir de imagenes); su rendimiento en tareas generales de lenguaje puede diferir del backbone Qwen3-VL.
- Idioma: la model card solo declara soporte de ingles (en); no se garantiza un rendimiento fiable en castellano u otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en la interpretacion de imagenes ambiguas o de baja calidad.
- Longitud de contexto no documentada en la informacion disponible; conviene verificarla antes de disenar flujos con contexto largo.
- Exclusivo de Apple Silicon y de la libreria MLX; no es desplegable en infraestructura CUDA sin conversion previa.
- Requiere hardware con memoria unificada amplia (orientativo 40 GB o mas), lo que excluye muchos equipos de consumo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, se recomienda revisar los terminos del modelo base y del backbone Qwen3-VL antes de un despliegue en produccion.
- Los benchmarks citados corresponden al modelo original de Microsoft, no a esta cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Version bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Version 4 bits: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- GitHub del autor: https://github.com/nicedreamzapp
- Patrocinio: https://github.com/sponsors/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/
