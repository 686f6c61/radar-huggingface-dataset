# Driw0x/my_awesome_billsum_model

## Resumen

Driw0x/my_awesome_billsum_model es un ajuste fino de google-t5/t5-small, un transformer encoder-decoder de tipo sequence-to-sequence, especializado en resumen abstractivo de texto legislativo. Lo desarrolla Driw0x como ejercicio practico del Hugging Face LLM Course y se entrena sobre el subconjunto de proyectos de ley del estado de California del dataset FiscalNote/billsum. El modelo resuelve la tarea de condensar documentos legales largos en resumenes breves mediante generacion abstractiva, no extractiva.

Con 60,5 millones de parametros totales y un repositorio de solo 0,2 GB, es un modelo muy ligero pensado para experimentacion educativa y reproduccion de flujos de trabajo de resumen con Transformers. La longitud de contexto efectiva de entrenamiento es de 1024 tokens de entrada y 128 tokens de salida, coherente con la arquitectura T5 original. Su relevancia actual es limitada como modelo de produccion, pero resulta util como referencia didactica de fine-tuning seq2seq y como punto de partida para tareas de resumen especializado en dominios legales o administrativos.

La licencia Apache 2.0 permite uso comercial sin restricciones adicionales, aunque el autor advierte explicitamente de que el modelo no ha sido validado para produccion ni para analisis legal de alto riesgo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5) |
| Parametros totales | 60.506.624 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1024 tokens de entrada, 128 tokens de salida (configuracion de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de transformers, no documentada por el autor) |
| Idiomas soportados | ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un T5-small estandar, es decir, un transformer encoder-decoder con atencion completa, sin mecanismos MoE ni atencion lineal. Se parte del checkpoint google-t5/t5-small y se ajusta con Seq2SeqTrainer sobre el split ca_test del dataset FiscalNote/billsum, dividido en 80/20 para entrenamiento y evaluacion. Las entradas se prefijan con el literal "summarize: " y se truncan a 1024 tokens; las salidas se limitan a 128 tokens. El padding se gestiona con DataCollatorForSeq2Seq.

Los hiperparametros de entrenamiento son: learning rate 2e-5, batch de 16 en entrenamiento y evaluacion, 4 epocas, weight decay 0,01, semilla 42, scheduler lineal, precision mixta FP16 con AMP nativo, optimizador AdamW (ADAMW_TORCH_FUSED) y evaluacion por epoca con generate. No se documenta uso de RLHF, DPO ni tecnicas de alineacion adicionales; es un ajuste supervisado clasico sobre pares documento-resumen. La evaluacion usa ROUGE con stemming. El autor advierte de que el split de evaluacion se genero durante el desarrollo y no constituye un benchmark final intacto.

## Capacidades

- Generacion de texto abstractivo: produce resumenes nuevos a partir de documentos de entrada, no solo extractos.
- Resumen de documentos legales y administrativos en ingles, especialmente proyectos de ley.
- Generacion condicionada por prefijo: acepta la instruccion "summarize: " para activar la tarea.
- Generacion determinista o con muestreo: soporta do_sample=False y parametros de generacion estandar de transformers.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No tiene modo thinking ni etiquetas think.
- No dispone de capacidades de vision ni audio.
- Capacidad multilingue muy limitada: entrenado solo en ingles; el vocabulario T5 original es multilingue, pero el ajuste fino no lo es.

## Casos de uso

- Resumen de proyectos de ley para revision preliminar: el modelo condensa textos legislativos en ingles en unas pocas frases, util para triaje interno de documentacion legal antes de la revision humana.
- Prototipado educativo de pipelines de resumen: sirve para reproducir el flujo completo de fine-tuning seq2seq del Hugging Face LLM Course con un coste computacional minimo.
- Generacion de resumenes de actas o normativa interna: con documentos en ingles de estructura similar a proyectos de ley, puede producir borradores de resumen que un revisor humano corrija.
- Baseline para comparativas de modelos de resumen: al ser t5-small ajustado, permite medir la mejora de modelos mayores o de arquitecturas decoder-only en la misma tarea.
- Experimentacion con cuantizacion y despliegue ligero: su tamano de 60,5 M de parametros permite probar tecnicas de cuantizacion, ONNX o destilacion en entornos con recursos limitados.
- Extraccion de puntos clave en corpus legislativos pequenos: integrable en scripts de procesamiento por lotes para generar resumenes de cientos de documentos con bajo coste de inferencia.
- Docencia y talleres sobre NLP: ejemplo real de model card con metricas ROUGE, hiperparametros y limitaciones documentadas para ensenar buenas practicas.

