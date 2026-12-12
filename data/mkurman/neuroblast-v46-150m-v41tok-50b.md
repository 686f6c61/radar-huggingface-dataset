# mkurman/neuroblast-v46-150m-v41tok-50b

## Resumen

NeuroBLAST v46 150M es un modelo de lenguaje base de tipo transformer, de 150 millones de parametros, desarrollado por el usuario independiente mkurman dentro de un proyecto de "entrenamiento en publico" (training-in-public). El modelo parte del checkpoint previo al decaimiento (pre-decay) de una primera ejecucion de 6.500 millones de tokens y lo continua hasta un presupuesto total de 50.000 millones de tokens, ampliando la mezcla de datos e incorporando una fase final de contexto largo de 32.768 tokens. Esta pensado como modelo base para continuacion de texto, no como asistente conversacional afinado.

La relevancia del proyecto es metodologica: documenta de forma transparente el proceso de preentrenamiento sobre una unica GPU NVIDIA A100 de 80 GB (entorno Colab), con curvas de evaluacion actualizadas en cada punto de control y registros de consumo de datos por fuente. Utiliza un esquema de learning rate warmup-stable-decay (WSD) y un optimizador hibrido Muon/AdamW, lo que lo convierte en un caso de estudio util para investigadores interesados en recetas de preentrenamiento de bajo presupuesto.

En el momento de la ultima actualizacion (15 de noviembre de 2026) el entrenamiento figura al 100 % de los pasos programados (465.119 de 465.119), con aproximadamente 37.750 millones de tokens vistos y una perdida de entrenamiento de 2,229. El autor advierte que las carpetas `checkpoint-*` son estados intermedios de entrenamiento (modelo, optimizador, planificador), no un modelo terminado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos no disponibles) |
| Parametros totales | 150M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens en la etapa principal; 32.768 tokens en la etapa final de contexto largo |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 150M de parametros. La model card no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni el tipo exacto de atencion; esa informacion figura como no disponible. El entrenamiento se organiza en dos etapas: una primera con contexto de 2.048 tokens, 48 filas por paso y aproximadamente 41.000 millones de tokens (pasos 90.000 a 946.419), y una segunda con contexto de 32.768 tokens, 3 filas por paso y unos 2.500 millones de tokens de documentos largos (pasos 946.419 a 992.274), dentro de la fase de decaimiento.

El esquema de learning rate es WSD: pico de 2e-3 que se mantiene hasta el paso 811.820 y despues decae linealmente hasta cero en el paso 992.274 (el ultimo 20 % de los pasos de esta ejecucion). El optimizador es Muon sobre matrices de pesos bidimensionales y AdamW para el resto de parametros, sin weight decay. La mezcla de datos combina FineWeb-Edu (36 % en fase estable, 31 % en decaimiento), DCLM (28 % y 13 %), PDFs educativos y cientificos, codigo filtrado por calidad (Stack v2 edu), matematicas (FineMath) y libros de dominio publico (Project Gutenberg y libros anteriores a 1929). El reparto se hace sobre tokens consumidos, no sobre documentos, y el entrenador envia cada fila a la fuente que esta mas por debajo de su cuota.

## Capacidades

- Generacion de texto en ingles: continuacion de texto coherente a partir de un prefijo, propio de un modelo base sin ajuste instruccional.
- Modelado de lenguaje y prediccion del siguiente token; util como base para fine-tuning posterior.
- Manejo de contexto largo de hasta 32.768 tokens en la etapa final, orientado a documentos extensos.
- Exposicion a codigo y matematicas por la inclusion de Stack v2 edu y FineMath en la mezcla, aunque sin evaluacion publicada de dichas competencias.
- Exposicion a texto cientifico y PDFs educativos.
- No dispone de tool calling ni function calling documentado.
- No dispone de modo de razonamiento, vision ni audio.
- No es un modelo conversacional: no hay ajuste por RLHF, DPO ni instrucciones.

## Casos de uso

- Investigacion en recetas de preentrenamiento: el modelo y sus checkpoints intermedios permiten estudiar el efecto de la mezcla de datos, el esquema WSD y el optimizador Muon en un presupuesto de una sola GPU.
- Punto de partida para fine-tuning de dominio: al ser un modelo base de 150M con licencia Apache 2.0, es adecuado para ajuste supervisado en tareas concretas (clasificacion, extraccion, resumen) con recursos modestos.
- Experimentos de contexto largo: la etapa de 32.768 tokens permite probar tecnicas de recuperacion en documentos largos y comparar con variantes de contexto corto.
- Generacion de texto asistida en entornos con restricciones de hardware: su tamano reducido permite inferencia en GPU de consumo y en CPU con cuantizacion, aunque esta no se distribuya oficialmente.
- Educacion y docencia: sirve como ejemplo didactico de un pipeline completo de preentrenamiento documentado paso a paso, con curvas de perdida y reparto de datos publicos.
- Reproducibilidad y auditoria de datos: los registros de consumo por fuente permiten replicar o auditar la composicion del corpus en estudios sobre calidad de datos.
- Prototipado rapido de pipelines de generacion antes de escalar a modelos mayores, gracias a su bajo coste de inferencia.

