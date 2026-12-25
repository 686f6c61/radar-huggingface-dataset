# divinetribe/AesCode-32B-abliterated-MLX-bf16

## Resumen
AesCode-32B-abliterated-MLX-bf16 es una conversión a formato MLX en bfloat16 de microsoft/AesCode-32B, un modelo multimodal de generación de código estético desarrollado por Microsoft. AesCode-32B parte de Qwen/Qwen3-VL-32B-Instruct (arquitectura Qwen3VLForConditionalGeneration) y se especializa en una tarea concreta: recibir una captura de pantalla y generar el HTML y CSS necesarios para recrearla, incluyendo slides, pósters, dashboards y páginas de producto. La variante publicada por divinetribe aplica una ablación direccional de rechazo (directional ablation, Arditi et al., 2024) sobre la torre de lenguaje, dejando intacta la torre de visión con sus 351 tensores.

El resultado es un modelo de aproximadamente 33.360 millones de parámetros, en precisión completa (sin cuantizar), que se ejecuta localmente en Apple Silicon mediante la librería mlx-vlm. La relevancia actual del modelo radica en dos factores: por un lado, ofrece una capacidad muy específica (imagen-a-código con énfasis en calidad visual) que rara vez se distribuye en pesos abiertos; por otro, elimina la dirección de rechazo para permitir usos sin restricciones de contenido en flujos privados y offline, sin sacrificar la parte de visión.

Se publica bajo licencia Apache 2.0, con foco en inglés y un tamaño de repositorio de 66,7 GB. El autor advierte explícitamente de que la ablación es esperable que no altere la calidad de código o visión, algo que verificó con una prueba de auditoría de una página de producto real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3VLForConditionalGeneration (torre de lenguaje + torre de visión) |
| Parametros totales | 33.357.390.064 (~33,36 B) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | bf16 (este build, sin cuantizar); existen variantes 8-bit y 4-bit de la misma familia |
| Idiomas soportados | Inglés (en); el tag de idiomas solo declara en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento
El modelo base AesCode-32B es un fine-tune de Qwen/Qwen3-VL-32B-Instruct con pipeline image-text-to-text. En el paper de AesCode, "AesCode: Aesthetic Code Generation with Decoupled Cross-Modal Rewards" (arXiv:2610.18860), se describe un enfoque de generación de código estético con recompensas multimodales desacopladas.

Sobre esa base, divinetribe aplica una ablación direccional de rechazo siguiendo el método de Arditi et al. (2024). La dirección se calcula en la capa 44 de 64, seleccionada por la mayor separación normalizada entre instrucciones harmanas y dañinas en la ventana de capas intermedias. La calibración usa 32 instrucciones dañinas frente a 32 inofensivas, con formato de chat y residual del último token. Esa dirección se proyecta ortogonalmente fuera de embed_tokens, de la proyección de salida de atención (self_attn.o_proj) y de mlp.down_proj en todas las capas. La torre de visión (los 351 tensores vision_tower.* y vision_config) queda intacta.

El modelo se empaqueta en bfloat16 sin cuantización para Apple Silicon usando mlx-vlm. No se han publicado detalles sobre tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO específicos de este build más allá de las referencias al paper de AesCode y al backbone Qwen3-VL.

## Capacidades
- Generación de código HTML/CSS a partir de una captura de pantalla (imagen-a-código).
- Recreación de slides, pósters, dashboards y páginas de producto con foco en calidad visual.
- Auditores de páginas: SEO, marketing, accesibilidad y generación de textos alternativos (alt-text) a partir de imágenes.
- Razonamiento multimodal sobre elementos reales de una interfaz (títulos, precios, botones, selectores de cantidad).
- Generación de texto conversacional con contexto visual.
- Soporte de agente y razonamiento multi-paso: no disponible de forma explícita en la información.
- Tool calling / function calling: no disponible de forma explícita en la información.
- Capacidades multilingües: limitadas al inglés según los metadatos.
- Sin modo "thinking" ni capacidades de audio documentadas.

## Casos de uso
- **Recreación de interfaces a partir de capturas**: el modelo recibe una captura y devuelve un HTML con CSS inline. Es adecuado porque su objetivo de entrenamiento es exactamente ese: captura de pantalla a página o póster.
- **Prototipado rápido de landing pages**: a partir de una referencia visual (mockup, captura de una web) se genera un primer borrador de código que un diseñador puede iterar. Aprovecha la combinación de razonamiento visual y generación de código.
- **Auditoría SEO y de marketing de páginas reales**: como muestra la prueba documentada, puede leer una página y sugerir título SEO, comentar el impacto del card, señalar el botón de compra y proponer mejoras de copy.
- **Generación de textos alternativos (alt-text) accesibles**: pasando miniaturas de producto, el modelo produce descripciones breves y utilizables, tal como se documenta en la auditoría del autor.
- **Generación de dashboards y visualizaciones a partir de referencias**: útil para un equipo de análisis que quiere replicar un panel visto en un demo.
- **Desarrollo offline y privado en Mac**: la combinación de MLX, bf16 y ejecución local con mlx-vlm permite trabajar con datos sensibles sin claves API ni telemetría. El autor promueve el uso dentro de Claude Code Local.
- **Pipelines de evaluación de diseño**: comparar una captura de diseño con el código generado para medir adherencia visual y de reglas, en línea con el benchmark del paper de AesCode.

