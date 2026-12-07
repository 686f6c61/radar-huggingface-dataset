# ePeryy/sexist_detection_quant

## Resumen

`ePeryy/sexist_detection_quant` es un adaptador LoRA cuantizado (qLoRA) sobre `google-bert/bert-base-uncased`, afinado por el usuario ePeryy para una tarea concreta de clasificacion binaria de texto: distinguir contenido sexista de no sexista en ingles. No es un modelo generativo ni un asistente conversacional, sino un clasificador de una sola etiqueta construido sobre la arquitectura encoder-only BERT.

El modelo parte de BERT-base, un transformer encoder de 12 capas y aproximadamente 110 millones de parametros, y anade un adaptador PEFT entrenado con LoRA en precision mixta. La model card lo describe como la version cuantizada del modelo `sexist_detection_text_data_v1`, entrenado sobre un corpus agregado de textos en ingles etiquetados como sexistas o no sexistas. El repositorio pesa 0,2 GB y se distribuye en formato safetensors con la libreria PEFT.

Su relevancia es acotada pero practica: ofrece un detector de sesgo de genero listo para integrar en pipelines de moderacion de contenido, con una accuracy declarada de 0,8583 en el conjunto de evaluacion y una perdida de 0,3212. Es util como componente de filtrado o triaje, no como solucion general de moderacion. La informacion publica es escasa: la model card esta autogenerada y faltan detalles sobre el dataset, los idiomas y los benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT-base) con adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 110 M (BERT-base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-base; no confirmado en la model card) |
| Tipos de cuantizacion | qLoRA (cuantizacion del modelo base durante el entrenamiento del adaptador); no se detalla el esquema exacto |
| Idiomas soportados | Ingles (unico idioma mencionado en la model card) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se construye sobre `google-bert/bert-base-uncased`, un transformer encoder-only de 12 capas con atencion bidireccional y aproximadamente 110 millones de parametros. Sobre esa base se entrena un adaptador LoRA en regimen qLoRA, es decir, con el modelo base cuantizado para reducir el coste de memoria durante el ajuste fino. El resultado es un checkpoint PEFT que debe cargarse junto al modelo base original mediante la libreria `transformers` y `peft`.

Los hiperparametros declarados son: learning rate de 2e-05, batch de entrenamiento y evaluacion de 16, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal, 15 epocas y precision mixta nativa (AMP). El entrenamiento alcanzo los 50.535 pasos. El corpus de entrenamiento es un agregado de textos en ingles etiquetados como sexistas o no sexistas, aunque la model card no especifica su composicion, tamano ni procedencia. No se documenta el uso de RLHF ni DPO, algo esperable en un clasificador encoder-only.

## Capacidades

- Clasificacion binaria de texto en ingles: distingue entre contenido sexista y no sexista.
- Salida de una unica etiqueta por fragmento de texto; no genera texto libre.
- Funciona como componente de moderacion o filtrado dentro de pipelines mayores.
- No soporta tool calling ni function calling.
- No esta disenado para razonamiento multi-paso ni para uso como agente.
- Capacidad multilingue: no disponible; la model card solo menciona ingles.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Moderacion de comentarios en foros y redes sociales: el clasificador puede puntuar cada mensaje entrante y marcar los que superen un umbral de probabilidad de sexismo para revision humana, reduciendo la carga de los moderadores.
- Filtrado previo en pipelines de publicacion de contenido generado por usuarios: integrar el modelo como paso de triaje antes de que un texto llegue a la cola de revision, con la ventaja de que BERT-base es barato de ejecutar en CPU.
- Analisis de sesgo en corpus de investigacion: etiquetar automaticamente grandes volumenes de texto en ingles para estudios de genero y discurso, usando la salida binaria como variable dependiente.
- Monitorizacion de comunidades online: procesar en lote los mensajes historicos de un foro para cuantificar la prevalencia de lenguaje sexista a lo largo del tiempo.
- Enriquecimiento de datasets de entrenamiento: usar el clasificador para preetiquetar textos y acelerar la anotacion manual en proyectos de construccion de corpus.
- Filtro de seguridad en asistentes conversacionales: colocar el modelo como guardarrail de salida o de entrada para detectar respuestas o consultas sexistas antes de mostrarlas al usuario, dado su bajo coste computacional.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). El unico dato de rendimiento declarado es la evaluacion interna del entrenamiento:

| Metrica | Valor |
|---|---|
| Loss de evaluacion | 0,3212 |
| Accuracy de evaluacion | 0,8583 |

La evolucion por epoca muestra una mejora sostenida desde 0,8260 de accuracy en la epoca 1 hasta 0,8587 en la epoca 13, con un ligero descenso en las epocas 14 y 15 (0,8580 y 0,8583). No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para BERT-base (aproximadamente 440 MB de pesos) y del orden de 0,5-1 GB con overhead de activaciones para secuencias de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Una GTX 1660, RTX 3060 o superior ejecuta el modelo sin problemas.
- Cabe en CPU: BERT-base es viable en inferencia por CPU para lotes pequenos, con latencias del orden de decenas de milisegundos por muestra.
- Opciones de despliegue: `transformers` con `peft` para cargar el adaptador sobre el modelo base; exportacion a ONNX para inferencia optimizada; integracion en servicios FastAPI o similares.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware y del tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ePeryy/sexist_detection_quant | ~110 M (BERT-base + LoRA) | 512 tokens | Clasificacion de sexismo en ingles | CC-BY-4.0 | Hugging Face |
| google-bert/bert-base-uncased | ~110 M | 512 tokens | Modelo base general (MLM) | Apache-2.0 | Hugging Face |
| Modelos de moderacion tipo Toxic-BERT | ~110 M (BERT-base) | 512 tokens | Clasificacion de toxicidad | Apache-2.0 (segun variante) | Hugging Face |

La comparativa directa con alternativas especificas de deteccion de sexismo no esta disponible en la informacion proporcionada. Frente a BERT-base sin ajustar, este modelo anade la cabeza de clasificacion entrenada; frente a clasificadores de toxicidad genericos, se especializa en una unica dimension (sexismo) y en un unico idioma.

## Limitaciones y advertencias

- La model card esta autogenerada y carece de informacion sobre el dataset de entrenamiento, su composicion y su procedencia, lo que impide evaluar sesgos de muestreo.
- El modelo solo clasifica texto en ingles; su comportamiento en otros idiomas no esta documentado.
- Riesgo de falsos positivos y falsos negativos: la accuracy de 0,8583 implica que aproximadamente un 14 % de las muestras se clasifican incorrectamente, con impacto directo en moderacion automatizada.
- No se documentan sesgos conocidos, pero al tratarse de un clasificador de contenido sensible es probable que herede sesgos del corpus de anotacion.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base BERT (Apache-2.0) al combinarlos.
- No apto para decisiones automatizadas de alta consecuencia sin revision humana.
- El adaptador requiere cargar el modelo base `google-bert/bert-base-uncased` de forma conjunta; no es un checkpoint autonomo.
- No se han publicado evaluaciones externas ni benchmarks independientes que validen la accuracy declarada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ePeryy/sexist_detection_quant
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Libreria PEFT: https://huggingface.co/docs/peft
- Libreria Transformers: https://huggingface.co/docs/transformers
