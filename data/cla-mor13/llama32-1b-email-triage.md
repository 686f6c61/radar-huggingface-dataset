# cla-mor13/llama32-1b-email-triage

## Resumen

llama32-1b-email-triage es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, publicado por el usuario cla-mor13 en Hugging Face. Su proposito es clasificar correos electronicos de soporte entrantes en cuatro colas operativas: facturacion (billing), errores (bug), peticiones de funcionalidad (feature) y cuenta (account). Se trata, por tanto, de un modelo especializado de triaje, no de un modelo generalista.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 1B, con aproximadamente 1.240 millones de parametros, y se distribuye bajo licencia MIT, lo que facilita su uso comercial sin las restricciones de la licencia Llama 3.2 original. La model card es muy escueta: unicamente indica el modelo base, la tarea y una perdida de evaluacion (eval loss) de 0,58. No se documentan hiperparametros de entrenamiento, composicion del dataset, numero de tokens ni resultados de benchmarks.

Su relevancia practica radica en el tamano reducido (1B), que permite desplegarlo en hardware modesto o incluso en CPU para tareas de clasificacion de alto volumen, y en la licencia permisiva. No obstante, la ausencia de documentacion detallada y el hecho de no tener descargas ni likes en el momento de la consulta obligan a tratarlo como un checkpoint experimental que requiere validacion propia antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de meta-llama/Llama-3.2-1B-Instruct) |
| Parametros totales | Aproximadamente 1.240 millones (segun el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (el modelo base admite cuantizaciones habituales: int8, int4, GGUF) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | MIT |
| Formato de pesos | Pesos de transformers (safetensors presumiblemente, no confirmado en la informacion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por aprendizaje supervisado (SFT) del checkpoint instruct de Llama 3.2 1B. La arquitectura subyacente es un transformer decoder-only denso con atencion por grupos (GQA en el modelo base), disenado por Meta para generacion de texto. El ajuste se ha realizado con la libreria transformers y la model card lo etiqueta como text-generation y base_model finetune, lo que indica que el autor partio de los pesos instruct y los adapto a la tarea de clasificacion.

La informacion disponible sobre el entrenamiento es minima: solo se declara una perdida de evaluacion de 0,58. No se especifica el numero de ejemplos de entrenamiento, la composicion del dataset, si se aplico RLHF o DPO, ni la longitud de contexto usada durante el ajuste. La tarea declarada es la clasificacion de correos de soporte en cuatro categorias (billing, bug, feature, account), pero no se detalla el formato de prompt ni de salida esperado, por lo que el usuario debera inferirlo o reconstruirlo a partir del comportamiento del modelo.

## Capacidades

- Clasificacion de correos electronicos de soporte en cuatro colas: billing, bug, feature y account.
- Generacion de texto en sentido general, heredada del modelo base instruct.
- Capacidad de seguir instrucciones basicas y responder en formato conversacional, al derivar de un checkpoint instruct.
- Soporte de tool calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamano de 1B limita esta capacidad.
- Capacidades multilingues: no documentadas; el modelo base Llama 3.2 soporta varios idiomas, pero el ajuste fino podria haber reducido ese soporte.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Triaje automatico de bandeja de entrada de soporte: el modelo recibe el asunto y cuerpo de un correo y devuelve una de las cuatro etiquetas, permitiendo enrutar tickets al equipo correspondiente con un coste de inferencia muy bajo.
- Enrutamiento en mesas de ayuda (helpdesk): integrado via API en herramientas como Zendesk o Freshdesk, puede preclasificar tickets antes de que un agente humano los revise, reduciendo el tiempo medio de primera respuesta.
- Filtrado previo en pipelines de correo: al ser un modelo de 1B, puede ejecutarse sobre cada mensaje entrante en un servidor modesto o incluso en CPU, actuando como primer filtro antes de modelos mayores.
- Clasificacion por lotes de correos historicos: util para analizar volumenes retrospectivos de tickets y generar estadisticas por categoria, ya que el modelo puede procesar lotes sin requisitos de GPU elevados.
- Prototipado rapido de asistentes de correo: sirve como punto de partida para experimentar con ajuste fino adicional sobre datos propios de una organizacion concreta.
- Despliegue en entornos con restricciones de licencia: la licencia MIT permite integrarlo en productos comerciales sin las clausulas de la licencia Llama 3.2, lo que simplifica la distribucion.
- Educacion y demostraciones: ejemplo didactico de SFT sobre un modelo pequeno para tareas de clasificacion textual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es una perdida de evaluacion (eval loss) de 0,58, sin que se especifique la metrica, el conjunto de evaluacion ni la distribucion de clases, por lo que no es comparable con resultados de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en precision fp16 (1.240 M parametros x 2 bytes); alrededor de 1,3 GB en int8 y 0,7 GB en int4, segun el modelo base.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; una RTX 3060, RTX 4060 o superior es suficiente. Para lotes grandes o mayor throughput, A10, L4 o A100.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: transformers (libreria declarada), vLLM, TGI, llama.cpp u Ollama si se convierte a GGUF; tambien es compatible con endpoints segun los tags.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera una latencia de decenas de milisegundos por correo en GPU consumer y throughput alto en lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| llama32-1b-email-triage | ~1.240 M | No disponible | MIT | Ajuste fino para triaje de correos; sin benchmarks publicados |
| meta-llama/Llama-3.2-1B-Instruct | ~1.240 M | 128.000 tokens | Llama 3.2 (restrictiva) | Modelo base generalista; no especializado en triaje |
| Qwen2.5-1.5B-Instruct | ~1.500 M | 32.768 tokens | Apache 2.0 | Alternativa generalista de tamano similar con licencia permisiva |
| SmolLM2-1.7B-Instruct | ~1.700 M | 8.192 tokens | Apache 2.0 | Alternativa pequena para clasificacion y generacion |

La comparacion con modelos especializados en triaje de correos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Documentacion muy escasa: no se detallan datos de entrenamiento, formato de prompt, esquema de etiquetas ni metricas de evaluacion, lo que dificulta reproducir o validar el comportamiento.
- Perdida de evaluacion de 0,58 sin contexto: no se indica el conjunto de evaluacion ni la metrica, por lo que no permite estimar la precision real en produccion.
- Riesgo de alucinacion: al ser un modelo generativo de 1B, puede producir etiquetas fuera del conjunto esperado o texto adicional si el prompt no se restringe adecuadamente.
- Sesgos: no documentados; el modelo base Llama 3.2 puede arrastrar sesgos de sus datos de preentrenamiento, y el ajuste fino sobre un dataset no descrito puede introducirlos o amplificarlos.
- Limitaciones de idioma: no se especifica que idiomas cubre el ajuste; es probable que este optimizado para ingles, dado el contexto de la tarea.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe verificar que el modelo base y los datos de ajuste no impongan restricciones adicionales.
- Estado del repositorio: cero descargas y cero likes en el momento de la consulta, sin senales de mantenimiento ni comunidad; tratarlo como checkpoint experimental.
- Adecuacion limitada a la tarea: no esta pensado como modelo generalista; su uso fuera del triaje de correos puede dar resultados pobres.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cla-mor13/llama32-1b-email-triage
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
