# mradermacher/MiMo-V2.6-Flash-RL-heretic-i1-GGUF

## Resumen

MiMo-V2.6-Flash-RL-heretic-i1-GGUF es una cuantizacion en formato GGUF, generada por mradermacher, del modelo makhdoomhussainraza/MiMo-V2.6-Flash-RL-heretic. Se trata de una variante "heretic" (abliterated) del modelo MiMo-V2.6-Flash, es decir, una version en la que se ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir el comportamiento de negativa del modelo ante ciertas peticiones. El repositorio incluye cuantizaciones con imatrix (i1) en multiples niveles de precision, desde Q2_K hasta Q6_K, pensadas para ejecucion local con llama.cpp y herramientas compatibles.

El modelo base declara 248.068.870 parametros segun los pesos en safetensors, lo que lo situa en la categoria de modelos pequenos (aproximadamente 248 millones de parametros). La model card indica que se trata de un modelo de vision, con ficheros mmproj disponibles en el repositorio estatico del mismo autor. La licencia declarada es MIT y el unico idioma listado es el ingles.

La relevancia de esta ficha radica en que combina tres factores poco habituales: un modelo multimodal pequeno, una variante abliterated sin filtros de rechazo y un conjunto amplio de cuantizaciones GGUF listas para usar en hardware de consumo. No obstante, la informacion publicada sobre arquitectura, datos de entrenamiento y benchmarks es practicamente inexistente, por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal con soporte de vision; arquitectura interna no documentada) |
| Parametros totales | 248.068.870 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | i1-Q2_K, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-Q4_1, i1-Q4_K_S, i1-Q4_K_M, i1-IQ4_NL (small), i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-IQ1_S, i1-IQ1_M, i1-IQ3_XXS, i1-IQ3_XS; ademas de fichero imatrix |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (cuantizaciones i1 con imatrix); safetensors en el modelo base |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. La model card del repositorio cuantizado unicamente indica que se trata de un modelo de vision (vision model) y que los ficheros mmproj, si existen, se encuentran en el repositorio estatico del mismo autor. El nombre del modelo base (MiMo-V2.6-Flash-RL-heretic) sugiere un entrenamiento con refuerzo (RL) sobre una version previa MiMo-V2.6-Flash, seguido de un proceso de abliteration/heretic para eliminar direcciones de rechazo, pero no se aportan detalles sobre el dataset, el numero de tokens de entrenamiento ni las tecnicas de alineacion empleadas.

