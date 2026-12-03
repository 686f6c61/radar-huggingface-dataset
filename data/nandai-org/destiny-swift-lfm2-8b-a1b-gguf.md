# nandai-org/Destiny-Swift-LFM2-8B-A1B-GGUF

## Resumen
Destiny Swift LFM2-8B-A1B es una distribución en formato GGUF del modelo base LiquidAI/LFM2-8B-A1B, empaquetada por nandai-org (Nandai Jewels) para su uso dentro de la aplicación de escritorio Destiny en macOS con Apple Silicon. El modelo subyacente lo desarrolla Liquid AI y emplea una arquitectura híbrida con mezcla de expertos dispersa: 8.339.930.560 parámetros totales con aproximadamente 1.500 millones de parámetros activos por token, lo que permite un decodificado rápido en hardware de consumo.

El repositorio no aporta pesos nuevos ni ajuste fino: se limita a la cuantización estándar de los tensores originales en tres variantes GGUF (Q8_0, Q6_K y Q4_K_M), verificadas con SHA-256. Su relevancia práctica está en ofrecer una vía de despliegue local en Mac con memoria unificada, con soporte declarado para ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español) y licencia LFM Open License v1.0.

La ficha se centra en lo que el repositorio documenta de forma verificable; los datos de arquitectura interna, composición del dataset de entrenamiento y benchmarks del modelo base no aparecen detallados en la información proporcionada y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con mezcla de expertos dispersa (MoE), según tags y model card del autor |
| Parametros totales | 8.339.930.560 (8,3 B) |
| Parametros activos | Aproximadamente 1,5 B por token (A1B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (8,26 GiB), Q6_K (6,38 GiB), Q4_K_M (4,70 GiB) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base LFM2-8B-A1B de Liquid AI se describe en este repositorio como un transformer híbrido con mezcla de expertos dispersa: de los 8,3 B de parámetros totales solo se activan unos 1,5 B por token, lo que reduce el coste computacional del decodificado frente a un modelo denso del mismo tamaño. La model card del distribuidor no detalla la proporción exacta de capas de atención, el mecanismo de enrutamiento de expertos ni innovaciones concretas de atención; esos datos corresponden a la documentación del modelo base y no están incluidos aquí.

Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El repositorio declara explícitamente que no se han modificado los pesos neuronales subyacentes más allá del empaquetado de cuantización GGUF estándar, y que cada artefacto se verifica bit a bit mediante SHA-256 antes de su activación local.

## Capacidades
- Generación de texto conversacional multi-turno en ocho idiomas, con uso previsto como modelo local de arranque instantáneo.
- Redacción y reescritura: generación de copy, refinado de gramática y claridad, y borradores de secciones para minisites estáticos.
- Resumen y extracción de datos estructurados sobre documentos, con flujo de pregunta-respuesta sobre material propio (RAG).
- Preparación de metadatos SEO y AEO: borradores de metadatos por página, esquemas de encabezados semánticos y JSON-LD de Schema.org.
- Asistencia a investigación financiera local: resumen de comunicados macro (BCE, BoC, BoE, RBA, Fed H.10, SEC EDGAR, Treasury, CFTC, EIA).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso
- Asistente de escritorio privado en macOS: el modelo se integra en la aplicación Destiny para M1 o posterior y se ejecuta sin inicio de sesión, de modo que prompts y documentos permanecen en el equipo; encaja por su tamaño contenido y su decodificado rápido en memoria unificada.
- Resumen de documentación interna: ingestión de informes y actas para producir resúmenes y respuestas extractivas, aprovechando el soporte multilingüe para corpus en inglés, francés, alemán o español.
- Redacción y corrección de textos profesionales: generación de borradores y refinado de estilo en un estudio de escritura local, sin enviar el contenido a servicios en la nube.
- Automatización de metadatos SEO: generación de títulos, descripciones y estructuras JSON-LD para páginas web antes de su publicación, con revisión humana posterior.
- Investigación macroeconómica asistida: resumen local de comunicados de bancos centrales y organismos reguladores junto a gráficos y backtesting, con fines exclusivamente informativos y analíticos.
- Extracción de datos estructurados de documentos: conversión de texto libre en campos tabulares o JSON para pipelines internos, usando las variantes Q4_K_M en equipos de 8 GB o Q6_K en 16 GB.
- Borradores multilingües: atención a usuarios o generación de contenido en árabe, chino, japonés o coreano dentro de una misma instalación local.

## Benchmarks y rendimiento
El repositorio solo publica telemetría de decodificado en Apple M4 Pro con 24 GB de memoria unificada, empleando la variante Q8_0:

| Metrica | Valor |
|---|---|
| Throughput single-stream (c=1) | 78,62 tok/s |
| Throughput 8 streams en paralelo (c=8) | 93,37 tok/s |
| Huella del proceso GUI Destiny.app | Aproximadamente 399–421 MB |
| Pesos GGUF con MAP_SHARED | 0 B dirty |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: 8 GB para Q4_K_M (4,70 GiB de pesos), 16 GB para Q6_K (6,38 GiB) y 16–24 GB para Q8_0 (8,26 GiB).
- Hardware objetivo declarado: Apple Silicon M1 o posterior; las cifras de rendimiento se midieron en un M4 Pro con 24 GB de memoria unificada.
- GPU de consumo en Windows o Linux: el formato GGUF permite su uso con llama.cpp u Ollama, pero el repositorio no aporta cifras de rendimiento para GPU NVIDIA o AMD; no disponible.
- Cabe en GPU de consumo con 8 GB o más de VRAM en Q4_K_M, siempre que el runtime GGUF lo soporte; no hay validación publicada en esta ficha.
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; la aplicación Destiny para macOS; los endpoints del autor se marcan como compatibles con endpoints estándar.
- Latencia y throughput: 78,62 tok/s en un solo flujo y 93,37 tok/s con ocho flujos en M4 Pro de 24 GB; el resto de plataformas no está medido.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Destiny Swift LFM2-8B-A1B (este) | 8,3 B | ~1,5 B | No disponible | LFM Open License v1.0 | GGUF | Distribución para macOS; sin benchmarks estándar publicados |
| LiquidAI/LFM2-8B-A1B | 8,3 B | ~1,5 B | No disponible | LFM Open License v1.0 | Safetensors y GGUF | Modelo base original de Liquid AI |
| Alternativas de tamaño similar | No disponible | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias
- No es un modelo nuevo ni ajustado: es una cuantización del modelo base, por lo que hereda sus sesgos, su riesgo de alucinación y sus limitaciones de conocimiento.
- No se documentan evaluaciones de sesgo, seguridad ni robustez en la información disponible.
- La longitud de contexto no está especificada; conviene consultar la model card del modelo base antes de usarlo con documentos largos.
- El soporte de tool calling, agentes y razonamiento multi-paso no está confirmado; no debe asumirse en producción sin validación previa.
- La licencia LFM Open License v1.0 permite uso comercial libre de regalías por debajo de 10 millones de dólares de ingresos anuales según la model card; por encima de ese umbral deben revisarse las condiciones del texto completo de la licencia.
- El rendimiento medido corresponde únicamente a Apple M4 Pro con 24 GB; extrapolar esas cifras a otros equipos no es válido.
- La model card incluye material promocional del distribuidor y enlaces a servicios propios; no debe interpretarse como validación independiente del modelo.
- Uso financiero: el propio autor advierte de que las notas de investigación son solo informativas y analíticas, no asesoramiento financiero.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/nandai-org/Destiny-Swift-LFM2-8B-A1B-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2-8B-A1B
- Licencia: https://huggingface.co/nandai-org/Destiny-Swift-LFM2-8B-A1B-GGUF/blob/main/LICENSE
- Sitio del distribuidor: https://nandai.org
- Descarga de la aplicación para macOS: https://nandai.org/download
- Calculadora de memoria unificada para GGUF: https://nandai.org/tools/gguf-vram-calculator
- Manifiesto de modelos: https://models.nandai.org/v1/models-manifest.json
- DOI Zenodo 1: https://doi.org/10.5281/zenodo.24711716
- DOI Zenodo 2: https://doi.org/10.5281/zenodo.24711718
- DOI Zenodo 3: https://doi.org/10.5281/zenodo.24712377
- DOI Zenodo 4: https://doi.org/10.5281/zenodo.24712381
- Cuenta oficial en X: https://x.com/nandaiorg
