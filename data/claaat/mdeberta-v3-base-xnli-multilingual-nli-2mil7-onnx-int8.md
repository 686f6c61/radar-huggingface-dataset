# claaat/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8

## Resumen

mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8 es una version cuantizada a int8 en formato ONNX del modelo de clasificacion zero-shot MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, publicada por el usuario claaat. Su proposito es permitir la clasificacion de textos en multiples idiomas asignando etiquetas arbitrarias definidas por el usuario, sin necesidad de entrenamiento adicional y ejecutandose en CPU.

El modelo parte de la arquitectura DeBERTa-v3 (denominada deberta-v2 en los tags de transformers) en su variante base, con unos 278 millones de parametros en el modelo original. La cuantizacion int8 reduce el peso del archivo a 507 MB, frente a los 558 MB del checkpoint PyTorch en 16 bits y los 1.116 MB de la version ONNX completa. La ventana de contexto es de 512 tokens, segun la truncacion configurada en los ejemplos de la model card.

Su relevancia practica reside en que conserva la precision del modelo original (74,1% de acierto en el conjunto de prueba del autor) mientras se ejecuta mediante transformers.js, ONNX Runtime y Optimum sin codigo remoto, lo que facilita su despliegue en entornos web y servidores sin GPU. Existe una alternativa hermana mas pequena (mDeBERTa-v3-base-mnli-xnli-onnx-int8, 444 MB) recomendada para empezar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 base (tag: deberta-v2); transformer encoder con atencion disentangled y pre-entrenamiento ELECTRA |
| Parametros totales | no disponible en la informacion proporcionada (modelo base DeBERTa-v3-base, aproximadamente 278 M en el original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncacion configurada en los ejemplos de la model card) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | arabe, aleman, ingles, espanol, frances, hindi, ruso y chino (ar, de, en, es, fr, hi, ru, zh) |
| Licencia | MIT |
| Formato de pesos | ONNX (archivo model_quantized.onnx) |

## Arquitectura y entrenamiento

El modelo base es mDeBERTa-v3-base-xnli-multilingual-nli-2mil7, un modelo DeBERTa-v3 base afinado para inferencia de lenguaje natural (NLI) y clasificacion zero-shot. Segun la model card, el modelo original fue entrenado con pares de texto en 27 idiomas y sobre el conjunto de datos 2mil7 (ingles, NLI). La variante aqui documentada es una conversion y cuantizacion a int8 en ONNX realizada por el autor claaat, sin reentrenamiento: se trata de una relacion "quantized" respecto al modelo base.

No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion completa del dataset del modelo original, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de esta publicacion es la cuantizacion int8 que preserva la precision del original en el benchmark propio del autor (74,1% frente a 68,7% del archivo int8 incluido en el repositorio original), con una velocidad 1,7 veces superior al modelo PyTorch y practicamente identica (1,02 veces) al ONNX completo.

## Capacidades

- Clasificacion zero-shot de texto: asigna etiquetas arbitrarias definidas en tiempo de inferencia sin entrenamiento previo.
- Inferencia de lenguaje natural (NLI) y clasificacion de pares de texto (text classification).
- Clasificacion multilingue en ocho idiomas (ar, de, en, es, fr, hi, ru, zh); las etiquetas pueden escribirse en ingles aunque el texto este en otro idioma.
- Ejecucion en CPU sin GPU mediante ONNX Runtime, transformers.js y Optimum, sin codigo remoto.
- Integracion en navegador y Node.js a traves de transformers.js con el pipeline zero-shot-classification.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo de clasificacion, no generativo.

## Casos de uso

- Enrutamiento de peticiones en asistentes de voz: clasificar transcripciones en temas como alarma, calendario, cocina, correo, noticias, transporte o clima para dirigirlas al modulo adecuado; la model card valida este escenario con un 74,1% de acierto sobre 768 peticiones en ocho idiomas.
- Moderacion de contenido en foros multilingues: asignar categorias de riesgo o tematica a mensajes con etiquetas definidas por el equipo, ejecutandose en CPU en el servidor de aplicacion.
- Clasificacion de tickets de soporte: etiquetar incidencias entrantes por area (facturacion, tecnica, comercial) sin entrenar un clasificador especifico, usando etiquetas en ingles sobre textos en espanol u otros idiomas.
- Filtrado y organizacion de correo: asignar etiquetas tematicas a mensajes en varios idiomas en un backend sin GPU, reduciendo coste de infraestructura frente a modelos generativos.
- Analisis de encuestas y feedback: categorizar respuestas abiertas multilingues en temas predefinidos para generar cuadros de mando rapidos.
- Clasificacion en el navegador: ejecutar la inferencia en cliente con transformers.js mediante el pipeline zero-shot-classification para preprocesar texto localmente y preservar la privacidad.
- Clasificacion de documentos legales o administrativos por tipo: seleccionar entre categorias como contrato, factura, reclamacion o notificacion en entornos sin GPU.

