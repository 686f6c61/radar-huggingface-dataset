# b3nwit/chandra-ocr-2-santa-lora

## Resumen

b3nwit/chandra-ocr-2-santa-lora es un adaptador LoRA de rango 16 entrenado sobre el modelo base datalab-to/chandra-ocr-2, un sistema de reconocimiento optico de caracteres (OCR) orientado a texto manuscrito. Lo desarrolla el usuario b3nwit en el contexto de un hackathon denominado "Letters to Santa" y su proposito es especializar el OCR base en la transcripcion de cartas manuscritas dirigidas a Papa Noel. El adaptador se distribuye como pesos PEFT en formato safetensors con un tamano de repositorio de 0,2 GB, coherente con un entrenamiento LoRA de bajo rango sobre un modelo ya existente.

La relevancia de esta ficha es acotada: no se trata de un modelo fundacional nuevo, sino de un ajuste fino ligero y experimental publicado con cero descargas y cero likes en el momento de la consulta. Sirve como ejemplo de adaptacion de un OCR generalista a un dominio muy concreto (manuscrito infantil multilingue) y como referencia practica de como un LoRA de rango bajo puede reorientar las capacidades de un modelo de vision-lenguaje para OCR sin reentrenar el modelo completo.

No se dispone de informacion sobre la arquitectura interna del modelo base ni sobre el numero de parametros del adaptador mas alla del rango declarado. La model card es extremadamente breve y se limita a indicar el rango, las epocas, el conjunto de datos y la licencia heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre datalab-to/chandra-ocr-2 (arquitectura del base no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset de entrenamiento contiene principalmente arabe, hebreo, tailandes, ruso y griego) |
| Licencia | openrail (OpenRAIL-M modificada, heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA | 16 |
| Epocas de entrenamiento | 2 |
| Tamano del repositorio | 0,2 GB |
| Modelo base | datalab-to/chandra-ocr-2 |

## Arquitectura y entrenamiento

El artefacto publicado no es un modelo completo sino un adaptador LoRA de rango 16 aplicado sobre datalab-to/chandra-ocr-2. La model card no detalla la arquitectura del modelo base (si es un transformer vision-lenguaje, un encoder-decoder o un modelo multimodal), por lo que no es posible describir capas, atencion ni mecanismo de decodificacion. El adaptador se entreno durante 2 epocas sobre 727 cartas manuscritas procedentes del split de entrenamiento del hackathon "Letters to Santa", con predominio de escritura en arabe, hebreo, tailandes, ruso y griego. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento es un ajuste supervisado clasico de adaptador de bajo rango.

La innovacion tecnica es minima y de naturaleza practica: demuestra que un LoRA de rango 16 y dos epocas basta para especializar un OCR generalista en un subconjunto de manuscritos multilingues. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset, el preprocesado de imagenes ni la funcion de perdida empleada.

## Capacidades

- Reconocimiento optico de caracteres sobre texto manuscrito, heredado del modelo base y especializado en cartas manuscritas.
- Transcripcion de manuscrito en arabe, hebreo, tailandes, ruso y griego, segun la composicion del dataset de entrenamiento.
- Procesamiento de documentos con escritura a mano no estructurada (cartas, notas).
- Capacidades del modelo base no documentadas en la model card.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues generales: no disponibles mas alla de los idiomas del dataset.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Digitalizacion de cartas manuscritas multilingues: el adaptador puede transcribir correspondencia escrita a mano en arabe, hebreo, tailandes, ruso o griego, aprovechando la especializacion del LoRA sobre ese tipo de documento.
- Archivo y catalogacion de colecciones de manuscritos: util para instituciones que conservan cartas historicas o infantiles y necesitan texto indexable sin transcripcion manual.
- Investigacion en OCR de escritura infantil: el modelo sirve como punto de partida para estudiar el rendimiento de OCR sobre caligrafia no adulta y no latina.
- Prototipado rapido de pipelines de OCR especializados: al ser un LoRA de 0,2 GB, se puede cargar junto al base en entornos de experimentacion sin reentrenar el modelo completo.
- Generacion de datasets de texto a partir de imagenes manuscritas: permite crear corpus etiquetados para entrenar otros sistemas de OCR o modelos de lenguaje.
- Educacion y preservacion cultural: transcripcion de cartas y documentos manuscritos en lenguas minorizadas para su publicacion o analisis.
- Prueba de concepto de ajuste fino ligero: ejemplo reproducible de como adaptar un OCR con LoRA de rango 16 y 2 epocas sobre un dataset pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; depende del modelo base datalab-to/chandra-ocr-2, cuyos requisitos no se documentan en la informacion proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no determinable sin conocer el modelo base; el adaptador en si ocupa 0,2 GB.
- Opciones de despliegue: PEFT con la libreria transformers sobre el modelo base; vLLM, llama.cpp, Ollama o TGI no estan confirmados para este artefacto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| b3nwit/chandra-ocr-2-santa-lora | no disponible (LoRA r=16) | no disponible | no disponible | openrail | Hugging Face |
| datalab-to/chandra-ocr-2 (base) | no disponible | no disponible | no disponible | openrail | Hugging Face |
| Otros OCR open source (p. ej. TrOCR, Donut) | no disponible en esta consulta | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones del modelo base que permitan una comparativa cuantitativa fiable. La comparativa se limita a la relacion adaptador-base y a la categoria general de OCR open source.

## Limitaciones y advertencias

- El adaptador hereda los sesgos y limitaciones del modelo base datalab-to/chandra-ocr-2, no documentados en la informacion disponible.
- Riesgo de alucinacion en la transcripcion: como todo modelo generativo de OCR, puede producir texto plausible pero incorrecto, especialmente en caligrafias no representadas en el entrenamiento.
- El entrenamiento se realizo sobre solo 727 cartas y 2 epocas, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al dominio "cartas a Papa Noel".
- Cobertura idiomatica restringida en la practica a los idiomas del dataset (arabe, hebreo, tailandes, ruso y griego); el rendimiento en otros idiomas no esta garantizado.
- Licencia OpenRAIL-M modificada: permite uso comercial con restricciones de uso responsable; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- No se documentan requisitos de hardware, contexto ni cuantizaciones, lo que dificulta la planificacion de un despliegue en produccion.
- El repositorio no incluye informacion sobre el pipeline ni sobre el preprocesado de imagenes esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/b3nwit/chandra-ocr-2-santa-lora
- Modelo base: https://huggingface.co/datalab-to/chandra-ocr-2
- Licencia (referenciada en la model card): LICENSE del repositorio del modelo base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
