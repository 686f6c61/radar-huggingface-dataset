# iclropen/evidence-audit-timezero7b-pc-a025-s0

## Resumen

`evidence-audit-timezero7b-pc-a025-s0` es un adaptador LoRA (PEFT) para el modelo base `wwwyyy/TimeZero-Charades-7B`, una variante de Qwen2.5-VL de 7.000 millones de parametros orientada a la localizacion temporal de eventos en video (*video temporal grounding*). Lo publica el perfil `iclropen` como copia anonima de la release para la revision de ICLR 2027 del articulo *Accuracy Is Not Evidence: Measuring and Training Evidence Dependence in Video Temporal Grounding*.

El adaptador no busca mejorar directamente el IoU o la precision de localizacion, sino ensenar al modelo a depender del contenido visual real del evento en lugar de atajos o sesgos del conjunto de datos. Para ello aplica un objetivo "placebo-controlled" con alfa = 0.25: penaliza que la probabilidad de la respuesta anotada caiga cuando se editan fotogramas del evento, pero tambien penaliza que caiga en exceso cuando se edita una zona fuera del evento (edicion placebo), de modo que el modelo no se vuelva sensible a cualquier cambio del video.

Es relevante ahora porque introduce una metodologia de auditoria de evidencia en tareas de video, un area donde la alta puntuacion de benchmark puede coexistir con modelos que ignoran el video. El adaptador ocupa 0.2 GB, se entrena sobre 2.400 pares del split de entrenamiento de Charades-STA en 300 pasos y requiere transformers 5.x para cargarse correctamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen2.5-VL (transformer multimodal vision-lenguaje con torre visual y encoder de video) |
| Parametros totales | No disponible para el adaptador; el modelo base TimeZero-Charades-7B declara 7B en su nombre |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de video: 2 fps, maximo 768 fotogramas) |
| Tipos de cuantizacion | No disponible (el adaptador se entrega en safetensors y se carga en bfloat16 sobre el base) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

Hiperparametros del adaptador: LoRA con r=16, alpha=32, dropout 0.05, aplicado a las proyecciones q/k/v/o y gate/up/down.

## Arquitectura y entrenamiento

El adaptador se inyecta sobre `wwwyyy/TimeZero-Charades-7B`, que la clase de carga (`Qwen2_5_VLForConditionalGeneration`) identifica como un Qwen2.5-VL. El LoRA no modifica la arquitectura del base: reparametriza las proyecciones de atencion (consulta, clave, valor y salida) y las proyecciones MLP (gate, up y down) de las capas del transformer, con un rango de 16.

El entrenamiento usa el objetivo placebo-controlled descrito en la seccion 4 del articulo. Se conserva la verosimilitud de la respuesta anotada ponderada por alfa, y se anaden dos margenes por cada operador de edicion: la respuesta anotada debe ser mas probable en el video limpio —y en un video con una edicion placebo emparejada fuera del evento— que en el video con el evento editado. Una funcion hinge mantiene la caida bajo la edicion placebo dentro de un limite fijado por el modelo de referencia. Los pesos por operador se fijan con Group-DRO, con alfa = 0.25 y beta = 0.1, y un limite placebo de caida <= 1.25 x caida de referencia + 0.10.

Datos y configuracion: 2.400 pares del split de entrenamiento de Charades-STA, 300 pasos de optimizador con acumulacion de gradiente 8, tasa de aprendizaje 5e-6, semilla 0 y plantilla de prompt `timer1_default`. Los operadores de edicion son swap, mask, blur, tshift y shuffle, aplicados dos por ejemplo. El video se muestrea a 2 fps con un maximo de 768 fotogramas. El entrenador es `code/27_papo_train_qcdro_v3seln_r5.py`.

## Capacidades

- Localizacion temporal de eventos en video sobre el dominio de Charades-STA (prediccion de intervalos de inicio y fin a partir de una descripcion textual).
- Razonamiento conjunto video-lenguaje: procesa fotogramas a 2 fps (hasta 768) junto con la consulta en texto.
- Dependencia de evidencia: el entrenamiento placebo-controlled busca que la prediccion cambie de forma especifica cuando se edita el evento y se mantenga estable ante ediciones irrelevantes.
- Evaluacion y auditoria: el adaptador se usa con los scripts del repo `iclropen/evidence-audit-code`, que aceptan `--model  --adapter <adaptador>`.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes o modo de razonamiento explicito: no disponible (no se documenta capacidad especifica).
- Vision: si, mediante la torre visual heredada del modelo base Qwen2.5-VL.
- Audio: no disponible.

## Casos de uso

