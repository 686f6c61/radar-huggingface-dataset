# aimanabdulmanan/distilbert-base-uncased-finetuned-AgNews-qlora

## Resumen

`distilbert-base-uncased-finetuned-AgNews-qlora` es un adaptador LoRA publicado por el usuario aimanabdulmanan sobre el modelo base `distilbert-base-uncased`. Se trata de un ajuste fino orientado a clasificacion de texto, presumiblemente sobre el corpus AG News (categorias de noticias), aunque la model card no confirma explicitamente el dataset utilizado. El resultado es un adaptador ligero que se aplica sobre DistilBERT, un transformer encoder de 6 capas y 66 millones de parametros.

El modelo resuelve una tarea concreta y acotada: clasificacion de textos cortos en categorias. No es un modelo generativo ni un asistente conversacional; es un encoder discriminativo pensado para inferencia rapida y bajo coste computacional. Su relevancia practica radica en que demuestra un flujo de ajuste fino con QLoRA (cuantizacion de 8 bits y optimizador paged AdamW) sobre un encoder pequeno, reproducible con hardware de consumo.

La informacion publicada es escasa: la model card esta generada automaticamente por el Trainer, no declara el dataset de entrenamiento, no especifica el numero de etiquetas ni el mapeo de clases, y no incluye resultados de benchmarks del model-index (la lista de resultados esta vacia). Los unicos datos objetivos son las metricas de validacion reportadas durante el entrenamiento: accuracy y F1 de 0,9377 y perdida de validacion de 0,1710.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas de atencion) |
| Parametros totales | Aproximadamente 66 millones (modelo base DistilBERT); el adaptador LoRA anade un numero reducido de parametros entrenables, no cuantificado en la model card |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (limite estandar de DistilBERT; no confirmado en la model card) |
| Tipos de cuantizacion | Entrenamiento con QLoRA (optimizador paged AdamW de 8 bits); no se declaran cuantizaciones de inferencia publicadas |
| Idiomas soportados | No disponible (el modelo base es uncased en ingles; la model card no especifica idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo base es DistilBERT, una version destilada de BERT que conserva el 97 % del rendimiento de BERT en tareas de comprension del lenguaje con un 40 % menos de parametros y un 60 % mas rapido. La arquitectura es un transformer encoder de 6 capas con embeddings de 768 dimensiones y atencion multi-cabeza de 12 cabezas. Sobre este base se ha aplicado un adaptador LoRA (PEFT 0.21.2) entrenado con QLoRA, segun indican los tags y el nombre del repositorio.

Los hiperparametros declarados son: learning rate de 0,0002, batch size de 64 en entrenamiento y evaluacion, 3 epocas, semilla 42, scheduler lineal, precision mixta nativa (AMP) y optimizador paged AdamW de 8 bits con betas (0,9; 0,999) y epsilon 1e-08. El entrenamiento completo consta de 5064 pasos (1688 por epoca). La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO (no procede en un encoder de clasificacion). Tampoco se documenta la innovacion tecnica mas alla del uso de QLoRA para reducir el coste de memoria del ajuste fino.

## Capacidades

- Clasificacion de texto corto: la unica capacidad documentada; el modelo devuelve una etiqueta de clase para una entrada de texto.
- Inferencia rapida y de bajo coste: al ser un encoder de 66 millones de parametros, es adecuado para entornos con recursos limitados.
- Ajuste fino eficiente: el adaptador LoRA permite cargar y descargar el ajuste sin duplicar el modelo base.
- No soporta generacion de texto, razonamiento multi-paso, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el modelo base es en ingles sin distincion de mayusculas.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Clasificacion de titulares de noticias: el modelo puede asignar una categoria tematica a titulares o resumenes cortos, que es el escenario implicito en el nombre del repositorio (AgNews). Es adecuado por su bajo coste y su latencia reducida en CPU.
- Moderacion de contenido en foros: clasificar mensajes cortos en categorias predefinidas (por ejemplo, spam frente a contenido valido) usando el adaptador sobre DistilBERT en un servicio de inferencia ligero.
- Etiquetado de tickets de soporte: asignar una categoria a la primera linea de un ticket de atencion al cliente, siempre que las clases coincidan con las del ajuste fino y el texto este en ingles.
- Filtrado previo en pipelines de datos: descartar o agrupar documentos cortos antes de pasarlos a un modelo mayor, aprovechando el bajo coste del encoder.
- Prototipado academico: servir como ejemplo reproducible de ajuste fino con QLoRA sobre un encoder pequeno para docencia o experimentacion.
- Clasificacion por lotes en entornos sin GPU: al ser un modelo de 66 millones de parametros, puede ejecutarse en CPU con throughput aceptable para lotes moderados.
- No es adecuado para generacion de texto, resumen, traduccion ni dialogos, por lo que no debe emplearse en esos escenarios.

## Benchmarks y rendimiento

El model-index oficial no contiene resultados (lista vacia). Las unicas metricas disponibles son las de validacion reportadas durante el entrenamiento:

| Epoca | Paso | Perdida de validacion | Accuracy | F1 |
|---|---|---|---|---|
| 1.0 | 1688 | 0,1940 | 0,9308 | 0,9307 |
| 2.0 | 3376 | 0,1765 | 0,9360 | 0,9359 |
| 3.0 | 5064 | 0,1710 | 0,9377 | 0,9377 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, y no procede compararlos con modelos generativos. El dataset de evaluacion no se identifica en la model card, por lo que estas cifras no son directamente comparables con otros ajustes sobre AG News.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 300-500 MB en fp32 para el modelo base de 66 millones de parametros; el adaptador LoRA anade unos pocos MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers con PEFT, vLLM (soporte limitado para encoders), TGI, o exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto en GPU y aceptable en CPU, pero no hay mediciones publicadas.
- Cuantizacion: el entrenamiento uso 8 bits, pero no se publican pesos cuantizados para inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| distilbert-base-uncased-finetuned-AgNews-qlora | ~66 M (base) + adaptador | 512 | Apache 2.0 | Hugging Face | Adaptador LoRA; dataset no declarado |
| distilbert-base-uncased | ~66 M | 512 | Apache 2.0 | Hugging Face | Modelo base sin ajuste |
| bert-base-uncased | ~110 M | 512 | Apache 2.0 | Hugging Face | Mayor, mas lento, sin adaptador |
| distilbert-base-uncased-finetuned-sst-2-english | ~66 M | 512 | Apache 2.0 | Hugging Face | Ajuste oficial para analisis de sentimiento |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada, salvo las metricas de validacion del propio adaptador.

## Limitaciones y advertencias

- La model card esta generada automaticamente y no documenta el dataset de entrenamiento, las clases ni el mapeo de etiquetas; esto impide conocer exactamente que tarea resuelve.
- El model-index no contiene resultados, por lo que no hay benchmarks verificables mas alla de las metricas de validacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si puede producir clasificaciones erroneas con alta confianza en entradas fuera de distribucion.
- Sesgos: no documentados; al derivar de DistilBERT en ingles, hereda los sesgos del corpus original.
- Limitacion de idioma: el modelo base es en ingles y sin distincion de mayusculas; el rendimiento en castellano no esta garantizado.
- Limitacion de contexto: 512 tokens; textos mas largos deben truncarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni documentacion de la procedencia de los datos de entrenamiento.
- Para produccion: al no declararse el dataset ni las clases, no se recomienda su uso directo sin validacion previa sobre datos propios.
- El repositorio tiene 0,0 GB de tamano y 41 descargas, lo que sugiere un uso muy limitado y escasa validacion por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aimanabdulmanan/distilbert-base-uncased-finetuned-AgNews-qlora
- Modelo base: https://huggingface.co/distilbert-base-uncased
- Documentacion de PEFT: https://huggingface.co/docs/peft
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de QLoRA: https://arxiv.org/abs/2305.14314
