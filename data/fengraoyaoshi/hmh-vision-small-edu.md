# fengraoyaoshi/HMH-Vision-Small-EDU

## Resumen
HMH Vision Small EDU es un clasificador de imagenes de dos clases (`horizontal` y `vertical`) desarrollado por el usuario fengraoyaoshi como material educativo dentro del proyecto HMH Vision. Se trata de un modelo de vision tipo transformer con 23.600.640 parametros y 12 cabezas de atencion que procesa imagenes RGB de 224x224 divididas en parches de 16x16, generando una secuencia de 197 tokens que incluye un token global aprendido. A diferencia de los transformers convencionales, emplea ventanas locales de 7x7 con enlaces globales (9.997 aristas por cabeza) y reutiliza pesos entre bloques.

El modelo resuelve una tarea sintetica muy acotada: determinar si un patron de rayas generado proceduralmente es horizontal o vertical. Ha sido entrenado con 48 pasos, batch de 8, semilla 42 y tasa de aprendizaje 0,00009 sobre un conjunto de 512 imagenes sinteticas, y exportado en FP32 para el runtime nativo HMH Vision 0.1.1. Su relevancia es principalmente pedagogica: permite comparar anchos y numero de cabezas frente a la variante Nano con la misma resolucion y numero de llamadas a bloque, y sirve como caso reproducible de extremo a extremo con un generador de datos incluido.

