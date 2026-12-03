# mradermacher/Mellum2.1-12B-A2.5B-Thinking-v0.2.0-i1-GGUF

## Resumen

Mellum2.1-12B-A2.5B-Thinking-v0.2.0-i1-GGUF es una cuantizacion en formato GGUF del modelo satyrn-ai/Mellum2.1-12B-A2.5B-Thinking-v0.2.0, publicada por el usuario mradermacher, especializado en generar versiones cuantizadas de modelos abiertos para su uso con llama.cpp y herramientas compatibles. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 12.149.923.072 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica el propio nombre del modelo. Esta orientado a generacion de texto conversacional con modo de razonamiento ("thinking") y esta entrenado principalmente en ingles.

La relevancia de esta publicacion radica en que ofrece el modelo en multiples niveles de cuantizacion (desde IQ1_S de 4,0 GB hasta Q6_K y superiores), lo que permite ejecutarlo en hardware de consumo con perdida controlada de calidad. Al tratarse de una arquitectura MoE con solo ~2,5B parametros activos, la inferencia es comparativamente rapida frente a modelos densos del mismo tamano total. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

Esta ficha describe la version cuantizada i1 (imatrix) publicada por mradermacher; los detalles de entrenamiento, dataset y benchmarks corresponden al modelo base y no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo; detalles no disponibles |
| Parametros totales | 12.149.923.072 (~12,15B) |
| Parametros activos | ~2,5B (segun nombre del modelo; no confirmado en documentacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, Q2_K_S, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_1, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K (i1/imatrix); version estatica en repo separado |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 12,15B parametros totales y aproximadamente 2,5B activos, segun la nomenclatura "12B-A2.5B". La model card del repositorio cuantizado no incluye informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o instruction tuning. Tampoco se detallan innovaciones arquitectonicas especificas (atencion lineal, decodificacion especulativa, etc.) mas alla de la propia estructura MoE.

Las cuantizaciones publicadas por mradermacher emplean el metodo i1 (imatrix), que utiliza un fichero de importancia de matrices generado a partir de datos de calibracion para mejorar la calidad de las cuantizaciones de baja precision. El repositorio incluye el fichero imatrix (0,2 GB) para que los usuarios puedan generar sus propias cuantizaciones. El proceso de conversion se realizo con Unsloth y el formato de salida es compatible con llama.cpp y text-generation-inference.

## Capacidades

- Generacion de texto conversacional en ingles, con modo de razonamiento explicito ("Thinking").
- Razonamiento multi-paso orientado a tareas que requieren cadenas de pensamiento.
- Inferencia eficiente gracias a la arquitectura MoE con ~2,5B parametros activos.
- Compatible con endpoints de text-generation-inference y con el ecosistema llama.cpp/Ollama a traves del formato GGUF.
- Capacidades de tool calling y function calling: no documentadas en la informacion disponible.
- Capacidades multimodales (vision, audio): no disponibles.
- Soporte multilingue: limitado a ingles segun la model card.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede gestionar dialogos multi-turno en equipos de sobremesa con GPU de consumo, usando cuantizaciones Q4_K_M (8,2 GB) o Q5_K_M (9,3 GB) que caben en GPUs de 12-16 GB de VRAM.
- Razonamiento asistido en entornos con recursos limitados: el modo thinking permite obtener cadenas de razonamiento en tareas de analisis, clasificacion o resolucion de problemas sin depender de APIs en la nube.
- Prototipado de agentes: al ser compatible con text-generation-inference y llama.cpp, puede integrarse en frameworks de agentes para pruebas de concepto locales antes de escalar a modelos mayores.
- Despliegue en estaciones de trabajo sin GPU dedicada de gama alta: las cuantizaciones IQ2/IQ3 (4,5-6,7 GB) permiten ejecucion en CPU o GPUs con 6-8 GB de VRAM, aunque con perdida de calidad.
- Generacion de texto en pipelines offline: al tener licencia Apache 2.0, puede incorporarse en productos comerciales sin obligaciones de atribucion adicionales mas alla de las de la licencia.
- Experimentacion e investigacion: el fichero imatrix incluido permite a investigadores generar cuantizaciones propias y estudiar el impacto de la precision en el rendimiento del modelo.
- Fine-tuning sobre la version base: aunque esta publicacion es GGUF (no apta para entrenamiento directo), el modelo base en safetensors puede usarse para ajuste fino y posterior cuantizacion con el flujo de mradermacher.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion (tamano de fichero como referencia; la VRAM real incluye overhead de contexto y KV cache):
  - IQ1_S / IQ1_M: 4,0-4,2 GB
  - IQ2_XXS a IQ2_M: 4,5-5,1 GB
  - Q2_K / Q2_K_S: 5,1 GB
  - IQ3_XXS a IQ3_M: 5,5-6,0 GB
  - Q3_K_S a Q3_K_L: 5,9-6,7 GB
  - IQ4_XS / IQ4_NL / Q4_0: 6,8-7,0 GB
  - Q4_K_S / Q4_1 / Q4_K_M: 7,5-8,2 GB
  - Q5_K_S / Q5_K_M: 8,7-9,3 GB
  - Q6_K: no disponible en el fragmento de model card proporcionado
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080, RTX 4090 para cuantizaciones Q4-Q6; A100/H100 para despliegues de mayor concurrencia o contexto largo.
- Cabe en GPU de consumo: si, desde GPUs de 6-8 GB con cuantizaciones IQ2/IQ3 hasta 12-16 GB con Q4/Q5.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (segun tags), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles; al tener ~2,5B parametros activos, se espera un throughput superior al de un modelo denso de 12B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Mellum2.1-12B-A2.5B-Thinking (este) | ~12,15B | ~2,5B | no disponible | Apache 2.0 | GGUF / safetensors |
| Modelos MoE comparables de ~12B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El modelo esta entrenado unicamente en ingles; su rendimiento en castellano u otros idiomas no esta garantizado y probablemente sea deficiente.
- No hay informacion publicada sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; se recomienda auditar el comportamiento antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; el modo thinking no elimina este riesgo y puede aumentar la latencia.
- Las cuantizaciones de muy baja precision (IQ1, IQ2, Q2_K) degradan notablemente la calidad; la propia model card advierte "for the desperate" en IQ1_S y "very low quality" en Q2_K_S.
- La longitud de contexto no esta documentada; no se debe asumir una ventana grande sin verificacion empirica.
- Aunque la licencia es Apache 2.0, el modelo base debe citarse y verificarse su procedencia (satyrn-ai) para cumplir con las buenas practicas de atribucion.
- El repositorio ocupa 150,7 GB en total; la descarga de todas las cuantizaciones no es necesaria, pero conviene seleccionar solo el fichero deseado.
- No se documentan capacidades de tool calling ni de agentes; su uso en pipelines automatizados requiere validacion previa.

## Enlaces

- Repositorio Hugging Face (cuantizacion i1): https://huggingface.co/mradermacher/Mellum2.1-12B-A2.5B-Thinking-v0.2.0-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/Mellum2.1-12B-A2.5B-Thinking-v0.2.0-GGUF
- Modelo base: https://huggingface.co/satyrn-ai/Mellum2.1-12B-A2.5B-Thinking-v0.2.0
- Pagina de resumen del autor: https://hf.tst.eu/model#Mellum2.1-12B-A2.5B-Thinking-v0.2.0-i1-GGUF
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
