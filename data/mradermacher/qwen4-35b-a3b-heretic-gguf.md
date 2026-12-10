# mradermacher/Qwen4-35B-A3B-heretic-GGUF

## Resumen

Qwen4-35B-A3B-heretic-GGUF es la version cuantizada en formato GGUF del modelo edougawa/Qwen4-35B-A3B-heretic, una variante "abliterated" (tambien etiquetada como uncensored o decensored) de un modelo Qwen4 de tipo Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B. La publica mradermacher, un conocido generador de cuantizaciones GGUF, y esta pensada para ejecucion local con llama.cpp y derivados.

El modelo base incorpora capacidades multimodales (existe un fichero mmproj separado para el proyector de vision) y sigue la estela de la familia Qwen, si bien la model card no documenta detalles de arquitectura, datos de entrenamiento ni resultados de benchmarks. La etiqueta "heretic" indica que se ha aplicado una tecnica de abliteration para eliminar total o parcialmente los mecanismos de rechazo y moderacion del modelo original.

Su relevancia practica radica en que ofrece una alternativa de pesos abiertos con licencia Apache 2.0, ejecutable en hardware de consumo gracias a su reducido numero de parametros activos y a las cuantizaciones disponibles desde Q2_K (25,7 GB) hasta Q8_0 (60,4 GB). El repositorio acumula 29.204 descargas, lo que sugiere un uso extendido pese a la ausencia de likes y de documentacion tecnica detallada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), multimodal; detalles no disponibles |
| Parametros totales | 56.376.690.560 (dato de safetensors; la nomenclatura indica 35B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en Q8_0 y f16 |
| Idiomas soportados | en (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en safetensors |

## Arquitectura y entrenamiento

La informacion disponible confirma que se trata de un modelo de tipo Mixture of Experts con capacidades multimodales, dado que el repositorio incluye ficheros mmproj (proyector multimodal) en Q8_0 y f16. La nomenclatura A3B sugiere 3.000 millones de parametros activos por token, lo que explicaria la eficiencia de inferencia pese al tamano total. No se detalla en la model card el numero de expertos, la estrategia de enrutamiento, la longitud de contexto nativa ni la composicion del dataset de entrenamiento.

Respecto al proceso de alineacion, la etiqueta "heretic" y "abliterated" indica que se ha aplicado una modificacion de pesos orientada a suprimir el comportamiento de rechazo, probablemente mediante tecnicas de abliteration sobre las direcciones de activacion asociadas a la negativa a responder. No se documenta si hubo RLHF, DPO ni el volumen de tokens de entrenamiento. Tampoco se especifican innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de conversaciones multi-turno.
- Razonamiento y respuesta a instrucciones, heredado del modelo Qwen4 base.
- Capacidades multimodales (vision) mediante el fichero mmproj incluido en el repositorio.
- Comportamiento "uncensored": menor probabilidad de rechazar peticiones que el modelo original, tras la abliteration.
- Compatibilidad con endpoints (tag endpoints_compatible) y con el ecosistema transformers/llama.cpp.
- Soporte de tool calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: la model card solo declara ingles.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M (36,7 GB) el modelo puede ejecutarse en GPUs de 48 GB o en configuraciones multi-GPU, aprovechando los 3B parametros activos para mantener velocidad aceptable.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration comparando respuestas con el modelo base original en tareas sensibles.
- Prototipado de asistentes conversacionales sin restricciones de moderacion: util en entornos de investigacion donde se necesita explorar respuestas sin filtros para analizar sesgos.
- Procesamiento de documentos con imagenes: el proyector mmproj permite tareas de descripcion de imagenes o extraccion de informacion visual en pipelines locales.
- Despliegue en servidores con llama.cpp o Ollama: los ficheros GGUF son directamente compatibles con estas herramientas, facilitando prototipos rapidos sin infraestructura de GPU dedicada.
- Experimentacion con arquitecturas MoE: sirve como banco de pruebas para medir el rendimiento de un MoE de 3B activos en tareas de generacion y razonamiento.
- Fine-tuning posterior sobre los pesos cuantizados o sobre el modelo base en safetensors para dominios especializados en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~26 GB, Q4_K_M ~37 GB, Q6_K ~52 GB, Q8_0 ~60 GB; el proyector multimodal anade 0,7-1,0 GB.
- GPU recomendadas: A100 80 GB o H100 para Q6_K/Q8_0; 2x RTX 4090 (48 GB) o A6000 48 GB para Q4_K_M; RTX 3090/4090 individuales solo con Q2_K o Q3_K y posible offload a RAM.
- Cabe en GPU de consumo con cuantizaciones bajas (Q2_K, Q3_K_S) en tarjetas de 24 GB, aunque con degradacion de calidad y posible necesidad de offload.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros frontends compatibles con GGUF; el modelo base en safetensors puede servirse con vLLM o TGI si se dispone de memoria suficiente.
- Latencia y throughput: no disponibles; los 3B parametros activos deberian ofrecer velocidad notablemente superior a un modelo denso de 35B, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic (este) | 56,4B (nominal 35B) | 3B | no disponible | Apache 2.0 | GGUF, safetensors |
| Modelo base edougawa/Qwen4-35B-A3B-heretic | 56,4B | 3B | no disponible | Apache 2.0 | safetensors |
| Qwen4-35B-A3B original (sin abliteration) | no disponible | 3B | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables documentados en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration puede degradar capacidades de razonamiento y coherencia, ademas de eliminar salvaguardas de seguridad; no es recomendable para aplicaciones orientadas al publico sin moderacion externa.
- Riesgo elevado de generar contenido danino, ofensivo o inexacto; la ausencia de filtros incrementa el riesgo de alucinacion y de respuestas inapropiadas.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta garantizado.
- La longitud de contexto no esta documentada, lo que impide planificar cargas de trabajo con ventanas largas.
- La discrepancia entre el nombre (35B) y el conteo real de safetensors (56,4B) sugiere que la nomenclatura comercial no coincide con el total de parametros; conviene verificar antes de dimensionar infraestructura.
- La licencia Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas si se emplea sin supervision.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad; se recomienda auditoria propia antes de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-GGUF
- Modelo base: https://huggingface.co/edougawa/Qwen4-35B-A3B-heretic
- Cuantizaciones ponderadas/imatrix: https://huggingface.co/mradermacher/Qwen4-35B-A3B-heretic-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-heretic-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