## Benchmarks y rendimiento

La model card incluye una evaluacion propia del autor sobre peticiones breves a un asistente de voz con siete temas (alarma, calendario, cocina, correo, noticias, transporte y clima), con 768 peticiones en ocho idiomas:

| Modelo | Tema correcto | Velocidad en CPU | Tamano |
|---|---|---|---|
| Este modelo (int8 ONNX) | 74,1% | 1,7 veces | 507 MB |
| Archivo int8 en el repositorio original | 68,7% | 1,9 veces | 339 MB |
| Original (PyTorch) | 74,1% | 1 (referencia) | 558 MB (1.116 MB como ONNX) |

En frases completas, el archivo int8 del repositorio original acierta el tema en el 42,8% de 504 frases, frente al 62,3% del modelo original. La velocidad se midio con frases individuales y 7 etiquetas sobre 12 hilos de un AMD Threadripper PRO 9975WX. Respecto al archivo ONNX completo, este modelo solo es 1,02 veces mas rapido en frases individuales.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el archivo ONNX int8 ocupa 507 MB en disco y puede ejecutarse integramente en memoria RAM de CPU.
- GPU recomendadas: no aplica; el despliegue de referencia es CPU (se midio en un AMD Threadripper PRO 9975WX con 12 hilos, 1,7 veces la velocidad del modelo PyTorch en frases individuales).
- Cabe en GPU consumer y en cualquier equipo con CPU moderna; tambien es apto para ejecucion en navegador con transformers.js.
- Opciones de despliegue: transformers.js (pipeline zero-shot-classification con dtype "q8"), ONNX Runtime en Python (CPUExecutionProvider), y Transformers con Optimum (optimum-onnx 0.1.0 y transformers < 4.58).
- Latencia y throughput estimados: no disponibles mas alla del factor de velocidad relativa de 1,7 veces frente al modelo PyTorch en frases individuales con 7 etiquetas; el autor indica que frente al ONNX completo apenas hay ganancia (1,02 veces).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (test del autor) | Licencia | Tamano |
|---|---|---|---|---|---|
| claaat/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8 | Base DeBERTa-v3 (no detallado) | 512 tokens | 74,1% de tema correcto | MIT | 507 MB |
| MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7 (PyTorch) | Base DeBERTa-v3 (no detallado) | 512 tokens | 74,1% | MIT | 558 MB |
| Archivo int8 del repositorio original | Base DeBERTa-v3 (no detallado) | 512 tokens | 68,7% (42,8% en frases completas) | MIT | 339 MB |
| claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8 | Base DeBERTa-v3 (no detallado) | no disponible | no disponible | MIT | 444 MB |

## Limitaciones y advertencias

- El propio modelo original acierta el tema solo en el 74,1% del conjunto de prueba del autor; no es un clasificador perfecto y los errores se concentran en categorias ambiguas.
- La cuantizacion int8 puede degradar la precision en entradas mas largas o complejas; el autor advierte de que en frases completas el archivo int8 del repositorio original cae al 42,8% frente al 62,3% del original, aunque este checkpoint mantiene el 74,1% en el test de peticiones breves.
- La ganancia de velocidad frente al ONNX completo es minima (1,02 veces); si el tamano no es un problema, el autor recomienda usar el ONNX completo.
- La ventana de 512 tokens limita la clasificacion de documentos largos, que deben truncarse o dividirse.
- El soporte multilingue se limita a los ocho idiomas indicados; no hay evidencia de rendimiento en otros.
- Los scores pueden variar ligeramente segun la herramienta (lectura de una etiqueta cada vez frente a lectura conjunta de todas).
- Licencia MIT: permite uso comercial y modificaciones con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- No dispone de datos de sesgo publicados en la informacion proporcionada; al ser un modelo entrenado sobre datos NLI y 2mil7, puede heredar sesgos de esos corpus.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/claaat/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7-onnx-int8
- Modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7
- Archivos ONNX del modelo base: https://huggingface.co/MoritzLaurer/mDeBERTa-v3-base-xnli-multilingual-nli-2mil7/tree/main/onnx
- Pagina de evaluacion del autor: EVALUATION.md (en el propio repositorio)
- Modelo hermano recomendado: https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8
