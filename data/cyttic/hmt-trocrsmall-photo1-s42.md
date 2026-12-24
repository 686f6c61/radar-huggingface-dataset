# cyttic/hmt-trocrsmall-photo1-s42

## Resumen

`cyttic/hmt-trocrsmall-photo1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) desarrollado por el usuario cyttic, que emplea una arquitectura basada en CTC (Connectionist Temporal Classification) y pesa 22,4 millones de parametros. Forma parte del estudio de *data augmentation* denominado «htr-metrics-transfer»: se trata de la variante del modelo `trocrsmall` entrenada con la estrategia de aumento de datos `photo1` y la semilla 42.

El modelo trabaja exclusivamente con hebreo (`he`) y fue entrenado sobre el conjunto `cyttic/hhd-optionb-split`, excluyendo los escritores asignados a validacion, lo que permite medir la transferencia de rendimiento a escritores no vistos. En la particion de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje, alcanza un CER de 0,2233 y un WER de 0,7383.

Su relevancia radica en que documenta de forma reproducible el efecto de una tecnica concreta de aumento de datos sobre tareas de transcripcion manuscrita de hebreo, con los pesos publicados en formato safetensors y un tamaño de repositorio de solo 0,1 GB, lo que lo hace ligero para experimentos comparativos y de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo card solo indica que es HTR con decodificacion CTC) |
| Parametros totales | 22.421.004 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo como una red de reconocimiento de texto manuscrito con salida CTC. El model card no detalla la arquitectura interna (si es una CNN con capas recurrentes, un transformer visual o un modelo hibrido), ni especifica la resolucion de entrada, el vocabulario de salida ni la longitud maxima de secuencia.

El entrenamiento se realizo sobre el conjunto `cyttic/hhd-optionb-split` en su particion de train excluyendo los escritores del conjunto de desarrollo, lo que configura una evaluacion estricta de generalizacion a escritores no vistos. La variante corresponde al aumento de datos `photo1` con semilla 42, dentro del estudio `htr-metrics-transfer`. No se reportan datos sobre numero de tokens de entrenamiento, composicion del dataset, regularizacion, ni sobre uso de preentrenamiento o ajuste fino a partir de un modelo base.

## Capacidades

- Reconocimiento y transcripcion de texto manuscrito en hebreo.
- Decodificacion CTC de secuencias (greedy decoding).
- Modelo de solo inferencia para tareas de HTR; no esta disenado para generacion de texto libre ni para conversacion.
- Capacidad multilingue: limitada al hebreo (`he`).
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible; el modelo no esta orientado a esas funciones.
- Capacidad de vision integrada: no disponible en la informacion proporcionada (aunque la tarea HTR implica procesamiento de imagenes, no se describe el modulo de vision).

## Casos de uso

- Digitalizacion de archivos historicos en hebreo: el modelo puede transcribir documentos manuscritos del conjunto HHD Option-B o de colecciones similares, procesando imagenes linea a linea o pagina a pagina en un pipeline de OCR/HTR.
- Investigacion en sobreajuste y aumento de datos: al estar publicado con una semilla y una estrategia de augmentation concretas, sirve como referencia controlada para comparar con otras variantes (`photo` con distintos parametros o semillas) creadas por el mismo autor dentro del estudio `htr-metrics-transfer`.
- Evaluacion de transferencia entre escritores: su entrenamiento exclude a los escritores de desarrollo, por lo que es util en experimentos que midan cuan bien un modelo HTR generaliza a caligrafias no vistas.
- Transcripcion asistida en entornos de bajo presupuesto: con 22,4 millones de parametros y 0,1 GB de pesos, puede ejecutarse en CPU o en GPU de consumo para procesar lotes de imagenes sin requerir infraestructura de servidor.
- Generacion de pares imagen-transcripcion para conjunto de datos: la salida del modelo puede usarse como pseudoetiquetado en un proceso de etiquetado asistido sobre corpus manuscritos en hebreo.
- Benchmark de pipelines HTR: al reportar CER y WER sin modelo de lenguaje y con decodificacion greedy, permite comparar directamente con otros modelos o variantes que usen la misma configuracion de decodificacion.

## Benchmarks y rendimiento

El model card reporta un unico resultado en la particion de test HHD Option-B, con decodificacion greedy y sin modelo de lenguaje:

| Metrica | Valor | Configuracion |
|---|---|---|
| CER | 0,2233 | Test HHD Option-B, greedy, sin LM |
| WER | 0,7383 | Test HHD Option-B, greedy, sin LM |

No se han publicado resultados de benchmarks adicionales (ni comparaciones con otros modelos) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 22.421.004 parametros en safetensors y un tamano de repositorio de 0,1 GB, los pesos ocupan aproximadamente 0,09 GB en precision completa; en fp16 o bf16 caben holgadamente en cualquier GPU con 2 GB de VRAM o mas. La VRAM adicional depende de la resolucion y el tamano de las imagenes de entrada, no disponible.
- GPU recomendadas: no se especifican; por tamano, el modelo no requiere A100, H100 ni aceleracion de datacenter. Una RTX 2060, RTX 3060, RTX 4090 o incluso una T4 son mas que suficientes.
- Cabe en consumer GPU: si, en cualquier GPU de consumo actual con 4 GB o mas de VRAM, y en CPU para lotes pequenos.
- Opciones de despliegue: no disponible; el model card no menciona integracion con vLLM, llama.cpp, Ollama ni TGI. Al ser safetensors y estar orientado a HTR, su despliegue habitual seria mediante scripts de inferencia basados en PyTorch o frameworks de OCR/HTR.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

La informacion proporcionada no incluye modelos comparables; no disponible.

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/hmt-trocrsmall-photo1-s42 | 22.421.004 | no disponible | CER 0,2233 / WER 0,7383 (test HHD Option-B) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas no especificadas en la informacion disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia `cc-by-nc-sa-4.0`: restringe el uso a fines no comerciales y exige compartir bajo la misma licencia las obras derivadas, lo que impide su uso en productos comerciales sin autorizacion.
- Modelo especifico de un unico idioma (`he`): no es util para transcripcion en castellano ni en otras lenguas.
- El modelo es una variante de un estudio de augmentation (semilla 42, estrategia `photo1`), por lo que su rendimiento esta muy condicionado a las caracteristicas del conjunto de entrenamiento HHD Option-B y probablemente degrade en dominios de caligrafia distintos.
- Los valores reportados de CER 0,2233 y WER 0,7383 son altos para produccion: sin un modelo de lenguaje o postprocesado, el WER superior al 73 % hace recomendable revisar o combinar con otros modelos antes de usar la transcripcion.
- Riesgo de alucinacion: no aplica en el sentido generativo; en HTR el riesgo equivalente es la produccion de transcripciones incorrectas o secuencias inesperadas en imagenes de baja calidad.
- El model card no documenta sesgos por escritor, genero, estilo caligrafico ni limitaciones de contexto de imagen (resolucion maxima, longitud de secuencia), por lo que esas condiciones deben validarse antes de desplegar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia publica de uso ni de validacion por terceros.
- No se proporciona informacion sobre requisitos de imagen de entrada ni sobre integracion en pipelines estandar (OCR/HTR), por lo que el despliegue requiere trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-photo1-s42
- Conjunto de datos de entrenamiento referido: `cyttic/hhd-optionb-split`
- Referencia del estudio: `results.json` (mencionado en el model card, no se proporciona URL directa)
- Papers, blogs, repositorios y demos adicionales: no disponible
