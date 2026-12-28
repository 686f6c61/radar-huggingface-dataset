# jimmykis/meddroid-v9-format-repair-safety

## Resumen

MedDroid-v9 Format-Repair Safety Second Opinion es un ajuste fino (fine-tune) de MedDroid-v9, a su vez derivado de MedGemma-4B-it de Google. Lo publica el usuario jimmykis en Hugging Face y esta orientado a la generacion de segundas opiniones sobre casos clinicos complejos en entornos sin conexion. El modelo produce diferenciales diagnosticos ordenados con codigos ICD-10, preguntas discriminantes, pruebas de bajo coste, senales de alarma (red flags) y una comprobacion de sesgo de anclaje.

El repositorio tiene un tamano de 2,5 GB y los metadatos del Hub declaran 3.880.263.168 parametros (aproximadamente 3,9 mil millones), lo que encaja con la base MedGemma-4B-it. Se distribuye unicamente en formato GGUF bajo la etiqueta conversational y con compatibilidad con endpoints. No se dispone de informacion sobre pipeline, licencia, idiomas soportados ni resultados de evaluacion publicados.

Su relevancia es acotada: se trata de un artefacto experimental con cero descargas y cero likes en el momento de la consulta, sin model card detallada mas alla de la descripcion del ajuste. Debe tratarse como un experimento de preservacion de formato y seguridad clinica, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base MedGemma-4B-it; detalles de la arquitectura base no disponibles) |
| Parametros totales | 3.880.263.168 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en formato GGUF; niveles de cuantizacion no especificados) |
| Idiomas soportados | No disponible |
| Licencia | No disponible en el Hub; la model card cita los terminos de Google Health AI Developer Foundation para la base |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La model card indica que se trata de un fine-tune de MedDroid-v9, que a su vez parte de MedGemma-4B-it de Google. El nombre ("Format-Repair Safety Second Opinion") sugiere un ajuste destinado a reparar la adherencia al formato de salida y a reforzar comportamientos de seguridad en respuestas de segunda opinion clinica, pero no se detallan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Como base, MedGemma-4B-it es un modelo de lenguaje multimodal de aproximadamente 4B parametros de Google, pero la model card del repositorio no documenta si el ajuste conserva las capacidades de vision ni que innovaciones tecnicas especificas incorpora. Tampoco se especifica el mecanismo de reparacion de formato (por ejemplo, ajuste supervisado sobre plantillas corregidas, preferencias o reglas de postprocesado).

## Capacidades

- Generacion de segundas opiniones clinicas sobre casos complejos en modo offline.
- Produccion de un diferencial diagnostico ordenado con codigos ICD-10.
- Generacion de preguntas discriminantes para afinar el diagnostico.
- Sugerencia de las pruebas diagnosticas de menor coste.
- Identificacion de senales de alarma (red flags) y aplicacion de reglas de derivacion urgente.
- Comprobacion de sesgo de anclaje (anchoring check) sobre el razonamiento previo.
- Formato de salida estructurado y conversacional (etiqueta conversational en el Hub).
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- Capacidades multilingues: no disponibles.
- Tool calling, uso de agentes o vision: no disponibles en la informacion proporcionada.

## Casos de uso

- Apoyo a triaje en entornos con conectividad limitada: al distribuirse en GGUF, el modelo puede ejecutarse localmente en un portatil o estacion de trabajo de un centro sanitario rural y generar un diferencial inicial ordenado con red flags, sin enviar datos de pacientes a la nube.
- Revision estructurada de un caso antes de derivar: el modelo devuelve preguntas discriminantes y las pruebas mas economicas, lo que puede usarse como lista de comprobacion para que el clinico prepare la derivacion a especialista.
- Formacion de residentes en razonamiento diferencial: el formato de salida (diferencial ordenado, ICD-10, preguntas, pruebas, red flags) sirve como plantilla didactica para practicar la estructura del razonamiento clinico.
- Deteccion de anclaje diagnostico: la comprobacion de anchoring check permite senalar cuando un diagnostico previo condiciona la evaluacion del caso y recordar hipotesis alternativas.
- Verificacion de seguridad en prototipos de asistencia clinica: el enfoque en "safety" y reglas de derivacion urgente puede servir para pruebas de formato y red flags en pipelines internos de investigacion.
- Evaluacion comparativa de modelos medicos en investigacion: su base MedGemma-4B-it y su salida estructurada facilitan experimentos reproducibles sobre adherencia al formato y seguridad en respuestas de segunda opinion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 2,5 GB en GGUF, lo que sugiere que puede ejecutarse por debajo de 4 GB de VRAM en cuantizaciones de 4 bits, aunque no se especifican los niveles de cuantizacion.
- GPU recomendadas: no disponibles. Por el tamano de 3,9B parametros, seria plausible en tarjetas consumer como RTX 3060, RTX 4060 o RTX 4090 con cuantizacion, pero no hay datos oficiales que lo confirmen.
- Cabe en GPU consumer: no disponible (no se documentan pruebas).
- Opciones de despliegue: el formato GGUF permite inferencia con llama.cpp y con motores compatibles con GGUF; el Hub indica compatibilidad con endpoints. No se documenta soporte verificado en vLLM, TGI u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDroid-v9 Format-Repair Safety Second Opinion (jimmykis) | 3,9B | No disponible | Sin benchmarks | No disponible (base cita terminos de Google Health AI Developer Foundation) | GGUF en Hugging Face, 0 descargas |
| MedDroid-v9 (base del fine-tune) | No disponible | No disponible | No disponible | No disponible | No disponible |
| MedGemma-4B-it (Google) | ~4B | No disponible en la ficha | No disponible en la ficha | Terminos de Google Health AI Developer Foundation | Disponible por Google |

No se dispone de datos suficientes para comparar rendimiento o contexto con alternativas de la misma categoria.

## Limitaciones y advertencias

- No es un sistema de diagnostico: la propia model card advierte de que no sustituye el juicio clinico y de que deben aplicarse reglas de derivacion urgente.
- Licencia no disponible en el Hub: la base MedGemma-4B-it se rige por los terminos de Google Health AI Developer Foundation, cuya aplicabilidad al finetune o a un uso comercial concreto no queda clara en el repositorio.
- Riesgo de alucinacion en el diferencial, los codigos ICD-10 y las pruebas sugeridas; al no haber benchmarks publicados no se puede cuantificar su fiabilidad.
- Contexto e idiomas sin documentar: no se puede garantizar el funcionamiento fuera del castellano o del ingles ni con historiales clinicos largos.
- Artefacto sin validacion comunitaria: 0 descargas y 0 likes en el momento de la consulta, sin afinaciones documentadas ni evaluacion externa.
- Etiqueta conversational y GGUF sin instrucciones de plantilla de chat documentadas en la model card, lo que puede afectar a la consistencia del formato de salida.
- Uso responsable: cualquier despliegue con datos de pacientes requiere revision etica y legal, y supervision humana en todo momento.

## Enlaces

- Hugging Face: https://huggingface.co/jimmykis/meddroid-v9-format-repair-safety
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.
