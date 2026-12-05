# manasrpandya/cnndm-summ-kd8k

## Resumen

cnndm-summ-kd8k es un modelo de resumen abstractivo en ingles desarrollado por el usuario manasrpandya como experimento secundario de una tarea de laboratorio de PLN. Se trata de un fine-tuning de facebook/bart-base (139,47 millones de parametros) sobre resumenes generados por bart-large-cnn para 8.000 articulos del corpus CNN/DailyMail, aplicando una tecnica de destilacion a nivel de secuencia (sequence-level distillation). El resultado es un modelo encoder-decoder de tamano contenido que aproxima la calidad de un modelo considerablemente mayor en la tarea de resumen de noticias.

La relevancia practica del modelo radica en su reducido coste de inferencia: al partir de BART-base, ocupa aproximadamente 0,6 GB en pesos safetensors y puede ejecutarse en hardware modesto, incluyendo GPU de consumo. Su ambito esta deliberadamente acotado: resumen de articulos periodisticos en ingles con un prefijo de longitud que controla la extension de la salida. No esta pensado como modelo generalista ni como asistente conversacional.

El modelo se publica bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales mas alla de las propias de dicha licencia. Su adopcion es muy limitada (50 descargas y ninguna interaccion en el momento de redactar esta ficha), por lo que debe considerarse un artefacto de investigacion mas que un componente listo para produccion sin evaluacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART) |
| Parametros totales | 139.470.681 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (BART-base admite hasta 1024 tokens de entrada; el autor no lo especifica) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es BART-base, un transformer encoder-decoder con atencion bidireccional en el encoder y autorregresiva en el decoder, disenado originalmente para denoising de secuencias. El modelo parte de los pesos preentrenados de facebook/bart-base y se ajusta de forma supervisada para la tarea de resumen.

El entrenamiento emplea destilacion a nivel de secuencia: en lugar de aprender directamente de los resumenes de referencia de CNN/DailyMail, el modelo se entrena sobre las salidas generadas por bart-large-cnn para 8.000 articulos del mismo corpus. Este enfoque transfiere parte de la capacidad del modelo profesor (bart-large-cnn, con aproximadamente 406 millones de parametros) a un alumno mucho menor. Adicionalmente, el modelo incorpora un prefijo de longitud en la entrada que condiciona la extension del resumen generado. No se documentan en la informacion disponible detalles sobre el numero total de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de resumenes abstractivos de articulos periodisticos en ingles.
- Control de la longitud del resumen mediante un prefijo de longitud en la entrada.
- Generacion condicionada por beam search (el autor reporta resultados con beam 4).
- Procesamiento de entradas de hasta 1024 tokens, segun la configuracion estandar de BART-base.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso.
- No dispone de modo de razonamiento explicito (thinking mode), vision ni audio.
- Capacidad multilingue limitada al ingles; no se documenta soporte de otros idiomas.

## Casos de uso

- Resumen automatico de noticias en ingles: el modelo genera resumenes de articulos periodisticos con una longitud controlable mediante el prefijo, adecuado para portales de noticias que necesitan sintesis rapidas de contenido.
- Generacion de boletines y newsletters: a partir de un conjunto de articulos, puede producir resumenes individuales que se ensamblan en un boletin diario, con coste de inferencia bajo gracias a su tamano reducido.
- Preprocesamiento en pipelines de analitica de medios: sirve para condensar grandes volumenes de articulos antes de pasarlos a etapas posteriores de clasificacion o extraccion de entidades, reduciendo el coste computacional del pipeline completo.
- Investigacion academica en destilacion de modelos: el modelo constituye un caso reproducible de sequence-level distillation sobre CNN/DailyMail, util para estudiar la transferencia de capacidad entre modelos profesor y alumno.
- Prototipado rapido de funcionalidades de resumen: al caber en GPU de consumo y requerir poca memoria, permite validar ideas de producto de resumen sin infraestructura dedicada.
- Generacion de resumenes en entornos con recursos limitados: su tamano permite despliegue en CPU o en GPU de gama baja para aplicaciones de resumen de noticias con latencia aceptable, aunque no se documentan mediciones de latencia ni throughput.

## Benchmarks y rendimiento

El autor reporta resultados sobre 2.000 articulos de test fijos con beam 4:

| Metrica | Valor |
|---|---|
| ROUGE-1 | 40,6 |
| ROUGE-2 | 17,9 |
| ROUGE-Lsum | 37,0 |

No se han publicado en la informacion disponible resultados de otros benchmarks como MMLU, HumanEval o GSM8K, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 0,6 GB para los pesos, mas memoria para activaciones y cache, en torno a 1-2 GB en total segun la longitud de secuencia.
- VRAM estimada en fp16: aproximadamente 0,3 GB para los pesos, con un total practico inferior a 1 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tarjetas como RTX 3060, RTX 4060, RTX 4090 o superiores son mas que suficientes. Tambien es viable en A100 o H100, aunque sobredimensionadas para este modelo.
- Cabe en GPU de consumo sin dificultad, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: transformers con PyTorch, vLLM (soporte de modelos encoder-decoder limitado, verificar compatibilidad), TGI (verificar soporte de BART), o exportacion a ONNX. No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE en CNN/DailyMail | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cnndm-summ-kd8k | 139,47 M | no disponible (BART-base: 1024) | ROUGE-1 40,6 / ROUGE-2 17,9 / ROUGE-Lsum 37,0 | Apache 2.0 | Hugging Face |
| facebook/bart-large-cnn | ~406 M | 1024 | no disponible en esta ficha (modelo profesor) | Apache 2.0 (verificar) | Hugging Face |
| facebook/bart-base | 139,47 M | 1024 | no disponible (modelo base sin fine-tuning de resumen) | Apache 2.0 (verificar) | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no puede completarse.

## Limitaciones y advertencias

- Modelo entrenado exclusivamente en ingles; no funciona correctamente en otros idiomas.
- Ambito restringido al resumen de noticias con el formato de CNN/DailyMail; el rendimiento puede degradarse en dominios distintos (texto cientifico, legal, conversacional).
- Entrenado mediante destilacion de bart-large-cnn, por lo que hereda los sesgos y errores del modelo profesor, incluyendo posibles sesgos presentes en el corpus CNN/DailyMail.
- Riesgo de alucinacion: como todo modelo generativo abstractivo, puede introducir informacion no presente en el articulo original.
- El prefijo de longitud es un requisito de formato; omitirlo o usarlo incorrectamente puede producir resumenes con longitudes inesperadas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; el modelo es un experimento de laboratorio con adopcion minima.
- No se documentan evaluaciones de robustez, seguridad ni sesgos; se recomienda una evaluacion propia antes de cualquier despliegue en produccion.
- El repositorio no incluye pesos cuantizados ni recetas de despliegue optimizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/manasrpandya/cnndm-summ-kd8k
- Repositorio de la tarea de laboratorio: https://github.com/manasrpandya/NLP_CV_Lab/tree/main/projects/03-summarization
- Modelo base: https://huggingface.co/facebook/bart-base
- Dataset: https://huggingface.co/datasets/abisee/cnn_dailymail
