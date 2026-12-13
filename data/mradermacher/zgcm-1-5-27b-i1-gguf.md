# mradermacher/ZGCM-1.5-27B-i1-GGUF

## Resumen

ZGCM-1.5-27B-i1-GGUF es la versión cuantizada con imatrix del modelo ZGCM-1.5-27B, publicada por el usuario mradermacher. El modelo original lo desarrolla zgcagi y se distribuye bajo licencia Apache 2.0. Se trata de un modelo multimodal de aproximadamente 26.900 millones de parámetros (26.895.998.464 según los pesos en safetensors), orientado a razonamiento, generación de código, uso de herramientas y contextos largos, con soporte para inglés y chino.

La relevancia de esta publicación concreta reside en que ofrece el modelo original en formato GGUF con cuantizaciones de tipo i1 (imatrix), lo que permite ejecutarlo en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, etc.) sin necesidad de GPUs de centro de datos. El repositorio incluye un amplio abanico de cuantizaciones, desde IQ1_S (7,8 GB) hasta Q6_K (22,2 GB), lo que cubre desde entornos con recursos muy limitados hasta configuraciones de alta fidelidad.

El modelo base está etiquetado como multimodal (visión), con capacidades declaradas de razonamiento, código, agente, tool-use y post-entrenamiento. No obstante, esta ficha se centra en la versión GGUF y en los datos efectivamente disponibles en la información proporcionada; muchos detalles técnicos del modelo original no están documentados en la model card de la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal; detalles no especificados) |
| Parámetros totales | 26.895.998.464 (~26,9B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (etiqueta "long-context" en el modelo base) |
| Tipos de cuantización | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-Q3_K_S, i1-IQ3_XS, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (además de cuantizaciones estáticas en el repo ZGCM-1.5-27B-GGUF) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones i1/imatrix); el modelo base en safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base ZGCM-1.5-27B. Las etiquetas de la model card indican que se trata de un modelo multimodal con capacidades de razonamiento, código, agente, tool-use, post-entrenamiento y contexto largo. El dataset de entrenamiento referenciado es zgcagi/ZGCM-1.5-Data. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Esta publicación concreta es una cuantización con imatrix (importance matrix) realizada por mradermacher sobre el modelo original. Las cuantizaciones i1 emplean una matriz de importancia calculada a partir de datos de calibración para preservar mejor la calidad en bits bajos. El repositorio incluye el propio fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. Los ficheros mmproj (necesarios para la parte de visión) se alojan en el repositorio de cuantizaciones estáticas, no en este.

## Capacidades

- Generación de texto y razonamiento (etiqueta "reasoning" en el modelo base).
- Generación y asistencia en código (etiqueta "code").
- Soporte multimodal / visión (el autor indica "This is a vision model"; los ficheros mmproj están en el repositorio estático).
- Tool calling / function calling (etiqueta "tool-use").
- Uso como agente y razonamiento multi-paso (etiqueta "agent").
- Contexto largo (etiqueta "long-context"; longitud exacta no disponible).
- Capacidades multilingües limitadas a inglés y chino según los metadatos.
- Modelo post-entrenado (etiqueta "post-training").
- Compatible con endpoints (etiqueta "endpoints_compatible").

## Casos de uso

