# asterisk-labs/betaearth-segformer

## Resumen

betaearth-segformer es un modelo de extracción de características para observación de la Tierra desarrollado por asterisk-labs. Su objetivo es emular los embeddings de AlphaEarth Foundations (AEF), un modelo cerrado de Google DeepMind, a partir de imágenes públicas de Sentinel-2 (L1C y L2A), Sentinel-1 RTC y el modelo digital de elevación COP-DEM. El resultado es una representación densa de 64 dimensiones por píxel, normalizada en L2, utilizable como base para tareas geoespectrales como clasificación de coberturas del suelo.

Se trata de una variante concreta dentro de la familia BetaEarth: la línea base «SF no FiLM», basada en una arquitectura SegFormer-B2 con cuatro codificadores entrenables, uno por modalidad, y sin condicionamiento temporal (no acepta día del año como entrada). Tiene 104,8 millones de parámetros totales, todos entrenables, y un repositorio de 0,4 GB. Su relevancia actual reside en que demuestra que es posible aproximar embeddings de un modelo cerrado con datos abiertos y alcanzar una similitud coseno media de 0,889 frente a AEF en un conjunto de test de 6.250 celdas Major TOM.

El modelo se publica con licencia CC-BY 4.0, lo que facilita su reutilización comercial con atribución, y se distribuye a través de la librería `betaearth` con un pipeline de `feature-extraction` en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SegFormer-B2 con cuatro codificadores independientes por modalidad, sin condicionamiento temporal (no FiLM) |
| Parametros totales | 104,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje; opera sobre recortes de imagen de 224×224 píxeles en la evaluación y admite mosaicos mayores con solapamiento de 112 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de lenguaje) |
| Licencia | CC-BY 4.0 |
| Formato de pesos | no disponible (repositorio de 0,4 GB; pesos gestionados por la librería `betaearth`) |

## Arquitectura y entrenamiento

El modelo parte de SegFormer-B2 y consta de cuatro codificadores entrenables, uno para cada modalidad de entrada: Sentinel-2 L1C (9 canales: B02, B03, B04, B08, B05, B06, B07, B11, B12), Sentinel-2 L2A (9 canales en el mismo orden), Sentinel-1 RTC (2 canales: VV, VH) y COP-DEM (1 canal en metros). La salida es un tensor de forma (H, W, 64) en float32 con normalización L2 por píxel. A diferencia de las variantes con FiLM, esta línea base no incorpora condicionamiento temporal ni acepta día del año como entrada.

El entrenamiento se realizó sobre conjuntos de datos Major-TOM: Core-S2L1C, Core-S2L2A, Core-S1RTC y Core-AlphaEarth-Embeddings. La tarea es de destilación de modelos: predecir los embeddings de AEF (modelo cerrado de Google DeepMind) a partir de las modalidades abiertas. No se especifica en la información disponible el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de refuerzo como RLHF o DPO. La evaluación se hace sobre 6.250 celdas Major TOM, con predicción de mosaicos completos con solapamiento de 112 píxeles y excluyendo los vectores objetivo AEF todo-ceros (1,2 % de los píxeles de test).

## Capacidades

- Extracción de características densas por píxel: genera embeddings de 64 dimensiones, normalizados en L2, a partir de las cuatro modalidades de entrada.
- Emulación de embeddings de AlphaEarth Foundations (AEF): similitud coseno media de 0,889 (desviación típica 0,078) frente a AEF.
- Clasificación de coberturas del suelo mediante probetas lineales sobre los embeddings predichos: precisión de 0,836 en LULC (probeta ajustada sobre embeddings predichos, partición 70/30 por mosaico completo, media de 5 semillas).
- Evaluación indirecta con X-probe: precisión de 0,794 aplicando una probeta ajustada sobre embeddings AEF reales a los embeddings predichos.
- Robusta a subconjuntos de modalidades: similitud coseno de 0,588 con solo S2, 0,366 con solo S1 y 0,333 con solo DEM (recorte central 224×224, n=6.197 mosaicos).
- Sin dependencia temporal: la variante no usa día del año (DOY=0 da 0,885, prácticamente igual al resultado con todas las entradas).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de visión puro.
- No disposición de capacidades multilingües ni de visión convencional (no es un VLM).

## Casos de uso

