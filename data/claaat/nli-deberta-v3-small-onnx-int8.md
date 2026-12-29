# claaat/nli-deberta-v3-small-onnx-int8

## Resumen

`claaat/nli-deberta-v3-small-onnx-int8` es una version cuantizada a int8 y exportada a ONNX del cross-encoder `cross-encoder/nli-deberta-v3-small`, derivado a su vez de DeBERTa v3 Small de Microsoft. Se distribuye para su uso con transformers.js, aunque tambien puede ejecutarse directamente con ONNX Runtime y la libreria `tokenizers`. Su tarea principal es la clasificacion zero-shot y la inferencia de lenguaje natural (NLI) sobre textos en ingles, permitiendo asignar etiquetas definidas por el usuario sin reentrenamiento.

El modelo reduce el tamano del original de 568 MB a 201 MB (fichero `onnx/model_quantized.onnx`) manteniendo una calidad casi identica en las pruebas del autor: 61.9 % frente a 62.1 % en clasificacion de temas de noticias y 87.3 % frente a 87.6 % en pares de textos. La arquitectura es DeBERTa v3, un transformer con atencion desacoplada y atencion mejorada por posicion relativa. No se han publicado datos sobre numero de parametros, aunque al tratarse de la variante Small de la familia DeBERTa v3 suele rondar los 44 millones.