El proceso de cuantizacion aplicado por mradermacher utiliza cuantizacion con importancia (imatrix), lo que mejora la calidad de las cuantizaciones de baja precision respecto a las cuantizaciones estaticas. El autor indica que las cuantizaciones IQ suelen ser preferibles a las no-IQ de tamano similar, y ofrece como referencia que i1-IQ3_S supera a las variantes Q3_K, e i1-IQ3_M es preferible a Q3_K_L. Tambien se proporciona el fichero imatrix (1,1 GB) para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de texto en ingles, segun el unico idioma declarado en la model card.
- Procesamiento de vision: la model card indica explicitamente que es un modelo de vision, con ficheros mmproj en el repositorio estatico.
- Comportamiento abliterated/heretic: la ablacion de direcciones de rechazo reduce las negativas del modelo ante peticiones que el modelo original rechazaria.
- Razonamiento y generacion de codigo: no documentado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Experimentacion con modelos multimodales pequenos en local: con aproximadamente 248 millones de parametros, el modelo puede ejecutarse en equipos de consumo y usarse para prototipar pipelines de vision-lenguaje sin depender de APIs externas.
- Investigacion sobre abliteration y alineacion: la variante heretic permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo en tareas sensibles, comparandolo con el modelo base original.
- Procesamiento de imagenes con descripcion textual en ingles: si los ficheros mmproj estan disponibles, el modelo puede emplearse para tareas basicas de image captioning o respuesta a preguntas sobre imagenes en entornos de bajo recursos.
- Generacion de texto en ingles para tareas de baja latencia: las cuantizaciones Q4_K_M o IQ4_XS (en torno a 165 GB en el caso de IQ4_XS, segun la tabla del autor) permiten despliegue en llama.cpp con requisitos de memoria moderados en relacion con modelos mayores, aunque el tamano real de los ficheros debe verificarse en el repositorio.
- Fine-tuning o destilacion sobre el modelo base: al estar disponible el modelo base en safetensors con licencia MIT, puede servir como punto de partida para ajustes especificos en ingles.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye un rango amplio de cuantizaciones (desde IQ1_M hasta Q6_K), lo que permite medir el impacto de la precision en la calidad de salida para un modelo pequeno con vision.
- Prototipado de asistentes conversacionales sin filtros: en entornos controlados de investigacion, la variante heretic puede usarse para estudiar respuestas del modelo ante prompts que el modelo original rechazaria, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: depende de la cuantizacion. Segun la tabla del autor, i1-Q2_K ocupa 113,4 GB, i1-Q3_K_S 133,6 GB, i1-IQ3_S 134,0 GB, i1-IQ3_M 135,7 GB, i1-Q3_K_M 148,3 GB, i1-Q3_K_L 160,9 GB e i1-IQ4_XS 165,5 GB. Estas cifras corresponden al tamano de los ficheros publicados y deben interpretarse como referencia de almacenamiento; la VRAM necesaria para inferencia depende de la implementacion y del contexto.
- GPU recomendadas: no disponible en la informacion proporcionada. Dado el tamano del repositorio (2410,5 GB en total) y las cifras de los ficheros, el despliegue requiere planificacion cuidadosa de memoria; no se confirma que quepa en GPU de consumo con las cuantizaciones mas grandes.
- Cabe en consumer GPU: no confirmado para las cuantizaciones publicadas; las cuantizaciones mas bajas (IQ1/IQ2) son las candidatas para hardware limitado, pero no se aportan mediciones.
- Opciones de despliegue: llama.cpp y herramientas compatibles con GGUF (por ejemplo, Ollama o interfaces basadas en llama.cpp). El autor remite a los README de TheBloke para el uso de ficheros GGUF multiparte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- La variante heretic/abliterated elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido inapropiado, sesgado o danino; no es recomendable para despliegues en produccion sin capas adicionales de moderacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; al ser un modelo pequeno (aproximadamente 248 millones de parametros), la tasa de alucinacion puede ser elevada en tareas de conocimiento factual.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta documentado y probablemente sea limitado.
- Contexto: la longitud de contexto no esta documentada, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- Licencia MIT: permite uso comercial, pero el usuario debe verificar las implicaciones eticas y legales de usar un modelo abliterated en productos comerciales, asi como las licencias del modelo base y de los ficheros mmproj.
- El repositorio tiene 2410,5 GB de tamano total y las cuantizaciones estan divididas en multiples partes; la descarga y el almacenamiento requieren planificacion.
- No hay informacion sobre sesgos conocidos, datos de entrenamiento ni evaluaciones de seguridad.
- El pipeline no esta declarado en Hugging Face, lo que puede complicar la integracion automatica con transformers.

## Enlaces

- Repositorio Hugging Face (cuantizaciones i1): https://huggingface.co/mradermacher/MiMo-V2.6-Flash-RL-heretic-i1-GGUF
- Repositorio de cuantizaciones estaticas: https://huggingface.co/mradermacher/MiMo-V2.6-Flash-RL-heretic-GGUF
- Pagina de descripcion del autor para este modelo: https://hf.tst.eu/model#MiMo-V2.6-Flash-RL-heretic-i1-GGUF
- Modelo base: https://huggingface.co/makhdoomhussainraza/MiMo-V2.6-Flash-RL-heretic
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