- Clasificación de coberturas del suelo a gran escala: usar los embeddings predichos con una probeta lineal (por ejemplo, sobre IO-LULC) para mapas de uso del suelo; la precisión reportada de 0,836 lo hace competitivo frente a AEF real (0,849 en la misma probeta).
- Búsqueda por similitud geospatial: almacenar embeddings L2-normalizados por píxel y recuperar zonas con firmas espectrales o de elevación similares mediante distancia coseno, útil para inventario de cultivos, masas forestales o zonas inundadas.
- Monitorización multitemporal sin dependencia temporal: al no necesitar DOY, el modelo sirve para series temporales donde la fecha no está disponible o no es fiable, y mantiene 0,885 de similitud coseno con DOY=0.
- Fluxes de trabajo con datos abiertos en lugar de AEF cerrado: replicar pipelines que dependían de los embeddings de AlphaEarth cuando no se tiene acceso al modelo original, con la ventaja de operar sobre Sentinel-2, Sentinel-1 y COP-DEM públicos.
- Detección de cambios y anomalías: comparar embeddings entre dos fechas sobre el mismo mosaico para identificar cambios en superficie construida, vegetación o agua, aprovechando las cuatro modalidades para reducir falsos positivos.
- Segmentación aguas abajo con preentrenamiento congelado: usar el modelo como extractor de características en arquitecturas de segmentación semántica (U-Net, cabezales de clasificación por píxel) en lugar de entrenar desde cero.
- Análisis de zonas con nubes parciales o cobertura incompleta: las pruebas con subconjuntos de modalidades (S2 only, S1 only, DEM only) permiten operar cuando falta alguna fuente, aunque con caída de similitud.
- Evaluación de robustez de modelos geoespaciales: servir como línea base «SF no FiLM» para comparar frente a las variantes con FiLM (film-robust, film, film-hilr, film-scratch) y las DINOv3 (ViT-L/16, ViT-S/16) y RGB-only dentro de la familia BetaEarth.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno media con AEF (test) | 0,889 (desv. típ. 0,078) |
| Precisión LULC (probeta lineal sobre embeddings predichos) | 0,836 |
| Precisión X-probe | 0,794 |
| Parámetros entrenables / totales | 104,8 M / 104,8 M |
| Similitud coseno con todas las modalidades | 0,885 |
| Similitud coseno solo S2 | 0,588 |
| Similitud coseno solo S1 | 0,366 |
| Similitud coseno solo DEM | 0,333 |
| Similitud coseno sin tiempo (DOY=0) | 0,885 |

Comparativa interna de la familia BetaEarth (similitud coseno / LULC / parámetros entrenables/totales):

| Repositorio HF | Variante | Cos sim | LULC | Trainable / total |
|---|---|---|---|---|
| betaearth-segformer-film-robust | SF curriculum (flagship) | 0,886 | 0,831 | 104,8 M / 104,8 M |
| betaearth-segformer-film | SF frozen+FiLM (reinit) | 0,897 | 0,833 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-hilr | SF frozen+FiLM (hilr) | 0,896 | 0,835 | ~0,3 M / 104,8 M |
| betaearth-segformer-film-scratch | SF from-scratch+FiLM | 0,896 | 0,834 | 104,8 M / 104,8 M |
| betaearth-segformer | SF no FiLM (baseline) | 0,889 | 0,836 | 104,8 M / 104,8 M |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 0,879 | 0,837 | 2,1 M / 304 M |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 0,868 | 0,832 | 1,8 M / 24 M |
| betaearth-rgb-only | SF RGB-only+FiLM | 0,847 | 0,821 | 26,3 M / 26,3 M |

Referencia adicional: las mismas probetas aplicadas a embeddings AEF reales alcanzan 0,849 en LULC.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 104,8 M de parámetros en float32, el peso bruto es de aproximadamente 0,42 GB, por lo que la inferencia cabe en GPUs de consumo, aunque no se han publicado cifras oficiales de VRAM ni de pico de memoria con mosaicos grandes.
- GPU recomendadas: no disponible en la documentación; por tamaño, debería funcionar en RTX 4090, RTX 3090, A100 y H100, pero no hay recomendaciones del autor.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (104,8 M de parámetros), aunque no se especifica el hardware de referencia ni el consumo con mosaicos completos y solapamiento de 112 píxeles.
- Opciones de despliegue: la librería oficial `betaearth` (instalación con `pip install betaearth` y carga con `BetaEarth.from_pretrained`). No se mencionan vLLM, llama.cpp, Ollama ni TGI: es un modelo de visión y esos motores no aplican.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros (entrenables/totales) | Contexto / resolución | Cos sim a AEF | LULC | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| betaearth-segformer | SegFormer-B2 sin FiLM (baseline) | 104,8 M / 104,8 M | Recortes 224×224 en eval; mosaicos con solapamiento 112 px | 0,889 | 0,836 | CC-BY 4.0 | Hugging Face (asterisk-labs) |
| betaearth-segformer-film-robust | SegFormer-B2 con FiLM, curriculum (flagship) | 104,8 M / 104,8 M | Ídem | 0,886 | 0,831 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vitl16 | DINOv3 ViT-L/16 | 2,1 M / 304 M | Ídem | 0,879 | 0,837 | CC-BY 4.0 | Hugging Face |
| betaearth-dinov3-vits16 | DINOv3 ViT-S/16 | 1,8 M / 24 M | Ídem | 0,868 | 0,832 | CC-BY 4.0 | Hugging Face |
| betaearth-rgb-only | SegFormer RGB-only con FiLM | 26,3 M / 26,3 M | Ídem | 0,847 | 0,821 | CC-BY 4.0 | Hugging Face |

