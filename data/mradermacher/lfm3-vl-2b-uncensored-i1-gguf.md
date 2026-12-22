# mradermacher/LFM3-VL-2B-Uncensored-i1-GGUF

## Resumen

LFM3-VL-2B-Uncensored-i1-GGUF es una cuantización en formato GGUF del modelo multimodal LFM3-VL-2B-Uncensored-Archive, publicado por mradermacher a partir del trabajo de GCSA-AiLab. Se trata de un modelo de visión-lenguaje (VL) de aproximadamente 1.728 millones de parámetros (etiquetado como 2B), derivado de la familia LFM3 de Liquid AI y sometido a un proceso de "abliteration" (eliminación de capas de rechazo) para reducir las negativas del modelo ante determinadas peticiones.

La relevancia de esta ficha radica en que ofrece una versión cuantizada con imatrix (método i1) pensada para despliegue en el borde (edge) y en hardware de consumo, con 27 variantes de cuantización que van desde 0,6 GB (IQ1_S) hasta 1,5 GB (Q6_K). El modelo soporta inglés y chino, y está orientado a tareas conversacionales con entrada de imagen.

Es importante advertir que el modelo base está marcado con la licencia `lfm1.0` (licencia "other" en el Hub) y que la versión "Uncensored" implica la retirada de salvaguardas de contenido, lo que condiciona su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión-lenguaje, familia LFM3; tag `lfm3_vl`) |
| Parámetros totales | 1.728.801.600 (~1,73 B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, IQ3_XXS, Q2_K, IQ3_XS, IQ3_S, Q3_K_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K; además archivo imatrix |
| Idiomas soportados | en, zh |
| Licencia | lfm1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (cuantizado con imatrix, conversión desde Hugging Face) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo en la documentación proporcionada. Los metadatos indican que pertenece a la familia `lfm3_vl` (Liquid Foundation Model 3, variante visión-lenguaje) y que el modelo base es `GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive`. El pipeline declarado es `transformers` y la librería de despliegue es GGUF.

Respecto al entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El sufijo "Uncensored" y el tag `abliteration` indican que el modelo base fue modificado mediante abliteration, una técnica que identifica y suprime direcciones en el espacio de activaciones asociadas al rechazo de peticiones, reduciendo la tendencia del modelo a negarse a responder. La cuantización i1 (imatrix) de mradermacher emplea una matriz de importancia calculada sobre el modelo para optimizar la asignación de bits por tensor, lo que mejora la calidad frente a cuantizaciones estáticas del mismo tamaño.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Comprensión de imágenes (modelo de visión-lenguaje); los archivos `mmproj` necesarios para el proyector multimodal se encuentran en el repositorio estático del autor.
- Razonamiento y respuesta a preguntas de carácter general.
- Capacidad de "abliteration": el modelo no aplica las capas de rechazo típicas, respondiendo a peticiones que un modelo alineado estándar rechazaría.
- Soporte de conversación multi-turno (tag `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible`).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido (thinking) en la información disponible.

## Casos de uso

- **Asistente visual en el borde (edge):** el modelo cabe en 1,2 GB en cuantización Q4_K_M, lo que permite ejecutar análisis de imágenes en dispositivos con poca memoria (Raspberry Pi, mini-PC, portátiles sin GPU dedicada) mediante llama.cpp u Ollama.
- **Descripción y etiquetado automático de imágenes:** con entrada multimodal en inglés o chino, puede generar descripciones y metadatos para catálogos de imágenes en pipelines de procesamiento por lotes.
- **Chat conversacional multilingüe (en/zh):** adecuado para atención al cliente o asistentes en entornos donde se requiera alternar entre inglés y chino con contexto visual.
- **Investigación sobre alineación y seguridad:** al ser una versión "Uncensored", sirve como objeto de estudio para evaluar el efecto de la abliteration en la calidad y los sesgos del modelo, comparándolo con la versión alineada.
- **Prototipado rápido de aplicaciones VL:** gracias a la disponibilidad de 27 cuantizaciones, permite ajustar el compromiso calidad/memoria en función del hardware de desarrollo.
- **Generación de contenido creativo sin restricciones de filtro:** para casos donde el filtrado estándar del modelo base resulta demasiado restrictivo (con las advertencias legales y éticas correspondientes).
- **Evaluación comparativa de cuantizaciones:** el archivo imatrix y la escala de cuantizaciones permiten medir el impacto de la compresión en la perplejidad y en tareas visuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia:** entre ~0,6 GB (IQ1_S) y ~1,5 GB (Q6_K) solo para los pesos; con el proyector multimodal (`mmproj`) y la caché KV, el consumo real será algo mayor (típicamente 1,5-2,5 GB en configuraciones de contexto moderado).
- **GPU recomendadas:** cualquier GPU con ≥4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060) es suficiente; también funciona en CPU.
- **Cabe en GPU de consumo:** sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- **Opciones de despliegue:** llama.cpp, Ollama, LM Studio, y servidores compatibles con GGUF; el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. Para el proyector multimodal se requieren los archivos `mmproj` del repositorio estático.
- **Latencia y throughput estimados:** no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-i1-GGUF (este) | ~1,73 B | no disponible | lfm1.0 | GGUF (i1/imatrix) | VL, en/zh, abliterated |
| LFM3-VL-2B-Uncensored-Archive (base) | ~1,73 B | no disponible | lfm1.0 | safetensors/HF | Modelo base sin cuantizar |
| LFM3-VL-2B-Uncensored-GGUF (estático) | ~1,73 B | no disponible | lfm1.0 | GGUF (estático) | Cuantizaciones sin imatrix; incluye mmproj |

No se dispone de datos de rendimiento ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- **Modelo "Uncensored":** la abliteration elimina las capas de rechazo, por lo que el modelo puede generar contenido dañino, ilegal o sensible sin filtros. No es apto para producción orientada al público sin moderación adicional.
- **Riesgo de alucinación:** al ser un modelo de ~1,7 B, la tasa de alucinación es previsiblemente alta en tareas de conocimiento factual y razonamiento complejo.
- **Idiomas limitados:** solo inglés y chino; no hay soporte documentado de español.
- **Contexto no documentado:** se desconoce la longitud máxima de contexto, lo que dificulta planificar casos de uso con entradas largas.
- **Licencia `lfm1.0`:** es una licencia "other" con posibles restricciones para uso comercial; debe revisarse el archivo LICENSE antes de desplegar en producción.
- **Cuantizaciones de baja calidad:** las variantes IQ1_S, IQ1_M, IQ2_XXS y Q2_K_S están marcadas por el autor como de calidad muy baja ("for the desperate", "very low quality"); no se recomiendan para uso serio.
- **Proyector multimodal separado:** los archivos `mmproj` no están en este repositorio, sino en el repositorio estático; sin ellos el modelo no procesa imágenes.
- **Fecha de creación futura en metadatos:** el Hub indica creación 2026-11-09, dato a verificar por posible error de metadatos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-i1-GGUF
- Repositorio estático (cuantizaciones estáticas y mmproj): https://huggingface.co/mradermacher/LFM3-VL-2B-Uncensored-GGUF
- Modelo base: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive
- Página de resumen del modelo: https://hf.tst.eu/model#LFM3-VL-2B-Uncensored-i1-GGUF
- Solicitudes de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- Gráfica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
