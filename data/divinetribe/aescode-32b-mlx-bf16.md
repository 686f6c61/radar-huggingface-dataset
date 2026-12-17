# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es una conversion a formato MLX en precision completa (bfloat16) del modelo microsoft/AesCode-32B, realizada por el usuario divinetribe para ejecucion nativa en Apple Silicon. AesCode-32B es a su vez un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales ricos en informacion (diapositivas, posters, dashboards, paginas de producto) en HTML y CSS a partir de un prompt y una imagen de referencia. El modelo ve una captura de pantalla y escribe el codigo correspondiente.

La relevancia de esta conversion reside en que preserva intacta la torre de vision (351 tensores `vision_tower.*`, `vision_config` y configuraciones del procesador), algo que muchas conversiones MLX de modelos vision-lenguaje omiten al no soportar la mitad visual. Con 33.357.390.064 parametros en bf16 y aproximadamente 62 GB en disco, permite inferencia multimodal local sin PyTorch, sin claves de API y sin telemetria en equipos Mac con chip de la serie M.

El modelo esta publicado bajo licencia Apache 2.0 y su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 33.357.390.064 (33,4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; la familia ofrece variantes 8-bit y 4-bit |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), bfloat16 |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-VL, un transformer multimodal de tipo vision-lenguaje con torre de vision y modelo de lenguaje acoplados. AesCode-32B es un finetune de Qwen3-VL-32B-Instruct realizado por el equipo de AesCode en Microsoft, orientado especificamente a la generacion de codigo estetico (HTML/CSS) condicionada por imagen de referencia. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), describe el metodo de entrenamiento basado en recompensas cross-modales desacopladas.

Esta conversion MLX no modifica el comportamiento del modelo: son los mismos pesos bf16 de 33,4B re-fragmentados en formato MLX para cargarse y ejecutarse nativamente en un Mac de la serie M. Se conservan los 351 tensores de la torre de vision y las configuraciones del procesador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia (capturas de pantalla, disenos, paginas de producto).
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Generacion de texto conversacional en ingles.
- Auditorias visuales sobre capturas de pantalla: el autor reporta pruebas reales de auditoria SEO, marketing y accesibilidad, ademas de generacion de texto alternativo (alt-text) para imagenes.
- Generacion de artefactos visuales: diapositivas, posters, dashboards y paginas de producto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos.

## Casos de uso

- Recreacion de interfaces a partir de capturas: dado un screenshot de una pagina web o aplicacion, el modelo genera un unico archivo HTML con CSS en linea que reproduce el diseno. Es adecuado por su entrenamiento especifico en generacion de codigo estetico condicionada por imagen.
- Prototipado rapido de paginas de producto: a partir de una imagen de referencia (mockup o captura de competidor) el modelo produce el HTML/CSS de la pagina, acelerando el ciclo de diseno a implementacion.
- Auditoria de accesibilidad y SEO sobre capturas: el modelo puede analizar una captura de pantalla y devolver observaciones sobre title tags, meta descripciones, marcado schema, jerarquia de encabezados y texto alternativo de imagenes, como demuestra la prueba del autor sobre una pagina de producto real.
- Generacion de dashboards y posters informativos: el modelo transforma una imagen de referencia o un brief visual en artefactos HTML con datos y estilos, util para equipos de marketing y business intelligence.
- Asistente de codigo local en Mac: ejecutado con mlx-vlm dentro de Claude Code Local, permite generacion y edicion de codigo offline y privada, sin enviar codigo a la nube.
- Generacion de texto alternativo para catalogos de producto: el modelo describe imagenes de producto con frases utilizables como alt-text, integrable en pipelines de publicacion de e-commerce.
- Conversion de disenos a diapositivas: a partir de una imagen de referencia de una presentacion, el modelo genera el HTML/CSS de las diapositivas, util para equipos que producen contenido visual recurrente.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper de AesCode y de la model card del modelo base microsoft/AesCode-32B. La evaluacion se realizo sobre 300 muestras de estilo infografico, puntuando correccion de seguimiento de reglas y calidad visual. No existe un leaderboard publico independiente que liste AesCode especificamente.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Segun el autor, AesCode-32B mejora la calidad visual respecto al baseline Qwen3-VL del mismo tamano en 22,4 puntos. Para evaluaciones generales de vision del backbone, deben consultarse las evaluaciones oficiales de Qwen3-VL-32B-Instruct, que no corresponden a AesCode. No se han publicado resultados de benchmarks independientes de esta conversion MLX en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada para inferencia en bf16: aproximadamente 62 GB en disco; en memoria unificada de Apple Silicon se requiere un Mac con al menos 64 GB (idealmente 96 GB o mas para margen de contexto y KV cache).
- Variantes de menor tamano: la familia ofrece AesCode-32B-MLX-8bit (aproximadamente la mitad de tamano) y AesCode-32B-MLX-4bit (aproximadamente un cuarto), pensadas para maquinas mas pequenas.
- GPU recomendadas: chips de Apple de la serie M con memoria unificada suficiente (M2 Ultra, M3 Max, M4 Max con 64 GB o mas). No esta pensado para GPU NVIDIA; para esas plataformas debe usarse el modelo base en PyTorch.
- Cabe en consumer GPU: no en GPU de consumo NVIDIA por el tamano en bf16; en Apple Silicon de gama alta si.
- Opciones de despliegue: mlx-vlm en Apple Silicon; el modelo base microsoft/AesCode-32B puede desplegarse con frameworks PyTorch habituales (vLLM, TGI) aunque no se detallan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall en benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33,4B | no disponible | 85,89 (heredado del base) | Apache 2.0 | MLX, Apple Silicon |
| microsoft/AesCode-32B | 33,4B | no disponible | 85,89 | Apache 2.0 | PyTorch, multi-plataforma |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61,10 (con referencia) | no disponible en la informacion | PyTorch y conversiones |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 (sin referencia) | propietaria | API en la nube |
| GPT-5.5 | no disponible | no disponible | 76,31 (sin referencia) | propietaria | API en la nube |

La comparativa con modelos propietarios no es homogenea: AesCode y Qwen3-VL se evaluaron con imagen de referencia, mientras que Claude Opus 4.8 y GPT-5.5 se evaluaron sin referencia.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta garantizado.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: como todo modelo generativo de codigo y texto, puede producir HTML/CSS incorrecto o descripciones inexactas de imagenes; requiere validacion en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de la licencia del modelo base Qwen3-VL-32B-Instruct, cuya licencia no se detalla en la informacion disponible.
- Plataforma: esta conversion es exclusiva de Apple Silicon (MLX); no funciona en GPU NVIDIA ni en CPU x86 sin reconvertir los pesos.
- La evaluacion reportada proviene del propio equipo autor del modelo (benchmark de 300 muestras); no hay validacion independiente en leaderboards publicos.
- El modelo esta orientado a generacion de codigo estetico y artefactos visuales; su rendimiento en tareas generales de razonamiento o matematicas no esta documentado en la informacion disponible.
- Variantes "abliterated" (sin censura) existen en la misma familia y no deben confundirse con esta build.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
