# fexg/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen
`fexg/Qwen4-35B-A3B-abliterated-UD-GGUF` es una cuantización GGUF en formato dynamic (UD) de una variante "abliterated" (con menos rechazos) del modelo Qwen4-35B-A3B, un modelo multimodal de tipo Mixture of Experts (MoE) con unos 35B de parámetros totales y 3B activos por token. Lo publica el usuario `fexg` en Hugging Face sobre el modelo base cuantizado de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`), y declara licencia Apache 2.0.

El modelo resuelve un caso concreto: disponer de una versión con menor tendencia a rechazar peticiones ("lower-refusal"), pensada para red-teaming, evaluación de sesgos y pipelines que necesitan salida sin filtros añadidos, manteniendo la mayor parte de las capacidades del modelo original. La modificación se realizó mediante "tensor transplant", es decir, una alteración quirúrgica de un subconjunto de pesos (típicamente los tensores de dirección de rechazo detectados por el método abliteration), en lugar de un reentrenamiento completo.

Su relevancia práctica es que se ofrece en GGUF con 12 niveles de cuantización cuyos tamaños coinciden exactamente con los tiers de Unsloth, de modo que se puede desplegar con llama.cpp/Ollama en hardware local limitado, aprovechando que sólo se activan 3B de parámetros por token durante la inferencia. El repositorio pesa 338,8 GB en total (suma de todos los niveles), y el pipeline declarado es `image-text-to-text`, lo que indica soporte de entrada de imagen y texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts); detalles de capas y atención: no disponible |
| Parametros totales | 35B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según el nombre del modelo) |
| Longitud de contexto | no disponible (etiqueta `long-context`, sin cifra publicada); el modelo base `unsloth/Qwen4-35B-A3B-GGUF` referenciado tampoco aporta longitud concreta en la información disponible |
| Tipos de cuantizacion | 12 tiers UD-GGUF (dynamic, estilo Unsloth); el autor recomienda empezar por UD-Q4_K_M; resto de niveles no especificados |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un modelo Qwen4 de tipo Mixture of Experts con 35B de parámetros totales y 3B activos por token, y con capacidad multimodal declarada en el pipeline (`image-text-to-text`). No se publican en la información disponible el número de capas, el número de expertos, la función de atención ni la longitud de contexto nominal.

El proceso de entrenamiento no está documentado para esta variante: el modelo base procede de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF`) como cuantización del Qwen4-35B-A3B original. La "abliteration" se realizó mediante modificación precisa de un subconjunto de pesos ("tensor transplant"), preservando el resto del modelo. Se etiqueta como entrenamiento de modelos de razonamiento (`reasoning`) en el modelo base, pero las rutas de entrenamiento concretas (preentrenamiento, SFT, RL/DPO) no están disponibles. El autor menciona explícitamente que los tamaños de fichero son idénticos a los tiers de Unsloth coincidentes.

## Capacidades
- Generación de texto y razonamiento de cadena larga con etiquetas think (según el tag `reasoning`).
- Capacidad multimodal de entrada de imagen y texto (`image-text-to-text`).
- Generación de código y matemáticas: no se especifica explícitamente en la ficha; se asume herencia del modelo base, sin datos verificables.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Multilingüe limitado a inglés (en) y chino (zh).
- Modo "uncensored"/abliterated: menor tendencia a rechazar peticiones, orientado a red-teaming.
- Contexto largo: etiqueta `long-context` sin cifra publicada.
- Inferencia compatible con llama.cpp/Ollama a través de GGUF.

