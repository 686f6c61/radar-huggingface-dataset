# NebuIA/nx-retriever

## Resumen

NX-Retriever es un sistema de recuperación de documentos visuales (visual document retrieval) de tipo late-interaction, desarrollado por NebuIA y publicado en Hugging Face. Está diseñado para buscar páginas dentro de expedientes escaneados en español (legales, notariales, corporativos y financieros) sin necesidad de OCR ni de un modelo visión-lenguaje en tiempo de búsqueda.

El sistema se compone de dos partes: un codificador de páginas basado en un ViT derivado de C-RADIOv4-SO400M (456 M de parámetros) que convierte cada página en una matriz de vectores de 128 dimensiones por celda de 32×32 píxeles, y un lector de preguntas de estilo ModernBERT con cabeza ColBERT (149 M de parámetros) que transforma cada consulta en unos 50 vectores. La puntuación se calcula mediante MaxSim entre ambas representaciones.

Es relevante porque ofrece una alternativa ligera y rápida a los retriever multimodales de gran tamaño: no requiere VLM en inferencia, el lector puede ejecutarse en CPU y todo el par cabe en unos 3 GB de VRAM en GPU. Tiene licencia NVIDIA Open Model License y soporta español e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Late-interaction multi-vector (ColBERT): ViT (page encoder, 27 bloques, 1152-d) + ModernBERT (query reader) con cabeza ColBERT |
| Parametros totales | 456.142.838 (metadatos Hub); página 456 M + lector 149 M según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en f32, convertidos a bf16 al cargar) |
| Idiomas soportados | es, en |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors (page encoder en `model.safetensors`; reader en carpeta `reader/` con layout sentence-transformers) |

## Arquitectura y entrenamiento

El codificador de páginas es un ViT de 27 bloques y dimensión 1152 derivado de nvidia/C-RADIOv4-SO400M, con un merge de tokens 2×2, tres bloques mixer y una cabeza lineal. Cada página se representa como un vector L2-normalizado de 128 dimensiones por cada celda de 32×32 píxeles (aproximadamente 1.330 vectores para una página tamaño carta, unos 340 KB en bf16). El lector de preguntas parte de nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML y produce unos 50 vectores de 128 dimensiones por consulta. La puntuación se obtiene por MaxSim: suma, para cada vector de la pregunta, del mejor producto escalar contra los vectores de la página.

El page encoder se entrenó por destilación de conocimiento, reproduciendo celda a celda los vectores de página de tencent/EVIE-4.5B, y se refinó después con pares pregunta-página. El reader se ajustó contra los vectores de este page encoder concreto, de modo que ambas partes solo funcionan juntas. Las actualizaciones del 21 y 22 de diciembre de 2026 ajustaron el reader con 609 preguntas reales de búsqueda y con páginas decididas visualmente; el 31 de diciembre se ajustó el page encoder contra el reader congelado, entrenando dos copias (una para maximizar la probabilidad de primer acierto y otra para ampliar el margen frente a páginas parecidas) y promediando sus pesos, con una similitud coseno media de 0,997 respecto a los vectores previos.

## Capacidades

- Búsqueda de páginas de documentos escaneados a partir de consultas en texto (visual document retrieval) sin emplear VLM ni OCR en tiempo de búsqueda.
- Representación multi-vector con interacción tardía (late interaction) de tipo ColBERT, puntuada mediante MaxSim.
- Preguntas gestionadas por un lector de texto pequeño que puede ejecutarse en CPU (27-35 ms con 8 hilos según la model card).
- Soporte para expedientes legales, notariales, corporativos y financieros escaneados.
- Multilingüe: español e inglés (entrenado mayoritariamente con documentos empresariales en español).
- Distinción entre el acto real y páginas que lo imitan (artículo legal citado, escritura anterior transcrita, ficha registral), según la actualización del 22 de diciembre de 2026.
- No ofrece generación de texto, razonamiento, código, herramientas ni capacidades de agente.

## Casos de uso

- Buscador de expedientes notariales: el par codifica páginas escaneadas y permite localizar escrituras concretas a partir de descripciones textuales, aprovechando la representación por celdas de 32×32 píxeles que capta la disposición visual de sellos y firmas.
- Localización de cláusulas en contratos financieros escaneados: el reader procesa la consulta con coste muy bajo y MaxSim puntúa las páginas sin necesitar OCR.
- Archivística corporativa multilingüe: soporsi español e inglés permite recuperar páginas de expedientes bilingües con una única consulta.
- Integración en motores de búsqueda propios con Crane: el formato safetensors y el `model_type: page_student` permiten desplegar el par en un servicio en Rust (nebuia-embs).
- Búsqueda de registros notariales con mejora incremental: las actualizaciones del reader no invalidan los índices existentes; la actualización del page encoder mantiene los vectores previos con coseno medio 0,997, de modo que se pueden mezclar índices antiguos y nuevos.
- Filtrado de falsos positivos legales: el ajuste de diciembre de 2026 permite discriminar el documento original de un artículo de ley citado o una ficha registral parecida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks públicos en la información disponible. La model card indica explícitamente que el modelo no se ha evaluado en ViDoRe y que solo existen evaluaciones en conjuntos privados del dominio (búsquedas notariales y corporativas en español), donde el par rinde en línea con su teacher.