El modelo no esta integrado en el ecosistema Transformers: los pesos usan el formato binario propietario HMHVIS01 y requieren el ejecutable C++17 del proyecto HMH Vision para su inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer con atencion por ventanas 7x7 y enlaces globales; 3 bloques distintos reutilizados en 2 pasadas (6 llamadas) |
| Parametros totales | 23.600.640 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 197 tokens (parches de 16x16 sobre 224x224 RGB mas token global aprendido) |
| Tipos de cuantizacion | no disponible; la exportacion distribuida es FP32 |
| Idiomas soportados | en, zh (etiquetas y documentacion; la tarea es de clasificacion visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | HMV (binario HMHVIS01), 94.402.658 bytes, FP32, solo inferencia |
| Tamano de entrada | 224 x 224 RGB, parches de 16 x 16 |
| Ancho y feed-forward | 768 y 2304 (feed-forward con compuerta) |
| Cabezas de atencion | 12 |
| Repo en Hugging Face | 0,1 GB |

## Arquitectura y entrenamiento
El modelo es un transformer de vision con tokenizacion por parches de 16x16 sobre imagenes de 224x224 RGB, lo que produce una secuencia de 197 tokens al anadir el token global aprendido. La atencion se restringe a ventanas locales de 7x7 combinadas con enlaces globales, con 9.997 aristas por cabeza y 12 cabezas en total. El ancho del modelo es 768 y el feed-forward con compuerta tiene 2304 unidades. Los pesos se comparten entre 3 bloques distintos aplicados en 2 pasadas, lo que suma 6 llamadas por inferencia.

El entrenamiento se realizo durante 48 pasos con batch de 8, semilla 42 y learning rate 0,00009 sobre un conjunto de 512 imagenes generadas proceduralmente. El generador produce patrones en escala de grises de 64x64 con variaciones de grosor, espaciado, fase, polaridad, deriva y ruido de pixel; cada par de orientaciones comparte los parametros de escena. El runtime replica la escala de grises en los tres canales RGB, redimensiona con interpolacion bilineal y normaliza los valores a [-1, 1]. El entrenamiento uso una GTX 1080 Ti con los kernels CUDA FP32 publicos y AdamW en host. No se documenta RLHF, DPO ni datos de origen natural: todo el entrenamiento es sintetico.

## Capacidades
- Clasificacion de imagenes en dos etiquetas: `horizontal` (0) y `vertical` (1), siempre eligiendo entre ambas incluso ante imagenes no relacionadas.
- Generacion de una distribucion de probabilidad (ranking top-k, con `--top 2`) sobre las dos clases.
- Inspeccion de metadatos del modelo mediante el subcomando `inspect` del runtime nativo.
- Ejecucion en CPU y GPU CUDA mediante ejecutables C++17 especificos.
- Soporte de verificacion de integridad por SHA-256 del archivo `model.hmv`.
- Idiomas de documentacion: ingles y chino; la tarea no implica generacion de texto.
- No soporta tool calling, agentes, razonamiento multi-paso, vision general ni audio.

## Casos de uso
- Docencia de transformers de vision: el modelo permite mostrar de forma reproducible como un transformer con ventanas locales y pesos compartidos clasifica patrones, comparando configuraciones con la variante Nano.
- Validacion de pipelines de datos sinteticos: el generador incluido en `stripe_benchmark.py` permite comprobar particiones de entrenamiento, validacion y test mediante el digest SHA-256 de los ficheros PGM.
- Pruebas de integracion del runtime HMH Vision: sirve como modelo de referencia de tamano pequeno para verificar compilacion CPU y CUDA, carga de cabeceras HMV y correctitud numerica.
- Control de orientacion en escaneos simulados: en un prototipo industrial podria actuar como detector rapido de rayas horizontales o verticales en imagenes binarias controladas, siempre que el dominio coincida con el sintetico.
- Benchmark de inferencia en hardware modesto: con 23,6 millones de parametros en FP32 (94,4 MB de exportacion), es util para medir latencia y throughput del runtime en GPU de gama consumer como la GTX 1080 Ti.
- Ejercicio de evaluacion frente a dominios fuera de distribucion: permite demostrar que un modelo con 100% de acierto en datos sinteticos no generaliza a imagenes naturales ni a braille.

## Benchmarks y rendimiento

| Split | Correctos | Precision | Entropia cruzada media |
|---|---:|---:|---:|
| Validacion | 128/128 | 100,00% | 2,51986e-08 |
| Test independiente | 128/128 | 100,00% | 2,04344e-09 |

La evaluacion se realizo sobre el archivo exportado real con CUDA FP32. Cada split contiene 64 semillas de escena independientes renderizadas en dos orientaciones; todos los splits proceden del mismo generador sintetico. No se han publicado resultados de benchmarks de proposito general (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 95 MB para los pesos FP32 mas el coste de activaciones para una imagen de 224x224; no se han publicado mediciones exactas.
- GPU utilizada en entrenamiento y evaluacion: GTX 1080 Ti con kernels CUDA FP32.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA y suficiente memoria para 94,4 MB de pesos deberia ser suficiente. Tambien existe ejecutable CPU.
- Cabe en GPU consumer: si, el archivo de pesos ocupa 94,4 MB en FP32.
- Opciones de despliegue: ejecutable nativo C++17 `hmh-vision` con backend `cpu` o `cuda`. No es compatible con vLLM, llama.cpp, Ollama, TGI ni pipelines de Transformers.
- Latencia y throughput: no disponibles; dependen del hardware, los compiladores y el orden de operaciones en coma flotante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HMH Vision Small EDU | 23.600.640 | 224x224 RGB, 197 tokens | 100,00% en validacion y test sinteticos (128/128) | Apache 2.0 | Hugging Face, formato HMV |
| HMH Vision Nano | no disponible | misma resolucion y parches | no disponible | no disponible | mismo repositorio HMH Vision |
| ViT-Small (16x16, 224) | 22,1 M (referencia estandar) | 224x224 RGB, 197 tokens | no disponible en esta ficha | no disponible | ecosistema Transformers |

La comparativa directa con la variante Nano tiene como objetivo aislar el efecto del ancho y del numero de cabezas, segun indica la model card. El resto de alternativas del ecosistema no se ha evaluado con el mismo generador sintetico, por lo que no hay datos comparables.

## Limitaciones y advertencias
- Tarea extremadamente acotada: solo clasifica rayas horizontales frente a verticales y fuerza una de las dos etiquetas incluso ante imagenes no relacionadas.
- Evaluacion sobre datos sinteticos del mismo generador: los resultados del 100% no aportan evidencia sobre imagenes naturales ni sobre calidad de reconocimiento de braille.
- Uso asistencial: la model card advierte explicitamente de que los resultados no demuestran seguridad para aplicaciones de asistencia a personas con discapacidad visual.
- Riesgo de alucinacion: al no existir opcion de rechazo, el modelo siempre asigna una etiqueta aunque la imagen no contenga rayas.
- Reproducibilidad: hardware, compiladores y orden de operaciones en coma flotante pueden alterar los resultados; se recomienda verificar el SHA-256 `e733b99f84ab12f7243e54d37225c6b9aedf77cbf228598531509568b88877d5`.
- Entrenamiento muy corto (48 pasos, 512 imagenes): no hay garantia de robustez fuera de la distribucion del generador.
- Compatibilidad: los pesos HMV no se pueden cargar con Transformers; es obligatorio usar el runtime HMH Vision.
- Licencia Apache 2.0: permite uso comercial, modificacion y redistribucion, pero exige incluir la licencia, conservar los avisos aplicables y marcar los ficheros modificados. Las dependencias de terceros mantienen sus propios terminos.
- El repositorio distribuido solo incluye el export de inferencia compacto; para continuar el entrenamiento hay que regenerar un checkpoint completo con el procedimiento indicado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/fengraoyaoshi/HMH-Vision-Small-EDU
- Repositorio principal HMH Vision: https://huggingface.co/fengraoyaoshi/HMH-Vision
- Pesos (model.hmv): https://huggingface.co/fengraoyaoshi/HMH-Vision-Small-EDU/resolve/main/model.hmv?download=true
- Configuracion (config.json): https://huggingface.co/fengraoyaoshi/HMH-Vision-Small-EDU/blob/main/config.json
- Generador y receta de entrenamiento (stripe_benchmark.py): https://huggingface.co/fengraoyaoshi/HMH-Vision-Small-EDU/blob/main/stripe_benchmark.py
- Licencia: https://huggingface.co/fengraoyaoshi/HMH-Vision-Small-EDU/blob/main/LICENSE
- Diagrama de arquitectura: https://huggingface.co/fengraoyaoshi/HMH-Vision/resolve/main/docs/architecture-en.png
- Instrucciones de compilacion del runtime: https://huggingface.co/fengraoyaoshi/HMH-Vision#build-the-runtime
