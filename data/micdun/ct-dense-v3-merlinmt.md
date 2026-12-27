# micdun/ct-dense-v3-merlinmt

## Resumen

`ct-dense-v3-merlinmt` es un ajuste fino denso (todos los pesos entrenables) del modelo multimodal Qwen2.5-VL-3B-Instruct, publicado por el usuario micdun en Hugging Face. Su propósito es interpretar imágenes de tomografía computarizada (TC) y generar respuestas en formato conversacional: descripción de hallazgos, localización de anomalías, presencia o ausencia de hallazgos y elaboración de informes radiológicos. Resuelve la tarea de image-text-to-text aplicada a volúmenes de TC abdominal y torácica, combinando tres conjuntos de datos distintos en un único modelo.

La relevancia de este lanzamiento reside en su enfoque de entrenamiento: fusiona datos de Merlin (abdomen), RadGenome-ChestCT (tórax) y las figuras de TC de MultiCaRe en un total de 61.096 filas y aproximadamente 214 millones de tokens, con todas las respuestas asistente supervisadas. La arquitectura subyacente es la de Qwen2.5-VL-3B, un transformer multimodal qwen2_5_vl con vision encoder y proyección de tokens visuales, por lo que hereda la capacidad de procesar tanto imágenes como vídeos (empleados aquí para representar volúmenes de TC como secuencias de cortes axiales a 1 fps).

