# mradermacher/Minus-v0.3-GGUF

## Resumen

Minus-v0.3 es un modelo de decisión especializado en la detección y el bloqueo de publicidad, desarrollado originalmente por TheGarageDev y cuantizado a formato GGUF por mradermacher. No es un modelo generativo de propósito general: está diseñado para emitir decisiones binarias o de clasificación (por ejemplo, si un segmento de contenido es publicidad) sobre flujos de vídeo en streaming de televisión. Con 380,7 millones de parámetros, es un modelo compacto pensado para ejecutarse en el borde (edge), incluyendo aceleradores NPU como el RK3588 mediante formato RKNN.

La relevancia de esta ficha radica en que el repositorio de mradermacher ofrece únicamente los pesos cuantizados estáticos en GGUF del modelo base de TheGarageDev, lo que facilita su despliegue en hardware de bajos recursos mediante llama.cpp u otras herramientas compatibles con GGUF. El modelo está etiquetado para detección de anuncios, bloqueo de anuncios, NPU, edge y streaming TV, y declara soporte exclusivo del idioma inglés.

La licencia es lfm1.0 (marcada como "other" en los metadatos), lo que condiciona su uso comercial. Al tratarse de una cuantización de un modelo base ajeno, las capacidades, el entrenamiento y los benchmarks deben atribuirse al modelo original TheGarageDev/Minus-v0.3, no al repositorio de cuantización.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de decisión; los metadatos indican feature-extraction y transformers) |
| Parametros totales | 380.732.161 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base TheGarageDev/Minus-v0.3 en la documentación proporcionada. Los metadatos de Hugging Face lo clasifican con la etiqueta `feature-extraction` y la librería `transformers`, y el número real de parámetros en safetensors es de 380.732.161. El repositorio de mradermacher es una cuantización estática (quantize_version 2, output_tensor_quantised 1, convert_type hf) del modelo original, sin cuantizaciones ponderadas ni imatrix disponibles en el momento de la publicación.

El modelo está orientado a tareas de decisión sobre flujos de streaming de televisión, con etiquetas explícitas de detección de publicidad, bloqueo de anuncios, NPU, edge y streaming TV. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Clasificación y decisión sobre contenido de streaming de televisión para detección de publicidad.
- Bloqueo de anuncios en flujos de vídeo (ad-blocking) mediante decisiones del modelo.
- Extracción de características (feature-extraction) según los metadatos de Hugging Face.
- Ejecución en el borde (edge) y en NPU, con soporte declarado para RK3588 mediante formato RKNN.
- Soporte multimodal aparente: el repositorio incluye archivos mmproj (mmproj-Q8_0 y mmproj-f16), lo que sugiere capacidad de procesamiento de entrada visual junto al texto.
- Idiomas: únicamente inglés.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Detección de publicidad en emisiones de televisión en directo: el modelo emite decisiones sobre segmentos del flujo para identificar cortes publicitarios, adecuado por su tamaño compacto y su orientación explícita a streaming TV.
- Bloqueo de anuncios en dispositivos de borde: al ejecutarse en NPU RK3588 mediante RKNN, puede integrarse en decodificadores o set-top boxes para filtrar publicidad en tiempo real sin depender de la nube.
- Filtrado de contenido en grabaciones DVR: procesamiento por lotes de grabaciones para marcar o eliminar segmentos publicitarios antes de la reproducción.
- Monitorización de calidad de emisión: uso de la extracción de características para detectar anomalías o cambios en la programación.
- Despliegue en hardware de bajos recursos: las cuantizaciones Q4_K_S y Q4_K_M (0,3 GB) permiten ejecución en dispositivos con memoria limitada, según las notas del autor que las marcan como "fast, recommended".
- Investigación en modelos de decisión especializados: servir como base para experimentos de destilación o ajuste fino en tareas de clasificación binaria sobre vídeo.
- Integración en pipelines de análisis de medios: combinación con otros modelos para enriquecer metadatos de emisiones (por ejemplo, segmentación de programación frente a publicidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 0,3 GB (Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M) y 0,9 GB (f16), según los tamaños de archivo publicados.
- GPU recomendadas: no se especifican; por el tamaño, cualquier GPU consumer con al menos 1-2 GB de VRAM libre es suficiente para las cuantizaciones pequeñas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU consumer actuales, dado el reducido tamaño de los pesos cuantizados.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF; despliegue en NPU RK3588 mediante RKNN según las etiquetas del modelo; el modelo base es compatible con transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (detección de publicidad en streaming TV con despliegue en edge).

## Limitaciones y advertencias

- El repositorio es una cuantización de un modelo base ajeno; cualquier limitación del modelo original TheGarageDev/Minus-v0.3 aplica a estas versiones.
- Soporte exclusivo del idioma inglés, lo que limita su uso en emisiones en otros idiomas.
- Licencia lfm1.0 (etiquetada como "other"): es necesario revisar el archivo LICENSE del modelo base antes de cualquier uso comercial.
- No se documentan sesgos conocidos, pero al ser un modelo de decisión sobre contenido audiovisual, puede heredar sesgos del dataset de entrenamiento del modelo original.
- Riesgo de alucinación o falsos positivos/negativos en la clasificación: no se han publicado métricas de precisión o recall en la información disponible.
- No se dispone de información sobre la longitud de contexto, lo que impide garantizar el procesamiento de secuencias largas.
- Las cuantizaciones de menor tamaño (Q2_K, Q3_K_M marcada como "lower quality") pueden degradar la calidad de las decisiones.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su uso en pipelines agénticos.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Minus-v0.3-GGUF
- Modelo base: https://huggingface.co/TheGarageDev/Minus-v0.3
- Página de descripción del modelo de mradermacher: https://hf.tst.eu/model#Minus-v0.3-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