- Despliegue local en estaciones de trabajo: gracias a las cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB), el modelo puede ejecutarse en GPUs de consumo de gama alta con suficiente VRAM, permitiendo asistentes de código y razonamiento sin conexión a servicios externos.
- Asistencia de programación en IDE: el modelo declara capacidades de código y tool-use, por lo que puede integrarse en flujos de autocompletado, revisión de parches y generación de tests dentro de pipelines de desarrollo.
- Agentes autónomos con llamadas a herramientas: la etiqueta "agent" y "tool-use" sugieren su uso en orquestadores que requieran planificación multi-paso y ejecución de funciones externas (APIs, bases de datos).
- Procesamiento de documentos con imagen y texto: al ser un modelo multimodal, puede emplearse para extraer información de capturas, diagramas o documentos escaneados, combinando visión y razonamiento (requiere los ficheros mmproj del repositorio estático).
- Razonamiento sobre contextos largos: útil para resumir o analizar conversaciones extensas, expedientes o bases de código amplias, aprovechando la etiqueta de contexto largo del modelo base (longitud exacta no confirmada).
- Atención al cliente bilingüe inglés-chino: el soporte declarado de ambos idiomas permite desplegar asistentes conversacionales en esos mercados, con la ventaja de ejecución local y licencia Apache 2.0 para uso comercial.
- Experimentación e investigación: la disponibilidad de cuantizaciones desde IQ1_S hasta Q6_K permite estudiar el impacto de la cuantización en la calidad del modelo en un rango amplio de presupuestos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF, más overhead de contexto y KV cache):
  - i1-IQ1_S: ~7,8 GB.
  - i1-IQ2_M: ~10,5 GB.
  - i1-IQ3_M: ~12,9 GB.
  - i1-Q4_K_M: ~16,9 GB (recomendado por el autor como "fast, recommended").
  - i1-Q5_K_M: ~19,5 GB.
  - i1-Q6_K: ~22,2 GB.
- GPU recomendadas: para Q4_K_M o superiores, GPUs con 20-24 GB de VRAM (RTX 3090, RTX 4090, A5000). Para cuantizaciones IQ2/IQ3, GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080). Para despliegues de alta concurrencia, A100 o H100 con el modelo en precisión mayor.
- ¿Cabe en GPU de consumo? Sí, en función de la cuantización: las variantes IQ1/IQ2 caben en GPUs de 8-12 GB; las Q4-Q5 requieren 16-24 GB.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, llama-cpp-python), así como servidores compatibles con GGUF. Para la parte de visión se requieren los ficheros mmproj del repositorio estático.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones completas del modelo base que permitan una comparación rigurosa con alternativas. A continuación se indica únicamente lo que puede contrastarse a nivel de metadatos:

| Modelo | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| ZGCM-1.5-27B (esta ficha, GGUF) | ~26,9B | no disponible | Apache 2.0 | GGUF (i1/imatrix) |
| Modelos comparables de ~27B | no disponible | no disponible | no disponible | no disponible |

No hay información suficiente para establecer comparaciones de rendimiento con modelos de la misma categoría.

## Limitaciones y advertencias

- La model card de esta cuantización no documenta sesgos conocidos del modelo base; se desconoce su comportamiento en dominios sensibles.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fiabilidad en la información disponible.
- Idiomas soportados limitados a inglés y chino según los metadatos; el rendimiento en castellano no está documentado y podría ser deficiente.
- La longitud de contexto real no está especificada; la etiqueta "long-context" no garantiza un valor concreto.
- Las cuantizaciones de muy baja precisión (IQ1, IQ2, Q2_K) degradan notablemente la calidad; el propio autor advierte "very low quality" en Q2_K_S y "for the desperate" en IQ1_S.
- La parte de visión requiere ficheros mmproj alojados en un repositorio distinto (ZGCM-1.5-27B-GGUF); no están incluidos en este repositorio.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original y de los datos de entrenamiento.
- El repositorio tiene 306,6 GB por la suma de todas las cuantizaciones; descargar solo los ficheros necesarios.
- No hay pipeline declarado ni resultados de benchmarks publicados en esta ficha.

## Enlaces

- Repositorio Hugging Face (esta cuantización): https://huggingface.co/mradermacher/ZGCM-1.5-27B-i1-GGUF
- Modelo base: https://huggingface.co/zgcagi/ZGCM-1.5-27B
- Cuantizaciones estáticas (incluye mmproj): https://huggingface.co/mradermacher/ZGCM-1.5-27B-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#ZGCM-1.5-27B-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/zgcagi/ZGCM-1.5-Data
- Guía de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Gráfico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
