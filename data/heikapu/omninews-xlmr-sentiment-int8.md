# Heikapu/omninews-xlmr-sentiment-int8

## Resumen

Omninews-xlmr-sentiment-int8 es un clasificador de sentimiento de noticias financieras bilingue (vietnamita e ingles) desarrollado por Heikapu. Se construye mediante un ajuste fino de parametros completos sobre FacebookAI/xlm-roberta-base y se exporta a ONNX Runtime con cuantizacion dinamica QInt8, lo que reduce el tamano del modelo de 1060,88 MB a 347,25 MB (una reduccion del 67,3%) manteniendo practicamente intacta la calidad de clasificacion.

El modelo resuelve un problema concreto: la clasificacion de polaridad (negativa, neutra, positiva) en noticias financieras en dos idiomas, pensada para integracion en tiempo real dentro del producto OmniNews AI. Su relevancia practica reside en la combinacion de un backbone multilingue ampliamente conocido (XLM-RoBERTa base, 278 millones de parametros) con una cuantizacion calibrada que permite inferencia en CPU con latencias de decenas de milisegundos, sin necesidad de GPU.

La ficha tecnica del autor reporta una Macro-F1 global de 0,8866 en un conjunto de validacion humano no contaminado (500 muestras en vietnamita y 500 en ingles), con una deriva media absoluta de probabilidad de 0,01337 tras la cuantizacion y un ECE de 0,0397, lo que indica que las probabilidades de salida siguen siendo utilizables para umbrales operativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) exportado a ONNX Runtime |
| Parametros totales | No disponible de forma explicita; el modelo base XLM-RoBERTa base tiene 278 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | QInt8 dinamica sobre ONNX Runtime (FP32 de referencia tambien reportado) |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | MIT |
| Formato de pesos | ONNX (model_int8.onnx); tokenizer compatible con Transformers |
| Etiquetas de salida | 3 clases: negative (0), neutral (1), positive (2) |
| Tamano del repositorio | 0,4 GB (modelo INT8: 347,25 MB) |
| Libreria | onnx |
| Pipeline | text-classification |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer multilingue basado en RoBERTa con vocabulario SentencePiece. El autor indica un ajuste fino de parametros completos (100,0% de parametros entrenables), es decir, sin congelar capas ni usar adaptadores. Sobre la cabeza de clasificacion se aplica temperature scaling (T* = 1,2100) para calibrar las probabilidades antes de la exportacion, y posteriormente se realiza una cuantizacion dinamica QInt8 con ONNX Runtime.

Los datos de entrenamiento reportados incluyen 5673 muestras en vietnamita y 5792 en ingles para entrenamiento, y 2052 para validacion, con verificaciones anti-fuga: cero solapamientos exactos o agnosticos a puntuacion, cero identificadores de articulo compartidos entre particiones, y cero pares casi duplicados segun similitud coseno TF-IDF >= 0,75 (maximo entre particiones de 0,6812). El conjunto de validacion y test son etiquetas humanas sin filtrado por IA (100% untouched human labels). El entrenamiento se realizo en una NVIDIA GeForce RTX 3050 Laptop GPU con 4,0 GB de VRAM durante 1025,9 segundos. No se detalla la composicion exacta del corpus ni si se aplicaron tecnicas de RLHF o DPO (no procede en un clasificador).

## Capacidades

- Clasificacion de sentimiento en tres clases (negativa, neutra, positiva) sobre textos de noticias financieras.
- Procesamiento bilingue nativo vietnamita-ingles en el mismo modelo, sin necesidad de dos cabezas separadas.
- Inferencia en CPU con ONNX Runtime, con latencias p50 de 21,9 ms y p95 de 40,0 ms en configuracion de 4 hilos.
- Probabilidades calibradas (ECE = 0,0397) aptas para umbrales de decision y agregacion de senales.
- Compatibilidad con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador discriminativo, no un modelo generativo.
- No dispone de capacidades de vision, audio ni modo thinking.

## Casos de uso

- Monitorizacion de sentimiento de noticias financieras en tiempo real: el modelo clasifica titulares y cuerpos de noticias en vietnamita e ingles con latencias inferiores a 50 ms en CPU, adecuado para paneles de alerta temprana en trading o gestion de riesgos.
- Filtrado de flujos de noticias para mesas de analisis: se puede aplicar a feeds RSS o APIs de noticias para etiquetar polaridad antes de que un analista humano revise los casos negativos o positivos extremos.
- Analisis de sentimiento cross-lingual en mercados emergentes: permite comparar cobertura mediatica de una misma empresa en prensa vietnamita e inglesa usando un unico modelo, evitando mantener dos pipelines separados.
- Enriquecimiento de bases de datos de eventos financieros: se añade una etiqueta de sentimiento a cada articulo almacenado, habilitando consultas agregadas por empresa, sector o periodo.
- Despliegue en entornos sin GPU: al ejecutarse en ONNX Runtime CPU con 347 MB de modelo, encaja en contenedores modestos, funciones serverless o instancias cloud de 2 vCPU (p95 de 54,6 ms reportado).
- Preprocesamiento para sistemas de resumen o generacion: el sentimiento actua como señal auxiliar para priorizar o colorear resumenes generados por un LLM posterior, sin coste de GPU adicional.
- Moderacion o triaje de contenido editorial: clasificacion rapida de tono en articulos entrantes para decidir si requieren revision editorial.

