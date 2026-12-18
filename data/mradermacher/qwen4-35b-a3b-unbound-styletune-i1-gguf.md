# mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF es la version cuantizada en formato GGUF, generada con el metodo i1 (imatrix) por mradermacher, del modelo Qwen4-35B-A3B-Unbound-StyleTune publicado por el usuario nsrag2030. Se trata de un modelo de tipo Mixture-of-Experts (MoE) derivado de la familia Qwen4, con 35B de parametros totales y 3B activos por token, afinado especificamente para roleplay, escritura creativa y conversacion sin restricciones de contenido (uncensored).

El modelo base es un merge/fine-tune orientado a estilo ("StyleTune") y a eliminar los filtros de rechazo habituales ("Unbound"), lo que lo hace relevante para desarrolladores e investigadores que necesitan un modelo conversacional de gran tamano ejecutable en hardware de consumo mediante cuantizacion agresiva. La arquitectura MoE permite activar solo 3B de parametros en cada paso, reduciendo el coste computacional frente a un denso de 35B.

El repositorio ofrece 24 variantes de cuantizacion GGUF con tamanos desde 20,1 GB (i1-IQ1_S) hasta 51,8 GB (i1-Q6_K), mas un fichero imatrix de 0,5 GB para generar cuantizaciones propias. El modelo esta etiquetado como vision y los ficheros mmproj, si existen, se alojan en el repositorio estatico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 56.376.690.560 (~56,4B segun metadatos del Hub; el nombre indica 35B) |
| Parametros activos | ~3B (indicado en el nombre A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_K_S, i1-Q4_1, i1-Q4_K_M, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K (mas imatrix) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizacion i1/imatrix); modelo base en transformers |
| Tamano del repo | 687,6 GB |
| Descargas / likes | 9.466 descargas, 2 likes |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Mixture-of-Experts de la familia Qwen4, con 56,4B de parametros totales segun los metadatos del Hub y aproximadamente 3B activos por token, segun indica el sufijo A3B. Esta configuracion permite un rendimiento de inferencia propio de un modelo de ~3B en coste computacional, manteniendo la capacidad de un modelo de decenas de miles de millones de parametros.

El checkpoint base, nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune, es un merge o fine-tune orientado a roleplay, escritura creativa, estilo conversacional y eliminacion de rechazos (uncensored). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o similar. La cuantizacion i1 de mradermacher utiliza ficheros imatrix generados con un dataset calibrado (etiqueta nicoboss) para preservar la calidad en cuantizaciones de baja precision, especialmente en los niveles IQ.

## Capacidades

