# ahmed22xa/Muse-Glimmer-30B-Uncensored-Heretic-GGUF

## Resumen

Muse-Glimmer-30B-Uncensored-Heretic-GGUF es una colección de cuantizaciones ligeras (Q3_K_M, IQ3_XXS e IQ2_M) del modelo Muse-Glimmer-30B en su variante "uncensored", publicada por el usuario ahmed22xa en Hugging Face. El modelo base es Muse-Glimmer-30B, desarrollado por Meta Superintelligence Labs, un transformer causal denso multimodal de unos 27,9 mil millones de parámetros con un codificador de visión ViT-G/14. La variante "Heretic" ha pasado por un proceso de abliteración realizado con la herramienta Heretic de p-e-w, que reduce sustancialmente su alineación de seguridad para eliminar rechazos.

La relevancia de este repositorio es doble: por un lado, permite ejecutar un modelo de ~28B con comprensión de imágenes en GPUs de consumo de 12 a 16 GB de VRAM gracias a cuantizaciones agresivas con matriz de importancia (imatrix); por otro, incluye un proyector de visión mmproj-Q4_K_M que no existía previamente, habilitando la comprensión de imágenes incluso con las cuantizaciones de 2 y 3 bits. El modelo ofrece una ventana de contexto de 131.072 tokens, un patrón de atención híbrido con ventana deslizante muy eficiente en caché KV, y soporte de razonamiento ajustable y tool calling mediante la plantilla de chat ATEM. Está dirigido a investigación, experimentación y red-teaming, no a despliegue en producción orientado a usuarios finales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso + codificador de visión (perception encoder), arquitectura `muse-glimmer` |
| Parametros totales | 27.854.794.240 (~27,9B en el LLM) + ~1,8B en el codificador de visión ViT-G/14 (mmproj) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q3_K_M (12,74 GiB), IQ3_XXS con imatrix (10,38 GiB), IQ2_M con imatrix (9,17 GiB); proyector de visión: mmproj-Q4_K_M (1,20 GiB), mmproj-Q8_0 (1,91 GiB) y mmproj-BF16 (3,58 GiB) en el repo upstream |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (requantizados con llama.cpp b12421 a partir de pesos UD-Q6_K_XL) |

## Arquitectura y entrenamiento

La arquitectura `muse-glimmer` es un transformer causal denso de 52 capas con dimensión oculta de 6656 y FFN de 19968 con activación SwiGLU. La atención usa 32 cabezas de consulta y solo 2 cabezas de clave-valor (GQA 16:1) con dimensión de cabeza de 128 y atención con mecanismo gated. El patrón de atención alterna bloques de tres capas locales y una global ([local, local, local, global]) con ventana deslizante de 2048 tokens en 39 de las 52 capas, dejando 13 capas de atención global. Esta configuración hace que la caché KV ocupe solo unos 13 KiB por token más un pequeño buffer fijo de SWA, lo que hace el contexto largo muy barato en memoria. El vocabulario tiene 202.048 tokens. La parte multimodal se resuelve con un proyector de visión (mmproj) basado en un encoder ViT-G/14 de ~1,8B de parámetros.

Sobre los datos de entrenamiento del modelo base no hay información publicada en este repositorio (no disponible). Lo que sí está documentado es el proceso de cuantización: los pesos se requantizaron localmente con llama.cpp b12421 desde los GGUF UD-Q6_K_XL upstream (la fuente de mayor calidad disponible), y la matriz de importancia para los tipos IQ se calculó con el archivo Q4_K_M upstream usando 100 fragmentos de 512 tokens de texto de calibración del dataset tatsu-lab/alpaca, con una perplejidad de referencia de aproximadamente 4,42. Es importante señalar que se trata de requantizaciones (de un GGUF ya cuantizado), no de cuantizaciones de un paso desde BF16; para cuantizaciones imatrix de un solo paso desde los pesos originales existe el repo de mradermacher. La variante Heretic fue generada con la herramienta Heretic, que automatiza la abliteración (reducción de la alineación de seguridad).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat AEMT integrada que gestiona canales de razonamiento y tool calling.
- Comprensión de imágenes (image-text-to-text) gracias al proyector de visión mmproj, incluso en las cuantizaciones pequeñas.
- Razonamiento con intensidad ajustable mediante el system prompt: `Reasoning strength: low|medium|high|xhigh`.
- Tool calling / function calling soportado nativamente por la plantilla de chat ATEM.
- Contexto muy largo (hasta 131.072 tokens) con coste de caché KV reducido (~13 KiB por token) gracias a GQA 16:1 y atención con ventana deslizante.
- Modelo "uncensored" por abliteración: responde sin los rechazos típicos de los modelos alineados, lo que lo hace adecuado para investigación de seguridad y red-teaming.
- Compatibilidad con frontends tipo LM Studio y llama.cpp, con detección automática del archivo mmproj.

## Casos de uso

