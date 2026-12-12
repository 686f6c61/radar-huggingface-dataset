# gatheluck/dinov3-vith16plus-coco2017-linear-probe

## Resumen

DINOv3 ViT-H+/16 frozen-feature probes for COCO 2017 object detection es un conjunto de tres cabezales de deteccion de objetos entrenados sobre el encoder congelado DINOv3 ViT-H+/16 de Meta (facebook/dinov3-vith16plus-pretrain-lvd1689m). Lo publica el usuario gatheluck como parte del proyecto *Revisiting Vision Model Baselines in the Deep Learning Era*, cuyo objetivo es establecer lineas base reproducibles y comparables para modelos de vision en tareas estandar. No es un modelo generativo ni un detector listo para produccion: es un artefacto de evaluacion que permite medir cuanto rendimiento se obtiene explotando caracteristicas congeladas de DINOv3 sin reentrenar el backbone.

El detector consume la rejilla final de patch tokens del ViT-H+/16, aplica una piramide de caracteristicas aprendida, una region proposal network (RPN) y cabezas ROI para producir cajas delimitadoras. Se publican tres semillas con pesos Safetensors independientes, cada una con su bbox AP en COCO 2017, lo que permite estimar la varianza del procedimiento de lectura. El resultado agregado es de 36,43 ± 0,02 AP de caja, una cifra que sirve como referencia para comparar encoders de vision de gran tamano en deteccion con backbone congelado.

