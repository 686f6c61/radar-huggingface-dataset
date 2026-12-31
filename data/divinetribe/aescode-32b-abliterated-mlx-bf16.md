# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen
AesCode-32B-abliterated-MLX-bf16 es una conversión en bfloat16 para Apple Silicon (formato MLX) del modelo microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct orientado a generar HTML y CSS a partir de capturas de pantalla. El autor, divinetribe, aplica una ablación direccional del vector de rechazo sobre la torre de lenguaje manteniendo intacta la torre de visión (351 tensores). El resultado es un modelo multimodal imagen-texto con 33.357.390.064 parámetros, contexto heredado de Qwen3-VL (no publicado de forma explícita en la ficha), pesos bf16 sin cuantizar y licencia Apache 2.0.

Su relevancia reside en dos factores: permite ejecutar localmente un modelo de 32B con visión en Macs de la serie M sin inferencia en la nube, y elimina las negativas del modelo sin degradar (según el autor) sus capacidades de código y visión, verificado con una auditoría de página de producto. El repositorio ocupa 66,7 GB y se distribuye en tres variantes (bf16, 8-bit y 4-bit), lo que facilita ajustar el balance entre calidad y memoria disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de lenguaje + torre de visión) |
| Parametros totales | 33.357.390.064 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 sin cuantizar en esta variante; el mismo autor publica variantes MLX 8-bit y 4-bit |
| Idiomas soportados | Ingles (etiqueta language: en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx, pipeline image-text-to-text) |

## Arquitectura y entrenamiento
El modelo base es microsoft/AesCode-32B, un finetune de Qwen/Qwen3-VL-32B-Instruct con arquitectura de transformers multimodal: una torre de visión que codifica la imagen y una torre de lenguaje que procesa el texto. Según la ficha del autor, el finetune está orientado a la generación estética de código (recreación de capturas como HTML/CSS con árboles de decisión de recompensa desacoplados entre modalidades, según el articulo arXiv:2610.18860). No se detallan los datos de entrenamiento (número de tokens, composición del dataset ni uso de RLHF/DPO) en la información disponible.

La modificación realizada por divinetribe es una ablación direccional según Arditi et al. (2024): calcula la dirección de rechazo en la capa 44 de 64 (la de mayor separación normalizada entre instrucciones dañinas y benévolas en la ventana central de la pila), calibrando con 32 instrucciones dañinas y 32 benévolas en formato de chat, con el residuo del último token. Esa dirección se ortogonaliza en `embed_tokens`, en la proyección de salida de atención (`self_attn.o_proj`) de cada capa y en `mlp.down_proj` de cada capa, de modo que el modelo deja de dirigirse hacia la negativa. La torre de visión (los 351 tensores `vision_tower.*` y `vision_config`) se conserva sin tocar, y los pesos se exportan en bfloat16 sin cuantizar.

## Capacidades
- Generación de código HTML y CSS a partir de imágenes: recrea slides, pósters, dashboards y páginas de producto desde una captura.
- Comprensión de imagen y texto (pipeline image-text-to-text), incluyendo auditorías de páginas web con detección de elementos reales (título de producto, precio, valoración, botones).
- Generación de texto alternativo (alt-text) para imágenes y elementos de página.
- Razonamiento visual: extrae y describe jerarquía de interfaz, colores, tipografía y estructura.
- Cumplimiento de instrucciones de formato (la evaluación del articulo mide rule-following correctness y calidad visual).
- Conversación multimodal de tipo chat (etiqueta conversational).
- Ablación de la dirección de rechazo: no rechaza peticiones asociadas a la dirección eliminada.
- Toolkit compatible con MLX (Apple Silicon) y mlx-vlm, sin dependencias de la nube.

## Casos de uso
- Recreación de interfaces a partir de capturas: el modelo recibe un screenshot y devuelve un archivo HTML con CSS inline, adecuado para prototipado rápido de slides, dashboard o landings en local sin conexión.
- Auditoría SEO y de conversión de páginas web: el modelo lee la captura, identifica elementos (título, precio, CTA, etiquetas) y sugiere mejoras de título, jerarquía y accesibilidad; se demostró con una página de producto real.
- Generación de alt-text y textos accesibles: analiza una imagen y redacta descripciones semánticas para textos alternativos cumpliendo requisitos WCAG.
- Asistencia de código en entorno local para desarrolladores en Mac: integrado con herramientas como Claude Code Local, funciona en terminal sin API keys ni telemetría, apropiado para equipos con confidencialidad de código.
- Automatización de diseño a código en pipelines de marketing: convertir mockups de campañas (posters, infografías) en HTML reutilizable en repositorios estáticos.
- Creación de prototipos de interfaces de producto: convertir wireframes o referencias visuales en componentes de frontend para revisar con producto antes de implementar.
- Análisis documental con imágenes: extraer estructura y contenido de infografías o paneles y generar un resumen HTML estructurado.