## Benchmarks y rendimiento

La model card no publica resultados en benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Solo se documentan metricas de evaluacion del propio entrenamiento sobre filas reservadas de FineWeb-Edu (2.048 tokens):

| Paso | Tokens vistos | Perdida de evaluacion | Bits/byte | Perplejidad |
|---:|---:|---:|---:|---:|
| 2.500 | 202M | 3,807 | - | 45,0 |
| 45.000 | 3,64B | 3,223 | - | 25,1 |
| 130.000 | 8,48B | 3,281 | 1,021 | 26,6 |
| 305.000 | 17,05B | 3,208 | 1,005 | 24,7 |
| 420.500 | 28,98B | 2,999 | 0,934 | 20,1 |
| 454.500 | 35,66B | 2,908 | 0,904 | 18,3 |
| 465.119 | 37,75B | 2,840 | 0,883 | 17,1 |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en precision completa (fp32) unos 0,6 GB solo de pesos; en bf16/fp16 unos 0,3 GB; en cuantizacion de 8 bits unos 0,15 GB y en 4 bits unos 0,08 GB, a los que hay que sumar la memoria de activaciones y cache KV, que crece con el contexto (hasta 32.768 tokens).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM es suficiente para contexto corto; una A100 80 GB es la utilizada para entrenamiento. Para contexto largo conviene una GPU con 16 GB o mas (RTX 4090, A10, L4, A100).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, especialmente con contexto moderado y cuantizacion.
- Opciones de despliegue: transformers (formato nativo safetensors). No se documentan adaptaciones oficiales para vLLM, llama.cpp, Ollama ni TGI; al no publicarse pesos GGUF, el uso con llama.cpp requeriria conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NeuroBLAST v46 150M | 150M | 2.048 / 32.768 | Apache 2.0 | Modelo base en entrenamiento publico, solo ingles |
| SmolLM2-135M | 135M | 8.192 | Apache 2.0 | Modelo base pequeno de Hugging Face, con variante instruida |
| Qwen2.5-0.5B | 500M | 32.768 | Apache 2.0 | Mayor tamano y contexto, multilingue |
| Pythia-160M | 160M | 2.048 | Apache 2.0 | Suite de investigacion con checkpoints publicos |

La comparacion con SmolLM2, Qwen2.5 y Pythia se ofrece como referencia de categoria; no se dispone de datos de rendimiento comparables de NeuroBLAST v46 en benchmarks estandar, por lo que no es posible establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo base sin ajuste instruccional: no sigue instrucciones ni mantiene conversaciones de forma fiable; genera continuaciones de texto.
- Solo soporta ingles; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo elevado de alucinacion y de generar contenido factualmente incorrecto, inherente a los modelos base de este tamano.
- Los checkpoints publicados son estados intermedios de entrenamiento (incluyen optimizador y planificador), no un modelo final validado.
- La model card advierte explicitamente de que el trabajo esta en curso y que el modelo no debe tratarse como un asistente terminado.
- Sesgos conocidos: no documentados; al entrenarse con web filtrada, PDFs y libros de dominio publico, es probable que herede sesgos de esas fuentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de calidad ni de idoneidad para produccion.
- El contexto de 32.768 tokens solo se entreno en la fase final con unos 2.500 millones de tokens; el rendimiento en contextos muy largos puede degradarse.
- No se distribuyen pesos cuantizados ni adaptaciones para motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mkurman/neuroblast-v46-150m-v41tok-50b
- Modelo base (primera ejecucion): https://huggingface.co/mkurman/neuroblast-v46-150m-v41tok
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset DCLM baseline: https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
- Dataset FinePDFs-Edu: https://huggingface.co/datasets/HuggingFaceFW/finepdfs-edu
- Dataset Dolma3 pool: https://huggingface.co/datasets/allenai/dolma3_pool
- Dataset Stack v2 edu filtrado: https://huggingface.co/datasets/common-pile/stackv2_edu_filtered
- Dataset FineMath: https://huggingface.co/datasets/HuggingFaceTB/finemath
- Dataset Project Gutenberg filtrado: https://huggingface.co/datasets/common-pile/project_gutenberg_filtered
- Dataset libros anteriores a 1929: https://huggingface.co/datasets/common-pile/pre_1929_books_filtered
