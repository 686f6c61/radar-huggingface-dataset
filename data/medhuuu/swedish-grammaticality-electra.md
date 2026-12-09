# medhuuu/swedish-grammaticality-electra

## Resumen

Swedish grammaticality scorer es un modelo de clasificación de texto especializado en detectar errores gramaticales en sueco. Lo desarrolla el usuario medhuuu y parte del discriminador ELECTRA base sueco de KBLab (125M parámetros), al que se ha aplicado un ajuste fino supervisado para producir una puntuación continua entre 0 y 1 que refleja la corrección gramatical de un texto. El modelo resuelve un problema concreto: asignar una nota graduada de gramaticalidad en lugar de una etiqueta binaria, de modo que un texto correcto obtiene aproximadamente 0,95, un texto con un error ronda 0,4 y con tres errores baja a 0,1.

La relevancia práctica del modelo está en su tamaño reducido (124,7 millones de parámetros) y en su empaquetado en ONNX, que permite inferencia sin PyTorch en CPU con latencias de pocos segundos para lotes de un centenar de textos. Está entrenado sobre un corpus sintético de errores generados por reglas a partir de Wikipedia sueca, Tatoeba y Talbanken, combinado con el conjunto DaLAJ-GED de SuperLim 2.0, que aporta errores reales de aprendices. El resultado es una herramienta de filtrado y evaluación gramatical orientada al sueco, con licencia CC BY-SA 4.0 y un contexto máximo de 512 tokens.

