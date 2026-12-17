# divinetribe/AesCode-32B-MLX-8bit

## Resumen

AesCode-32B-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct orientado a la generacion de codigo HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm, sin inferencia en la nube ni claves de API.

El modelo resuelve una tarea concreta: dada una imagen de una interfaz (una diapositiva, un poster, un dashboard o una pagina de producto), produce el HTML y el CSS que la recrean. La particularidad de este build es que solo la torre de lenguaje se cuantiza a 8 bits, mientras que los 351 tensores de la torre de vision se mantienen en bfloat16, de modo que la ruta de imagen conserva su calidad. El repositorio ocupa aproximadamente 36 GB y la model card indica unos 34 GB en disco.

Es relevante porque permite ejecutar localmente un modelo multimodal de 32B con capacidades de generacion de codigo visual en equipos Apple Silicon, lo que facilita flujos privados y offline de prototipado de interfaces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 32B (segun el nombre del modelo y el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit en la torre de lenguaje; bf16 en la torre de vision |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, un transformer multimodal con torre de vision y torre de lenguaje. AesCode-32B se entrena para la tarea de generacion de codigo estetico a partir de imagenes de referencia, segun el paper "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion destacable de este build concreto es la cuantizacion selectiva: la torre de lenguaje se cuantiza a 8 bits para reducir el tamano aproximadamente a la mitad respecto a bf16, pero los 351 tensores `vision_tower.*` se mantienen en bfloat16, junto con `vision_config` y las configuraciones del procesador. El autor indica que cada build pasa una prueba de vision antes de publicarse, consistente en auditar una captura real de una pagina de producto y comprobar que la calidad de lectura de imagen se mantiene.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes de interfaz (diapositivas, posters, dashboards, paginas de producto).
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Auditoria de paginas a partir de capturas: SEO, marketing y accesibilidad, segun la prueba descrita en la model card.
- Generacion de texto alternativo (alt-text) para imagenes.
- Conversacion multi-turno (tag conversational).
- Generacion de codigo en general (tag code-generation).
- Capacidades multilingues limitadas al ingles (unico idioma declarado).

## Casos de uso

- Recreacion de interfaces desde capturas: el modelo recibe una captura de una diapositiva o pagina y devuelve un unico archivo HTML con CSS en linea, util para prototipado rapido de front-end.
- Auditoria SEO y de accesibilidad de paginas web: a partir de una captura, el modelo identifica encabezados, llamadas a la accion, badges de confianza y propone texto alternativo para imagenes.
- Generacion de alt-text en pipelines de contenido: integrado en un flujo de publicacion para describir imagenes de producto de forma automatica.
- Prototipado offline en Apple Silicon: ejecucion local con mlx-vlm sin claves de API ni telemetria, adecuada para entornos con requisitos de privacidad.
- Asistencia de codigo dentro de Claude Code Local: la model card menciona su uso dentro de esta herramienta para desarrollo local en Mac.
- Conversion de mockups a codigo en equipos de diseno: el modelo traduce referencias visuales a HTML y CSS reutilizable en fases tempranas de desarrollo.
- Analisis de paginas de producto: extraccion de elementos visibles (titulo principal, valoraciones, botones) para tareas de control de calidad de contenido.

## Benchmarks y rendimiento

Los datos disponibles provienen del paper y de la model card del modelo base microsoft/AesCode-32B, evaluados sobre 300 muestras de estilo infografia con metrica de correccion de reglas y calidad visual. No hay leaderboard publico independiente que liste AesCode especificamente.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

Estos son los numeros del modelo original; no se han publicado resultados de benchmarks especificos para esta cuantizacion MLX 8-bit.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 36 GB y la model card indica unos 34 GB en disco; se necesita memoria unificada suficiente para cargar los pesos mas el overhead de inferencia.
- GPU recomendadas: Apple Silicon (serie M) con memoria unificada amplia; no es compatible con CUDA.
- Cabe en consumer GPU: no aplica en el sentido habitual; el objetivo es Apple Silicon, no GPUs NVIDIA.
- Opciones de despliegue: mlx-vlm sobre Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este build.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-8bit | 32B | no disponible | no disponible para este build | apache-2.0 | Hugging Face (MLX) |
| microsoft/AesCode-32B | 32B | no disponible | 85.89 | apache-2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | 32B | no disponible | 61.10 (con referencia) | no disponible en la informacion | Hugging Face |
| AesCode-32B-MLX-bf16 | 32B | no disponible | no disponible | apache-2.0 | Hugging Face (MLX) |

## Limitaciones y advertencias

- La cuantizacion a 8 bits reduce precision a cambio de tamano; no anade conocimiento ni garantiza que la salida sea correcta.
- El unico idioma declarado es el ingles, lo que limita su uso en castellano u otros idiomas.
- La evaluacion publicada corresponde al modelo original, no a esta cuantizacion; el autor solo describe una prueba cualitativa de vision.
- Riesgo de alucinacion en la generacion de codigo y en la interpretacion de imagenes; se recomienda revision humana en produccion.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base microsoft/AesCode-32B y de Qwen3-VL-32B-Instruct.
- Dependencia de mlx-vlm y de Apple Silicon; no hay soporte documentado para CUDA ni para otros frameworks.
- La longitud de contexto no esta documentada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Base de Qwen3-VL: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Build bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Build 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
