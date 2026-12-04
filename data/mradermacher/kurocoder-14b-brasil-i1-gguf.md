# mradermacher/KuroCoder-14B-Brasil-i1-GGUF

## Resumen

KuroCoder-14B-Brasil-i1-GGUF es una coleccion de cuantizaciones GGUF generadas por mradermacher a partir del modelo base engenho-ai/KuroCoder-14B-Brasil, un modelo de lenguaje de 14.770.033.664 parametros (aproximadamente 14,8 mil millones) especializado en codigo, ciberseguridad y sistemas embebidos, con soporte para portugues e ingles. El modelo pertenece a la "linha Kuro" del proyecto engenho-ai y esta publicado bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Este repositorio concreto no contiene pesos en formato safetensors, sino un conjunto de ficheros GGUF cuantizados con la tecnica i1 (imatrix) de mradermacher, que emplea un fichero de importancia matricial para preservar mejor la calidad en tasas de compresion agresivas. Se ofrecen 26 variantes que van desde IQ1_S (3,7 GB) hasta Q6_K (12,2 GB), lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con poca VRAM hasta estaciones de trabajo con aceleradores profesionales.

La relevancia de esta ficha radica en que facilita la evaluacion de un modelo de nicho (codigo y seguridad en portugues) en entornos de inferencia local mediante llama.cpp u Ollama, sin necesidad de infraestructura de servidores dedicada. El repositorio acumula 2.612 descargas y un tamano total de 171 GB, lo que refleja un interes moderado pero sostenido por parte de la comunidad lusofona de desarrollo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 14.770.033.664 (14,8 B) |
| Parametros activos | no disponible (no es MoE segun los datos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas fichero imatrix) |
| Idiomas soportados | portugues (pt), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base engenho-ai/KuroCoder-14B-Brasil en la documentacion proporcionada. Por el numero de parametros (14,8 B) y la nomenclatura habitual de la familia, se trata de un transformer decoder-only, pero no se confirma si emplea atencion lineal, decodificacion especulativa u otras innovaciones. Tampoco se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

Lo que si es verificable es el proceso de cuantizacion: mradermacher ha generado las variantes i1 utilizando un fichero de importancia matricial (imatrix) propio del modelo, lo que mejora la preservacion de pesos relevantes en cuantizaciones de baja tasa de bits. La model card indica que las cuantizaciones i1 se generaron con quantize_version 2 y output_tensor_quantised 1, y que los ficheros estaticos equivalentes estan disponibles en un repositorio hermano. No se mencionan tecnicas de atencion especulativa ni modos de razonamiento extendido.

## Capacidades

- Generacion de codigo en multiples lenguajes, con enfasis declarado en el dominio de programacion y en el contexto lusofono (portugues e ingles).
- Capacidades de ciberseguridad, segun las etiquetas del modelo (cybersecurity), orientadas a tareas de analisis y asistencia en seguridad.
- Soporte para programacion de sistemas embebidos (tag embedded).
- Conversacion multi-turno (tag conversational) y uso como asistente tecnico.
- Soporte de portugues e ingles como idiomas principales.
- No se documenta soporte explicito de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido con etiquetas think.
- Compatible con endpoints de inferencia (tag endpoints_compatible), lo que sugiere integracion con servidores tipo llama.cpp server u Ollama.

## Casos de uso

