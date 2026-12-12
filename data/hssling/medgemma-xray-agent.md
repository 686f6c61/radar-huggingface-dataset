# hssling/MedGemma-XRay-Agent

## Resumen

MedGemma-XRay-Agent es un modelo especializado en diagnostico de radiografias de torax, desarrollado por el usuario hssling mediante ajuste fino con LoRA sobre la serie google/medgemma. El modelo parte de la familia MedGemma de Google, orientada a tareas medicas multimodales, y se ha adaptado especificamente para generar hallazgos diagnosticos a partir de imagenes de radiografia de torax.

El entrenamiento se ha realizado sobre el NIH Chest X-ray 10k Control Dataset, un subconjunto de 10.000 imagenes del conocido dataset NIH ChestX-ray14, que incluye etiquetas de multiples patologias toracicas. El uso de Parameter-Efficient Fine-Tuning (LoRA) permite adaptar el modelo base con un coste computacional reducido, manteniendo los pesos originales congelados y anadiendo adaptadores de bajo rango.

La relevancia de este modelo radica en su caracter de agente especializado en un dominio clinico concreto, lo que lo hace potencialmente util para tareas de triaje radiologico y generacion de informes asistidos. No obstante, la informacion publicada es muy limitada: el repositorio tiene 0.0 GB, no se especifican licencia, idiomas ni pipeline, y no se han publicado resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base: google/medgemma) con adaptadores LoRA |
| Parametros totales | no disponible (depende del modelo base MedGemma utilizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye mediante Parameter-Efficient Fine-Tuning (LoRA) sobre la serie google/medgemma. Esto implica que la arquitectura subyacente es la del modelo base MedGemma, que combina un encoder de vision con un decoder de lenguaje para tareas medicas multimodales. Los adaptadores LoRA se insertan en las capas del transformer y se entrenan sobre el NIH Chest X-ray 10k Control Dataset, mientras los pesos del modelo base permanecen congelados.

El dataset de entrenamiento, NIH Chest X-ray 10k Control, es un subconjunto de 10.000 imagenes del NIH ChestX-ray14, que contiene radiografias de torax con etiquetas de 14 patologias (atelectasia, cardiomegalia, efusion, infiltracion, masa, nodulo, neumonia, neumotorax, consolidacion, edema, enfisema, fibrosis, hernia y derrame pleural). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si se empleo decodificacion especulativa u otras innovaciones tecnicas.

## Capacidades

- Generacion de hallazgos diagnosticos a partir de radiografias de torax, incluyendo deteccion de patologias como neumonia, neumotorax, cardiomegalia, efusion pleural, masas y nodulos.
- Capacidad multimodal vision-lenguaje heredada del modelo base MedGemma.
- Generacion de texto descriptivo en formato de informe radiologico.
- No se ha confirmado soporte de tool calling ni function calling en la informacion disponible.
- No se ha confirmado soporte de agentes multi-paso ni razonamiento encadenado.
- Capacidades multilingues no disponibles en la informacion proporcionada.
- No se ha confirmado la presencia de modo thinking ni otras capacidades especiales.

## Casos de uso

- Triaje radiologico automatizado: el modelo puede procesar radiografias de torax y generar una descripcion inicial de hallazgos, permitiendo priorizar casos con posibles patologias criticas como neumotorax o derrame pleural en servicios de urgencias.
- Generacion de borradores de informes radiologicos: a partir de una imagen de torax, el modelo produce un texto estructurado con los hallazgos detectados, que el radiologo puede revisar y completar, reduciendo el tiempo de redaccion.
- Segunda lectura asistida: integrado en un visor DICOM, el modelo puede ofrecer una interpretacion adicional que el profesional compare con su propia lectura, sirviendo como herramienta de apoyo a la decision.
- Docencia y formacion en radiologia: el modelo puede generar descripciones de hallazgos en casos de ejemplo, ayudando a residentes a contrastar su interpretacion con la del sistema.
- Investigacion en vision medica: el modelo sirve como punto de partida para experimentos de fine-tuning adicional sobre subconjuntos especificos de patologias del NIH ChestX-ray14.
- Procesamiento por lotes de estudios retrospectivos: para proyectos de investigacion que requieran etiquetado automatico preliminar de grandes volumenes de radiografias de torax, el modelo puede generar hallazgos que luego se validan manualmente.
- Integracion en pipelines de analisis de imagen medica: al estar en formato safetensors, puede cargarse con librerias como transformers o PEFT para integrarse en flujos de procesamiento automatizado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Depende del tamano del modelo base MedGemma y del metodo de cuantizacion empleado.
- GPU recomendadas: no disponible. Para modelos multimodales de la familia MedGemma se suelen requerir GPUs con al menos 16-24 GB de VRAM en precision reducida, pero no se confirma en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: al estar en formato safetensors, es compatible con librerias del ecosistema Hugging Face (transformers, PEFT). No se confirma soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MedGemma-XRay-Agent | no disponible | no disponible | no disponible | Hugging Face |
| google/medgemma | no disponible en la informacion | no disponible | no disponible | Hugging Face |
| Alternativas especializadas en radiografia de torax | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio tiene un tamano de 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que el repositorio esta vacio o incompleto.
- No se especifica licencia, lo que impide determinar las condiciones de uso comercial. Se debe contactar con el autor antes de cualquier uso en produccion.
- El modelo se entrena sobre un subconjunto de 10.000 imagenes del NIH ChestX-ray14, lo que limita la diversidad de equipos, protocolos y poblaciones representadas.
- Riesgo de alucinacion: como modelo generativo de lenguaje, puede producir hallazgos inexistentes o descripciones plausibles pero incorrectas.
- No se han publicado metricas de sensibilidad, especificidad, AUC ni validacion clinica, por lo que su rendimiento diagnostico real es desconocido.
- No debe utilizarse como sustituto del diagnostico radiologico profesional. Cualquier uso clinico requiere validacion regulatoria y supervision medica.
- Sesgos conocidos: no documentados en la informacion disponible, pero previsibles por el desbalance de clases del dataset NIH ChestX-ray14 y la composicion demografica del mismo.
- Limitaciones de idioma: no se especifican los idiomas soportados; el modelo base MedGemma esta orientado principalmente al ingles.
- El autor es un usuario individual (hssling), no una institucion con gobernanza de modelos medicos; no se documentan procesos de evaluacion clinica ni auditoria.

## Enlaces

- [Hugging Face: hssling/MedGemma-XRay-Agent](https://huggingface.co/hssling/MedGemma-XRay-Agent)
- [Modelo base: google/medgemma](https://huggingface.co/google/medgemma)
- [NIH ChestX-ray14 dataset](https://nihcc.app.box.com/v/ChestXray-NIHCC)
- No se han encontrado papers, blogs, repositorios o demos adicionales en la informacion disponible.