## Casos de uso
- Red-teaming y evaluación de seguridad: se usa la variante abliterated para probar respuestas del modelo en dominios sensibles sin los rechazos estándar, comparando la degradación de capacidad frente al modelo base.
- Investigación de alineación y sesgos: al disponer de una versión sin filtros, permite estudiar qué tipos de contenido aparecen y cómo se comportan las capas de moderación frente al modelo original.
- Documentación técnica y generación de contenido sin filtros editoriales: útil en pipelines internos donde se necesita respuesta directa sin plantillas de rechazo, con contexto en inglés y chino.
- Asistente multimodal local: al aceptar imagen y texto y empaquetarse en GGUF, se puede desplegar en un equipo personal para tareas de descripción de imágenes, lectura de capturas o resumen de documentos visuales, sin depender de la nube.
- I+D sobre modelos MoE y cuantización: permite reproducir experimentos de "tensor transplant" con 35B totales y 3B activos, comparando degradación entre 12 tiers de cuantización.
- Análisis conversacional interno en entornos controlados: al tener contexto largo (aunque no cuantificado) y soporte de inglés/chino, se puede usar para análisis de grandes volúmenes de texto interno, siempre en entornos aislados por la ausencia de filtros.
- Evaluación comparativa de cuantizaciones: los 12 niveles permiten medir el impacto de la cuantización en tareas de razonamiento y generación multimodal en un modelo abliterated.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- No se dispone de cifras oficiales de VRAM. Orientación no verificada, estimada a partir del modelo de 35B totales y 3B activos, y teniendo en cuenta que los tamaños de fichero son los de los tiers UD-GGUF de Unsloth: un Q4_K_M de 35B suele rondar los 20-22 GB, por lo que requiere unas 24 GB de VRAM para inferencia en GPU, mientras que niveles Q2/Q3 pueden caber en GPU consumer de 12-16 GB.
- GPU recomendadas: para niveles altos (Q5, Q6, Q8) y contextos largos se necesitan A100 40/80 GB, H100 80 GB o GPUs de 48 GB; para Q4_K_M, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) es la opción típica; niveles inferiores pueden caber en RTX 4080/4070 Ti (12-16 GB).
- Despliegue en GPU consumer: sí, con cuantizaciones ≤Q4 en GPU de 24 GB; en 12-16 GB es posible con Q2/Q3, con matriz de calidad a verificar.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otras herramientas compatibles con GGUF. No se mencionan vLLM ni TGI como soportados (no disponible).
- Latencia y throughput: no disponibles. Al ser MoE con 3B activos, se espera un throughput superior a un dense de 35B, pero no hay mediciones publicadas.
- Tamaño del repo: 338,8 GB en total (suma de los 12 tiers y los ficheros auxiliares).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `fexg/Qwen4-35B-A3B-abliterated-UD-GGUF` | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 | GGUF (12 tiers UD) | Variante abliterated, multimodal, en/zh |
| `unsloth/Qwen4-35B-A3B-GGUF` (modelo base) | 35B / 3B activos | no disponible | Apache 2.0 | GGUF (dynamic) | Fuente de las cuantizaciones; sin abliteración |
| `SC117/Qwen4-35B-A3B-abliterated-UD-GGUF` | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | Otra variante abliterated del mismo modelo, publicada por SC117 (referenciada en la model card) |
| `SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF` | 35B / 3B activos | no disponible | Apache 2.0 | GGUF (GSQ-RCO) | Variante abliterated con cuantización GSQ, referenciada por el autor |
| `SC117/Qwen4-35B-A3B-abliterated-Strata` y `-Basalt` | 35B / 3B activos | no disponible | Apache 2.0 | GGUF | Otras variantes abliterated del mismo modelo según la model card |

## Limitaciones y advertencias
- La abliteración reduce rechazos de forma deliberada: el modelo puede producir contenido dañino, ofensivo o ilegal, por lo que su uso debe restringirse a entornos controlados, investigación de seguridad y red-teaming; no es adecuado para atención al público ni para producción sin filtros externos.
- El modelo está etiquetado como `uncensored`; la licencia Apache 2.0 cubre el software, pero la responsabilidad legal sobre las salidas recae en el usuario, especialmente en la Unión Europea por el AI Act (según el caso).
- Riesgo de alucinación no evaluado: no hay benchmarks publicados; la cuantización y la modificación de pesos pueden degradar capacidades de razonamiento y generación de código en relación con el modelo base.
- Idiomas limitados: sólo en y zh; el español no está soportado oficialmente y puede degradarse.
- Contexto no documentado: aunque existe la etiqueta `long-context`, no se publica la longitud nominal ni se garantiza que la abliteración preserve la ventana de contexto original.
- Modificación de pesos no verificada independientemente: el autor no reporta métricas de degradación ni comparativas frente al modelo base.
- El repositorio agrupa 12 tiers; descargar el total (338,8 GB) es considerable. Elegir el tier adecuado según memoria disponible y validar calidad antes de usar en producción.
- No hay documentación de tool calling ni de despliegue en vLLM/TGI; no asumir disponibilidad de esas capacidades.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fexg/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Variantes abliterated del mismo modelo referenciadas en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF (EN/中文 README, `TECHNICAL.md`, `SHA256SUMS.txt`)
- Variantes adicionales en la model card: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF , https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata , https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt , https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Repositorio de llama.cpp (soporte GGUF): https://github.com/ggml-org/llama.cpp
- Ollama (soporte GGUF): https://ollama.com
- Herramienta de cuantización UD-GGUF de Unsloth: https://huggingface.co/unsloth (no disponible URL directa concreta en la información buscada)
- No se encontraron papers, blogs de lanzamiento ni demos adicionales en la información disponible.
