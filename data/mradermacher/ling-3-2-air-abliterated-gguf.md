# mradermacher/Ling-3.2-air-abliterated-GGUF

## Resumen

Ling-3.2-air-abliterated-GGUF es la versión cuantizada en formato GGUF del modelo Ling-3.2-air-abliterated, un modelo de lenguaje de tipo Mixture of Experts (MoE) con 127.486.405.600 parámetros totales, derivado a su vez del modelo Ling-3.2-air mediante la técnica de abliteration (eliminación de la dirección de rechazo en el espacio de activaciones). La cuantización la publica mradermacher, un conocido empaquetador de modelos en GGUF, y el modelo base abliterado lo publica el usuario mrfakename. La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño en hardware de consumo mediante cuantización agresiva (desde Q2_K hasta Q8_0), con licencia MIT y soporte multimodal (archivos mmproj).

El modelo está etiquetado como "lucid", "moe", "abliterated" y "uncensored", y está pensado para conversación y despliegue local. La información pública disponible es escasa: la model card del repositorio GGUF es una plantilla estándar de mradermacher centrada en los archivos de cuantización, sin detalles sobre arquitectura interna, datos de entrenamiento, longitud de contexto o benchmarks. Por tanto, muchos campos de esta ficha se marcan como "no disponible" conforme a la política de no inventar datos.

El interés técnico principal es la combinación de un modelo MoE de ~127 mil millones de parámetros con cuantizaciones que van de 46,6 GB (Q2_K) a 135,7 GB (Q8_0), lo que lo sitúa en el rango de servidores con múltiples GPU o estaciones de trabajo de gama alta, no en el de una GPU de consumo individual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), según etiqueta del autor; detalles internos no disponibles |
| Parámetros totales | 127.486.405.600 (~127,5 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizado); modelo base en safetensors |
| Tamaño del repositorio | 866,6 GB |
| Modelo base | mrfakename/Ling-3.2-air-abliterated |
| Biblioteca | transformers |
| Descargas | 4.789 |
| Likes | 1 |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo de arquitectura Mixture of Experts (etiqueta "moe" en la model card) con aproximadamente 127,5 mil millones de parámetros totales. No se dispone de datos sobre el número de expertos, el número de parámetros activos por token, la dimensión oculta, el número de capas ni el mecanismo de atención. Tampoco hay información sobre la longitud de contexto nativa ni sobre innovaciones técnicas como decodificación especulativa o atención lineal.

Respecto al entrenamiento, no se han publicado en la información disponible los detalles del dataset, el número de tokens, la composición de los datos ni si hubo fases de RLHF, DPO u otras técnicas de alineación. Lo que sí se sabe es que el modelo base (mrfakename/Ling-3.2-air-abliterated) es una variante "abliterated" del modelo Ling-3.2-air, lo que implica una modificación post-entrenamiento orientada a eliminar la dirección de rechazo en las activaciones, reduciendo la tendencia del modelo a negarse a responder. Esta técnica no es un reentrenamiento completo, sino una intervención sobre los pesos que altera el comportamiento de rechazo sin cambiar la arquitectura ni el conocimiento subyacente.

## Capacidades

- Generación de texto conversacional en inglés, según la etiqueta "conversational" del repositorio.
- Capacidad multimodal: el repositorio incluye archivos mmproj (mmproj-Q8_0 y mmproj-f16), lo que indica soporte de entrada de imágenes en el modelo base, aunque no se detalla el alcance de esta capacidad.
- Comportamiento "uncensored": la abliteration reduce los rechazos, lo que puede ser útil en investigación sobre alineación y en aplicaciones creativas, pero también incrementa el riesgo de generar contenido inapropiado.
- No se dispone de información sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No se dispone de información sobre capacidades matemáticas o de generación de código específicas.
- Idiomas: la model card solo declara inglés; no hay evidencia de capacidades multilingües.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo abliterado permite estudiar cómo la eliminación de la dirección de rechazo afecta al comportamiento del modelo en comparación con el original, útil para equipos que investigan mecanismos de seguridad en LLM.
- Despliegue local en estaciones de trabajo con múltiples GPU: las cuantizaciones Q4_K_M (77,1 GB) y Q5_K_M (90,6 GB) permiten ejecutar el modelo en configuraciones de 2-4 GPU de 24-48 GB, adecuado para prototipado sin depender de APIs externas.
- Generación creativa sin restricciones de contenido: para escritura de ficción, guiones o contenido editorial donde los rechazos del modelo estándar resultan un obstáculo, el modelo abliterado ofrece menor fricción, siempre con revisión humana.
- Experimentación con modelos MoE de gran escala: permite a investigadores comparar el rendimiento de un MoE de ~127,5 mil millones de parámetros cuantizado frente a modelos densos de tamaño similar en tareas de razonamiento y generación.
- Evaluación de cuantizaciones: el repositorio ofrece desde Q2_K hasta Q8_0, lo que permite medir la degradación de calidad por nivel de cuantización en un modelo MoE grande, un caso de uso metodológico relevante.
- Procesamiento de documentos con imágenes: gracias a los archivos mmproj, puede emplearse en tareas de descripción de imágenes o extracción de información visual, aunque sin datos publicados sobre su precisión en estas tareas.
- Chatbot de propósito general en inglés para entornos controlados: con la licencia MIT, puede integrarse en productos internos sin restricciones de uso comercial, siempre que se asuma la falta de salvaguardas del modelo abliterado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada según cuantización (tamaño de archivo, más overhead de contexto y KV cache):
  - Q2_K: ~46,6 GB
  - Q3_K_S: ~55,2 GB
  - Q3_K_M: ~60,9 GB
  - Q3_K_L: ~66,1 GB
  - IQ4_XS: ~68,6 GB
  - Q4_K_S: ~72,5 GB
  - Q4_K_M: ~77,1 GB
  - Q5_K_S: ~88,0 GB
  - Q5_K_M: ~90,6 GB
  - Q6_K: ~104,9 GB (dividido en 3 partes)
  - Q8_0: ~135,7 GB (dividido en 3 partes)
  - mmproj-Q8_0: ~0,7 GB; mmproj-f16: ~1,0 GB (suplemento multimodal)
