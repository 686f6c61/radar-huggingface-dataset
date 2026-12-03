# google/medgemma-2-26B-A4B-it

## Resumen

MedGemma 2 26B-A4B-it es un modelo multimodal de generacion imagen-texto desarrollado por Google, especializado en tareas del dominio sanitario. Se distribuye a traves de Hugging Face bajo la licencia Health AI Developer Foundations, con acceso restringido que exige aceptar condiciones antes de la descarga. El identificador interno "A4B" y el recuento real de parametros en safetensors (25.805.936.206, aproximadamente 25,8 mil millones) sugieren una arquitectura de mezcla de expertos (MoE) con un subconjunto de parametros activos por token, aunque el dato exacto de parametros activos no esta disponible en la informacion proporcionada.

El modelo forma parte de la familia Gemma 4 (tag `gemma4`) y esta afinado para instrucciones (sufijo `-it`), lo que lo orienta a conversacion multi-turno y a la interpretacion de imagenes medicas junto con texto. Su relevancia actual radica en la creciente demanda de modelos abiertos con capacidad multimodal aplicables a radiologia, dermatologia, patologia o documentacion clinica, donde el acceso a pesos y la posibilidad de despliegue local son factores criticos por motivos de privacidad y cumplimiento normativo.

La ficha se elabora a partir de los metadatos publicados en Hugging Face. No se dispone de model card detallada, datos de entrenamiento, benchmarks ni informacion sobre idiomas en las fuentes consultadas, por lo que varios apartados se marcan explicitamente como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4), presumiblemente MoE segun el sufijo A4B; detalle no disponible |
| Parametros totales | 25.805.936.206 (aprox. 25,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se confirman GGUF ni otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | health-ai-developer-foundations (acceso restringido, requiere aceptacion de condiciones) |
| Formato de pesos | safetensors (tamano del repo: 51,6 GB) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia Gemma 4 y se distribuye como un transformer multimodal orientado a la tarea image-text-to-text, es decir, recibe imagenes y texto y genera texto. El sufijo "A4B" en el nombre, junto con el recuento de parametros totales cercano a 26 mil millones, apunta a una arquitectura de mezcla de expertos en la que solo una fraccion de los parametros se activa por token; sin embargo, el numero exacto de parametros activos, el numero de expertos y la politica de enrutamiento no se detallan en la informacion disponible.

No se han publicado en las fuentes consultadas datos sobre el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La model card no esta accesible en la busqueda realizada, por lo que estos extremos quedan como "no disponible".

## Capacidades

- Generacion de texto conversacional multi-turno, con sufijo `-it` que indica ajuste por instrucciones.
- Procesamiento de imagen y texto de forma conjunta (pipeline image-text-to-text), orientado a la interpretacion de imagenes en contexto clinico.
- Razonamiento sobre contenido visual medico: la denominacion "med" y la licencia Health AI Developer Foundations indican especializacion sanitaria, aunque el alcance exacto no esta documentado en las fuentes.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el campo de idiomas no aparece cumplimentado en Hugging Face.
- Modo thinking, vision, audio u otras capacidades especiales: no disponible; solo se confirma la entrada imagen-texto.

## Casos de uso

- Apoyo a la lectura de informes de imagen diagnostica: el modelo puede recibir una radiografia o una captura de modalidad de imagen medica junto con una pregunta en lenguaje natural y generar una descripcion textual; su naturaleza image-text-to-text lo hace adecuado para prototipos de asistencia a radiologos, siempre con supervision humana.
- Triaje de consultas con imagenes en atencion primaria: un paciente envia una fotografia de una lesion cutanea o de un documento clinico y el modelo genera una primera descripcion estructurada que el personal sanitario revisa antes de decidir la derivacion.
- Documentacion clinica asistida: transcripcion y resumen de notas con imagenes adjuntas (analiticas escaneadas, informes) para generar borradores de historia clinica, aprovechando la capacidad conversacional del ajuste `-it`.
- Investigacion en vision medica: fine-tuning sobre datasets propios de patologia o dermatologia gracias a la disponibilidad de pesos safetensors y a una licencia especifica para desarrolladores de salud, que permite adaptar el modelo a dominios concretos.
- Educacion y formacion medica: generacion de explicaciones sobre imagenes de atlas anatomicos o casos simulados para estudiantes, con la ventaja de poder desplegarse en infraestructura propia y evitar la exposicion de datos a servicios externos.
- Procesamiento de documentacion sanitaria multimodal: extraccion de informacion de formularios, recetas o resultados de laboratorio escaneados combinando OCR implicito con razonamiento textual, en entornos donde la privacidad impide usar APIs comerciales.
- Despliegue en entornos con requisitos de cumplimiento: al poder ejecutarse on-premise con pesos abiertos (bajo la licencia Health AI Developer Foundations), encaja en hospitales y aseguradoras que exigen que los datos no salgan de su infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 25,8 mil millones de parametros totales y pesos safetensors en precision nativa (probablemente bf16), el modelo completo ocupa del orden de 51,6 GB, lo que exige al menos 60-80 GB de VRAM para inferencia sin cuantizar.
- GPU recomendadas para precision completa: NVIDIA A100 80 GB, H100 80 GB o configuraciones multi-GPU (por ejemplo, 2x A100 40 GB) si no se dispone de una unica GPU de 80 GB.
- GPU de consumo: no cabe en tarjetas consumer de 24 GB (RTX 4090, RTX 3090) en precision nativa; seria necesario cuantizar a 4 bits (aproximadamente 13-15 GB) o 8 bits (aproximadamente 26 GB), aunque no se confirman variantes GGUF/AWQ/GPTQ publicadas.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI, llama.cpp u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles; dependen de la arquitectura MoE, del numero de parametros activos y del hardware, datos no publicados.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada. A continuacion se recoge una comparacion estructural basica con modelos multimodales abiertos de rango similar, marcando como "no disponible" los campos sin datos verificables.

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| MedGemma 2 26B-A4B-it | 25,8 mil millones (MoE, activos no disponibles) | no disponible | health-ai-developer-foundations | Restringido (gated) |
| Alternativas multimodales abiertas de rango 20-30B | no disponible | no disponible | no disponible | no disponible |

No se han podido verificar en las fuentes consultadas modelos comparables directos con datos de parametros, contexto y rendimiento, por lo que la comparativa cuantitativa queda como "no disponible".

## Limitaciones y advertencias

- El modelo esta especializado en dominio sanitario y no debe emplearse como sustituto del juicio clinico; cualquier uso en diagnostico o tratamiento requiere validacion regulatoria y supervision profesional.
- Riesgo de alucinacion en la descripcion de imagenes medicas: puede generar hallazgos inexistentes o interpretaciones erroneas, especialmente en modalidades poco representadas en el entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; en modelos medicos son frecuentes los sesgos por subrepresentacion de poblaciones, equipos de imagen o patologias poco prevalentes.
- Idiomas soportados: no disponibles; se desconoce si el modelo cubre castellano con calidad suficiente para uso clinico.
- Longitud de contexto: no disponible, lo que impide planificar casos de uso con historiales largos o series de imagenes.
- Licencia restrictiva: la licencia health-ai-developer-foundations y el acceso gated implican condiciones especificas para uso comercial y para despliegues en produccion; es obligatorio revisar los terminos antes de integrar el modelo.
- Ausencia de benchmarks publicados: no es posible comparar su rendimiento con alternativas ni estimar su calidad en tareas concretas sin evaluacion propia.
- Formato unico safetensors: la falta de variantes cuantizadas confirmadas complica el despliegue en hardware de gama media.
- Fecha de publicacion muy reciente (diciembre de 2026) y solo 1 descarga y 2 likes en el momento de la consulta: ecosistema y validacion comunitaria practicamente inexistentes.

## Enlaces

- Hugging Face: https://huggingface.co/google/medgemma-2-26B-A4B-it
- Repositorio de referencia de la familia Gemma en Hugging Face: https://huggingface.co/google (no se ha localizado enlace especifico adicional en la busqueda)
- Papers citados en los tags del modelo (referencias arXiv, sin URL directa verificada en las fuentes): arXiv:2406.19578, arXiv:2604.05081, arXiv:2405.03162, arXiv:2601.13918, arXiv:2308.16458, arXiv:2410.21591, arXiv:2605.20176, arXiv:2506.04405, arXiv:2505.11733, arXiv:2412.19260, arXiv:2203.14371, arXiv:2009.13081, arXiv:2603.09018, arXiv:1909.06146, arXiv:2511.15718, arXiv:2510.01179, arXiv:2411.15640, arXiv:1605.01397, arXiv:2404.05590, arXiv:2102.09542