Se trata de un modelo de investigación (3.75 miles de millones de parámetros según los metadatos del Hub, repositorio de 7,5 GB) y el autor indica explícitamente que no debe usarse en práctica clínica. No hay información disponible sobre licencia, idiomas soportados ni evaluación en conjuntos de validación independientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen2_5_vl; vision language model con encoder visual) |
| Parametros totales | 3.754.622.976 (3,75 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (repo de 7,5 GB; pesos guardados en bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-3B-Instruct, un transformer multimodal que combina un encoder visual con un modelo de lenguaje y proyecta representaciones de imagen y vídeo a tokens de contexto. Se entrenó como ajuste fino completo (pesos densos, sin congelar) durante 1 época con AdamW, learning rate 2e-5, warmup del 10 por ciento, semilla 42, gradient checkpointing y batch efectivo de 192 (1 por GPU x 48 pasos de acumulación x 4 GPUs), lo que supone 319 pasos de optimizador. La pérdida se calcula como media sobre todos los tokens supervisados de cada paso: todos los turnos asistente se supervisan, mientras que los tokens de imagen y vídeo, los turnos de usuario y las cabeceras de rol se enmascaran.

El conjunto de entrenamiento agrupa tres fuentes: Merlin (TC abdominal) con 15.309 filas, RadGenome-ChestCT (volúmenes CT-RATE) con 24.128 filas y MultiCaRe (figuras de TC) con 21.659 filas. En Merlin y RadGenome, cada fila es un vídeo formado por 64 cortes axiales a 336 píxeles y 1 fps; MultiCaRe utiliza entre 1 y 16 imágenes por fila. La novedad respecto a la versión anterior (`ct-dense-v2-toknorm`) es que las filas de un solo turno de Merlin se fusionaron en una fila multi-turno por exploración, de modo que cada TC se ve una vez en lugar de aproximadamente dos. No se empleó split de validación para el entrenamiento. La codificación de cada corte empaqueta tres ventanas de unidades Hounsfield (HU) en los canales RGB (rojo: ventana amplia -1024 a 1024; verde: tejido blando -150 a 250; azul: hígado -5 a 145 o pulmón -1350 a 150). La pérdida final fue de aproximadamente 0,87 (0,99 de media en la época). No se ha ejecutado evaluación con datos reservados.

## Capacidades

- Generación de texto multimodal a partir de imágenes de TC y secuencias de cortes axiales representadas como vídeo.
- Interpretación de volúmenes CT con codificación de ventanas HU específicas (amplia, tejido blando, hígado o pulmón).
- Respuestas multi-turno: presencia de hallazgo, anomalía, localización, región, trastornos, tamaño y redacción de informe.
- Descripción y extracción de hallazgos sobre figuras de TC individuales (MultiCaRe).
- Conversación interactiva image-text-to-text compatible con text-generation-inference y endpoints.
- No hay evidencia proporcionada de soporte de tool calling, uso de agentes, modo de razonamiento explícito ni capacidades de audio.

## Casos de uso

- Asistencia a radiología en investigación: revisión de TC abdominales que clasifica presencia o ausencia de hallazgos y elabora un informe final consumiendo 64 cortes axiales por exploración. Adecuado por su entrenamiento específico en Merlin.
- Tamizado de anomalías torácicas: identificación de presencia, localización y trastornos en volúmenes CT-RATE de RadGenome, usando la codificación de ventana pulmonar en el canal azul.
- Anotación de figuras de artículos y casos clínicos: generación de pies de figura y hallazgos a partir de las imágenes de TC de MultiCaRe para acelerar la catalogación de literatura médica.
- Evaluación de modelos de visión multimodal: servir como referencia de investigador para comparar el efecto del empaquetado multi-turno por exploración frente a versiones previas como ct-dense-v2-toknorm.
- Apoyo a la generación de conjuntos de datos sintéticos: al producir informes estructurados y localizaciones a partir de volúmenes crudos, puede alimentar pipelines de preetiquetado en proyectos de investigación biomédica.
- Integración en prototipos de agentes clínicos experimentales: su formato conversacional y la compatibilidad con text-generation-inference permiten desplegarlo como servicio REST para investigación interna sobre datos anonimizados.
- Validación de sistemas de codificación HU: la dependencia en ventanas RGB concretas permite comprobar que los pipelines de preprocesamiento producen entradas consistentes con el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida final de ~0,87 (0,99 de media en la época) y ausencia de evaluación con split reservado.

## Requisitos de hardware

- VRAM estimada para inferencia: ~7,5 GB con pesos en bf16; con cuantización a 8 bits bajaría a unos 4 GB y a 4 bits a unos 2-2,5 GB (estimación orientativa, no confirmada en la documentación).
- El tamaño del repositorio (7,5 GB) sugiere que la descarga completa con safetensors requiere ese espacio en disco.
- GPU recomendadas: A100, H100 o L40 para cargas concurrentes; RTX 4090 (24 GB) para inferencia single-GPU sin problemas.
- Cabe en GPUs de consumo: sí, en GPUs con 8 GB o más en bf16 (por ejemplo RTX 3060 12 GB, RTX 4060 Ti 16 GB) y con cuantización en GPUs de 6-8 GB.
- Opciones de despliegue: transformers con `Qwen2_5_VLForConditionalGeneration` (probado), text-generation-inference (etiqueta presentes en el Hub), y endpoints compatibles; el uso de llama.cpp, Ollama o vLLM no está documentado para este modelo.
- Latencia y throughput estimados: no disponibles.
- Requisito específico de inferencia: las entradas de TC deben preprocesarse como vídeos de 64 cortes axiales a 336 px con la codificación de tres ventanas HU en RGB, de lo contrario el modelo recibirá entradas fuera de distribución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especialidad | Disponibilidad |
|---|---|---|---|---|---|
| ct-dense-v3-merlinmt | 3,75 mil millones | No disponible | No disponible | TC multimodal (abdomen, tórax, figuras) | Hugging Face (micdun) |
| ct-dense-v2-toknorm | No disponible | No disponible | No disponible | TC multimodal (versión previa, filas single-turn de Merlin) | Hugging Face (micdun) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3,75 mil millones | No disponible | No disponible | Modelo base multimodal general | Hugging Face (Qwen) |
| RadGenome-ChestCT (conjunto de datos, no modelo) | No aplica | No aplica | No disponible | TC torácica para entrenamiento | Hugging Face / repositorio |

La comparativa con alternativas del mismo dominio es limitada: no se dispone de resultados de benchmarks publicados para ct-dense-v3-merlinmt que permitan contrastarlo con otros modelos médicos multimodales como MedGemma o LLaVA-Med, por lo que esos datos figuran como no disponibles.

## Limitaciones y advertencias

- Modelo de investigación; el autor advierte explícitamente que no es apto para uso clínico.
- Sin evaluación en split de validación ni pruebas externas: la fiabilidad clínica y el riesgo de alucinación en hallazgos no están medidos.
- Licencia no disponible: no se puede confirmar la viabilidad de uso comercial ni las obligaciones de atribución.
- Idiomas no confirmados; no hay información sobre cobertura multilingüe.
- La inferencia depende de un preprocesado muy concreto de las ventanas HU; cualquier desviación (resolución, número de cortes, fps, codificación RGB) puede degradar severamente la calidad de las respuestas.
- Sesgos potenciales derivados de los tres conjuntos de entrenamiento (población, equipos de escáner, protocolos de adquisición) y de la mezcla con figuras de artículos científicos.
- Riesgo de sobreajuste a formatos de respuesta específicos de los datasets (por ejemplo, la estructura multi-turno de Merlin), lo que puede limitar la generalización a preguntas fuera de distribución.
- La pérdida final (~0,87) no es un indicador de rendimiento clínico; sin benchmarks públicos no se puede comparar con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/micdun/ct-dense-v3-merlinmt
- Versión anterior: https://huggingface.co/micdun/ct-dense-v2-toknorm
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
