# divinetribe/AesCode-32B-MLX-bf16

## Resumen

AesCode-32B-MLX-bf16 es una conversion a formato MLX en precision completa (bfloat16) del modelo microsoft/AesCode-32B, un finetune de Qwen3-VL-32B-Instruct orientado a la generacion de artefactos visuales en HTML y CSS a partir de una imagen de referencia. El modelo recibe un prompt y una captura de pantalla, y produce codigo HTML/CSS que reproduce o mejora esa interfaz (presentaciones, posters, dashboards, paginas de producto).

La conversion la firma el usuario divinetribe y mantiene intacta la torre de vision (351 tensores `vision_tower.*`), de modo que el modelo funciona como vision-language nativo sobre Apple Silicon mediante `mlx-vlm`, sin PyTorch ni inferencia en la nube. Con 33.357.390.064 parametros en pesos completos, es una alternativa local para desarrolladores que quieren generar codigo visual de alta fidelidad en un Mac con chip de la serie M.

Su relevancia actual radica en que cubre un nicho poco servido en abierto: la generacion de codigo estetico (aesthetic code generation) guiada por imagen, con una licencia permisiva (Apache 2.0) y un paper asociado que reporta mejoras notables frente al backbone Qwen3-VL-32B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal con torre de vision) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 sin cuantizar en este repo; existen variantes 8-bit y 4-bit en la misma familia |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria `mlx` / `mlx-vlm` |

## Arquitectura y entrenamiento

El modelo es un finetune de Qwen3-VL-32B-Instruct, que a su vez es un transformer multimodal de la familia Qwen3-VL con una torre de vision acoplada al modelo de lenguaje. La conversion MLX conserva los 351 tensores de la torre de vision, la `vision_config` y la configuracion del procesador, de modo que la ruta de vision queda operativa. El repo ocupa unos 62 GB en disco en bf16.

Los detalles de entrenamiento del finetune original (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. El paper asociado, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), sugiere el uso de recompensas multimodales desacopladas para alinear la generacion de codigo con la calidad visual, pero no se detallan hiperparametros ni volumen de datos en la model card.

## Capacidades

- Generacion de codigo HTML y CSS a partir de una imagen de referencia (image-text-to-text).
- Generacion de texto y conversacion multimodal.
- Razonamiento visual sobre capturas de pantalla: identificacion de elementos, jerarquia, colores, botones, precios, breadcrumbs, etc.
- Generacion de artefactos visuales: slides, posters, dashboards, paginas de producto.
- Auditoria SEO, marketing y accesibilidad sobre imagenes de paginas web, con generacion de alt-text.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: vision nativa con torre intacta; no se menciona modo thinking ni audio.

## Casos de uso

- Recreacion de interfaces a partir de capturas: el modelo recibe un screenshot y devuelve un unico archivo HTML con CSS inline, util para prototipado rapido o migracion de disenos legacy.
- Generacion de paginas de producto para e-commerce: a partir de una imagen de referencia produce HTML/CSS con titulo, breadcrumb, precio, rating y CTA, como se valido en la prueba con ineedhemp.com.
- Auditoria SEO y de accesibilidad sobre capturas: el modelo analiza una pagina renderizada y sugiere title tag, meta description, schema markup y alt-text para cada imagen.
- Generacion de dashboards y slides: a partir de una maqueta visual produce el codigo de un panel o una presentacion estatica.
- Asistencia local en Claude Code: integrable mediante Claude Code Local para generar codigo visual sin salida a la nube, con privacidad total.
- Prototipado offline en Apple Silicon: desarrolladores que trabajan sin conexion o con requisitos de confidencialidad pueden generar codigo visual en un Mac M-series.
- Creacion de posters y material grafico en HTML: util para marketing que necesita variaciones rapidas de una pieza visual a partir de una referencia.

## Benchmarks y rendimiento

Datos del paper de AesCode (300 muestras de estilo infografia, evaluadas en correccion de reglas y calidad visual):

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85.89 | 77.44 |
| Claude Opus 4.8 (sin referencia) | 76.78 | no disponible |
| GPT-5.5 (sin referencia) | 76.31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61.10 | no disponible |

La mejora en calidad visual sobre el backbone Qwen3-VL-32B es de 22.4 puntos. No hay leaderboard publico independiente que liste AesCode. Los benchmarks generales de vision del backbone estan en la model card oficial de Qwen3-VL-32B-Instruct.

## Requisitos de hardware

- VRAM/unified memory estimada: en bf16 el repo ocupa unos 62 GB en disco, por lo que la inferencia requiere del orden de 60-70 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Mac con chip de la serie M con al menos 64 GB de memoria unificada (M2 Ultra, M3 Max 64 GB o superior, M4 Max). No esta pensado para GPU NVIDIA en este formato.
- Cabe en consumer GPU: no en el sentido habitual (RTX 4090 con 24 GB no es suficiente para bf16). Las variantes 8-bit (aprox. mitad) y 4-bit (aprox. cuarto) de la misma familia permiten maquinas mas pequenas.
- Opciones de despliegue: `mlx-vlm` sobre Apple Silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-MLX-bf16 | 33.4B | no disponible | Generacion de codigo visual HTML/CSS guiada por imagen | Apache 2.0 | Hugging Face (MLX) |
| microsoft/AesCode-32B | 33.4B | no disponible | Mismo modelo en formato original (PyTorch) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-VL-32B-Instruct | 32B aprox. | no disponible | Vision-language generalista | Apache 2.0 | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | Modelo cerrado generalista | Propietaria | API |

AesCode-32B supera al backbone Qwen3-VL-32B en la tarea especifica de generacion de codigo visual (85.89 frente a 61.10 en el benchmark del paper) y se acerca a modelos cerrados de frontera en esa misma tarea, aunque estos ultimos se evaluaron sin imagen de referencia.

## Limitaciones y advertencias

- Idiomas: solo ingles declarado; el rendimiento en castellano no esta verificado.
- Sesgos: no se documentan sesgos especificos, pero al estar entrenado sobre datos web y de codigo visual hereda los sesgos de esas fuentes.
- Alucinacion: como todo modelo generativo, puede inventar elementos de la interfaz que no estan en la imagen de referencia; conviene revisar el HTML/CSS generado.
- Contexto: la longitud de contexto no esta publicada en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-VL-32B-Instruct y del finetune original de Microsoft.
- Hardware: bf16 requiere una maquina Apple Silicon con mucha memoria unificada; en equipos con menos de 64 GB hay que usar las variantes 8-bit o 4-bit, con perdida de calidad.
- Formato: los pesos estan en MLX, por lo que no se cargan directamente en entornos PyTorch/CUDA sin conversion.
- Variantes abliterated: existen versiones sin censura en la misma familia; no son equivalentes a este repo y deben evaluarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Paper: https://arxiv.org/abs/2610.18860
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-MLX-4bit
- Variante abliterated: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Herramienta de ejecucion local: https://github.com/nicedreamzapp/claude-code-local
- Libreria mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
