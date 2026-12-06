# mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF

## Resumen

Laguna-S-2.1-Uncensored-Heretic-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo llmfan46/Laguna-S-2.1-Uncensored-Heretic. Se trata de una variante "abliterated" o "decensored" del modelo Laguna-S-2.1, en la que se ha eliminado total o parcialmente el alineamiento de seguridad del modelo original, de ahi las etiquetas heretic, uncensored, decensored y abliterated. El resultado es un modelo conversacional que responde sin las restricciones tipicas de los modelos ajustados con RLHF.

El modelo cuenta con aproximadamente 117.560 millones de parametros (segun los pesos en safetensors del modelo base), lo que lo situa en la categoria de modelos grandes tipo ~120B. Las cuantizaciones i1 (imatrix) que ofrece mradermacher cubren un rango amplio de tamanos, desde 23,9 GB en IQ1_S hasta 96,7 GB en Q6_K, lo que permite desplegarlo en configuraciones de hardware muy distintas, desde estaciones de trabajo con una sola GPU hasta servidores multi-GPU.

La relevancia de esta ficha radica en que combina un modelo de gran tamano con cuantizaciones optimizadas mediante imatrix, lo que facilita su ejecucion en llama.cpp y otros runners compatibles con GGUF. Es importante senalar que la model card no documenta arquitectura detallada, datos de entrenamiento ni benchmarks, por lo que muchos datos tecnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, inferido del uso de transformers y GGUF) |
| Parametros totales | 117.561.977.600 (~117,6B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K; ademas de imatrix y quants estaticos en el repo hermano |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la model card proporcionada. Por el uso de la libreria transformers y la existencia de pesos en safetensors con 117,6B de parametros, se infiere una arquitectura transformer de gran escala, pero no se confirma si emplea atencion lineal, mezcla de expertos (MoE) u otras variantes. El modelo base es llmfan46/Laguna-S-2.1-Uncensored-Heretic, una variante abliterated/decensored de Laguna-S-2.1.

El proceso de cuantizacion realizado por mradermacher emplea imatrix (importance matrix), lo que permite generar cuantizaciones de baja precision con mejor calidad relativa que las cuantizaciones estaticas equivalentes. La model card incluye la matriz de importancia (imatrix.gguf, 0,8 GB) para que otros usuarios puedan generar sus propias cuantizaciones. No se documentan en la informacion disponible los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO; el proceso de abliteration del modelo base tampoco se detalla.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a dialogos multi-turno.
- Respuestas sin el alineamiento de seguridad habitual (uncensored/abliterated), lo que implica menor rechazo a peticiones que los modelos estandar rechazarian.
- Compatibilidad con vLLM y con el ecosistema transformers, segun las etiquetas del repositorio.
- Ejecucion mediante llama.cpp y runners compatibles con GGUF gracias a las cuantizaciones i1.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar el comportamiento de un modelo sin salvaguardas, comparando sus respuestas con las del modelo original para analizar el efecto de la abliteration en dominios sensibles.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los modelos alineados suelen rechazar o suavizar el contenido.
- Despliegue en local con hardware limitado: las cuantizaciones de menor tamano (IQ1_S, 23,9 GB; IQ2_M, 38,5 GB) permiten ejecutar un modelo de ~117B en estaciones de trabajo con una o dos GPU de gran memoria, algo inviable con los pesos completos.
- Experimentacion con cuantizacion imatrix: la disponibilidad de la imatrix y de 24 variantes de cuantizacion permite comparar calidad y velocidad entre niveles de precision en un mismo modelo.
- Analisis de sesgos y contenido danino: util como herramienta de red teaming para generar respuestas que otros modelos filtrarian y evaluar la robustez de sistemas de moderacion.
- Fine-tuning posterior o destilacion: el modelo base en safetensors puede servir como punto de partida para ajustes especificos, aunque las cuantizaciones GGUF no son adecuadas para entrenamiento.
- Prototipado de asistentes conversacionales en ingles: para entornos controlados donde el operador asume la responsabilidad del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion, mas overhead de contexto):
  - i1-IQ1_S: ~24 GB de pesos; requiere al menos ~26-30 GB de VRAM.
  - i1-IQ2_M: ~38,5 GB; requiere ~42-45 GB.
  - i1-Q3_K_M: ~56,3 GB; requiere ~60-65 GB.
  - i1-Q4_K_M: ~71,3 GB; requiere ~76-82 GB.
  - i1-Q5_K_M: ~83,6 GB; requiere ~88-95 GB.
  - i1-Q6_K: ~96,7 GB; requiere ~102-110 GB.
- GPU recomendadas: configuraciones multi-GPU para los cuants grandes (2x A100 80GB, 2x H100 80GB, 4x RTX 4090 24GB para cuants bajos). Para IQ1_S e IQ2_M puede bastar una A100 80GB o una H100 80GB con margen.
- Cabe en consumer GPU: solo las cuantizaciones mas bajas (IQ1_S, IQ1_M, IQ2_XXS) en configuraciones de 2-4 GPU consumer de 24 GB; el resto requiere GPUs de centro de datos o descarga a CPU/RAM.
- Opciones de despliegue: llama.cpp, Ollama (importando el GGUF), runners compatibles con GGUF; vLLM segun la etiqueta del repositorio (aunque vLLM suele requerir safetensors, no GGUF, por lo que conviene verificar).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la informacion proporcionada que permitan una comparativa rigurosa con alternativas de la misma categoria. Se indica "no disponible".

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Laguna-S-2.1-Uncensored-Heretic-i1-GGUF (este) | ~117,6B | no disponible | openmdw-1.1 | GGUF |
| llmfan46/Laguna-S-2.1-Uncensored-Heretic (base) | ~117,6B | no disponible | openmdw-1.1 | safetensors |
| Alternativas de ~120B abliterated | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo uncensored/abliterated: carece de las salvaguardas de seguridad habituales, por lo que puede generar contenido ofensivo, ilegal o danino. No apto para despliegues publicos sin moderacion externa.
- Riesgo de alucinacion: no documentado, pero inherente a los modelos de lenguaje de gran escala; la ausencia de benchmarks impide cuantificarlo.
- Idioma: solo ingles segun la etiqueta; el rendimiento en castellano no esta garantizado.
- Licencia openmdw-1.1: es necesario revisar los terminos exactos para uso comercial, ya que la model card no detalla restricciones adicionales.
- Sin datos de arquitectura ni de entrenamiento: dificulta evaluar el modelo con rigor y reproducir resultados.
- El proceso de abliteration puede degradar capacidades generales (razonamiento, codigo) respecto al modelo original; no hay benchmarks que lo confirmen o desmientan.
- Las cuantizaciones de baja precision (IQ1, IQ2, Q2_K) sufren perdida notable de calidad; la propia model card advierte "very low quality" o "for the desperate" en varias de ellas.
- Repositorio de gran tamano (1237,6 GB): la descarga de todas las variantes es costosa; conviene seleccionar solo el cuant necesario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/Laguna-S-2.1-Uncensored-Heretic
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/Laguna-S-2.1-Uncensored-Heretic-GGUF
- Pagina de descarga del autor: https://hf.tst.eu/model#Laguna-S-2.1-Uncensored-Heretic-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