- Auditoria de evidencia en modelos de video: aplicar este adaptador y los scripts de evaluacion para medir cuanto cambia la prediccion al editar fotogramas del evento frente a editar zonas ajenas, y detectar modelos que "aciertan sin mirar".
- Busqueda y recuperacion de momentos en video: dado un texto como "una persona abre una puerta", localizar el intervalo correspondiente en videos de interiores o actividad domestica, uso alineado con Charades-STA.
- Investigacion academica sobre atajos de benchmark: usar el checkpoint como referencia experimental (aparece en las tablas 6, 7, 10 y 13-17 y en las figuras 1, 4, 5 y 11 del articulo) para reproducir resultados frente al base sin adaptador.
- Construccion de pipelines de anotacion asistida: prelocalizar candidatos temporales en un video antes de la revision humana, reduciendo el coste de revision manual.
- Evaluacion de robustez en produccion de video analitica: comprobar si una instalacion de vigilancia o indexing depende de patrones de fondo y no del evento descrito, mediante ediciones controladas.
- Generacion de datos de entrenamiento contrastivos: usar el adaptador y los operadores de edicion (swap, mask, blur, tshift, shuffle) para sintetizar pares "video limpio / video editado" en nuevas tareas de grounding.
- Demostracion reproducible en revision por pares: el repositorio mantiene la copia anonima e inmutable para verificacion de resultados, con instrucciones de carga y un comprobador de claves LoRA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita que el adaptador aparece en las tablas 6, 7, 10 y 13-17 y en las figuras 1, 4, 5 y 11 del articulo (arXiv:2611.30320), pero no incluye las cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada: el adaptador pesa 0.2 GB; la inferencia debe soportar el modelo base de 7B en bfloat16 (en torno a 14-16 GB de VRAM para pesos, mas el coste de la torre visual y de hasta 768 fotogramas, no cuantificado en la informacion).
- GPU recomendadas: no disponibles en la informacion; el ejemplo de carga usa `device_map="auto"`, lo que permite repartir el modelo entre GPUs.
- GPU de consumo: viable en tarjetas de 24 GB (por ejemplo, una RTX 4090) para el base en bfloat16 si se reduce el numero de fotogramas; no se documenta una configuracion de cuantizacion del adaptador.
- Opciones de despliegue: no se documenta vLLM, llama.cpp, Ollama ni TGI; la ruta soportada es `transformers` (5.x, probado 5.12.1) con `peft` >= 0.19.1 y `qwen-vl-utils`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `evidence-audit-timezero7b-pc-a025-s0` (adaptador) | LoRA sobre base 7B | 2 fps, hasta 768 fotogramas | No publicado en la ficha | other | Hugging Face (`iclropen`) |
| `wwwyyy/TimeZero-Charades-7B` (base) | 7B | No disponible | No disponible | No disponible | Hugging Face (`wwwyyy`) |
| Otros adaptadores/checkpoints del proyecto | No disponible | No disponible | No disponible | No disponible | Hugging Face (`jinzijie-bupt`) |

No se dispone de datos suficientes para comparar cifras de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- Compatibilidad de versiones: los adaptadores guardados con transformers 4.51 y con transformers 5.x usan nombres de modulo distintos. Cargar uno bajo la otra version no lanza error pero deja las ponderaciones LoRA sin usar; hay que emplear transformers 5.x (probado 5.12.1) y `peft` >= 0.19.1, y verificar con `tools/check_lora_keys.py`.
- Licencia "other": no se detallan los terminos; no puede asumirse uso comercial sin consultar la licencia del modelo base y la del proyecto.
- Dominio limitado: el adaptador se entrena con 2.400 pares de Charades-STA, un conjunto de actividades domesticas, por lo que la generalizacion a otros dominios de video no esta documentada.
- Riesgo de sobreajuste al protocolo de auditoria: al optimizar margenes frente a operadores de edicion concretos (swap, mask, blur, tshift, shuffle), la medicion de dependencia de evidencia puede no trasladarse a tipos de edicion no previstos.
- Idioma: no consta el conjunto de idiomas soportados; el prompt usa la plantilla `timer1_default` del proyecto.
- Entrada de video restringida: 2 fps y maximo 768 fotogramas, lo que limita la cobertura temporal de videos largos.
- Alucinacion: no se publican tasas de alucinacion ni evaluaciones cualitativas en la informacion disponible.
- Sesgos: no se documentan analisis de sesgos del conjunto Charades-STA.
- Estado del articulo: la ficha del repositorio procede de una copia anonima de revision; el propio autor indica que fue aceptado en ICLR 2217 y mantenido sin cambios, pero no se proporcionan datos de rendimiento en el repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/iclropen/evidence-audit-timezero7b-pc-a025-s0
- Modelo base: https://huggingface.co/wwwyyy/TimeZero-Charades-7B
- Repositorio de codigo de la release: https://huggingface.co/iclropen/evidence-audit-code
- Articulo (arXiv): https://arxiv.org/abs/2611.30320
- Codigo en GitHub: https://github.com/jinzijie-bupt/Accuracy-Is-Not-Evidence
- Modelos y datos del autor: https://huggingface.co/jinzijie-bupt
- Pagina del proyecto: https://jinzijie-bupt.github.io/Accuracy-Is-Not-Evidence/