## Benchmarks y rendimiento

Resultados de evaluacion reportados por el autor sobre el split de validacion generado (no es un benchmark final intacto):

| Epoca | Validation loss | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-Lsum | Longitud generada |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2,6039 | 0,1365 | 0,0440 | 0,1119 | 0,1117 | 19,0 |
| 2 | 2,5241 | 0,1466 | 0,0524 | 0,1196 | 0,1196 | 19,0 |
| 3 | 2,4884 | 0,1535 | 0,0597 | 0,1271 | 0,1271 | 19,0 |
| 4 | 2,4781 | 0,1558 | 0,0618 | 0,1288 | 0,1288 | 19,0 |

Resultado final reportado: validation loss 2,4781; ROUGE-1 0,1558; ROUGE-2 0,0618; ROUGE-L 0,1288; ROUGE-Lsum 0,1288; longitud media generada 19,0 tokens. No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,25 GB solo para pesos (60,5 M de parametros), mas activaciones y cache; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En FP16 o BF16: alrededor de 0,12 GB para pesos; ejecutable en CPU sin problemas y en GPUs integradas.
- GPUs recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) funciona sobradamente; el modelo no requiere GPU dedicada.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GTX 1650 o inferiores.
- Opciones de despliegue: transformers con AutoModelForSeq2SeqLM, pipeline de summarization, ONNX Runtime, TorchScript y llama.cpp no aplica directamente (no es un modelo GGUF nativo, aunque podria convertirse). vLLM y TGI no estan optimizados para T5-small en la configuracion documentada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano, se espera inferencia en decenas de milisegundos por documento en GPU y en el orden de cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Driw0x/my_awesome_billsum_model | 60,5 M | 1024 entrada / 128 salida | Resumen abstractivo legal (ingles) | Apache 2.0 | Hugging Face, 35 descargas |
| google-t5/t5-small | 60,5 M | 512 tokens (configuracion original) | Traduccion, resumen, QA (multitarea) | Apache 2.0 | Hugging Face, ampliamente usado |
| google/pegasus-cnn_dailymail | ~568 M | 1024 tokens | Resumen abstractivo de noticias | Apache 2.0 | Hugging Face |
| facebook/bart-large-cnn | ~406 M | 1024 tokens | Resumen abstractivo de noticias | MIT | Hugging Face |

La comparativa se limita a modelos de resumen de referencia; no se dispone de datos de rendimiento comparables del modelo evaluado frente a estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado unicamente con el subconjunto de California del dataset BillSum; el rendimiento puede degradarse en documentos de otras jurisdicciones o dominios.
- Basado en t5-small, un checkpoint relativamente pequeno; los ROUGE reportados son bajos (ROUGE-1 0,1558, ROUGE-2 0,0618).
- Puede omitir detalles importantes o introducir informacion no respaldada por el documento original (alucinacion extractiva y abstractiva).
- El split de evaluacion se genero durante el desarrollo y no es un benchmark final intacto; las metricas deben interpretarse con cautela.
- Solo soporta ingles; no se ha validado para otros idiomas.
- Hereda sesgos y errores del modelo base google-t5/t5-small y del dataset FiscalNote/billsum.
- No validado para produccion, analisis legal ni usos de alto riesgo, segun el propio autor.
- La licencia Apache 2.0 permite uso comercial, pero la falta de validacion y las limitaciones tecnicas desaconsejan su uso en entornos criticos sin revision humana.
- Creado como ejercicio de curso; no hay garantia de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Driw0x/my_awesome_billsum_model
- Modelo base: https://huggingface.co/google-t5/t5-small
- Dataset de entrenamiento: https://huggingface.co/datasets/FiscalNote/billsum
- Repositorio de cursos y notebook de entrenamiento: https://huggingface.co/Driw0x/hf-ai-courses (ruta llm-course/1-transformer-models/notebooks/summarization.ipynb)
- Hugging Face LLM Course: https://huggingface.co/learn/llm-course