## Benchmarks y rendimiento

Datos reportados por el autor sobre un holdout humano no contaminado (500 muestras en vietnamita y 500 en ingles):

| Metrica | PyTorch FP32 | ONNX INT8 | Objetivo |
|---|---|---|---|
| Macro-F1 vietnamita | 0,8560 | 0,8542 | >= 0,8400 |
| Macro-F1 ingles | 0,9082 | 0,9093 | >= 0,8600 |
| Macro-F1 global | 0,8872 | 0,8866 | — |
| Caida maxima de F1 (FP32 a INT8) | — | 0,18% | <= 1,20% |
| Deriva media absoluta de probabilidad | — | 0,01337 | < 0,0200 |
| Calibracion (T* / ECE 10 bins) | T* = 1,2100 | ECE = 0,0397 | ECE < 0,0800 |
| Tamano del modelo | 1060,88 MB | 347,25 MB (-67,3%) | >= 55,0% de reduccion |
| Latencia CPU 4 hilos p50 / p95 | 32,4 ms / 59,8 ms | 21,9 ms / 40,0 ms | p95 <= 45,0 ms |
| Latencia CPU 2 vCPU cloud p50 / p95 | — | 28,7 ms / 54,6 ms | Telemetria |

No se han publicado resultados de benchmarks estandar (MMLU, GLUE, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no requiere GPU para inferencia; el modelo INT8 ocupa 347,25 MB en disco y puede ejecutarse en RAM de CPU.
- GPU recomendadas: no necesarias; el autor entreno en una RTX 3050 Laptop (4,0 GB de VRAM) durante 1025,9 s, lo que da una idea del coste de reentrenamiento.
- Cabe en cualquier GPU consumer, pero su uso previsto es CPU.
- Opciones de despliegue: ONNX Runtime (CPUExecutionProvider), contenedores compatibles con text-embeddings-inference, endpoints compatibles segun tags. No se mencionan vLLM, llama.cpp ni Ollama, que no aplican a un encoder de clasificacion.
- Latencia: p50 de 21,9 ms y p95 de 40,0 ms con 4 hilos; p50 de 28,7 ms y p95 de 54,6 ms en 2 vCPU cloud.
- Throughput: no disponible de forma explicita; puede estimarse a partir de la latencia por peticion, pero no se reporta el numero de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|---|
| Heikapu/omninews-xlmr-sentiment-int8 | XLM-R base (278 M) | 384 tokens | vi, en | MIT | ONNX INT8 | Macro-F1 global 0,8866 |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Multilingue (100 idiomas) | MIT | PyTorch safetensors | No es clasificador de sentimiento por defecto; requiere fine-tuning |
| cardiffnlp/twitter-xlm-roberta-base-sentiment | XLM-R base | 512 tokens | Multilingue | MIT | PyTorch | Entrenado en Twitter, no en noticias financieras; metricas no comparables directamente |
| ProsusAI/finbert | BERT base (110 M) | 512 tokens | en | Apache 2.0 | PyTorch | Solo ingles, dominio financiero; no cubre vietnamita |

La comparativa directa con alternativas es limitada porque el modelo esta especializado en noticias financieras bilingues vi-en y no se han publicado evaluaciones cruzadas con los modelos citados. Los datos de rendimiento de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre vietnamita e ingles; no se ha validado en otros idiomas aunque el backbone sea multilingue.
- La longitud de contexto practica es de 384 tokens; textos mas largos se truncan, lo que puede perder informacion relevante en articulos extensos.
- Es un clasificador de tres clases; no distingue intensidad ni matices finos del sentimiento, y puede confundir noticias neutras con tono ligeramente positivo o negativo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea en dominios alejados del financiero (por ejemplo, noticias deportivas o culturales).
- Sesgos conocidos: no se documentan analisis de sesgo por fuente, pais o tendencia editorial; el corpus de entrenamiento podria sobrerrepresentar ciertos medios.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios distintos al de entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion independiente por parte de la comunidad.
- Las metricas reportadas proceden del propio autor y no han sido replicadas externamente.
- La fecha de creacion indicada (2026-12-04) es futura respecto a la redaccion habitual de fichas; conviene verificar la vigencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Heikapu/omninews-xlmr-sentiment-int8
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Documentacion de ONNX Runtime: https://onnxruntime.ai/
- Documentacion de Transformers: https://huggingface.co/docs/transformers
- No se han encontrado en la busqueda web papers, blogs, repositorios adicionales ni demos asociados a este modelo.