- GPU recomendadas: para Q4_K_M se necesitan al menos 2 GPU de 48 GB (A100 80GB, L40S, RTX 6000 Ada) o 4 GPU de 24 GB (RTX 4090, A10G). Para Q2_K cabría en 2 GPU de 24 GB con contexto reducido. No cabe en una única GPU de consumo.
- No es viable en una GPU de consumo individual (RTX 4090 de 24 GB) salvo con cuantizaciones extremas no incluidas en este repositorio y contexto muy limitado.
- Opciones de despliegue: llama.cpp y sus derivados (Ollama, LM Studio) por el formato GGUF; el modelo base en safetensors puede servirse con vLLM o TGI, aunque el repositorio GGUF está orientado a llama.cpp.
- Latencia y throughput: no disponibles. Al ser un MoE, el throughput dependerá del número de parámetros activos, dato no publicado.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ling-3.2-air-abliterated-GGUF (este) | ~127,5 mil millones (MoE) | no disponible | MIT | GGUF | Abliterado, multimodal (mmproj), cuantizaciones Q2-Q8 |
| Ling-3.2-air (original, no abliterado) | no disponible | no disponible | no disponible | safetensors | Modelo base sin modificar; conserva salvaguardas |
| mrfakename/Ling-3.2-air-abliterated | ~127,5 mil millones (MoE) | no disponible | MIT | safetensors | Versión abliterada sin cuantizar, origen de este GGUF |
| mradermacher/Ling-3.2-air-abliterated-i1-GGUF | ~127,5 mil millones (MoE) | no disponible | MIT | GGUF (imatrix) | Cuantizaciones ponderadas con imatrix, alternativa de mayor calidad |

No se dispone de datos de benchmarks para comparar el rendimiento real frente a estas alternativas. La comparativa se limita a parámetros, formato y licencia.

## Limitaciones y advertencias

- Modelo abliterado: la eliminación de la dirección de rechazo reduce las salvaguardas de seguridad. Puede generar contenido sensible, ofensivo o inapropiado sin filtros, lo que exige supervisión humana en cualquier despliegue en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; al ser un modelo conversacional sin datos de benchmarks, se desconoce su tasa de alucinación.
- Idiomas: solo se declara inglés; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Contexto: se desconoce la longitud de contexto nativa, lo que impide garantizar el rendimiento en conversaciones largas o documentos extensos.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo ni sobre el cumplimiento normativo en aplicaciones sensibles.
- Tamaño: con 127,5 mil millones de parámetros, el despliegue requiere hardware de gama alta; las cuantizaciones bajas (Q2_K, Q3_K) degradan la calidad de forma notable.
- Información escasa: la model card no documenta arquitectura interna, datos de entrenamiento ni parámetros activos, lo que dificulta evaluar su idoneidad para tareas específicas.
- Multimodalidad: la presencia de archivos mmproj sugiere soporte de visión, pero no se documenta su alcance ni su precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Ling-3.2-air-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/mrfakename/Ling-3.2-air-abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Ling-3.2-air-abliterated-i1-GGUF
- Página de descargas del autor: https://hf.tst.eu/model#Ling-3.2-air-abliterated-GGUF
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Gráfico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
