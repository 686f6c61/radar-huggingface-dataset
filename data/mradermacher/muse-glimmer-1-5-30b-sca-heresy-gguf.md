# mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF

## Resumen

Muse-Glimmer-1.5-30B-SCA-heresy-GGUF es una version cuantizada en formato GGUF del modelo MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy, un modelo conversacional de aproximadamente 27.850 millones de parametros (etiquetado comercialmente como 30B) derivado de la familia Muse-Glimmer 1.5. La cuantizacion la realiza mradermacher, un autor conocido en el ecosistema de Hugging Face por publicar versiones GGUF de modelos open source para su uso en llama.cpp y herramientas compatibles.

El modelo base pertenece a la categoria de modelos "abliterated" o "decensored": se ha modificado el comportamiento de rechazo del modelo original mediante tecnicas de abliteration, de modo que responde a peticiones que un modelo alineado convencional rechazaria. La ficha del repositorio incluye etiquetas como heretic, uncensored, decensored y abliterated, y declara licencia Apache 2.0.

Su relevancia actual es limitada pero especifica: ofrece una via para desplegar localmente un modelo de ~28B parametros sin censura en hardware de consumo o servidores modestos, gracias a la disponibilidad de cuantizaciones desde Q2_K (10,8 GB) hasta Q8_0 (29,7 GB), ademas de un modulo multimodal (mmproj) que sugiere capacidades de vision en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer; no se detalla en la informacion proporcionada) |
| Parametros totales | 27.854.794.240 (~27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, mmproj-Q8_0, mmproj-f16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy: no se especifica si emplea atencion estandar, atencion lineal, arquitectura hibrida o Mixture of Experts. El recuento de parametros (27,85B) y la presencia de un modulo multimodal mmproj indican un modelo de lenguaje de gran tamano con capacidad de vision, pero no se proporcionan datos sobre el numero de capas, dimensiones de atencion ni longitud de contexto nativa.

Respecto al entrenamiento, la model card no documenta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO. La unica informacion relevante es que el modelo ha sido sometido a un proceso de "abliteration" (eliminacion de la direccion de rechazo en los pesos) para producir la variante "heresy", lo que explica las etiquetas uncensored, decensored y abliterated. Este proceso tipicamente degrada parcialmente el rendimiento en tareas de seguridad y puede afectar a la coherencia general, aunque no se aportan mediciones al respecto.

## Capacidades

- Generacion de texto conversacional en ingles, segun el pipeline declarado (conversational) y la etiqueta de idioma.
- Capacidades multimodales: el repositorio incluye ficheros mmproj (Q8_0 y f16), lo que indica soporte de entrada de imagenes en el modelo base, aunque no se detalla el alcance.
- Comportamiento sin censura (abliterated): responde a peticiones que modelos alineados rechazarian.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando sus respuestas con las del modelo original no modificado, algo util para equipos que investigan jailbreaks y robustez de salvaguardas.
- Despliegue local en estaciones de trabajo con GPU de consumo: las cuantizaciones Q4_K_M (17 GB) o Q5_K_M (19,9 GB) permiten ejecutar un modelo de ~28B en GPUs como la RTX 4090 (24 GB) mediante llama.cpp u Ollama, sin depender de APIs externas.
- Generacion creativa sin restricciones editoriales: escritores y creadores que necesitan explorar narrativas oscuras o controvertidas pueden usar el modelo en local para borradores que un modelo censurado rechazaria.
- Procesamiento de documentos e imagenes en local: el modulo mmproj habilita el analisis de imagenes junto con texto en entornos aislados, util para prototipos de vision-lenguaje sin conexion a la nube.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 11 niveles de cuantizacion, lo que permite a investigadores medir el impacto de la compresion en perplejidad y calidad de respuesta sobre un mismo modelo base.
- Chatbot de proposito general en ingles para entornos de pruebas: con la etiqueta conversational y el formato GGUF, puede integrarse rapidamente en interfaces tipo chat para validar flujos de producto antes de invertir en modelos mayores.
- Base para fine-tuning posterior: al estar bajo licencia Apache 2.0 y disponible en safetensors en el modelo base, puede servir como punto de partida para ajustes especificos de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~10,8 GB; Q3_K_M ~13,8 GB; IQ4_XS ~15,4 GB; Q4_K_M ~17,0 GB; Q5_K_M ~19,9 GB; Q6_K ~23,0 GB; Q8_0 ~29,7 GB. A estas cifras hay que sumar el modulo mmproj (2,2-3,9 GB) si se usa la parte multimodal y el espacio para la cache KV.
- GPU recomendadas: para Q8_0 o Q6_K, GPUs de 32-48 GB (A100 40GB, RTX A6000, L40S); para Q4_K_M o Q5_K_M, RTX 4090 (24 GB) o A100 40GB; para Q2_K o Q3_K, GPUs de 16 GB como RTX 4080 o RTX 4060 Ti 16GB.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con Q2_K o Q3_K, con perdida notable de calidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, KoboldCpp y cualquier runtime compatible con GGUF; tambien es posible usar vLLM o TGI con el modelo base en safetensors, aunque no con los ficheros GGUF.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-SCA-heresy-GGUF (este) | ~27,85B | no disponible | Apache 2.0 | GGUF | Variante abliterated, solo ingles |
| MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy (base) | ~27,85B | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF (imatrix) | Cuantizaciones ponderadas del mismo base |
| Otros modelos abliterated de ~30B (p. ej. variantes de Llama o Qwen) | ~30B | variable | variable | GGUF | No se dispone de datos concretos en la informacion proporcionada |

La comparativa con alternativas de la misma categoria (modelos abliterated de ~30B) no puede completarse con datos verificados a partir de la informacion disponible; se recomienda consultar el repositorio base para confirmar la familia de origen.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo reduce las salvaguardas de seguridad y puede producir contenido inapropiado, ofensivo o peligroso sin aviso; no es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Solo ingles: los metadatos declaran unicamente el idioma en, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como todo LLM de ~28B sin datos de benchmark, puede inventar hechos, citas y codigo.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es un derivado modificado y el usuario debe verificar que el modelo original cumple las condiciones de la licencia y de los datos de entrenamiento subyacentes.
- Sin datos de contexto: se desconoce la longitud de ventana nativa, lo que dificulta planificar casos de uso con documentos largos.
- Cuantizaciones agresivas (Q2_K, Q3_K) degradan notablemente la calidad; para produccion se recomienda Q4_K_M o superior.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicacion reciente y sin validacion comunitaria extensa.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su soporte en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-GGUF
- Modelo base: https://huggingface.co/MuXodious/Muse-Glimmer-1.5-30B-SCA-heresy
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-SCA-heresy-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-SCA-heresy-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Solicitudes de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
