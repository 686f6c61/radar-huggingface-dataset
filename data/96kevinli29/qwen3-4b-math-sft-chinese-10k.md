# 96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k

## Resumen

Qwen3-4B-Math-SFT-Chinese-10k es un ajuste fino (SFT) a parámetros completos de Qwen3-4B, realizado por el equipo de investigación de la Universidad de Luxemburgo (Li, Li, Wu, Danoy y Bouvry) sobre 9.334 soluciones matemáticas con razonamiento en cadena larga (chain-of-thought) escritas en chino, traducidas automáticamente desde las trazas en inglés del conjunto de datos open-r1/OpenR1-Math-220k. El checkpoint liberado corresponde a la primera época de las tres configuradas.

El propósito principal del modelo no es servir como modelo de producción, sino actuar como control monolingüe en el artículo "What Does Post-Training Change in Multilingual Reasoning?" (arXiv 2609.37104, aceptado en AAAI 2027). Su función es responder a una pregunta concreta: ¿entrenar en seis idiomas simultáneamente tiene algún coste frente a entrenar en un solo idioma? Los resultados muestran que, en chino, este control monolingüe alcanza un J@1 del 60,2 % frente al 57,3 % del modelo multilingüe, pero sigue por debajo del Qwen3-4B original (73,8 %).