- Generacion de texto conversacional y creativo, con enfasis en roleplay y escritura de ficcion.
- Modo de conversacion multi-turno sin filtros de rechazo (uncensored), adecuado para contenido que los modelos alineados rechazarian.
- Estilo afinado ("StyleTune") que favorece un tono narrativo y consistente en respuestas largas.
- Capacidad multimodal (etiqueta "vision" en la model card), con ficheros mmproj en el repositorio estatico si existen.
- Soporte de inferencia con llama.cpp y derivados compatibles con GGUF (Ollama, LM Studio, kobold.cpp, entre otros).
- Etiqueta "endpoints_compatible", lo que indica compatibilidad con endpoints de inferencia estandar.
- No se documentan capacidades especificas de tool calling, agentes, matematicas o codigo en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo esta afinado para mantener personajes y estilo a lo largo de conversaciones largas; su naturaleza uncensored evita rechazos en tramas adultas o violentas dentro de un entorno creativo controlado.
- Escritura creativa asistida: generacion de ficcion, dialogos y descripciones con un tono estilizado coherente, aprovechando el fine-tune StyleTune para mantener la voz narrativa.
- Prototipado de asistentes conversacionales sin filtros: util para investigar el comportamiento de modelos sin alineacion de rechazo en entornos de laboratorio o evaluacion de seguridad.
- Despliegue local en hardware de consumo: las cuantizaciones i1-Q4_K_M (36,7 GB) o i1-IQ4_XS (31,6 GB) permiten ejecutar el modelo en GPUs de 48 GB o en configuraciones multi-GPU, y las variantes IQ2/IQ3 en GPUs de 24 GB con calidad reducida.
- Generacion de contenido multimodal: si se dispone de los ficheros mmproj del repositorio estatico, el modelo puede procesar imagenes junto con texto en tareas de descripcion o dialogo visual.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye 24 variantes y un imatrix, lo que permite estudiar el impacto de la cuantizacion en la calidad de un MoE de 56B en tareas creativas.
- Fine-tuning posterior o merges: al estar disponible el modelo base en transformers, se puede partir de el para nuevos ajustes o fusiones con otras variantes de Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): desde ~20 GB (i1-IQ1_S) hasta ~52 GB (i1-Q6_K); la recomendada i1-Q4_K_M ocupa 36,7 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o RTX 6000 Ada para cuantizaciones Q5/Q6; RTX 4090 (24 GB) o A6000 (48 GB) para IQ3/IQ4; configuraciones multi-GPU para Q4_K_M y superiores.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) con cuantizaciones IQ1/IQ2/IQ3 (20-28 GB), con perdida de calidad notable en los niveles mas bajos; en GPUs de 48 GB (RTX 6000 Ada, A6000) caben IQ4_XS y Q4_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, kobold.cpp y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI si se dispone de VRAM suficiente.
- Latencia y throughput estimados: no disponibles; al ser MoE con ~3B activos, el throughput por token deberia ser superior al de un denso de 56B, pero no hay mediciones publicadas.
- Nota: el repo completo ocupa 687,6 GB, por lo que conviene descargar solo la cuantizacion deseada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF | 56,4B totales / ~3B activos | no disponible | no disponible | GGUF en HF (24 cuantizaciones) | Fine-tune uncensored para roleplay y escritura creativa |
| Qwen4-35B-A3B-Unbound-StyleTune (base) | 56,4B totales / ~3B activos | no disponible | no disponible | HF (transformers) | Checkpoint original sin cuantizar |
| Qwen4-35B-A3B-Unbound-Styletune-GGUF (estatico) | 56,4B totales / ~3B activos | no disponible | no disponible | GGUF en HF | Cuantizaciones estaticas y posibles mmproj |
| Otros MoE de ~30-50B de la familia Qwen | no disponible | no disponible | no disponible | HF | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos suficientes para comparar rendimiento numerico con alternativas concretas; la comparativa se limita a parametros, formato y disponibilidad.

## Limitaciones y advertencias

- Modelo uncensored: no aplica filtros de rechazo, por lo que puede generar contenido sensible, ofensivo o inapropiado; requiere moderacion propia en produccion.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de Qwen4 y de un fine-tune de roleplay, es previsible que herede sesgos del modelo base y del dataset de estilo.
- Riesgo de alucinacion: no evaluado; los modelos de roleplay tienden a priorizar coherencia narrativa sobre veracidad factual.
- Idioma: solo ingles etiquetado; el rendimiento en castellano no esta garantizado.
- Contexto: no se documenta la longitud de contexto; conviene verificar en el modelo base antes de usarlo en tareas de contexto largo.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune y de la familia Qwen4 antes de desplegarlo.
- Cuantizaciones muy bajas (IQ1, IQ2, Q2_K_S) pueden degradar gravemente la calidad; el propio autor las marca como "for the desperate" o "very low quality".
- El modelo esta etiquetado como vision, pero los ficheros mmproj no estan en este repositorio sino en el estatico; sin ellos no hay soporte multimodal.
- El tamano del repo (687,6 GB) y la discrepancia entre el nombre (35B) y los metadatos (56,4B) deben tenerse en cuenta al planificar el almacenamiento y la VRAM.

## Enlaces

- Repositorio GGUF i1: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF
- Repositorio GGUF estatico: https://huggingface.co/mradermacher/Qwen4-35B-A3B-Unbound-Styletune-GGUF
- Modelo base: https://huggingface.co/nsrag2030/Qwen4-35B-A3B-Unbound-StyleTune
- Pagina de descargas del autor: https://hf.tst.eu/model#Qwen4-35B-A3B-Unbound-Styletune-i1-GGUF
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