## Limitaciones y advertencias

- Naturaleza de destilación: el modelo emula los embeddings de AlphaEarth Foundations, no los reproduce; la similitud coseno media es de 0,889 con desviación típica de 0,078, lo que implica deriva por píxel.
- Rendimiento inferior a AEF real en la probeta LULC: 0,836 frente a 0,849 con embeddings AEF; la X-probe del modelo es 0,794, sensiblemente inferior a la probeta sobre AEF real.
- Dependencia fuerte de las modalidades: con solo S1 la similitud cae a 0,366 y con solo DEM a 0,333; con solo S2 baja a 0,588. El modelo necesita las cuatro fuentes para su rendimiento nominal.
- Sin condicionamiento temporal: al no aceptar día del año, no puede modelar variaciones estacionales explícitas; la variante flagship con FiLM puede ser más adecuada para series temporales.
- Exclusión de vectores AEF todo-ceros: en la evaluación se excluyó un 1,2 % de los píxeles de test, por lo que los resultados no cubren esas zonas.
- Restricciones de licencia: CC-BY 4.0 permite uso comercial con atribución obligatoria; es necesario citar también AlphaEarth Foundations (arXiv:2507.22291) y la atribución del dataset de embeddings («The AlphaEarth Foundations Satellite Embedding dataset is produced by Google and Google DeepMind»).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni razonamiento; solo produce embeddings de visión.
- No hay datos publicados en la información disponible sobre sesgos geográficos, latencia, memoria en producción ni sobre el proceso de entrenamiento detallado (tokens, composición del dataset, técnicas de alineación).
- Uso fuera de dominio: no se documentan pruebas con imágenes de otros satélites, resoluciones o zonas no cubiertas por Major-TOM; el uso fuera de ese dominio no está validado.

## Enlaces

- Hugging Face: https://huggingface.co/asterisk-labs/betaearth-segformer
- Repositorio de código (GitHub): https://github.com/asterisk-labs/beta-earth
- Formato de entradas y orden de bandas (GitHub README): https://github.com/asterisk-labs/beta-earth#input-formats
- Preprint (EarthArXiv): https://doi.org/10.31223/X5GN8B
- AlphaEarth Foundations (arXiv): https://arxiv.org/abs/2507.22291
- Dataset Major-TOM Core-S2L1C: https://huggingface.co/datasets/Major-TOM/Core-S2L1C
- Dataset Major-TOM Core-S2L2A: https://huggingface.co/datasets/Major-TOM/Core-S2L2A
- Dataset Major-TOM Core-S1RTC: https://huggingface.co/datasets/Major-TOM/Core-S1RTC
- Dataset Major-TOM Core-AlphaEarth-Embeddings: https://huggingface.co/datasets/Major-TOM/Core-AlphaEarth-Embeddings
- Variante flagship: https://huggingface.co/asterisk-labs/betaearth-segformer-film-robust
- Variante frozen+FiLM (reinit): https://huggingface.co/asterisk-labs/betaearth-segformer-film
- Variante frozen+FiLM (hilr): https://huggingface.co/asterisk-labs/betaearth-segformer-film-hilr
- Variante from-scratch+FiLM: https://huggingface.co/asterisk-labs/betaearth-segformer-film-scratch
- Variante DINOv3 ViT-L/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vitl16
- Variante DINOv3 ViT-S/16: https://huggingface.co/asterisk-labs/betaearth-dinov3-vits16
- Variante RGB-only con FiLM: https://huggingface.co/asterisk-labs/betaearth-rgb-only
