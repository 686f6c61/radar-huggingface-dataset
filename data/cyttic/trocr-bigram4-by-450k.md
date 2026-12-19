# cyttic/trocr-bigram4-BY-450k

## Resumen

`cyttic/trocr-bigram4-BY-450k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR, en su variante vision-encoder-decoder, publicado por el usuario cyttic en Hugging Face. Se trata de un ajuste fino (fine-tuning) del modelo base `cyttic/exp2-frozen-benyehuda-cont`, con 299.495.168 parámetros y un repositorio de 3,6 GB en formato safetensors. El modelo resuelve la tarea de transcripción automática de texto contenido en imágenes, es decir, pipeline `image-text-to-text`.

El modelo se entrenó durante 3 épocas con un total de 84.000 pasos, partiendo de un learning rate de 2e-05, y alcanza en el conjunto de evaluación una pérdida de 0,3969, una tasa de error de caracteres (CER) de 0,0154 y una tasa de error de palabras (WER) de 0,0479. Su relevancia radica en que ofrece una alternativa especializada y ligera (en comparación con modelos de visión-lenguaje generalistas) para tareas de OCR en dominios concretos, aunque con una licencia no comercial que restringe su uso en producción comercial.

La información pública disponible es escasa: la model card está generada automáticamente y no documenta el conjunto de datos de entrenamiento, los idiomas soportados ni las limitaciones específicas. Esto obliga a tratar muchos apartados como "no disponible" y a recomendar una evaluación propia antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones no documentadas) |
| Idiomas soportados | No disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR, un esquema vision-encoder-decoder en el que un codificador de visión procesa la imagen de entrada y un decodificador de texto autorregresivo genera la transcripción. El modelo parte de `cyttic/exp2-frozen-benyehuda-cont`, un checkpoint previo del mismo autor, y se ajusta sobre un conjunto de datos no especificado en la model card ("unknown dataset").

El entrenamiento se realizó con los siguientes hiperparámetros: learning rate de 2e-05, tamaño de batch de entrenamiento de 8, tamaño de batch de evaluación de 8, acumulación de gradientes de 2 (batch total efectivo de 16), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 8.400 pasos de warmup, semilla 42 y 3 épocas completas (84.000 pasos). La evolución del entrenamiento muestra una reducción sostenida de la pérdida de validación desde 1,7101 (paso 2.000) hasta 0,3969 (paso 84.000), con el CER bajando de 0,2032 a 0,0154 y el WER de 0,4148 a 0,0479. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre imágenes: transcripción de texto presente en imágenes mediante el pipeline `image-text-to-text`.
- Generación de texto condicionada a imagen: el decodificador produce la secuencia de texto correspondiente a la imagen de entrada.
- Evaluación cuantitativa mediante métricas CER y WER, reportadas por el autor en el conjunto de evaluación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No se documentan capacidades especiales como modo de razonamiento, visión adicional, audio o similares.

## Casos de uso

- Digitalización de documentos históricos o impresos: el modelo puede transcribir imágenes de páginas escaneadas a texto plano, aprovechando su entrenamiento específico en OCR y su bajo CER (0,0154) en el conjunto de evaluación del autor.
- Extracción de texto en formularios y facturas: integrado en un pipeline de preprocesado documental, el modelo convierte recortes de imagen en cadenas de texto que después se parsean con reglas o modelos posteriores.
- Automatización de archivo y catalogación: para bibliotecas o archivos que necesitan indexar grandes volúmenes de imágenes escaneadas, el modelo permite generar metadatos textuales de forma automática.
- Procesamiento de matrículas o etiquetas en imágenes: en escenarios de control de acceso o logística, el modelo puede leer texto corto impreso en imágenes capturadas por cámaras.
- Accesibilidad: conversión de texto contenido en imágenes (carteles, capturas, documentos) a texto legible por lectores de pantalla o sistemas de texto a voz.
- Preprocesado para pipelines de RAG documental: el modelo actúa como etapa de OCR previa a la indexación semántica de documentos escaneados, alimentando un almacén vectorial con el texto extraído.
- Evaluación comparativa de modelos OCR: por su métrica CER/WER documentada, puede servir como línea base en experimentos internos de reconocimiento de texto en imágenes.

## Benchmarks y rendimiento

El autor declara los siguientes resultados en el conjunto de evaluación (datos de la model card):

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,3969 |
| CER | 0,0154 |
| WER | 0,0479 |

La model card incluye además una tabla de evolución del entrenamiento con 42 puntos de control (pasos 2.000 a 84.000). No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible, y el campo `model-index` del autor está vacío (`results: []`).

## Requisitos de hardware

- VRAM estimada para inferencia: con 299,5 millones de parámetros en precisión completa (fp32) se requieren aproximadamente 1,2 GB solo para pesos; en fp16/bf16, unos 0,6 GB. A ello hay que sumar la memoria del codificador de visión y de las activaciones, por lo que una estimación práctica razonable es de 2 a 4 GB de VRAM en fp16, y de 1 a 2 GB con cuantización de 8 bits (no documentada oficialmente).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería ser suficiente; se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060, RTX 4090, así como en A100 o H100 para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: al ser un modelo de `transformers` con arquitectura vision-encoder-decoder, es compatible con la librería `transformers` y con `endpoints_compatible` (según los tags del Hub). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; para OCR especializado, la inferencia con `transformers` es la vía documentada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/trocr-bigram4-BY-450k | 299,5 M | No disponible | CER 0,0154; WER 0,0479 (eval. del autor) | cc-by-nc-sa-4.0 | Hugging Face |
| TrOCR (Microsoft, variantes base/large) | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Modelos OCR alternativos (p. ej. Donut, PaddleOCR) | No disponible en esta ficha | No disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa fiable con alternativas concretas; los modelos citados se incluyen solo como referencia de categoría y sus cifras deben consultarse en sus respectivas fichas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la model card no documenta sesgos ni análisis de sesgo.
- Riesgo de alucinación: como todo modelo generativo de texto condicionado a imagen, puede producir transcripciones incorrectas o inventar caracteres cuando la imagen es borrosa o de baja calidad; el CER de 0,0154 corresponde a un conjunto de evaluación no especificado y no garantiza el mismo rendimiento en otros dominios.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; se desconoce si el modelo está entrenado para alfabetos no latinos o para texto manuscrito.
- Restricciones de licencia: la licencia cc-by-nc-sa-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; esto impide su uso en productos o servicios comerciales sin autorización adicional del titular.
- Caveats para producción: la model card está generada automáticamente y contiene secciones sin completar ("More information needed"), incluidos el conjunto de datos de entrenamiento y las limitaciones previstas. El modelo tiene solo 17 descargas y 0 likes en el Hub, lo que indica una validación comunitaria muy limitada. No se documentan cuantizaciones ni formatos de despliegue optimizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/trocr-bigram4-BY-450k
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