La relevancia actual es metodologica: en un ecosistema saturado de modelos fundacionales de vision, disponer de sondas lineales y cabezales congelados estandarizados facilita comparaciones honestas entre encoders (DINOv3, SigLIP, CLIP, etc.) sin confundir el efecto del preentrenamiento con el de un fine-tuning agresivo. El repositorio ocupa 0,2 GB e incluye solo los parametros de la tarea y la documentacion, no el encoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-H+/16 congelado (DINOv3) + piramide de caracteristicas aprendida, RPN y cabezas ROI |
| Parametros totales | no disponible (el repo de 0,2 GB contiene solo los parametros de la tarea; el encoder se obtiene por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen, no texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | DINOv3 License (license: other, license_name: dinov3) |
| Formato de pesos | Safetensors (un fichero por semilla: seed-0, seed-1, seed-2) |

## Arquitectura y entrenamiento

El backbone es el Vision Transformer DINOv3 ViT-H+/16 preentrenado por Meta con el objetivo de destilacion autosupervisada de DINOv3 sobre el corpus LVD-1689M. En esta ficha el backbone permanece congelado: no se actualizan sus pesos durante el entrenamiento del detector. Sobre la rejilla final de patch tokens se monta una piramide de caracteristicas aprendida que alimenta una region proposal network y cabezas ROI, siguiendo el esquema clasico de deteccion en dos etapas. El modelo base referenciado es facebook/dinov3-vith16plus-pretrain-lvd1689m, y el autor indica que hay que descargar el encoder congelado por separado desde un commit concreto.

El entrenamiento se realiza sobre COCO 2017 (Lin et al.), con los identificadores de categoria y anotaciones oficiales del dataset. Se entrenan tres semillas independientes y se reporta el AP de caja de cada una (36,42, 36,46 y 36,43), lo que da una media de 36,43 ± 0,02. El autor verifico que los tres ficheros Safetensors exportados producen las mismas salidas que sus checkpoints de origen sobre tres imagenes reales de evaluacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de COCO 2017, ni si se aplicaron tecnicas de aumento de datos o regularizacion especificas.

## Capacidades

- Deteccion de objetos en dos etapas sobre imagenes de entrada, con salida de cajas delimitadoras y etiquetas de categoria de COCO 2017.
- Extraccion de caracteristicas visuales de alta calidad a partir del encoder DINOv3 ViT-H+/16 congelado, reutilizable como base para otras tareas de vision.
- Reproducibilidad controlada: tres semillas con pesos publicados y puntuaciones individuales, lo que permite analizar la varianza del procedimiento de lectura.
- Evaluacion estandarizada de encoders de vision: sirve como sonda congelada para comparar DINOv3 con otros backbones bajo el mismo protocolo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto.
- No tiene capacidades multilingues ni de vision-lenguaje; es exclusivamente un modelo de vision para deteccion.
- No dispone de modo thinking, vision generativa, audio ni otras capacidades especiales.

## Casos de uso

- Benchmarking de encoders de vision: usar el cabezal congelado como sonda estandar para comparar DINOv3 ViT-H+/16 con otros backbones (SigLIP, CLIP, etc.) en deteccion sobre COCO 2017, manteniendo constante el protocolo de lectura.
- Reproduccion de resultados academicos: cargar los pesos de cada semilla y verificar el AP de caja reportado (36,42, 36,46, 36,43) para validar pipelines de evaluacion propios antes de publicar comparativas.
- Estudio de la varianza de inicializacion: las tres semillas permiten cuantificar cuanto varia el AP de caja por efecto de la inicializacion aleatoria de las cabezas, con una desviacion tipica de 0,02 puntos.
- Prototipado de deteccion en dos etapas: servir de punto de partida para experimentar con piramides de caracteristicas, RPN y cabezas ROI sobre caracteristicas DINOv3 congeladas antes de invertir en fine-tuning completo.
- Docencia e investigacion en vision por computador: ejemplo reproducible de como evaluar un backbone fundacional con cabezales ligeros, util en cursos y laboratorios.
- Analisis de transferibilidad: medir la calidad de las caracteristicas de DINOv3 en una tarea densa (deteccion) frente a tareas de clasificacion o segmentacion, para decidir si conviene congelar o afinar el encoder en un proyecto real.
- Base para comparativas internas: si una organizacion evalua varios encoders para su producto de vision, este cabezal proporciona una referencia publica y trazable con la que contrastar sus propias mediciones.

## Benchmarks y rendimiento

| Semilla | bbox AP (COCO 2017) |
|---|---:|
| 0 | 36,42 |
| 1 | 36,46 |
| 2 | 36,43 |
| Media | 36,43 ± 0,02 |

El unico benchmark publicado en la informacion disponible es el AP de caja en COCO 2017 con el encoder congelado. No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas, por no ser aplicables a un modelo de vision. Tampoco se incluyen comparaciones numericas con otros encoders en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del encoder ViT-H+/16 (que se descarga aparte) y de las cabezas de deteccion; el repositorio de la tarea solo ocupa 0,2 GB.
- GPU recomendadas: no disponible. Al tratarse de un ViT-H+/16, se espera que requiera GPU de clase profesional (A100, H100) para inferencia comoda, pero el autor no publica mediciones.
- Compatibilidad con GPU de consumo: no disponible. No se confirma que quepa en RTX 4090 u otras GPU de consumo con las configuraciones habituales.
- Opciones de despliegue: no disponible. El autor no menciona vLLM, llama.cpp, Ollama, TGI ni ningun otro runtime; el flujo descrito consiste en construir el modelo de evaluacion y cargar los Safetensors manualmente.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-H+/16 frozen-feature probe (esta ficha) | no disponible (encoder aparte) | no aplica | Deteccion COCO 2017, backbone congelado | DINOv3 License | Hugging Face, 3 semillas |
| DINOv3 ViT-H+/16 (encoder base) | no disponible | no aplica | Vision general (clasificacion, segmentacion, deteccion con fine-tuning) | DINOv3 License | Hugging Face (facebook/dinov3-vith16plus-pretrain-lvd1689m) |
| Otras sondas congeladas del proyecto Vision Model Baselines | no disponible | no aplica | Deteccion COCO 2017 | segun modelo base | Repositorio del proyecto |

No se dispone en la informacion proporcionada de resultados numericos de modelos alternativos bajo el mismo protocolo, por lo que la comparativa cuantitativa queda como no disponible. La comparacion natural es contra el propio encoder DINOv3 con fine-tuning completo, pero el autor no publica esa cifra en la model card.

## Limitaciones y advertencias

- No es un modelo generativo ni un asistente: no procesa texto, no responde preguntas y no tiene capacidades linguisticas.
- El encoder no esta incluido en el repositorio; hay que descargarlo por separado desde un commit concreto de facebook/dinov3-vith16plus-pretrain-lvd1689m, lo que anade un paso manual y un riesgo de desalineacion de versiones.
- La carga de los pesos requiere construir el modelo de evaluacion y verificar claves y formas contra task_config.json; un mapeo incorrecto puede producir resultados silenciosamente erroneos.
- El rendimiento esta acotado por el protocolo de backbone congelado: el AP de caja de 36,43 es inferior al que se obtendria con fine-tuning completo, y no debe interpretarse como el techo del encoder.
- Entrenado exclusivamente sobre COCO 2017: las 80 categorias oficiales delimitan su espacio de etiquetas; no generaliza a categorias fuera de ese conjunto sin reentrenamiento.
- Riesgo de sesgo heredado del dataset COCO y del corpus de preentrenamiento LVD-1689M, con posibles desequilibrios por categoria, contexto geografico y representacion visual.
- Riesgo de alucinacion en el sentido de detecciones falsas positivas o cajas mal localizadas, especialmente en objetos pequenos u ocluidos, propio de cualquier detector en dos etapas.
- Licencia DINOv3 License (license: other): es imprescindible revisar LICENSE y NOTICE antes de cualquier uso comercial; no es una licencia permisiva estandar tipo Apache o MIT.
- Solo se incluyen parametros de tarea y documentacion; no hay garantia de mantenimiento, actualizaciones ni soporte por parte del autor.
- Creado y actualizado en diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso comunitario ni validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gatheluck/dinov3-vith16plus-coco2017-linear-probe
- Encoder base DINOv3 ViT-H+/16: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m
- Commit concreto del encoder indicado por el autor: https://huggingface.co/facebook/dinov3-vith16plus-pretrain-lvd1689m/tree/c807c9eeea853df70aec4069e6f56b28ddc82acc
- Recursos del proyecto y paper: https://gatheluck.github.io/VisionModelBaselines/
- Dataset COCO 2017: https://cocodataset.org/
- Pesos por semilla: weights/seed-0.safetensors, weights/seed-1.safetensors, weights/seed-2.safetensors (dentro del repositorio)
- Configuracion de la tarea: task_config.json (dentro del repositorio)
- Licencia: LICENSE (dentro del repositorio)
- Atribucion: NOTICE (dentro del repositorio)
