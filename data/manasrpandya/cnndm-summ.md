# manasrpandya/cnndm-summ

## Resumen

cnndm-summ es un modelo de resumen abstractivo en inglés obtenido por fine-tuning de facebook/bart-base sobre el corpus CNN/DailyMail 3.0.0. Lo desarrolla el usuario de Hugging Face manasrpandya y su rasgo diferencial es el control explícito de la longitud de salida mediante un prefijo textual en la entrada ("summarize short:", "summarize medium:" o "summarize long:"), elegido a partir de los tertiles de la longitud de referencia (41 y 55 palabras).

El modelo parte de la arquitectura BART base (encoder-decoder transformer con 139,47 millones de parámetros) y se ha ajustado durante una sola época sobre 40.000 artículos, con entrenamiento en fp16, label smoothing de 0,1 y truncado de la entrada a 512 tokens. Es, por tanto, un modelo compacto y ligero, orientado a tareas de resumen de noticias más que a razonamiento general.

Su relevancia práctica está en el binomio tamaño reducido más control de longitud: permite desplegar resumen de documentos en hardware modesto y ajustar la concisión de la salida sin reentrenar. En un subconjunto fijo de 2.000 artículos de test, con prefijo "medium" y beam search de 4, reporta ROUGE-1 40,5, ROUGE-2 18,0 y ROUGE-Lsum 37,1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BART (transformer encoder-decoder) |
| Parametros totales | 139.470.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrada truncada a 512 tokens |
| Tipos de cuantizacion | fp16 en entrenamiento; version ONNX int8 en cnndm-summ-onnx |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un BART base estándar: un transformer encoder-decoder con atención bidireccional en el encoder y autorregresiva en el decoder, preentrenado originalmente por Facebook mediante denoising y fine-tuneado aquí para resumen abstractivo. El ajuste se realizó durante una única época sobre 40.000 artículos de CNN/DailyMail 3.0.0, en precisión fp16, con label smoothing de 0,1 y truncando la entrada a 512 tokens.

La innovación práctica no está en la arquitectura sino en el condicionamiento por prefijo de longitud: cada ejemplo de entrenamiento se prefija con "summarize short:", "summarize medium:" o "summarize long:", asignado según los tertiles de la longitud del resumen de referencia (cortes en 41 y 55 palabras). Así, el modelo aprende a asociar el prefijo con un rango de longitud objetivo, lo que permite controlar la concisión en inferencia sin cambiar hiperparámetros de decodificación. No se documenta en la información disponible el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de resúmenes abstractivos de artículos de noticias en inglés.
- Control de longitud de salida mediante prefijos "summarize short:", "summarize medium:" y "summarize long:".
- Manejo de entradas de hasta 512 tokens (truncado por encima de ese límite).
- Decodificación configurable con beam search (el autor reporta resultados con num_beams=4 y max_length=142).
- Compatible con el pipeline de summarization de transformers.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Resumen de noticias para portales y agregadores: el modelo condensa artículos de CNN/DailyMail en pocas frases y permite elegir entre resumen corto, medio o largo según el espacio disponible en la interfaz.
- Generación de titulares y entradillas: con el prefijo "summarize short:" se obtienen salidas concisas adecuadas para boletines y alertas push.
- Preprocesado de corpus para búsqueda y RAG: resumir documentos antes de indexarlos reduce el coste de almacenamiento y acelera la recuperación semántica en pipelines de recuperación aumentada.
- Moderación y triaje de contenido: resúmenes rápidos de noticias entrantes para que editores humanos decidan qué revisar primero, gracias al bajo coste computacional del modelo.
- Prototipado e investigación en NLP: al ser un BART base fine-tuneado con receta reproducible, sirve como línea base para experimentos de control de longitud y comparación de estrategias de decodificación.
- Despliegue en navegador o edge: la variante ONNX int8 (cnndm-summ-onnx) permite ejecutar resumen en cliente sin servidor dedicado, útil para extensiones y aplicaciones web ligeras.
- Generación de resúmenes en lote para boletines internos: con 139 millones de parámetros cabe en una GPU de consumo y procesa lotes de artículos con latencia baja.

## Benchmarks y rendimiento

Resultados reportados por el autor en un subconjunto fijo aleatorio de 2.000 artículos de test, con prefijo "medium" y beam search de 4:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 40,5 |
| ROUGE-2 | 18,0 |
| ROUGE-Lsum | 37,1 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas para los prefijos "short" y "long".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,3 GB de pesos, con overhead de activaciones que sitúa el consumo práctico en torno a 1-2 GB según longitud de entrada y tamaño de lote.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para cargas moderadas.
- GPU de datacenter (A100, H100) innecesarias para este tamaño; solo justificables para procesamiento masivo en lote.
- Opciones de despliegue: transformers (pipeline de summarization), vLLM y TGI para serving, llama.cpp y Ollama no aplican de forma nativa a BART en este formato; la variante ONNX permite despliegue con onnxruntime en navegador o edge.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnndm-summ | 139,47 M | 512 tokens de entrada | BART fine-tuneado con control de longitud | apache-2.0 | Hugging Face |
| facebook/bart-base | ~139 M | 1024 tokens (posiciones) | BART preentrenado, sin fine-tuning específico de resumen | MIT | Hugging Face |
| facebook/bart-large-cnn | ~406 M | 1024 tokens (posiciones) | BART large fine-tuneado en CNN/DailyMail | MIT | Hugging Face |

No se dispone en la información proporcionada de métricas de cnndm-summ frente a estas alternativas en el mismo conjunto de evaluación, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- Entrada truncada a 512 tokens: artículos largos pierden información y el resumen puede omitir partes relevantes.
- Entrenado únicamente con CNN/DailyMail, por lo que puede generalizar mal a dominios distintos (textos técnicos, legales, conversacionales).
- Riesgo de alucinación inherente a los modelos abstractivos: puede introducir datos no presentes en el artículo original.
- Sesgos heredados de BART base y del corpus de noticias, con posible sobrerrepresentación de ciertos temas y estilos periodísticos.
- El control de longitud es aproximado y depende del prefijo; no garantiza un número exacto de palabras.
- Fine-tuning de una sola época sobre 40.000 ejemplos: modelo compacto con capacidad limitada frente a alternativas de mayor tamaño.
- Licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del corpus CNN/DailyMail y del modelo base BART para usos derivados.
- No se documentan evaluaciones de robustez, sesgo ni seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/cnndm-summ
- Variante ONNX int8: https://huggingface.co/manasrpandya/cnndm-summ-onnx
- Código del proyecto: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/03-summarization
- Modelo base: https://huggingface.co/facebook/bart-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
