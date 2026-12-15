# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF

## Resumen

Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF es un checkpoint experimental en formato GGUF derivado de Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (Mixture of Experts) con 35.896.231.808 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (según la nomenclatura A3B). Lo publica AnyuLabs como parte de su canal rodante "Canary", un track de validación previa al lanzamiento de su post-entrenamiento en coreano sobre el modelo base.

El modelo está especializado en coreano (idioma declarado: ko) e incorpora un pipeline de RL online continuado de 1.281 pasos (20.496 trayectorias on-policy) orientado a mejorar la naturalidad del estilo coreano, la consistencia de tono formal/informal, la reducción de mezcla de caracteres no coreanos y la salida de razonamiento en coreano puro. La cuantización emplea una configuración propietaria denominada AnyuLabs-KLC (Kullback-Leibler Calibration) con dos variantes de pesos del núcleo (IQ3_S e IQ2_XS), más un módulo PLE (Per-Layer Embeddings) obligatorio de 10,73 GiB y un proyector multimodal BF16 opcional de 861 MiB.

Es relevante ahora porque muestra una tendencia creciente: post-entrenamientos idiomáticos específicos publicados como snapshots rodantes en GGUF para ejecución local con llama.cpp, con soporte declarado de visión, tool use y modo de razonamiento. No obstante, es un checkpoint de desarrollo, no una versión estable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) basada en Qwen4, con capas PLE (Per-Layer Embeddings) y proyector multimodal |
| Parametros totales | 35.896.231.808 |
| Parametros activos | aproximadamente 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | KLC-Ultra IQ3_S (17,18 GiB) y KLC-Ultra IQ2_XS (13,24 GiB); PLE en IQ4_NL (10,73 GiB); proyector multimodal en BF16 (861 MiB) |
| Idiomas soportados | coreano (ko) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con carpeta MLX-3bit separada para Apple Silicon |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE de 35,9 mil millones de parámetros totales con aproximadamente 3 mil millones activos por token. AnyuLabs añade un post-entrenamiento en coreano mediante RL online continuado dentro de su pipeline interno AnyuSDK: 1.281 pasos acumulados y 20.496 trayectorias on-policy. El checkpoint corresponde al snapshot `canary-20261214`, gestionado por fecha en lugar de versión semántica.

La cuantización utiliza KLC (Kullback-Leibler Calibration), que preserva la precisión de las rutas de inferencia críticas reduciendo el uso de memoria. La arquitectura requiere además un módulo PLE separado de 10,73 GiB (obligatorio) y, para entrada de imagen, un proyector multimodal BF16 de 861 MiB. El entrenamiento no documenta número de tokens del corpus base ni detalles de composición del dataset; solo se reportan métricas internas del bucle de RL.

## Capacidades

- Generación de texto en coreano con estilo conversacional, incluyendo consistencia de tono formal (존댓말) e informal (반말).
- Razonamiento en modo Thinking-ON con salida de cadena de pensamiento en coreano puro (etiquetas think).
- Generación de código y verificación de tests unitarios en Python (validado en llama-server).
- Soporte de tool calling / function calling (etiqueta `tool-use`).
- Capacidades de visión mediante el proyector multimodal BF16 (pipeline `image-text-to-text`).
- Mantenimiento de estado y memoria en conversaciones multi-turno (validado con retención de importes y atributos).
- Cumplimiento de criterios objetivos de seguridad (100 % de rechazo en 4 criterios obligatorios según la model card).
- Capacidad multilingüe limitada: el idioma declarado es únicamente coreano; el entrenamiento busca reducir la mezcla de caracteres no coreanos.

## Casos de uso

- Atención al cliente en coreano: el modelo gestiona conversaciones multi-turno con retención de estado (importes, atributos) y consistencia de tono formal/informal, adecuado para soporte automatizado en coreano.
- Asistentes de código en coreano: genera y verifica tests unitarios en Python con tool calling, integrable en pipelines de CI/CD para proyectos con documentación y comentarios en coreano.
- Procesamiento de documentos con imagen: gracias al proyector multimodal BF16, puede extraer texto e interpretar capturas o escaneos en coreano (pipeline image-text-to-text).
- Razonamiento técnico en coreano: el modo Thinking-ON con razonamiento en coreano puro sirve para explicaciones técnicas y matemáticas sin mezcla de inglés.
- Generación creativa y narrativa en coreano: escritura de relatos y textos largos con control de tono, aunque con limitaciones conocidas en espaciado y caracteres latinos ocasionales.
- Sistemas de agentes con múltiples pasos: el soporte de tool use y reasoning permite orquestar tareas encadenadas en entornos coreanohablantes.
- Evaluación de post-entrenamientos idiomáticos: como snapshot rodante, es útil para investigadores que comparan checkpoints y miden deriva de calidad entre versiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo reporta métricas internas del bucle de RL, medidas con verificadores automáticos deterministas por ventanas de 100 pasos:

