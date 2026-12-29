# mradermacher/Nezou-2.0-35B-A3B-GGUF

## Resumen

Nezou-2.0-35B-A3B-GGUF es la version cuantizada en formato GGUF del modelo Nezou-2.0-35B-A3B, publicada por el usuario mradermacher a partir del modelo base dancingfrog/Nezou-2.0-35B-A3B. Se trata de un modelo de lenguaje de arquitectura MoE (Mixture of Experts) con capacidades multimodales de vision-lenguaje, etiquetado como modelo "abliterated" (abliteracion de pesos para eliminar comportamientos de rechazo) y orientado a conversacion y razonamiento.

El modelo base procede de la familia Qwen4 según las etiquetas de la model card (qwen4_moe), lo que situa su arquitectura dentro de los transformers MoE de nueva generacion. Los metadatos del Hub indican 56.376.690.560 parametros totales, mientras que la nomenclatura del nombre (35B-A3B) sugiere aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque esta correspondencia no se detalla de forma explicita en la informacion disponible.

Este repositorio es relevante ahora porque ofrece cuantizaciones estaticas listas para su uso en herramientas de inferencia local (llama.cpp, Ollama y derivados) en un rango de 25,7 GB (Q2_K) a 60,4 GB (Q8_0), junto con los adaptadores multimodales mmproj necesarios para procesar imagenes. No se han publicado datos de benchmarks ni resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) sobre transformer, multimodal vision-language; etiqueta qwen4_moe |
| Parametros totales | 56.376.690.560 (segun metadatos del Hub); el nombre indica 35B-A3B |
| Parametros activos | 3B (segun la nomenclatura A3B del nombre; no confirmado en documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0 (cuantizaciones estaticas); mmproj en Q8_0 y f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible apenas describe la arquitectura: las etiquetas de la model card indican que se trata de un modelo MoE (qwen4_moe) multimodal de vision-lenguaje, con capacidad conversacional y de razonamiento, y con pesos sometidos a abliteracion (eliminacion de la direccion de rechazo). El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

La innovacion destacable de este repositorio concreto es la disponibilidad de cuantizaciones estaticas GGUF, junto con dos variantes de adaptador multimodal (mmproj-Q8_0 de 0,7 GB y mmproj-f16 de 1,0 GB) que permiten la inferencia sobre imagenes en entornos compatibles con llama.cpp. El autor indica que las cuantizaciones ponderadas o con matriz de importancia (imatrix) no estan disponibles en el momento de la publicacion.

## Capacidades

- Generacion de texto en ingles con modo conversacional.
- Razonamiento (etiqueta reasoning; la model card no detalla si emplea etiquetas think).
- Capacidades multimodales de vision-lenguaje mediante los adaptadores mmproj incluidos.
- Soporte de cuantizacion variada para ejecucion en local con llama.cpp y herramientas compatibles.
- Comportamiento "abliterated": los pesos han sido modificados para reducir los rechazos del modelo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Otras capacidades especiales (audio, thinking mode explicito): no disponible.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en estaciones de trabajo con GPUs de gama alta o en servidores con multiples GPUs, usando cuantizaciones Q4_K_M (36,7 GB) para equilibrar calidad y velocidad en conversaciones multi-turno.
- Analisis de imagenes en entornos sin nube: los adaptadores mmproj permiten procesar imagenes y generar descripciones o respuestas en ingles, util en flujos de trabajo con requisitos de privacidad donde no se puede enviar datos a APIs externas.
- Experimentacion en investigacion sobre abliteracion: el modelo sirve como caso de estudio para evaluar como la eliminacion de la direccion de rechazo afecta a la calidad conversacional y a la seguridad del modelo.
- Despliegue en pipelines de inferencia con llama.cpp: las cuantizaciones GGUF estaticas permiten integrar el modelo en aplicaciones basadas en llama.cpp o servidores compatibles, sin necesidad de conversiones adicionales.
- Evaluacion comparativa de cuantizaciones: el rango de Q2_K (25,7 GB) a Q8_0 (60,4 GB) permite medir la degradacion de calidad y el impacto en memoria y latencia en hardware concreto.
- Prototipado de aplicaciones de razonamiento en ingles: el modelo puede utilizarse como backend para tareas de razonamiento y generacion de texto en entornos de desarrollo, aprovechando la naturaleza MoE para reducir el coste computacional por token si se confirma el dato de 3B activos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q2_K ~26 GB; Q3_K_M ~30 GB; Q4_K_S ~35 GB; Q4_K_M ~37 GB; Q5_K_M ~42 GB; Q6_K ~52 GB; Q8_0 ~60 GB, mas 0,7-1,0 GB adicionales para el adaptador mmproj si se usa vision.
- GPU recomendadas: A100 (80 GB) para Q6_K y Q8_0; H100 (80 GB) para las cuantizaciones mayores; A6000/RTX 6000 Ada (48 GB) para Q4_K_M y Q5_K_M; RTX 4090 (24 GB) no alcanza ninguna de las cuantizaciones estaticas publicadas.
- Cabida en GPU consumer: no cabe integra en una RTX 4090 (24 GB) ni en tarjetas de 32 GB; requiere al menos una GPU de 40-48 GB o reparto entre varias GPUs.
- Opciones de despliegue: llama.cpp, Ollama y otros motores compatibles con GGUF; el adaptador mmproj requiere soporte multimodal de llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nezou-2.0-35B-A3B-GGUF | 56,38B totales (nombre: 35B-A3B) | no disponible | sin benchmarks publicados | Apache 2.0 | GGUF en Hugging Face |
| dancingfrog/Nezou-2.0-35B-A3B | no disponible | no disponible | sin benchmarks publicados | Apache 2.0 | pesos completos en safetensors en Hugging Face |
| Otros cuantizadores GGUF de mradermacher (p. ej. familias Qwen MoE) | varian | varian | no disponible | segun modelo base | GGUF en Hugging Face |

No se dispone de datos de benchmarks ni de parametros de modelos comparables en la informacion proporcionada, por lo que la comparativa queda limitada a la relacion entre el modelo base y su version cuantizada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; la abliteracion puede alterar el comportamiento y reducir la cautela del modelo ante peticiones sensibles.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones publicadas.
- Limitaciones de idioma: el modelo esta declarado solo en ingles; no se garantiza un rendimiento correcto en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y los terminos del modelo base dancingfrog/Nezou-2.0-35B-A3B antes de su uso en produccion.
- Requisitos de memoria elevados: la cuantizacion mas pequena (Q2_K) ocupa 25,7 GB, por lo que no es viable en GPUs de 24 GB ni en configuraciones domesticas convencionales.
- Cuantizaciones estaticas sin imatrix: el autor advierte de que las cuantizaciones ponderadas o imatrix no estan disponibles, lo que puede implicar mayor perdida de calidad en las cuantizaciones bajas (Q2_K, Q3_K).
- No hay informacion sobre longitud de contexto, soporte de tool calling, agentes ni benchmarks; cualquier decision de produccion deberia acompanarse de evaluaciones propias.
- La correspondencia entre 56,38B de parametros en el Hub y el nombre 35B-A3B no esta explicada en la documentacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Nezou-2.0-35B-A3B-GGUF
- Modelo base: https://huggingface.co/dancingfrog/Nezou-2.0-35B-A3B
- Pagina de resumen del cuantizador: https://hf.tst.eu/model#Nezou-2.0-35B-A3B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (README de referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- nethype GmbH: https://www.nethype.de/
