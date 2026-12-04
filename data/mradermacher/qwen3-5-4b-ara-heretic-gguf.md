# mradermacher/Qwen3.5-4B-ARA-heretic-GGUF

## Resumen

Qwen3.5-4B-ARA-heretic-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo richardyoung/Qwen3.5-4B-ARA-heretic, un derivado del Qwen3.5-4B de Alibaba al que se le ha aplicado una tecnica de eliminacion de rechazos (abliteration o decensoring). El trabajo de cuantizacion lo firma mradermacher, que publica versiones estaticas listas para su uso con llama.cpp y herramientas compatibles. El modelo base conserva la arquitectura del Qwen3.5-4B original, con 4.205.751.296 parametros segun los pesos en safetensors, pero modifica el comportamiento de rechazo para reducir las negativas ante peticiones que el modelo original bloquearia.

La relevancia de esta publicacion radica en que ofrece un modelo de 4B con supresion de rechazos en un formato ligero y ejecutable en hardware de consumo, lo que lo hace atractivo para investigacion en seguridad de IA, red-teaming y evaluacion de alineamiento. El autor del modelo base, Richard J. Young, lo distribuye bajo acceso condicionado con un formulario de solicitud orientado a investigacion, mientras que la licencia declarada es Apache 2.0 heredada del Qwen3.5-4B original. La cuantizacion de mradermacher elimina esa barrera de acceso condicionado al redistribuir los pesos en GGUF.

El repositorio incluye un abanico amplio de cuantizaciones, desde Q2_K de 2,0 GB hasta f16 de 8,5 GB, ademas de suplementos multimodales mmproj en Q8_0 y f16, lo que sugiere que el modelo base incorpora capacidad de vision. La fecha de creacion del repositorio es el 6 de noviembre de 2026 y la ultima actualizacion el 27 de noviembre de 2026, con unas 2108 descargas acumuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B; detalles de capas y atencion no disponibles) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros. Sobre ese modelo se aplico un proceso de abliteration o decensoring, una tecnica que identifica y modifica las direcciones de activacion asociadas al comportamiento de rechazo para reducir la probabilidad de que el modelo se niegue a responder. El resultado se etiqueta como heretic, uncensored, decensored y abliterated. El autor del modelo base declara que el proceso es reproducible y lo enmarca en investigacion de seguridad de IA.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original Qwen3.5-4B, ya que la model card proporcionada no incluye esos datos. Tampoco se documentan innovaciones tecnicas especificas del proceso de abliteration mas alla de su caracter reproducible. La presencia de archivos mmproj en el repositorio indica que el modelo base incorpora un proyector multimodal, lo que apunta a capacidad de vision, aunque no se detalla la arquitectura de ese componente.

## Capacidades

- Generacion de texto conversacional en ingles, con el comportamiento de rechazo reducido respecto al modelo original.
- Capacidad multimodal probable (vision) segun la presencia de suplementos mmproj, aunque no se documenta el alcance exacto.
- Razonamiento y respuesta a instrucciones heredados del Qwen3.5-4B base.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues limitadas al ingles segun la etiqueta de idioma declarada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de IA: el modelo permite estudiar como se comporta un modelo con rechazos eliminados frente a peticiones sensibles, comparandolo con el Qwen3.5-4B original para analizar el efecto de la abliteration en las respuestas.
- Red-teaming y evaluacion de alineamiento: util para construir conjuntos de pruebas adversarias y medir la robustez de filtros y salvaguardas en pipelines propios.
- Experimentacion personal en hardware de consumo: las cuantizaciones Q4_K_S y Q4_K_M (2,7 y 2,8 GB) caben en GPUs de gama media y permiten ejecutar el modelo localmente con llama.cpp u Ollama.
- Docencia y cursos sobre modelos de lenguaje: sirve para ilustrar tecnicas de cuantizacion, formatos GGUF y diferencias entre modelos alineados y no alineados.
- Prototipado de asistentes conversacionales en ingles: el modelo puede gestionar dialogos multi-turno basicos, aunque la longitud de contexto no esta documentada y conviene validarla antes de usarlo en produccion.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece doce variantes de cuantizacion mas dos mmproj, lo que facilita estudios de degradacion de calidad frente a tamano, usando la grafica de perplejidad referenciada en la model card.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0 GB (Q2_K) hasta 8,5 GB (f16); las variantes recomendadas Q4_K_S y Q4_K_M requieren en torno a 2,7-2,8 GB de pesos mas overhead de contexto.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 y GPUs de datacenter como A100 o H100 para las variantes de mayor precision; cualquier GPU con 4 GB o mas puede ejecutar las cuantizaciones Q4.
- Cabe en GPU de consumo: si, practicamente en todas las GPU modernas con 4 GB o mas de VRAM, e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF; los suplementos mmproj permiten inferencia multimodal en runtimes que los soporten.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-ARA-heretic-GGUF (este) | 4,2B | no disponible | Apache 2.0 | GGUF | Rechazos eliminados, multimodal probable |
| richardyoung/Qwen3.5-4B-ARA-heretic | 4,2B | no disponible | Apache 2.0 | safetensors | Modelo base con acceso condicionado |
| Qwen/Qwen3.5-4B | 4,2B | no disponible | Apache 2.0 | safetensors | Modelo original alineado, con rechazos |

La comparativa con alternativas de otros autores no esta disponible en la informacion proporcionada; los unicos modelos documentados son la cadena de derivacion del propio modelo.

## Limitaciones y advertencias

- La eliminacion de rechazos puede producir respuestas daninas, sesgadas o inapropiadas; el modelo no debe desplegarse en produccion sin salvaguardas externas.
- Riesgo elevado de alucinacion, comun en modelos de 4B y agravado por la perdida de calidad en cuantizaciones bajas como Q2_K o Q3_K_S.
- El modelo solo declara soporte de ingles; su rendimiento en castellano u otros idiomas no esta garantizado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base se distribuye con acceso condicionado y un formulario que restringe el uso a investigacion; la redistribucion en GGUF puede entrar en conflicto con esas condiciones, por lo que conviene revisar los terminos antes de un uso comercial.
- La longitud de contexto no esta documentada; validar el comportamiento en ventanas largas antes de usarlo en aplicaciones que dependan de contexto extenso.
- Las cuantizaciones de menor tamano (Q2_K, Q3_K_S, Q3_K_M) degradan notablemente la calidad; la propia model card marca Q3_K_M como de calidad inferior.
- No se confirma soporte de tool calling ni de agentes, por lo que no debe asumirse para pipelines automatizados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.5-4B-ARA-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/Qwen3.5-4B-ARA-heretic
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Cuantizaciones con imatrix: https://huggingface.co/mradermacher/Qwen3.5-4B-ARA-heretic-i1-GGUF
- Pagina de descargas del autor de las cuantizaciones: https://hf.tst.eu/model#Qwen3.5-4B-ARA-heretic-GGUF
- Peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
- CV del autor del modelo base: https://cv.deepneuro.ai
- Perfil del autor del modelo base: https://huggingface.co/richardyoung
- Grafica de perplejidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones de Artefact2: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Ejemplo de uso de GGUF (README de TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
