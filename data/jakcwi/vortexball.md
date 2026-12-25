# JakCwi/vortexball

## Resumen

VortexBall es una arquitectura experimental de modelo de lenguaje profundo propuesta por JakCwi que elimina por completo las multiplicaciones de matrices (0-GEMM). En lugar de self-attention, capas feed-forward densas y proyecciones de vocabulario, el modelo utiliza rotaciones continuas de cuaterniones sobre esferas 3D (S³), tablas de búsqueda geométricas de coste O(1) y una memoria documental lineal O(T). La arquitectura comprende 36 capas con dimensión oculta d = 576 y un vocabulario V = 50.000 tokens.

El proyecto se encuentra cerrado en su forma original desde diciembre de 2026, según indica el propio autor en la model card. Los resultados medidos de la etapa GPU y los motivos del cierre se documentan en una nota de cierre, y el desarrollo continúa en una arquitectura sucesora denominada Prismformer. El repositorio de Hugging Face no contiene pesos ni checkpoints publicados: el tamaño del repo es de 0,0 GB y la hoja de ruta marca como pendientes los resultados empíricos y los checkpoints del modelo.

Su relevancia es fundamentalmente investigadora: explora una alternativa radical a la computación densa en transformers mediante geometría de cuaterniones y triangulación de símplices, con invariantes verificados (0 llamadas GEMM, preservación de norma unitaria, causalidad estricta). No obstante, al no existir pesos entrenados publicados, no es un modelo utilizable en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer geométrico sin matrices (0-GEMM): flujo residual de cuaterniones sobre (S³)¹⁴⁴, memoria de símplices con compuerta y cabeza de salida sectorial en tres niveles |
| Parametros totales | No disponible (no se publican pesos; el modelo de referencia EUGEN 160M tiene 164,49 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (memoria documental de coste O(T) en longitud de secuencia) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay checkpoints publicados) |

## Arquitectura y entrenamiento

VortexBall sustituye las proyecciones lineales densas y los flujos residuales euclídeos por una formulación geométrica sin matrices construida sobre tres componentes. Primero, un flujo residual Vortex sobre (S³)¹⁴⁴ que factoriza el estado oculto en 144 esferas unitarias 3D, aprovechando la estructura de grupo de Lie de los cuaterniones unitarios (Sp(1) ≅ SU(2)) para parametrizar isometrías SO(4) con norma espectral unitaria exacta y sin matrices de pesos; el intercambio entre bloques se realiza mediante desplazamientos cíclicos fijos que forman un grafo de Cayley dirigido sobre ℤ₁₄₄, y el contexto causal entre posiciones se propaga mediante una cuarta dirección cuaterniónica que lee y escribe una memoria documental Hebbian–Delta sobre símplices de Kuhn a coste O(T). Segundo, una Gated Simplex Memory (GSM) en 𝔹⁴ que reemplaza los bloques feed-forward densos por tablas de búsqueda continuo-dispersas indexadas sobre un atlas de ocho cartas cúbicas de S³ mediante triangulación de símplices de Freudenthal–Kuhn (lectura O(1), 4 vértices por bloque, pesos baricéntricos Lipschitz-continuos), con una compuerta direccional de banda y contracción radial suave sobre la bola unitaria abierta 𝔹⁴. Tercero, una cabeza de salida sectorial en tres niveles sin matrices que factoriza exactamente la probabilidad jerárquica (sector → subgrupo → token) sobre V = 50.000 tokens.

El entrenamiento se plantea en comparación directa contra un modelo denso de referencia de 36 capas, EUGEN 160M (164,49 M de parámetros, SwiGLU + MuonH de norma fija), sobre el mismo corpus y el mismo tokenizador BPE de 50k, empezando por una puerta Chinchilla 1× (aproximadamente 3,3B tokens) con cuatro marcadores formales de éxito (M1–M4): eficiencia computacional, calidad predictiva iso-dato, tiempo real hasta la calidad (TTQ) y salud mecanística sectorial. Los resultados empíricos están pendientes de publicación. El autor indica que las constantes de inicialización, los calendarios de estabilización, los tamaños de rejilla y tabla, los hiperparámetros de entrenamiento y los detalles de implementación se omiten en el informe inicial y se publicarán con los resultados a escala completa.

## Capacidades

