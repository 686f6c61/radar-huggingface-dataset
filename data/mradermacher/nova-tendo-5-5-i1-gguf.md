# mradermacher/NOVA-Tendo-5.5-i1-GGUF

## Resumen

NOVA-Tendo-5.5-i1-GGUF es una colección de cuantizaciones GGUF del modelo base NOVA-Tendo-5.5, publicada por el usuario mradermacher, conocido en el ecosistema por generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base lo desarrolla cortex-ai-nova y cuenta con aproximadamente 31.200 millones de parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de tamaño medio-grande.

Esta ficha describe específicamente el repositorio de cuantizaciones, no el modelo original. Las cuantizaciones se han generado con el método i1 (imatrix) de mradermacher, que utiliza un fichero de importancia de pesos para mejorar la calidad de las versiones de baja precisión. El repositorio ofrece un abanico amplio de tipos de cuantización, desde IQ1_S de 7,7 GB hasta Q6_K de 26,1 GB, lo que permite desplegar el modelo en hardware muy diverso.

La relevancia de esta publicación radica en que facilita el uso local del modelo base en equipos de consumo, algo imposible con los pesos completos en precisión original. Sin embargo, la información pública disponible sobre el modelo base es muy limitada: no se detallan arquitectura interna, datos de entrenamiento ni resultados de benchmarks, por lo que muchas especificaciones quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer, no confirmado) |
| Parametros totales | 31.221.488.576 (~31,2 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K, i1-Q2_K_S, i1-IQ3_XXS, i1-IQ3_XS, i1-IQ3_M, i1-IQ3_S, i1-Q3_K_S, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_K_S, i1-Q4_0, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en, zh |
| Licencia | MIT |
| Formato de pesos | GGUF (con fichero imatrix adicional) |

## Arquitectura y entrenamiento

No se dispone de información pública sobre la arquitectura del modelo base NOVA-Tendo-5.5 en la documentación proporcionada. El recuento de parámetros (~31,2 B) sugiere un transformer denso de gran tamaño, pero no se confirma si emplea mezcla de expertos, atención lineal u otras variantes. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización: mradermacher ha generado las versiones i1 utilizando un fichero imatrix (NOVA-Tendo-5.5.imatrix.gguf, 0,2 GB) que pondera la importancia de los pesos durante la cuantización. Este método produce, según el autor, cuantizaciones de mayor calidad que las estáticas equivalentes, especialmente en rangos bajos. El repositorio incluye además un conjunto de cuantizaciones estáticas en un repositorio hermano (NOVA-Tendo-5.5-GGUF) para quienes prefieran ese formato.

## Capacidades

- Generación de texto conversacional: el tag "conversational" del Hub indica que el modelo base está orientado a diálogo multi-turno.
- Soporte multilingüe limitado a inglés (en) y chino (zh) según los metadatos del modelo.
- Compatibilidad con endpoints: el tag "endpoints_compatible" sugiere que puede servirse a través de infraestructura de inferencia estándar.
- No hay información disponible sobre tool calling, function calling, capacidades de agente, visión, audio, modo de razonamiento extendido ni otras capacidades especiales.
- Las cuantizaciones conservan las capacidades del modelo base en la medida en que la precisión reducida lo permite; las versiones IQ1 e IQ2 degradan notablemente la calidad.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: usando la cuantización i1-Q4_K_M (19,6 GB) el modelo cabe en GPUs con 24 GB de VRAM como la RTX 4090, permitiendo conversación local sin conexión a servicios en la nube.
- Servicio de chat en inglés o chino: dado que los idiomas declarados son en y zh, es adecuado para asistentes conversacionales en esos dos idiomas, no así en castellano.
- Prototipado e investigación: la licencia MIT y la disponibilidad de cuantizaciones de todos los tamaños permiten experimentar con el modelo en distintos regímenes de precisión y medir el impacto en calidad.
- Inferencia en CPU con llama.cpp: las versiones IQ2 e IQ3 (9-15 GB) pueden ejecutarse en equipos sin GPU dedicada, con throughput reducido pero funcional para tareas por lotes.
- Evaluación comparativa de cuantizaciones: el repositorio ofrece más de veinte variantes del mismo modelo, útil para estudiar la curva calidad/tamaño con el fichero imatrix incluido.
- Integración en pipelines de generación de texto autoalojados: mediante llama.cpp u Ollama, puede servir como componente de generación en aplicaciones que requieran soberanía del dato y no puedan usar APIs externas.
- Fine-tuning posterior sobre el modelo base: quien necesite adaptar el modelo puede partir de los pesos originales (no de estas cuantizaciones) y luego cuantizar con el imatrix proporcionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización: IQ1_S ~7,7 GB; IQ2_M ~11,4 GB; IQ3_S ~14,5 GB; IQ4_XS ~17,5 GB; Q4_K_M ~19,6 GB; Q5_K_M ~22,7 GB; Q6_K ~26,1 GB (cifras de tamaño de fichero; la VRAM necesaria añade overhead de contexto y caché KV).
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; RTX 3090 (24 GB) equivalente; A100 40/80 GB y H100 para las versiones Q6_K con contexto largo; GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) para IQ3_S e IQ4_XS.
- Cabe en GPU de consumo: sí, desde IQ1_S (8 GB) hasta Q5_K_M (24 GB) según el modelo de tarjeta.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o text-generation-webui). vLLM y TGI no consumen GGUF de forma nativa, por lo que requerirían los pesos originales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento del modelo base ni de alternativas comparables de la misma categoría, por lo que no es posible establecer una comparación rigurosa con otros modelos de ~30 B.

## Limitaciones y advertencias

- La información pública sobre el modelo base es mínima: se desconocen arquitectura, contexto, datos de entrenamiento y rendimiento, lo que dificulta evaluar su idoneidad para producción.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano, por lo que su uso en español no está garantizado.
- Las cuantizaciones de baja precisión (IQ1, IQ2, Q2_K_S) degradan la calidad de forma notable; el propio autor las etiqueta como "for the desperate" o "very low quality".
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para este modelo.
- Licencia MIT: permite uso comercial y modificación, pero conviene verificar la licencia del modelo base original en su repositorio (cortex-ai-nova/NOVA-Tendo-5.5) por si impusiera condiciones adicionales.
- El repositorio ocupa 346,2 GB en total; descargar todas las cuantizaciones no es práctico, conviene seleccionar una sola variante.
- No hay información sobre sesgos conocidos ni sobre mitigaciones aplicadas durante el entrenamiento.

## Enlaces

- Repositorio de cuantizaciones i1: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-i1-GGUF
- Modelo base: https://huggingface.co/cortex-ai-nova/NOVA-Tendo-5.5
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/NOVA-Tendo-5.5-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#NOVA-Tendo-5.5-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Peticiones de cuantización: https://huggingface.co/mradermacher/model_requests
- Análisis de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