- Asistencia a desarrolladores lusofonos: el modelo puede responder dudas de programacion en portugues e ingles, lo que lo hace util para equipos de Brasil y Portugal que trabajan con documentacion tecnica en ambos idiomas.
- Revision de codigo en pipelines de CI/CD: con la cuantizacion Q4_K_M (9,1 GB) puede desplegarse en un servidor con una GPU de 12-16 GB y ejecutar analisis estatico asistido por LLM sobre diffs de pull requests.
- Formacion y tutoria en ciberseguridad: generar explicaciones de vulnerabilidades, ejemplos de exploits en entornos controlados y guias de mitigacion, aprovechando la especializacion declarada del modelo.
- Desarrollo de firmware y sistemas embebidos: asistencia en la generacion de codigo C/C++ para microcontroladores, con la ventaja de que las cuantizaciones pequenas (IQ2/IQ3, 4-7 GB) caben en portatiles con GPU integrada.
- Despliegue en local para equipos con hardware limitado: la variante IQ1_S (3,7 GB) permite ejecutar el modelo en GPUs de 6-8 GB, util para prototipado rapido sin conexion a la nube.
- Traduccion tecnica portugues-ingles: aunque no es un modelo de traduccion dedicado, su entrenamiento bilingue permite asistir en la localizacion de documentacion y comentarios de codigo.
- Chatbot de soporte interno para equipos de ingenieria: con la variante Q5_K_M (10,6 GB) se obtiene un equilibrio razonable entre calidad y huella de memoria para uso en estaciones de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de cuantizaciones no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas con otros modelos. Tampoco se aportan datos de perplejidad por variante de cuantizacion, mas alla de la referencia generica al grafico de ikawrakow sobre calidad relativa de tipos de cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3,7 GB (i1-IQ1_S) y 12,2 GB (i1-Q6_K), segun la variante elegida. Para contexto largo y offloading parcial, anadir 1-3 GB adicionales de margen.
- GPU recomendadas: RTX 4090 (24 GB) para las variantes Q5/Q6 con contexto amplio; RTX 4080/4070 Ti (12-16 GB) para Q4_K_M y Q5_K_S; RTX 3060/4060 (8-12 GB) para IQ3/IQ4; GPUs integradas o de 6 GB para IQ1/IQ2.
- Cabe en GPU de consumo: si, practicamente todas las variantes hasta Q5_K_M caben en GPUs de 12 GB o mas; las variantes IQ1 e IQ2 caben en GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp (recomendado por el formato GGUF), Ollama, LM Studio, text-generation-webui y servidores compatibles con la API de llama.cpp. No se documenta soporte nativo en vLLM ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependeran del hardware, del numero de capas offloaded a CPU y de la variante de cuantizacion.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de sus cuantizaciones, por lo que la comparacion se limita a parametros estructurales y disponibilidad. Se comparan alternativas de tamano similar orientadas a codigo.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| KuroCoder-14B-Brasil (i1-GGUF) | 14,8 B | no disponible | Apache 2.0 | GGUF (i1) | Especializado en codigo, ciberseguridad y embebidos; pt/en |
| Qwen2.5-Coder-14B | 14,7 B | 128 K (segun model card publica) | Apache 2.0 | safetensors, GGUF | Referencia habitual en generacion de codigo; multilingue amplio |
| DeepSeek-Coder-V2-Lite | 15,7 B (MoE, 2,4 B activos) | 128 K (segun model card publica) | DeepSeek License | safetensors, GGUF | MoE con menor coste de inferencia por token |
| CodeLlama-13B | 13 B | 16 K (segun model card publica) | Llama 2 Community | safetensors, GGUF | Modelo de codigo con licencia mas restrictiva |

Nota: los datos de contexto y licencia de los modelos comparados provienen de sus model cards publicas y no han sido verificados en esta ficha mas alla de la informacion general disponible. No se incluyen metricas de rendimiento porque no hay benchmarks publicados para KuroCoder en la informacion consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse principalmente con datos de codigo y en pt/en, es probable que presente sesgos hacia esos dominios y un rendimiento inferior en otros idiomas.
- Riesgo de alucinacion: inherente a los modelos de 14 B; en tareas de ciberseguridad, las respuestas generadas deben validarse manualmente antes de su uso.
- Limitaciones de contexto o idioma: solo se declaran portugues e ingles; el rendimiento en castellano u otros idiomas no esta garantizado. La longitud de contexto no se especifica, lo que impide planificar despliegues con ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, pero se recomienda conservar los avisos de atribucion y revisar la licencia del modelo base por si hubiera condiciones adicionales no reflejadas en la model card.
- Caveats para produccion: las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad (la propia model card las describe como "for the desperate" o "mostly desperate"); para produccion se recomienda Q4_K_M o superior. Ademas, el formato GGUF no es compatible con vLLM o TGI, lo que limita el despliegue en infraestructuras de alto throughput basadas en esos servidores.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/KuroCoder-14B-Brasil-i1-GGUF
- Modelo base: https://huggingface.co/engenho-ai/KuroCoder-14B-Brasil
- Cuantizaciones estaticas del mismo modelo: https://huggingface.co/mradermacher/KuroCoder-14B-Brasil-GGUF
- Pagina de descargas y vision general: https://hf.tst.eu/model#KuroCoder-14B-Brasil-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de modelos de mradermacher: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/