La arquitectura base es Qwen3-4B (transformer causal, 4.411.424.256 parámetros según los safetensors del repositorio, 8,8 GB en total), con plantilla de chat de Qwen3 y etiquetas de razonamiento (think) activadas. Es relevante ahora porque aporta evidencia empírica sobre el compromiso entre especialización monolingüe y cobertura multilingüe en el post-entrenamiento de modelos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm), basado en Qwen3-4B |
| Parametros totales | 4.411.424.256 (dato real de los safetensors) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens en entrenamiento; 24.576 tokens de presupuesto de generación en la evaluación |
| Tipos de cuantizacion | No disponible (los pesos liberados están en bfloat16 sin cuantizar) |
| Idiomas soportados | Chino (evaluado también en inglés, pero entrenado solo con trazas en chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8,8 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only causal de unos 4,4 mil millones de parámetros con soporte de razonamiento mediante etiquetas think en la plantilla de chat. El ajuste fino fue a parámetros completos (full-parameter), no LoRA, usando el entrenador SFT del framework verl con FSDP sobre 4 GPU A100-40GB en un solo nodo del superordenador MeluXina (LuxProvide).

El objetivo de entrenamiento fue entropía cruzada a nivel de token sobre la respuesta completa, incluido el razonamiento (no solo la respuesta final). Se usó AdamW con tasa de aprendizaje 2e-5 y decaimiento coseno hasta 0,1x, ratio de warmup de 0,01, weight decay de 0,1, clip de gradiente 1,0 y precisión bfloat16. El batch fue de 4 trazas con contexto de hasta 32.768 tokens. Se configuraron 3 épocas, aunque solo se ha liberado el checkpoint de la época 1. No se empleó RLHF ni DPO: es un SFT puro sobre datos traducidos por máquina desde OpenR1-Math-220k.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen3 (compatible con transformers 4.x y 5.x).
- Razonamiento matematico con chain-of-thought largo: el razonamiento aparece dentro de las etiquetas think antes de la respuesta final.
- Resolucion de problemas de competicion matematica (nivel AIME y AMC), su caso de uso principal.
- Razonamiento multilingüe residual: aunque entrenado solo en chino, se evaluó también en inglés con un 66,2 % de J@1 y un 99,8 % de respuestas en el idioma solicitado.
- Generacion con muestreo (temperature 0.7 recomendada en la documentacion) y presupuestos largos de generacion (hasta 24.576 tokens).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Investigacion sobre razonamiento multilingüe: sirve como control monolingüe para comparar el coste del entrenamiento multilingüe frente al monolingüe, que es su funcion principal documentada.
- Resolucion de problemas de competicion matematica en chino: puede abordar problemas tipo AMC/AIME generando razonamiento detallado en chino dentro de las etiquetas think, con un 60,2 % de J@1 en la evaluacion.
- Experimentos de SFT monolingüe: base para replicar o extender el estudio del articulo, por ejemplo comparando con los controles en ingles, espanol, frances, arabe y ruso del mismo proyecto.
- Analisis de generalizacion entre idiomas: permite estudiar cuanta capacidad de razonamiento se transfiere del chino al ingles sin entrenamiento explicito en este ultimo (66,2 % de J@1 en ingles).
- Estudio de modos de fallo en generacion larga: los bucles de repeticion documentados (12,1-17,5 % de respuestas sin terminar) lo hacen util como caso de prueba para estrategias de deteccion y mitigacion de repeticiones.
- Prototipado rapido con transformers: carga directa con AutoModelForCausalLM y plantilla de chat estandar, util para validar pipelines de SFT antes de entrenar modelos propios.

## Benchmarks y rendimiento

Evaluacion propia del autor sobre 70 problemas de competicion (30 AIME-2026 y 40 AMC-2023) del conjunto Multilingual-Math-Reasoning-Eval, 16 muestras por problema a temperatura 0,7 con presupuesto de 24.576 tokens. La metrica J@1 exige respuesta correcta, razonamiento en el idioma solicitado y terminacion (J = C ∧ L ∧ T, puntuado por respuesta).

| Idioma | Correct | En idioma | Sin terminar | J@1 | J@16 | J@1, Qwen3-4B original | J@1, SFT multilingüe |
|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| Ingles | 66,5 % | 99,8 % | 12,1 % | 66,2 % | 88,6 % | 80,4 % | 71,7 % |
| Chino | 60,4 % | 99,9 % | 17,5 % | 60,2 % | 84,3 % | 73,8 % | 57,3 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4,4 mil millones de parametros en bfloat16 (8,8 GB de pesos), cabe razonablemente en una GPU con 12-16 GB de VRAM, sin contar el KV cache de contextos largos.
- GPU recomendadas para entrenamiento (según la documentacion): 4 x NVIDIA A100-40GB en un nodo.
- Consumer GPU: por tamano de pesos, deberia funcionar en GPUs de consumo tipo RTX 3090/4090 (24 GB) en bfloat16 con contextos moderados; no hay cifras oficiales de consumo en la informacion disponible.
- Despliegue: la model card documenta carga con transformers (AutoModelForCausalLM, device_map="auto"); el repositorio esta etiquetado como text-generation-inference y endpoints_compatible. No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Datos SFT | Idioma | J@1 (chino) | J@1 (ingles) | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-4B-Math-SFT-Chinese-10k (este) | 4,41 B | 9.334 trazas matematicas | Chino | 60,2 % | 66,2 % | Apache 2.0 |
| Qwen3-4B-Math-SFT-English-10k (control ingles) | 4,41 B (base identica) | Trazas en ingles | Ingles | No disponible | No disponible | Apache 2.0 |
| Qwen3-4B-Multilingual-Reasoning-SFT (6 idiomas) | 4,41 B (base identica) | Trazas en 6 idiomas | Multilingüe | 57,3 % | 71,7 % | Apache 2.0 |
| Qwen3-4B (original) | 4,41 B | Post-entrenamiento oficial de Qwen | Multilingüe | 73,8 % | 80,4 % | Apache 2.0 |

La comparativa se limita a los modelos del propio estudio, que son los unicos evaluados en las mismas condiciones (no disponible una comparacion con modelos de terceros).

## Limitaciones y advertencias

- Es un checkpoint de control experimental: una sola semilla, un solo idioma, solo matematicas y datos de entrenamiento traducidos por maquina; la calidad de las traducciones puede introducir ruido.
- Riesgo documentado de bucles de repeticion en problemas largos: el 17,5 % de las respuestas en chino (y el 12,1 % en ingles) no terminan dentro del presupuesto de 24.576 tokens.
- Rendimiento inferior al Qwen3-4B original en ambos idiomas evaluados (60,2 % frente a 73,8 % en chino; 66,2 % frente a 80,4 % en ingles): el SFT monolingüe sobre datos traducidos degrada la capacidad general del modelo base.
- Solo se evaluó en chino e ingles; no hay datos sobre su comportamiento en otros idiomas.
- Sesgos conocidos: no disponible informacion especifica sobre sesgos; adicionalmente, hereda los del modelo base y añade los potenciales de los datos traducidos automaticamente.
- Licencia Apache 2.0: sin restricciones relevantes para uso comercial.
- No apto como modelo de proposito general en produccion: los propios autores recomiendan usar el modelo multilingüe del proyecto para construir sobre el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Chinese-10k
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Articulo (arXiv): https://arxiv.org/abs/2609.37104
- Pagina del proyecto: https://seafill.info/multilingual-reasoning/
- Codigo en GitHub: https://github.com/96kevinli29/multilingual-reasoning-post-training
- Dataset de entrenamiento: https://huggingface.co/datasets/open-r1/OpenR1-Math-220k
- Dataset de evaluacion: https://huggingface.co/datasets/96kevinli29/Multilingual-Math-Reasoning-Eval
- Modelo multilingüe recomendado por los autores: https://huggingface.co/96kevinli29/Qwen3-4B-Multilingual-Reasoning-SFT
- Controles en otros idiomas: https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Spanish-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-French-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Arabic-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-Russian-10k, https://huggingface.co/96kevinli29/Qwen3-4B-Math-SFT-English-43k
- Framework de entrenamiento (verl): https://github.com/volcengine/verl