- Investigación en alineación y seguridad: al estar abliterado, permite estudiar el comportamiento de un modelo de 28B sin filtros de seguridad, generar datasets de red-teaming o analizar fallos de alineación.
- Experimentación con cuantizaciones extremas: las variantes IQ3_XXS e IQ2_M con imatrix son candidatos ideales para medir la degradación de calidad en requantizaciones de 2 y 3 bits sobre un modelo de ~28B.
- Análisis local de documentos e imágenes en GPU de consumo: con Q3_K_M + mmproj-Q4_K_M (~13,9 GiB) se puede hacer preguntas sobre imágenes y documentos en una RTX 4090 de 16 GB con contexto largo.
- Prototipado de agentes con tool calling: la plantilla ATEM soporta function calling y razonamiento multi-paso ajustable, útil para probar pipelines de agentes localmente antes de escalar.
- Procesamiento de contextos largos con presupuesto de VRAM limitado: la caché KV de ~13 KiB por token permite usar decenas de miles de tokens de contexto incluso en GPUs de 12 GB con las cuantizaciones más ligeras.
- Evaluación comparativa de calidad de visión: disponer de tres proyectores de visión (Q4_K_M, Q8_0 y BF16) permite comparar el impacto de la cuantización del encoder visual sobre las respuestas del modelo.
- Desarrollo y depuración con llama.cpp: los comandos de ejemplo y la compatibilidad con CUDA facilitan integrarlo en scripts de prueba y benchmarks personales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento cuantitativo mencionado es la perplejidad del texto de calibración usado para la imatrix (~4,42) y las expectativas cualitativas de calidad: Q3_K_M ≈ sólido; IQ3_XXS ≈ utilizable con cierta degradación; IQ2_M ≈ experimental con pérdida de calidad notable en tareas complejas. Todas las variantes fueron probadas de forma básica (smoke test) con llama.cpp en CUDA sobre una RTX 3090 y producen salida coherente.

## Requisitos de hardware

- 16 GB de VRAM: Q3_K_M + mmproj-Q4_K_M (~13,9 GiB en total) con visión y contexto largo (32k+); o Q3_K_M + mmproj-Q8_0 upstream (~14,7 GiB) para la mejor calidad de visión.
- 12 GB de VRAM: IQ2_M + mmproj-Q4_K_M (~10,4 GiB) con visión y contexto moderado; o IQ3_XXS solo texto (~10,4 GiB) con mejor calidad de texto pero sin visión.
- Cabe en GPUs de consumo de 12–16 GB (por ejemplo RTX 3090/4090 de 16 GB o tarjetas de 12 GB como RTX 3060/4070); probado en RTX 3090.
- Despliegue: llama.cpp (herramienta principal, build b12421 o superior), LM Studio y frontends compatibles con GGUF multimodal que auto-adjunten el archivo mmproj. no disponible información sobre vLLM, TGI u Ollama.
- Configuración de muestreo sugerida: temperature 1.0, top_k 64, top_p 0.95; contexto hasta 131.072 según VRAM disponible; offload completo a GPU (`-ngl 99`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-30B-Uncensored-Heretic-GGUF (este repo) | ~27,9B + 1,8B visión | 131.072 | Sí (mmproj) | Apache 2.0 | Requants Q3/IQ3/IQ2, abliterado, KV cache muy ligera |
| OS-Software/Muse-Glimmer-30B-Uncensored-Heretic-GGUF | ~27,9B + 1,8B visión | 131.072 | Sí (mmproj hasta BF16) | Apache 2.0 | Cuants UD de mayor calidad (UD-Q6_K_XL), requiere más VRAM |
| mradermacher/Muse-Glimmer-30B-Uncensored-Heretic-i1-GGUF | ~27,9B | 131.072 | No (sin mmproj; el de este repo es compatible) | Apache 2.0 | Cuants imatrix de un paso desde pesos originales |
| meta-models/Muse-Glimmer-30B | ~27,9B + 1,8B visión | 131.072 | Sí | Apache 2.0 | Modelo base original de Meta Superintelligence Labs, alineado |

## Limitaciones y advertencias

- Abliteración severa: el modelo ha perdido gran parte de su alineación de seguridad y tiene más probabilidad de generar contenido dañino, inexacto, sesgado u ofensivo. Está pensado solo para investigación y experimentación (seguridad, alineación, red-teaming).
- No apto para producción orientada a usuarios finales: los autores desaconsejan explícitamente desplegarlo en servicios públicos o de cara al usuario.
- Riesgo de alucinación elevado: todas las salidas deben tratarse como no fiables y verificarse de forma independiente.
- Degradación por cuantización: IQ2_M es experimental con pérdida de calidad notable en tareas complejas; IQ3_XXS muestra cierta degradación; además, al ser requantizaciones (no cuants de un paso desde BF16), la calidad es inferior a la de los GGUF UD upstream.
- Idiomas soportados: no disponible, por lo que el rendimiento en castellano no está documentado.
- La abliteración puede degradar capacidades generales además de eliminar rechazos (efecto habitual de estos procesos, aunque no hay datos cuantitativos en este repo).
- El uso del modelo es bajo la responsabilidad exclusiva del usuario, que debe cumplir la legislación y normativa aplicable; se ofrece sin garantía de ningún tipo.
- Datos de entrenamiento, evaluaciones formales y composición del dataset del modelo base: no disponibles en este repositorio.

## Enlaces

- Repositorio principal: https://huggingface.co/ahmed22xa/Muse-Glimmer-30B-Uncensored-Heretic-GGUF
- GGUF upstream (cuants UD y mmproj de mayor calidad): https://huggingface.co/OS-Software/Muse-Glimmer-30B-Uncensored-Heretic-GGUF
- Modelo abliterado original: https://huggingface.co/OS-Software/Muse-Glimmer-30B-Uncensored-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Cuants imatrix de un paso (alternativa): https://huggingface.co/mradermacher/Muse-Glimmer-30B-Uncensored-Heretic-i1-GGUF
- Dataset de calibración imatrix: https://huggingface.co/datasets/tatsu-lab/alpaca
- Herramienta Heretic (abliteración): https://heretic-project.org y https://github.com/p-e-w