- Generación de texto y modelado de lenguaje autoregresivo (diseño previsto; sin pesos publicados no es verificable).
- Memoria documental causal de coste lineal O(T) en la longitud de secuencia.
- Causalidad estricta e aislamiento entre documentos verificados en la implementación del cuerpo de 36 capas (diferencia exacta 0 antes de las posiciones perturbadas y entre fronteras de documento).
- Preservación de la variedad verificada: desviación máxima de norma unitaria de 1,8 × 10⁻⁷ en las 36 capas y 144 bloques (float32 y bf16).
- Pesos de símplice de Kuhn con error de partición de la unidad ≤ 6,0 × 10⁻⁸ en float32 y 0 en float64, con pesos estrictamente no negativos.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en arquitecturas sin matrices: el modelo sirve como banco de pruebas para estudiar si las rotaciones de cuaterniones y las tablas geométricas pueden sustituir a las proyecciones densas en transformers, gracias a sus invariantes verificados (0 GEMM, preservación de norma).
- Estudio de eficiencia computacional: la ausencia total de llamadas GEMM en forward y backward permite analizar cuellos de botella alternativos (búsqueda en tablas, interpolación de símplices) frente a modelos densos de tamaño comparable como EUGEN 160M.
- Modelado de documentos largos: la memoria documental de coste O(T) con aislamiento estricto entre documentos es adecuada para experimentos de comprensión de documentos extensos sin fuga de contexto entre ellos.
- Reproducción de protocolos de evaluación iso-dato: el protocolo comparativo con puerta Chinchilla 1× y marcadores M1–M4 permite replicar comparaciones controladas entre arquitecturas geométricas y densas sobre el mismo corpus y tokenizador.
- Docencia y divulgación sobre geometría diferencial aplicada a deep learning: la formulación sobre esferas S³, símplices de Freudenthal–Kuhn y grupos de Lie ofrece material concreto para explicar alternativas a la atención clásica.
- Base para la arquitectura sucesora Prismformer: los hallazgos e invariantes de VortexBall documentados en el informe técnico sirven como punto de partida para el desarrollo continuado en Prismformer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La hoja de ruta del proyecto marca los resultados empíricos (puerta Chinchilla 1× y benchmarks de horizonte largo frente a EUGEN 160M) como pendientes, y el proyecto está cerrado en su forma original.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados; el tamaño del repo es de 0,0 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible; no existen checkpoints ni formatos de pesos publicados.
- Latencia y throughput estimados: no disponible. El autor menciona una nota de cierre con los resultados medidos de la etapa GPU, pero no se proporcionan cifras en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VortexBall | No disponible (36 capas, d = 576, V = 50.000) | No disponible (memoria O(T)) | 0-GEMM geométrica con cuaterniones y símplices | Apache 2.0 | Sin pesos publicados; proyecto cerrado |
| EUGEN 160M | 164,49 M | No disponible | Densa (SwiGLU + MuonH de norma fija), 36 capas | No disponible | Modelo de referencia del mismo autor; informe de entrenamiento enlazado |
| Prismformer | No disponible | No disponible | Arquitectura sucesora (detalles no disponibles) | No disponible | Desarrollo en curso; DOI y web enlazados |

## Limitaciones y advertencias

- El proyecto está cerrado en su forma original desde diciembre de 2026; no habrá más desarrollo de la arquitectura VortexBall tal como se describe.
- No existen pesos entrenados ni checkpoints publicados: el modelo no puede ejecutarse ni evaluarse en la práctica.
- Los resultados empíricos frente a EUGEN 160M están pendientes; no hay evidencia publicada de calidad predictiva, eficiencia real ni tiempo hasta la calidad.
- El autor omite deliberadamente constantes de inicialización, calendarios de estabilización, tamaños de rejilla y tabla, hiperparámetros e detalles de implementación, lo que impide una reproducción completa.
- Sesgos conocidos: no disponible (no hay evaluación sobre datos reales publicada).
- Riesgo de alucinación: no evaluado.
- Limitaciones de contexto o idioma: no disponible; no se especifican idiomas soportados.
- La licencia Apache 2.0 permite uso comercial, pero al no haber pesos publicados esta restricción es teórica.
- Para producción, la advertencia principal es que se trata de una prueba de concepto de investigación sin artefactos desplegables; cualquier uso práctico requeriría esperar a Prismformer o a la publicación de resultados y checkpoints.

## Enlaces

- Hugging Face: https://huggingface.co/JakCwi/vortexball
- Informe técnico (proof of concept): VortexBall_Proof-of-Concept_Paper.pdf (referenciado en la model card)
- Nota de cierre tras la etapa GPU: VortexBall_After_the_GPU_Stage.pdf (referenciado en la model card)
- Informe de entrenamiento del modelo de referencia EUGEN 160M: https://huggingface.co/datasets/JakCwi/K-CONF/blob/main/eugen_160m/EUGEN_160M_Training_Report.pdf
- Prismformer (arquitectura sucesora), DOI: https://doi.org/10.5281/zenodo.25569225
- Prismformer, web: https://prismformer.com