Datos de rendimiento del conjunto de evaluación privado (efecto de las actualizaciones del reader, con los mismos vectores de página):

| Conjunto privado | Primera versión | 2026-12-21 | 2026-12-22 |
|---|---|---|---|
| Preguntas reales, páginas revisadas a mano (236 preguntas, 10 documentos) | 75,4 % | 83,5 % | 87,7 % |
| Páginas abiertas por agentes de búsqueda (463 búsquedas) | 71,3 % | 71,9 % | 72,6 % |

## Requisitos de hardware

- VRAM estimada: aproximadamente 3 GB con ambas partes cargadas, según la model card.
- El page encoder necesita GPU CUDA; el reader y la búsqueda MaxSim pueden ejecutarse en CPU.
- Velocidades medidas con Crane en una RTX 4090 limitada a 500 W y un Ryzen 9 5900X:
  - Decodificación y redimensionado de página (1 núcleo): ~7 ms.
  - Codificación de página en GPU: 44-46 ms (unas 22 páginas/s).
  - Codificación de pregunta en GPU: ~6 ms.
  - Codificación de pregunta en CPU (8 hilos): 27-35 ms.
  - MaxSim sobre 100 páginas en CPU: ~2,3 ms.
- Despliegue: Crane (implementación en Rust de referencia, con CUDA) y el servicio nebuia-embs (`MODEL_PATH=page-student`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- No hay implementación de carga en Python verificada contra Crane para el page encoder.
- GPU recomendadas: RTX 4090 (medición oficial); no se han publicado mediciones en A100, H100 ni otras.
- No se ha publicado una estimación de si cabe en GPU de consumo distintas de la RTX 4090; por los ~3 GB de VRAM el modelo es compatible con tarjetas de consumo actuales, aunque no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Evaluación pública |
|---|---|---|---|---|---|
| NX-Retriever (NebuIA) | 456 M + 149 M | no disponible | es, en | nvidia-open-model-license | no evaluado en ViDoRe |
| tencent/EVIE-4.5B (teacher) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |
| nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML | 149 M (lector) | no disponible | no disponible | no disponible | no disponible |
| ColQwen / ColPali | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

La model card advierte que los vectores de NX-Retriever no son intercambiables con los de EVIE ni con los de ningún modelo ColQwen/ColPali.

## Limitaciones y advertencias

- No está evaluado en benchmarks públicos como ViDoRe; debe tratarse como modelo de dominio, no como retriever de propósito general.
- Las evaluaciones existentes son privadas y parte de ellas emplea descripciones de campos que el reader vio durante el entrenamiento (en documentos no vistos).
- Los vectores no son intercambiables con EVIE ni con ColQwen/ColPali; cualquier índice creado con otro modelo debe reconstruirse.
- Las páginas indexadas antes de la actualización del 31 de diciembre de 2026 mantienen la calidad de ranking antigua hasta que se reindexen.
- El redimensionado debe coincidir con la preprocesación oficial (área ≤ 1.835.008 píxeles con lados múltiplos de 32, decodificación JPEG compatible con Pillow y reescalado bicúbico): pequeñas diferencias de píxeles pueden alterar desempates en el ranking.
- El page encoder necesita GPU CUDA; el reader y la búsqueda no.
- No existe código de carga en Python probado para el page encoder; Crane es la implementación de referencia y usa las primeras 128 dimensiones de la salida del reader.
- Licencia NVIDIA Open Model License: deben revisarse sus términos antes de uso comercial; la etiqueta del Hub figura como `other`.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible (el modelo no genera texto, por lo que el riesgo de alucinación se limita a errores de ranking).
- Longitud máxima de secuencia y límites de idioma más allá de es e en: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/NebuIA/nx-retriever
- Repositorio Crane: https://github.com/xellDart/Crane
- Servicio nebuia-embs: https://github.com/xellDart/nebuia-embs
- Licencia NVIDIA Open Model License: https://developer.download.nvidia.com/licenses/nvidia-open-model-license-agreement-june-2024.pdf
- Teacher EVIE-4.5B: https://huggingface.co/tencent/EVIE-4.5B
- Modelo base del reader: https://huggingface.co/nanovdr/ColNanoVDR-Q-Ettin150M-EVIE45B-2048-ML