## Benchmarks y rendimiento
Los únicos datos de benchmarks publicados son los del modelo original AesCode-32B en el paper de sus autores, sobre 300 muestras de infográficos puntuadas en seguimiento de reglas y calidad visual. No hay leaderboard público independiente.

| Modelo (con imagen de referencia) | Overall | Visual |
|---|---|---|
| AesCode-32B | 85,89 | 77,44 |
| Claude Opus 4.8 (sin referencia) | 76,78 | no disponible |
| GPT-5.5 (sin referencia) | 76,31 | no disponible |
| Qwen3-VL-32B base (con referencia) | 61,10 | no disponible |

Estos números corresponden al modelo original; la ablación se dirige solo a la dirección de rechazo y no se espera que afecte a la calidad de código o visión. No se han publicado resultados propios de este build MLX.

## Requisitos de hardware
- **VRAM estimada**: los pesos en bfloat16 rondan los 66-67 GB, por lo que la inferencia requiere en torno a 70 GB de memoria unificada o VRAM sumando overhead. La versión 8-bit reduce aproximadamente a la mitad y la 4-bit a un cuarto.
- **GPU recomendadas**: en Apple Silicon, Macs M-series con memoria unificada de alta capacidad (M-series con 64 GB o más para bf16). En GPUs NVIDIA, A100 80 GB o H100 para cuantizado bf16; GPUs de 24 GB no son viables a bf16 completo, pero sí con las variantes 4-bit/8-bit.
- **¿Cabe en GPU consumer?** En formato bf16 completo, no en RTX 4090 (24 GB). Las variantes 4-bit y 8-bit sí pueden ser viables en GPUs consumer de gama alta con cuantización adicional.
- **Opciones de despliegue**: mlx-vlm (librería oficial recomendada en la model card), mediante el comando `python -m mlx_vlm.generate`. No se documentan despliegues en vLLM, llama.cpp u Ollama para esta variante MLX concreta.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Overall, AesCode bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AesCode-32B-abliterated-MLX-bf16 | ~33,36 B | no disponible | 85,89 (heredado del original) | Apache 2.0 | Hugging Face, formato MLX |
| AesCode-32B (original Microsoft) | ~33 B | no disponible | 85,89 | Apache 2.0 | Hugging Face |
| Qwen3-VL-32B-Instruct | ~32 B | no disponible | 61,10 (con referencia) | no disponible en la información | Hugging Face |
| Claude Opus 4.8 | no disponible | no disponible | 76,78 (sin referencia) | propietaria | API propietaria |
| GPT-5.5 | no disponible | no disponible | 76,31 (sin referencia) | propietaria | API propietaria |

La ventaja principal de este build es la combinación de pesos abiertos Apache 2.0, ejecución local en Apple Silicon y ablación de la dirección de rechazo. Sus competidores propietarios ofrecen mayor accesibilidad en API pero no permiten ejecución offline ni inspección de pesos.

## Limitaciones y advertencias
- **Sesgos**: la ablación direccional elimina la dirección de rechazo, lo que puede incrementar la probabilidad de responder a peticiones dañinas o sensibles. No hay filtros de seguridad activos en el modelo.
- **Riesgo de alucinación**: como todo LLM multimodal, puede inventar elementos en la interfaz (precios, textos) que no aparecen realmente en la captura. Verificar siempre la salida frente a la imagen.
- **Idioma**: los metadatos solo declaran inglés. El rendimiento en castellano no está documentado.
- **Licencia**: Apache 2.0 permite uso comercial, pero la ablación elimina la salvaguarda de rechazo, por lo que el cumplimiento normativo (uso responsable, contenidos sensibles) recae por completo en el despliegue.
- **Formato**: MLX es específico de Apple Silicon; no se puede cargar directamente en vLLM o llama.cpp sin reconversión previa.
- **Contexto**: no se documenta la longitud de contexto máxima; el autor no la especifica en la model card, por lo que debe asumirse la del backbone Qwen3-VL-32B.
- **Evaluación independiente**: no existe leaderboard público independiente para AesCode, y las métricas citadas son las del propio autor.

## Enlaces
- Hugging Face: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-bf16
- Modelo base: https://huggingface.co/microsoft/AesCode-32B
- Backbone: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Variante 8-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-8bit
- Variante 4-bit: https://huggingface.co/divinetribe/AesCode-32B-abliterated-MLX-4bit
- Línea estándar (sin ablación): https://huggingface.co/divinetribe/AesCode-32B-MLX-bf16
- Paper AesCode: https://arxiv.org/abs/2610.18860
- Referencia de ablación (arxiv:2406.11717): https://arxiv.org/abs/2406.11717
- Repositorio del autor: https://github.com/nicedreamzapp/claude-code-local
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil del autor en GitHub: https://github.com/nicedreamzapp