Se trata de un modelo de nicho, no de un LLM generativo: no produce texto, solo puntúa. Su utilidad está en pipelines de control de calidad lingüística, generación aumentada con verificación gramatical o evaluación de sistemas de corrección de errores en sueco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ELECTRA (discriminador), fine-tuned para clasificación de secuencias con una sola salida |
| Parametros totales | 124.691.713 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (los textos se truncan a 512) |
| Tipos de cuantizacion | no disponible (el repo incluye pesos ONNX y safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors y ONNX |
| Modelo base | KBLab/electra-base-swedish-cased-discriminator |
| Pipeline | text-classification |
| Tamano del repositorio | 2,0 GB |
| Libreria declarada | onnx |

## Arquitectura y entrenamiento

El modelo es un ELECTRA base en configuracion de discriminador, con 124,7 millones de parametros y vocabulario en sueco con distincion de mayusculas y minusculas. Sobre esa base se anade una cabeza de clasificacion con una unica salida logit; la puntuacion final se obtiene aplicando sigmoid a ese logit. El entrenamiento usa entropia cruzada binaria contra una puntuacion blanda (soft score) asignada a cada texto, lo que convierte el problema en una regresion disfrazada de clasificacion binaria.

Los datos de entrenamiento suman 197.546 textos y provienen de dos fuentes. La primera es el dataset sintetico medhuuu/swedish-grammaticality-synthetic, construido insertando errores basados en reglas en frases de Wikipedia sueca, Tatoeba y Talbanken, con puntuaciones graduadas segun el numero y tipo de error. La segunda es DaLAJ-GED (particiones train y dev) de SuperLim 2.0, con frases de aprendices etiquetadas como correctas (0,95) o incorrectas (0,4). La configuracion de entrenamiento fue de 8.000 pasos con batch 32, learning rate 3e-5, warmup del 6 %, longitud maxima 128, semilla 0 y fp16 sobre una Tesla T4, con un tiempo total de 17 minutos. El codigo de entrenamiento esta publicado en el repositorio de GitHub del autor (commit a24a867), con el comando `train.py --data synthetic dalaj --steps 8000`.

## Capacidades

- Puntuacion de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 donde valores altos indican mayor correccion gramatical.
- Deteccion graduada de errores: la puntuacion decrece con el numero y la gravedad de los errores, con calibracion aproximada de 0,95 para texto correcto, 0,4 para un error y 0,1 para tres errores.
- Inferencia sin PyTorch mediante ONNX Runtime, con script `predict.py` que procesa ficheros JSONL de entrada y salida.
- Integracion con PyTorch mediante `AutoModelForSequenceClassification`, aplicando sigmoid sobre `logits[:, 0]`.
- Clasificacion de pares correcto/incorrecto con alta separabilidad (ROC-AUC de 0,992 en el conjunto de desarrollo).
- Procesamiento por lotes de textos en sueco con truncamiento a 512 tokens.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es exclusivamente un scorer de clasificacion.

## Casos de uso

- Control de calidad en generacion de texto sueco: puntuar las salidas de un LLM o de un sistema de traduccion automatica al sueco y filtrar o marcar las frases con puntuacion baja antes de publicarlas. El coste por texto es bajo y el modelo cabe en CPU.
- Evaluacion de sistemas de corrección gramatical (GEC): usar la puntuacion como metrica automatica complementaria para comparar versiones de un corrector en sueco, aprovechando la alta correlacion de rango medida (Spearman 0,865).
- Filtrado de corpus para entrenamiento: descartar frases mal formadas de un corpus web o de reseñas de usuarios antes de incorporarlas a un dataset de entrenamiento, reduciendo ruido gramatical.
- Preprocesado en pipelines de datos: integrar el scorer como etapa de validacion en un ETL que procese texto sueco y marque registros sospechosos para revision humana.
- Correccion asistida en entornos educativos: puntuar redacciones de estudiantes de sueco como segunda lengua y priorizar las que requieren atencion del profesor, dado que el modelo se entreno parcialmente con errores reales de aprendices (DaLAJ).
- Moderacion de contenido generado por usuarios: detectar publicaciones con gramatica deficiente o posible spam generado automaticamente en foros y comunidades en sueco.
- Verificacion en pipelines RAG: comprobar la calidad gramatical de las respuestas generadas en sueco antes de devolverlas al usuario final, como capa de control adicional.

## Benchmarks y rendimiento

Resultados en el conjunto de desarrollo: 598 textos del repositorio inicial de la asignacion, ninguno usado en entrenamiento, con intervalos de confianza bootstrap del 95 %.

| Metrica | Resultado (IC 95 %) |
|---|---|
| Spearman | 0,865 (0,847–0,880) |
| ROC-AUC (bueno vs pobre) | 0,992 (0,986–0,997) |
| Pares bueno/pobre ordenados correctamente | 100,0 % |

Comparacion con la linea base del repositorio inicial (embeddings de ModernBERT-large + SVR, 120 textos de test): Spearman 0,528 y AUC 0,783.

Tiempos de puntuacion de 120 textos con `predict.py`, incluyendo carga del modelo (mediana de 3 ejecuciones):

| Hardware | Backend | Tiempo |
|---|---|---|
| Tesla T4 | torch | 10,0 s |
| CPU (4 hilos) | torch | 11,3 s |
| CPU (4 hilos) | onnx | 5,0 s |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 124,7 millones de parametros, por lo que en fp32 ocupa aproximadamente 500 MB de pesos; en fp16 unos 250 MB. Con overhead de activaciones y runtime, menos de 1 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; se ha validado en Tesla T4. Tambien funciona en GPUs consumer modestas (GTX 1650, RTX 3050 en adelante) e incluso en iGPU.
- Cabe en cualquier GPU consumer actual y en CPU: la inferencia en CPU con 4 hilos y ONNX tarda 5,0 s para 120 textos, lo que equivale a unos 24 textos por segundo.
- Opciones de despliegue: ONNX Runtime (via `predict.py` del repositorio), PyTorch con `AutoModelForSequenceClassification`, y potencialmente servidores de inferencia compatibles con ONNX. No se documenta soporte especifico para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: en T4 con torch, 10,0 s para 120 textos (unos 12 textos/s); en CPU con ONNX, 5,0 s para 120 textos (unos 24 textos/s). Cifras medidas con carga de modelo incluida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| medhuuu/swedish-grammaticality-electra | 124,7 M | 512 tokens | Puntuacion de gramaticalidad en sueco | CC BY-SA 4.0 | Hugging Face, ONNX y safetensors |
| KBLab/electra-base-swedish-cased-discriminator | 125 M aprox. | 512 tokens | Modelo base ELECTRA sueco (representaciones) | no disponible en la informacion | Hugging Face |
| Linea base ModernBERT-large + SVR (repositorio inicial) | no disponible | no disponible | Puntuacion de gramaticalidad en sueco | no disponible | Referencia del autor, Spearman 0,528 |

No se dispone de datos de benchmarks de otros modelos comparables de deteccion de errores gramaticales en sueco en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado mayoritariamente con errores sinteticos generados por reglas; los errores reales de aprendices solo estan cubiertos por DaLAJ, lo que puede limitar la generalizacion a errores humanos no contemplados.
- Punto debil documentado en preposiciones; los errores lexicos y los calcos no estan representados en los datos sinteticos.
- Las puntuaciones reflejan el numero y tipo de errores tal como los define el conjunto de entrenamiento, no valoraciones humanas de gramaticalidad.
- Los textos se truncan a 512 tokens, por lo que errores mas alla de ese limite no se detectan.
- Modelo monoidioma (solo sueco): no evalua ni puntua texto en otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial pero impone atribucion y compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su integracion en productos propietarios.
- Riesgo de falsos positivos en registros informales, dialectales o con estilo muy marcado, no representados en el corpus de entrenamiento.
- No es un modelo generativo: no corrige texto ni explica los errores, solo asigna una puntuacion.
- El modelo base ELECTRA sueco de KBLab puede arrastrar sesgos del corpus sueco de origen (Wikipedia y fuentes web), no documentados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/medhuuu/swedish-grammaticality-electra
- Modelo base: https://huggingface.co/KBLab/electra-base-swedish-cased-discriminator
- Dataset sintetico: https://huggingface.co/datasets/medhuuu/swedish-grammaticality-synthetic
- Dataset SuperLim 2.0 (DaLAJ-GED): https://huggingface.co/datasets/sprakbanken-se/superlim-2
- Codigo de entrenamiento: https://github.com/medhuuuu/Swedish_Grammaticality_Scoring
