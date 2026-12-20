# divinetribe/AesCode-32B-MLX-4bit

## Resumen

AesCode-32B-MLX-4bit es una cuantizacion de 4 bits en formato MLX de microsoft/AesCode-32B, un modelo multimodal de 32.000 millones de parametros especializado en generar codigo HTML y CSS a partir de capturas de pantalla. Lo publica el usuario divinetribe y esta pensado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm, sin inferencia en la nube ni claves de API.

El modelo base es un finetune de Qwen/Qwen3-VL-32B-Instruct con arquitectura `Qwen3VLForConditionalGeneration`, orientado a tareas de generacion de codigo estetico: reconstruir diapositivas, posters, dashboards y paginas de producto a partir de una imagen de referencia. La cuantizacion afecta solo al language tower, mientras que los 351 tensores del vision tower se mantienen en bfloat16 para preservar la calidad del camino de vision.

Su relevancia actual reside en que permite ejecutar localmente un modelo multimodal de 32B especializado en generacion de codigo visual sobre un Mac con chip M, con un tamano en disco de aproximadamente 18 GB y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal, vision tower + language tower) |
| Parametros totales | no disponible (el recuento de parametros de la model card no esta verificado; tamano del repo: 19,6 GB) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit en el language tower; bf16 en el vision tower (351 tensores `vision_tower.*`) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx-vlm) |

## Arquitectura y entrenamiento

La arquitectura corresponde a `Qwen3VLForConditionalGeneration`, un modelo multimodal de tipo vision-language que combina un vision tower con un language tower. En esta build, solo el language tower se cuantiza a 4 bits; el vision tower completo, con sus 351 tensores, se conserva en bfloat16, junto con la configuracion `vision_config` y los configs del processor. El modelo base microsoft/AesCode-32B es un finetune de Qwen/Qwen3-VL-32B-Instruct, entrenado especificamente para generar HTML y CSS que reproduzcan una captura de pantalla.

Segun el paper de los autores, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), el entrenamiento emplea recompensas multimodales desacopladas para optimizar simultaneamente el cumplimiento de reglas y la calidad visual del codigo generado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de codigo HTML y CSS a partir de imagenes (image-text-to-text).
- Reconstruccion de interfaces: diapositivas, posters, dashboards y paginas de producto.
- Comprension de imagenes y descripcion de elementos de interfaz (auditoria de SEO, marketing y accesibilidad, generacion de alt-text).
- Generacion de texto conversacional en ingles.
- Capacidades de code-generation orientadas a diseno web.
- No se dispone de informacion sobre soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Reconstruccion de interfaces desde capturas: el modelo recibe una imagen de una pantalla y genera un archivo HTML con CSS inline que reproduce el diseno; es adecuado para prototipado rapido y migracion de mockups a codigo.
- Auditoria de paginas web: a partir de una captura de una pagina en produccion, el modelo puede analizar elementos de SEO, marketing y accesibilidad y proponer textos alternativos para imagenes.
- Prototipado de dashboards y paneles de datos: el modelo convierte bocetos o imagenes de referencia en maquetas HTML/CSS funcionales que luego se refinan manualmente.
- Generacion de paginas de producto para comercio electronico: el modelo reproduce la estructura de una ficha de producto (imagenes, formulario de compra, badges de confianza) a partir de una captura de referencia.
- Creacion de diapositivas y posters en HTML: util para generar presentaciones o material grafico exportable a partir de una imagen de diseno.
- Asistencia de desarrollo local en Mac: integrado en flujos tipo Claude Code Local, permite generar y revisar codigo de interfaz de forma privada y offline en Apple Silicon.
- Documentacion visual: el modelo puede describir elementos de interfaz y generar alt-text utilizable en pipelines de accesibilidad.

## Benchmarks y rendimiento

Los datos disponibles provienen del benchmark de los autores de AesCode sobre 300 muestras de tipo infografico, puntuadas en cumplimiento de reglas y calidad visual. Son numeros del modelo original microsoft/AesCode-32B, no de esta build cuantizada.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

No hay un leaderboard publico independiente que incluya especificamente a AesCode. Para benchmarks de vision general del backbone, deben consultarse las evaluaciones oficiales de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- Tamano en disco: aproximadamente 18 GB (repo de 19,6 GB).
- VRAM/unified memory estimada para inferencia: no disponible de forma oficial; por el tamano en disco, se requiere un Mac con al menos 24-32 GB de memoria unificada para cargar el modelo con margen.
- GPU recomendadas: Apple Silicon (chips de la serie M); no esta pensado para GPU NVIDIA.
- Cabe en consumer GPU: si, en Mac con chip M y memoria unificada suficiente; no aplica a GPU de consumo NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-vlm (`python -m mlx_vlm.generate`); no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Overall, benchmark AesCode) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-4bit | 32B (no verificado) | no disponible | no disponible para la build cuantizada | apache-2.0 | Hugging Face (MLX) |
| microsoft/AesCode-32B | 32B | no disponible | 85,89 | apache-2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B | no disponible | 61,10 (con referencia) | no disponible | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 (sin referencia) | propietaria | API |

La comparativa con Claude Opus 4.8 y GPT-5.5 no es homogenea, ya que estos modelos se evaluaron sin imagen de referencia.

## Limitaciones y advertencias

- La cuantizacion a 4 bits reduce precision; el autor advierte que no anade conocimiento ni garantiza correccion en la salida.
- El modelo solo declara soporte de ingles; no hay informacion sobre otros idiomas.
- No se dispone de datos sobre sesgos conocidos ni sobre la tasa de alucinacion.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- El modelo esta orientado a generacion de codigo visual (HTML/CSS); su uso fuera de ese dominio no esta validado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir tambien las condiciones de sus respectivas licencias.
- El recuento de parametros de la model card no esta verificado; no deben inferirse requisitos de VRAM a partir de el.
- El modelo esta disenado para Apple Silicon con mlx-vlm; no hay soporte documentado para otros runtimes.
- Los benchmarks publicados corresponden al modelo original, no a esta build cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Modelo backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Build bf16: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Build 8bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Herramienta Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Web del autor: https://nicedreamzwholesale.com/software/huggingface/