## Benchmarks y rendimiento
El autor cita la evaluación del modelo original en el artículo de AesCode (300 muestras de estilo infografía, puntuadas por seguimiento de reglas y calidad visual). Los datos son del modelo base microsoft/AesCode-32B, no de la versión abliterada, que el autor indica no se espera que cambie en calidad de código o visión (revalidada cualitativamente con una página de producto).

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | - |
| GPT-5.5 (sin referencia) | 76,31 | - |
| Qwen3-VL-32B base (con referencia) | 61,10 | - |

No se han publicado resultados de benchmarks en la informacion disponible para las evaluciones generales (MMLU, HumanEval, GSM8K) de esta versión abliterada; el autor remite a las evaluaciones oficiales de Qwen3-VL-32B-Instruct para el backbone.

## Requisitos de hardware
- Repositorio de 66,7 GB en bf16; el modelo requiere memoria unificada suficiente en Apple Silicon (la variedad 8-bit del mismo autor ocupa aproximadamente la mitad y la 4-bit una cuarta parte).
- GPU recomendadas: Apple M-series con memoria unificada amplia (al menos 64 GB para bf16 con margen de contexto y KV cache); no se especifica un modelo concreto de chip en la información proporcionada.
- Capa consumer: apto para Macs de gama alta de la serie M; en GPU NVIDIA consumer (RTX 4090 de 24 GB) no cabe en bf16 sin cambio de formato, por lo que sería necesario emplear las variantes 4-bit u 8-bit de MLX, o convertir a GGUF.
- Opciones de despliegue: MLX con `mlx-vlm` (comando `python -m mlx_vlm.generate`), y la integración con Claude Code Local para uso tipo asistente de código. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están verificadas en la información proporcionada.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | 33,36B | No disponible | Qwen3-VL multimodal | Apache 2.0 | MLX (Apple Silicon) |
| microsoft/AesCode-32B (base) | 33,36B | No disponible | Qwen3-VL multimodal | Apache 2.0 | Hugging Face (formatos estándar) |
| Qwen/Qwen3-VL-32B-Instruct | ~32B | No disponible | Qwen3-VL multimodal | No disponible en la informacion | Hugging Face |
| divinetribe/AesCode-32B-MLX-bf16 (estandar) | 33,36B | No disponible | Qwen3-VL multimodal | Apache 2.0 | MLX |

La diferencia principal frente a la build estándar es la eliminación de la dirección de rechazo; frente al original de Microsoft, la disponibilidad en MLX y la preservación de la torre de visión. No se han publicado comparativas cuantitativas entre versiones abliteradas y estándar en la información disponible.

## Limitaciones y advertencias
- Riesgo de alucinación inherente a modelos de 32B y a la generación de código a partir de imágenes; la licencia no certifica exactitud funcional del HTML producido.
- La ablación de rechazo puede aumentar la probabilidad de respuestas que un modelo alineado rechazaría; conviene aplicar filtros y controles de seguridad adicionales en producción.
- Soporte solo en inglés según la etiqueta `language: en`; calidad multilingüe no garantizada.
- Longitud de contexto no especificada en la ficha; puede verse limitada por la memoria unificada del Mac.
- La evalación del autor se limita a una tarea cualitativa de página de producto y a los datos del artículo del modelo original; no hay pruebas independientes completas para la versión abliterada.
- Dependencia de la librería MLX y de Apple Silicon: no es directamente desplegable en GPU NVIDIA sin conversión.
- Formato bf16 con repositorio de 66,7 GB: alto consumo de memoria unificada y de disco.
- Licencia Apache 2.0: uso comercial permitido, con obligación de incluir aviso de licencia y atribución.
- Restricción implícita en los modelos base derivados de Qwen (en el caso de Qwen3-VL, condiciones de licencia propias no detalladas en esta ficha).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Qwen3-VL-32B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Articulo AesCode: https://arxiv.org/abs/2610.18860
- Referencia de ablación direccional (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Linea estandar (no abliterada): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Claude Code Local: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
