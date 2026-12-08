# 96kevinli29/Qwen3-4B-Math-SFT-English-43k

## Resumen

Qwen3-4B-Math-SFT-English-43k es un ajuste fino supervisado de Qwen3-4B, el modelo denso de 4.000 millones de parametros de la familia Qwen3 de Alibaba, publicado por el investigador 96kevinli29 como parte del trabajo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv:2609.37104). El modelo se entrena sobre las versiones originales en ingles de 43.218 problemas matematicos de OpenR1-Math-220k, con el objetivo de servir de control monolingue frente a un entrenamiento equivalente en seis idiomas.

Su relevancia es metodologica mas que de producto: permite aislar si la perdida de precision observada tras el SFT multilingue se debe a la mezcla de idiomas en los datos o a otros factores del proceso de ajuste. La comparacion directa muestra que el control en ingles alcanza un 71,6% de respuestas correctas frente al 71,7% del modelo multilingue y el 80,4% del Qwen3-4B original, lo que sugiere que la mezcla linguistica no es la causa principal del deterioro.

Arquitectonicamente hereda de Qwen3-4B: transformer causal denso con modo de razonamiento explicito (etiquetas think), ventana de contexto nativa de 32.768 tokens y licencia Apache 2.0. El repositorio ocupa 8,8 GB en safetensors y acumula 648 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (Qwen3), con modo de razonamiento explicito |
| Parametros totales | 4.411.424.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (contexto de entrenamiento); no se documenta extension adicional |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar de transformers) |
| Idiomas soportados | en (entrenamiento y evaluacion solo en ingles; el modelo base es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer causal denso de 4.411 millones de parametros con plantilla de chat Qwen3 y modo de pensamiento activado, en el que la traza de razonamiento se emite entre etiquetas think. El ajuste es de parametros completos (full-parameter), no LoRA, realizado con el entrenador SFT de verl sobre FSDP, en precision bfloat16 y con clipping de gradiente de 1.0.

Los datos son las versiones en ingles de los mismos 43.218 problemas de OpenR1-Math-220k utilizados en el experimento multilingue, de modo que solo cambia el idioma de las trazas. La objetivo es entropia cruzada a nivel de token sobre toda la respuesta, incluyendo el razonamiento. Se usa AdamW con learning rate 2e-5, decaimiento coseno hasta 0,1x, warmup del 1% y weight decay 0,1; lotes de 16 trazas con hasta 32.768 tokens de contexto. Se publica la epoca 2, igual que en el modelo de seis idiomas, entrenada en A100-40GB sobre MeluXina (LuxProvide). No se documenta RLHF ni DPO en esta fase.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso con traza visible en ingles.
- Resolucion de problemas de competicion (AIME, AMC) mediante cadenas de razonamiento largas, con presupuesto de hasta 24.576 tokens de generacion en la evaluacion.
- Modo de pensamiento activado por defecto mediante la plantilla de chat de Qwen3.
- Generacion de codigo y capacidades generales heredadas del modelo base Qwen3-4B, aunque no evaluadas en esta ficha.
- Soporte multilingue de entrada: procesa problemas en espanol, frances, arabe, chino o ruso, pero razona y responde en ingles (0,0% de respuestas en el idioma solicitado para espanol, frances y arabe).
- No se documenta soporte de tool calling, function calling ni capacidades de agente en la informacion proporcionada.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Control experimental en investigacion sobre razonamiento multilingue: sirve como referencia monolingue para aislar el efecto del idioma de los datos de SFT en estudios de post-entrenamiento, replicando el diseno del paper con la misma semilla y volumen de datos.
- Evaluacion de la fidelidad linguistica del razonamiento: permite medir cuanto del deterioro de precision tras SFT se atribuye a la mezcla de idiomas y cuanto al propio ajuste, comparando contra el modelo multilingue y el base.
- Generacion de soluciones matematicas en ingles para pipelines de datos sinteticos: con 43.218 trazas de entrenamiento y contexto de 32.768 tokens, puede producir razonamientos largos verificables para aumentar datasets de matematicas.
- Reproduccion de resultados academicos: al publicarse la epoca 2 y todos los hiperparametros, es util para replicar las cifras del paper (71,6% en ingles) en entornos con A100-40GB.
- Tutoria de matematicas en ingles: responde problemas de competicion con razonamiento visible, adecuado para entornos donde el usuario final lee ingles y necesita inspeccionar cada paso.
- Filtrado y anotacion de problemas matematicos: puede clasificar o resolver lotes de problemas AMC/AIME en ingles como paso previo a la curacion de datasets, aunque con la cautela de su tasa de no finalizacion del 2,9% en ingles.
- Baseline para ablaciones de idioma: junto con los controles de 10K por idioma (chino, espanol, frances, arabe, ruso) publicados por el mismo autor, permite comparar el efecto del volumen y del idioma de entrenamiento de forma controlada.

## Benchmarks y rendimiento

Evaluacion sobre 70 problemas de competicion (30 AIME-2026 + 40 AMC-2023) por idioma, 16 muestras a temperatura 0,7 y presupuesto de 24.576 tokens. Una respuesta se considera entregada si es correcta, esta en el idioma solicitado y termina (J = C y L y T).

| Idioma | Correcto | En idioma | No finaliza | J@1 | J@16 | J@1 Qwen3-4B liberado | J@1 SFT multilingue |
|---|---|---|---|---|---|---|---|
| Ingles | 71,6% | 99,9% | 2,9% | 71,6% | 92,9% | 80,4% | 71,7% |
| Chino | 62,9% | 100,0% | 10,6% | 62,9% | 84,3% | 73,8% | 57,3% |
| Espanol | 69,2% | 0,0% | 2,2% | 0,0% | 0,0% | 0,1% | 64,6% |
| Frances | 69,6% | 0,0% | 0,7% | 0,0% | 0,0% | 0,0% | 64,6% |
| Arabe | 68,8% | 0,0% | 2,6% | 0,0% | 0,0% | 0,0% | 53,6% |
| Ruso | 56,1% | 99,5% | 22,7% | 54,3% | 80,0% | 69,1% | 61,2% |

Lectura clave: el SFT monolingue en ingles reduce la precision respecto al modelo base (71,6% frente a 80,4%) de forma casi identica al SFT multilingue (71,7%), lo que descarta la mezcla de idiomas como causa principal. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: en torno a 9 GB solo para pesos, mas cache KV; con contexto de 32.768 tokens la demanda crece de forma notable, por lo que se recomienda al menos 24 GB para uso comodo.
- Cuantizacion a 8 bits: aproximadamente 5 GB de pesos; a 4 bits, en torno a 2,5-3 GB, aunque no se documentan ficheros GGUF en el repositorio.
- GPU profesionales: A100-40GB (la usada en entrenamiento), H100 o L40S para inferencia con contexto largo y lotes.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16 con contexto moderado; en RTX 4080 (16 GB) o 4070 Ti (12 GB) requiere cuantizacion o contextos reducidos.
- Opciones de despliegue: transformers 4.x y 5.x (verificado por el autor), text-generation-inference (tag endpoints_compatible) y, presumiblemente, vLLM y llama.cpp mediante conversion, aunque no se documentan en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Resultado en la eval (J@1, ingles) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-English-43k | 4,4B denso | 32.768 | 71,6% | Apache 2.0 | Hugging Face |
| Qwen3-4B-Multilingual-Reasoning-SFT | 4,4B denso | 32.768 | 71,7% (ingles); 64,6% en espanol | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B (base liberado) | 4,4B denso | 32.768 | 80,4% (ingles); 0,1% en espanol | Apache 2.0 | Hugging Face |
| Qwen3-4B-Math-SFT-English-10k | 4,4B denso | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparativa relevante es interna al propio linaje experimental: el control en ingles no supera al modelo base en precision, y su ventaja frente al multilingue se limita a mantener el razonamiento en ingles, no a mejorar la correccion.

## Limitaciones y advertencias

- Checkpoint de control: una sola semilla, datos exclusivamente en ingles y dominio exclusivamente matematico; no es un modelo de proposito general.
- No corrige el idioma del razonamiento: en problemas en espanol, frances y arabe la tasa de respuestas en el idioma solicitado es del 0,0%, por lo que no es adecuado para usuarios hispanohablantes que esperen razonamiento en castellano.
- Peor precision que el Qwen3-4B original en todos los idiomas evaluados (por ejemplo, 56,1% frente a 69,1% en ruso, y 22,7% de respuestas sin finalizar en ruso).
- Riesgo de alucinacion y de trazas de razonamiento largas que no terminan dentro del presupuesto de tokens; la tasa de no finalizacion llega al 10,6% en chino y al 22,7% en ruso.
- Evaluacion limitada a 70 problemas por idioma y a matematicas de competicion; no hay datos de MMLU, HumanEval ni de tareas generativas abiertas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo hereda los sesgos y limitaciones del Qwen3-4B base, no auditados en esta ficha.
- No se documentan ficheros GGUF ni cuantizaciones oficiales; el despliegue en hardware de consumo exige conversion propia.
- El autor recomienda explicitamente usar Qwen3-4B-Multilingual-Reasoning-SFT si el objetivo es construir sobre el modelo, y reservar este checkpoint para experimentos comparativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Paper: https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelo multilingue recomendado: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Control en ingles a 10K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k
- Controles por idioma a 10K: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset multilingue: https://huggingface.co/datasets/96kevinli29/OpenR1-Math-Multilingual-43k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Framework de entrenamiento: https://github.com/volcengine/verl