Es relevante para desarrolladores que necesitan clasificacion zero-shot en local sobre CPU, sin dependencias de PyTorch ni llamadas a servicios externos, integrable en pipelines de JavaScript o Python ligeros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa v3 (transformer con atencion desacoplada); exportada a ONNX y cuantizada a int8 |
| Parametros totales | No disponible en la informacion proporcionada (variante Small de DeBERTa v3) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (fichero `model_quantized.onnx`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX int8 (carpeta `onnx/`); tamaño del repositorio 0.2 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura DeBERTa v3 Small del proyecto Cross-Encoder de Sentence Transformers, que a su vez parte de Microsoft DeBERTa v3. DeBERTa v3 emplea atencion desacoplada (disentangled attention), donde vectores de contenido y posicion se representan de forma separada en el calculo de atencion, junto con una capa de embedding mejorada por posicion relativa. El modelo base se entrena para NLI y posteriormente se utiliza como cross-encoder para clasificacion zero-shot mediante la formulacion de hipotesis del tipo "This example is {label}.".

El autor de este repositorio no ha entrenado el modelo: unicamente ha exportado a ONNX, cuantizado a int8 y validado calidad respecto al original. No hay informacion disponible sobre el dataset exacto de entrenamiento, numero de tokens, tecnicas de alineacion (RLHF/DPO) ni detalles de la cuantizacion aplicada (calibracion, algoritmo). El repositorio incluye una pagina `EVALUATION.md` con resultados detallados de las pruebas del autor.

## Capacidades

- Clasificacion zero-shot de textos cortos en ingles con etiquetas definidas por el usuario.
- Inferencia de lenguaje natural (NLI): determinar si una hipotesis se sigue de una premisa (entailment), la contradice (contradiction) o es neutral.
- Puntuacion de relevancia entre pares de textos (cross-encoder).
- Ejecucion en CPU sin PyTorch ni codigo remoto, tanto en JavaScript (transformers.js) como en Python (onnxruntime + tokenizers).
- Integracion con el pipeline `zero-shot-classification` de transformers.js mediante `dtype: "q8"`.
- Cuantizacion reducida a 201 MB, optimizada para despliegue en entornos con poca memoria.
- No dispone de capacidades de generacion de texto, vision, audio, tool calling ni agentes; es exclusivamente un modelo discriminativo de clasificacion.

## Casos de uso

- Triaje de tickets de soporte: clasificar incidencias entrantes en categorias como facturacion, incidencias tecnicas o solicitudes comerciales usando etiquetas personalizables, ejecutando el modelo en CPU de un servidor modesto gracias a sus 201 MB y a la inferencia ONNX int8.
- Clasificacion de noticias o contenidos editoriales en un CMS: etiquetar articulos cortos en ingles por tema (deportes, economia, tecnologia) para indexacion automatica, aprovechando la ventana de 512 tokens y la ejecucion local sin coste por llamada.
- Moderacion preliminar de contenido: combinar NLI para detectar si un comentario se sigue de una politica definida (entailment) o la contradice, como filtro de primera fase antes de revision humana.
- Enrutado de correos o formularios: asignar correos entrantes en ingles a departamentos definiendo las etiquetas como palabras clave o descripciones breves, en un pipeline JavaScript con transformers.js embebido en el navegador o en un backend Node.
- Validacion de pares en pipelines de datos: comprobar mediante NLI si un resumen se sigue del documento fuente o si una respuesta contradice el contexto, integrado como paso previo a la publicacion de datos.
- Filtrado de datasets en investigacion: etiquetar automaticamente muestras de un corpus en ingles con categorias de interes para reducir el volumen antes de un analisis o entrenamiento posterior, dado que el modelo no requiere GPU ni entorno PyTorch.
- Deteccion de relevancia en buscadores o recomendadores: puntuar pares consulta-documento como cross-encoder para reordenar resultados de un buscador interno con volumen moderado y requisitos estrictos de privacidad.

## Benchmarks y rendimiento

Resultados publicados por el autor en dos pruebas con datos no usados para generar el fichero (4.000 textos de noticias con 4 temas; 3.687 pares de textos para NLI):

| Modelo | Temas de noticias | Pares de textos | Tamano |
|---|---|---|---|
| Este modelo (int8 ONNX) | 61.9 % | 87.3 % | 201 MB |
| Original PyTorch `cross-encoder/nli-deberta-v3-small` | 62.1 % | 87.6 % | 568 MB |
| Fichero int8 del original (`model_quint8_avx2.onnx`) | 54.4 % | 85.7 % | 173 MB |
| Fichero int8 de Xenova (`Xenova/nli-deberta-v3-small`) | 54.4 % | 85.8 % | 172 MB |

Notas de rendimiento segun el autor:

- Velocidad: 2,0 a 2,9 veces mas rapido que el original en PyTorch y 1,1 a 1,2 veces mas rapido que el fichero ONNX completo, medido con un texto y 4 etiquetas en 12 hilos de un AMD Threadripper PRO 9975WX. No es claramente mas rapido que el int8 de Xenova.
- Un fichero adicional del repositorio original (`model_qint8_avx512.onnx`, 173 MB) obtuvo 60.4 % frente a 69.6 % del original en una prueba inicial con 1.004 frases y 7 temas; este modelo no aparece en esa comparacion inicial.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica, el modelo esta disenado para CPU (proveedor `CPUExecutionProvider` de ONNX Runtime); en GPU el consumo seria minimo dado el tamano de 201 MB.
- GPU recomendadas: no disponibles; el autor no ha realizado pruebas en GPU.
- Cabe en consumer: si, en cualquier CPU moderna, e incluso en entornos con poca RAM; el autor no ha probado CPUs antiguas reales, CPUs ARM ni navegadores, aunque en una CPU antigua emulada sin VNNI dio las mismas respuestas en 200 de 200 ejemplos.
- Opciones de despliegue: transformers.js (`pipeline("zero-shot-classification", ..., { dtype: "q8" })`), ONNX Runtime en Python con `onnxruntime` + `tokenizers` + `huggingface_hub`, o cualquier runtime compatible con ONNX int8.
- Latencia y throughput: no se han publicado cifras absolutas; solo las ratios relativas indicadas en la seccion de benchmarks (2,0-2,9x frente a PyTorch, 1,1-1,2x frente a ONNX completo, en 12 hilos de Threadripper PRO 9975WX).

## Comparativa con modelos similares

| Modelo | Formato / tamano | Contexto | Idiomas | Rendimiento (noticias / NLI) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `claaat/nli-deberta-v3-small-onnx-int8` | ONNX int8 / 201 MB | 512 tokens | en | 61.9 % / 87.3 % | Apache-2.0 | Hugging Face |
| `cross-encoder/nli-deberta-v3-small` (original) | PyTorch / 568 MB | 512 tokens | en | 62.1 % / 87.6 % | Apache-2.0 | Hugging Face |
| `Xenova/nli-deberta-v3-small` (int8) | ONNX int8 / 172 MB | 512 tokens | en | 54.4 % / 85.8 % | Apache-2.0 | Hugging Face |
| `claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8` | ONNX int8 / no disponible | no disponible | multilingue | no comparado por el autor | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo ingles. Para otros idiomas el autor sugiere su modelo multilingue `claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8`, aunque no ha comparado ambos.
- Alta tasa de error esperada: en la prueba de noticias, aproximadamente 4 de cada 10 textos reciben un tema incorrecto. El autor recomienda probar con los textos y etiquetas propios antes de usarlo en produccion.
- Fuerte dependencia de las etiquetas y el dominio: detecto el 96.7 % de los textos de deportes pero solo el 29.1 % de los de la categoria "world" (el original, 97.1 % y 28.7 %). La eleccion de palabras de las etiquetas influye mucho.
- Coste proporcional al numero de etiquetas: el modelo procesa el texto una vez por cada etiqueta, por lo que muchas etiquetas incrementan la latencia linealmente.
- Limite de 512 tokens. En JavaScript (transformers.js), si el texto excede el limite, se trunca tambien la etiqueta, por lo que conviene recortar el texto manualmente antes de llamar al pipeline.
- Hardware no validado: las mediciones se hicieron en una CPU moderna concreta; no se probaron CPUs antiguas reales, ARM ni navegadores.
- No es un modelo generativo: no sirve para tareas de generacion, razonamiento libre ni tool calling.
- Riesgo de alucinacion: no aplica en el mismo sentido que en modelos generativos, pero las probabilidades devueltas pueden ser erroneas o sobreconfiadas; conviene calibrar umbrales con datos propios.
- Licencia Apache-2.0 (igual que el original), permisiva para uso comercial con atribucion; el autor no ha entrenado el modelo ni modificado pesos mas alla de la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/claaat/nli-deberta-v3-small-onnx-int8
- Modelo original: https://huggingface.co/cross-encoder/nli-deberta-v3-small
- Version int8 de Xenova: https://huggingface.co/Xenova/nli-deberta-v3-small
- Modelo multilingue del autor: https://huggingface.co/claaat/mDeBERTa-v3-base-mnli-xnli-onnx-int8
- Otro modelo del autor (PII en ingles): https://huggingface.co/claaat/OpenMed-PII-SuperClinical-Small-44M-onnx-int8
- DeBERTa v3 Small de Microsoft: https://huggingface.co/microsoft/deberta-v3-small
- Proyecto Cross-Encoder de Sentence Transformers: https://huggingface.co/cross-encoder
- Pagina de evaluacion del autor: `EVALUATION.md` dentro del repositorio