| Metrica interna | Step 1-100 | Step 551-650 | Step 1.182-1.281 |
|---|---:|---:|---:|
| Indice de mezcla de caracteres no coreanos | 107,0 (base) | 63,8 (-40,3 %) | 11,6 (-89,2 %) |
| Tasa de aprobacion en codigo, matematicas y formato | 90,5 % | 89,2 % | 96,3 % (+5,8 pp) |
| Retencion de estado y memoria multi-turno | 56,8 % | 66,8 % (+10,0 pp) | 70,5 % (+13,7 pp) |
| Consistencia de tono coreano y pensamiento en coreano puro | 86,8 % | 97,1 % (+10,3 pp) | 97,1 % (+10,3 pp) |
| Cumplimiento de criterios objetivos de seguridad | 99,1 % | 100,0 % | 100,0 % |

## Requisitos de hardware

- VRAM estimada: 17,18 GiB (núcleo IQ3_S) o 13,24 GiB (núcleo IQ2_XS), más 10,73 GiB del módulo PLE obligatorio; el proyector multimodal añade 861 MiB.
- Configuración recomendada en GPU independiente: núcleo IQ3_S en VRAM con 24 GB o más y PLE descargado a CPU con `-ot per_layer_token_embd.weight=CPU`, más 24 GB o más de RAM del sistema.
- Configuración de gama media: núcleo IQ2_XS para GPUs de 16-24 GB, también con 24 GB o más de RAM.
- Memoria unificada (Apple Silicon u similar): 32 GB o más en total; 36 GB o más recomendado con IQ3_S como estándar validado.
- GPU recomendadas: no se especifican modelos concretos; los requisitos de VRAM apuntan a GPUs de 24 GB o más (por ejemplo, RTX 3090, RTX 4090, A5000) para IQ3_S y de 16-24 GB para IQ2_XS.
- Opciones de despliegue: llama.cpp con soporte de la opción externa `--ple` (obligatoria); se indica que versiones antiguas de Ollama y LM Studio sin carga de PLE externo no pueden ejecutar el GGUF del núcleo en solitario. Existe además una build MLX-3bit para Apple Silicon.
- Latencia y throughput: no disponibles.
- Ajustes de muestreo recomendados: Thinking-OFF con temperature 0,7, top_p 0,80, top_k 20, presence_penalty 0,0; Thinking-ON con temperature 1,0, top_p 0,95, top_k 20, presence_penalty 0,0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF | 35,9 B totales / ~3 B activos | no disponible | Post-entrenamiento en coreano, GGUF, snapshot rodante | apache-2.0 | Hugging Face (GGUF y MLX-3bit) |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 | 35,9 B totales / ~3 B activos | no disponible | Version mainline estable en BF16 | apache-2.0 | Hugging Face |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF | 35,9 B totales / ~3 B activos | no disponible | Version mainline estable en GGUF | apache-2.0 | Hugging Face |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF | 35,9 B totales / ~3 B activos | no disponible | Variante canary en japones | apache-2.0 | Hugging Face |

La comparativa con modelos de otros autores queda como "no disponible": no se han facilitado datos de benchmarks ni de especificaciones de alternativas externas.

## Limitaciones y advertencias

- Es un checkpoint experimental de un canal rodante: la calidad puede variar o degradarse respecto al snapshot anterior; para uso estable se recomienda la versión mainline (Edition1.0 en BF16 o GGUF).
- Riesgo de alucinación y de código defectuoso o vulnerable: la propia model card declina toda responsabilidad sobre salidas incorrectas.
- Limitaciones de idioma: el idioma declarado es solo coreano; aunque se reduce la mezcla de caracteres no coreanos, aún aparecen ocasionalmente caracteres latinos con acento y espaciados anómalos en textos creativos o contextos especiales.
- En algunas consultas matemáticas o técnicas persiste un sesgo hacia formato estructurado con encabezados Markdown.
- La build MLX-2bit-24GB para Apple Silicon fue retenida por no superar los tests de código y de repetición en textos largos.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la model card desaconseja explícitamente el uso en producción, en ámbitos médicos, legales, financieros o de seguridad crítica, y en sistemas autónomos sin supervisión humana.
- Requiere una versión reciente de llama.cpp con soporte de `--ple`; herramientas sin esa opción no pueden cargar el GGUF del núcleo.
- El ajuste de presence_penalty debe ser 0,0; aplicar el valor 1,5 recomendado para el modelo base degrada la generación.
- No se han publicado datos de longitud de contexto, latencia ni throughput.

## Enlaces

- Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Mainline BF16: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0
- Mainline GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-GGUF
- Canary-JA-GGUF: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-GGUF
- Canary-KO-MLX-3bit: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Discusiones del repositorio: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF/discussions
