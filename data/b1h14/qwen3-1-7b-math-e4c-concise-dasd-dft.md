# B1h14/qwen3-1.7b-math-e4c-concise-dasd-dft

## Resumen

Qwen3-1.7B Math Reasoning (Ablation E4c) es un ajuste fino experimental del modelo base Qwen/Qwen3-1.7B-Base, desarrollado por el usuario B1h14 como parte de un estudio de ablación sobre funciones de perdida en destilacion de razonamiento matematico. El modelo se entrena mediante destilacion desde un profesor Qwen3-8B-AWQ (cuantizado a 4 bits) sobre 3.891 trazas de razonamiento del dataset DASD, con el objetivo de transferir capacidad de resolucion de problemas matematicos a un modelo de 1.700 millones de parametros.

El experimento compara dos objetivos de entrenamiento sobre exactamente los mismos datos: entropia cruzada convencional (NLL) y Dynamic Fine-Tuning (DFT). Este checkpoint concreto corresponde a la variante DFT, y su interes principal es documental: demuestra empiricamente que DFT colapsa la entropia de los tokens de entrenamiento (0,045 frente a 0,246) y degrada el rendimiento en MATH-500 en 7,0 puntos porcentuales respecto a la variante NLL. Es, por tanto, una pieza de investigacion reproducible mas que un modelo listo para produccion.

Arquitectonicamente hereda la estructura transformer densa de Qwen3-1.7B, con contexto nativo de 32.768 tokens y licencia Apache 2.0. Su relevancia actual reside en que ofrece evidencia cuantitativa sobre el impacto negativo de DFT en tareas de razonamiento con presupuesto de tokens limitado, un hallazgo util para quienes disenan pipelines de destilacion de modelos pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), decoder-only |
| Parametros totales | 1.720.574.976 (1,72 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (heredado de Qwen3-1.7B-Base; no se especifica en la model card) |
| Tipos de cuantizacion | BF16 en el checkpoint publicado; el profesor se cuantizo a 4 bits AWQ (5,78 GiB). No se publican variantes GGUF ni GPTQ |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only denso con atencion por query/key normalizada y RoPE, disenado para generacion de texto. Sobre esta base se realiza un ajuste fino completo (Full-FT) en BF16, sin LoRA ni adaptadores, durante la Fase 2A de una ablacion de objetivos de perdida. El profesor es Qwen3-8B-AWQ, cuantizado a 4 bits con AWQ (5,78 GiB), del que se extraen 3.891 trazas de razonamiento matematico del dataset B1h14/qwen3-math-distillation-training-data, etiquetadas como "DASD" y en estilo conciso.

La innovacion tecnica del experimento es el uso de Dynamic Fine-Tuning (DFT) como funcion de perdida en lugar de la entropia cruzada estandar (NLL), manteniendo identicos datos, profesor y configuracion de entrenamiento. El resultado es un colapso de la entropia de los tokens de entrenamiento de 5,5x (0,045 frente a 0,246), lo que se traduce en una perdida de diversidad en las cadenas de razonamiento generadas y en una caida medible del rendimiento. El checkpoint se publica como evidencia de ablacion, no como modelo final. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento matematico paso a paso, entrenado especificamente sobre trazas de resolucion de problemas.
- Resolucion de problemas de competicion (MATH-500, AMC23) y aritmetica de nivel escolar (GSM8K).
- Generacion de cadenas de razonamiento concisas: la media de tokens generados en MATH-500 es de 772,7, con un 13,8% de truncamientos.
- Capacidad multilingue limitada al ingles segun la model card.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso con herramientas.
- No dispone de vision, audio ni modo thinking explicito con etiquetas think.
- Compatible con text-generation-inference y endpoints de Hugging Face.

## Casos de uso

- Investigacion sobre funciones de perdida en destilacion: el modelo sirve como referencia negativa para comparar DFT frente a NLL sobre datos identicos, permitiendo reproducir la caida de 7,0 pp en MATH-500.
- Evaluacion de tecnicas de compresion de conocimiento: util para estudiar como un profesor de 8B transfiere razonamiento a un alumno de 1,7B y donde se pierde fidelidad.
- Generacion de soluciones matematicas de referencia en ingles para conjuntos de datos sinteticos de entrenamiento, dado su rendimiento del 66,4% greedy en MATH-500.
- Benchmarking de pipelines de evaluacion: sus resultados publicados (MATH-500, GSM8K, AMC23, Val-Dev-200) permiten validar implementaciones de harness de evaluacion.
- Prototipado de tutores matematicos en ingles para problemas de nivel secundaria, con la advertencia de que el truncamiento del 37,5% en AMC23 limita su uso en problemas largos.
- Estudio de calibracion y entropia de tokens: el checkpoint permite analizar como DFT reduce la diversidad de las salidas y afecta a metricas de pass@k frente a maj@k.
- Docencia e investigacion reproducible: el notebook companion y los datos publicados facilitan replicar el experimento en entornos academicos con una sola GPU.

## Benchmarks y rendimiento

| Benchmark | Greedy | S@1 | maj@4 | pass@4 | Tokens medios | Truncamiento |
|---|---|---|---|---|---|---|
| HuggingFaceH4/MATH-500 (n=500) | 66,4% | 63,65% | 67,2% | 75,0% | 772,7 | 13,8% |
| openai/gsm8k (300, OOD) | 83,67% | no disponible | no disponible | no disponible | 302,6 | 0,67% |
| math-ai/amc23 (n=40, OOD) | 35,0% | 33,75% | 35,0% | 45,0% | 1343,5 | 37,5% |
| Val-Dev-200 (n=200) | 73,5% | no disponible | no disponible | no disponible | 726,0 | 12,0% |

Comparacion interna de la ablacion (mismos datos, mismo profesor): la variante NLL obtiene 74,2% maj@4 en MATH-500 y 80,8% pass@4, frente al 67,2% y 75,0% de esta variante DFT, con una diferencia de -7,0 pp (p=3,88e-5) y -5,8 pp respectivamente. En AMC23, la variante DFT cae 17,5 pp en pass@4 (62,5% a 45,0%).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 3,5 GB para los pesos mas overhead de activaciones, en torno a 5-6 GB en total para inferencia con contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 2 GB de pesos; en 4 bits, alrededor de 1 GB.
- GPU recomendadas: cabe en GPUs consumer como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; en datacenter, A100, H100 y L40S sin problema.
- Despliegue: transformers (carga documentada con AutoModelForCausalLM en BF16 y device_map auto), text-generation-inference y endpoints de Hugging Face. No se publican pesos GGUF, por lo que llama.cpp y Ollama requeririan conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MATH-500 (maj@4) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| B1h14/qwen3-1.7b-math-e4c-concise-dasd-dft | 1,72B | 32.768 (heredado) | 67,2% | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,72B | 32.768 | no disponible (modelo base sin ajuste matematico) | Apache 2.0 | Hugging Face |
| Variante NLL del mismo experimento | 1,72B | 32.768 (heredado) | 74,2% | Apache 2.0 | Referenciada en la model card, no se confirma publicacion |
| Qwen/Qwen3-8B-AWQ (profesor) | 8,2B | 32.768 | no disponible | Apache 2.0 | Hugging Face |

La comparativa mas directa es la variante NLL del propio experimento, que supera a este checkpoint en todas las metricas publicadas. Frente al modelo base sin ajuste, no se aportan cifras comparativas en la informacion disponible.

## Limitaciones y advertencias

- El modelo es una ablacion experimental, no un modelo final: su rendimiento es inferior al de la variante NLL con los mismos datos (7,0 pp menos en MATH-500 maj@4).
- El colapso de entropia inducido por DFT reduce la diversidad de las cadenas de razonamiento y puede producir respuestas mas rigidas o repetitivas.
- Truncamiento elevado en problemas largos: 37,5% en AMC23 y 13,8% en MATH-500, lo que indica que el modelo agota el presupuesto de tokens antes de terminar en una fraccion relevante de casos.
- Solo soporta ingles segun la model card; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion en pasos intermedios de razonamiento matematico, no cuantificado en la informacion disponible.
- Sin soporte documentado de tool calling ni de agentes, lo que limita su integracion en pipelines que requieran verificación externa.
- La licencia Apache 2.0 permite uso comercial, pero el caracter experimental y el rendimiento inferior a la variante NLL desaconsejan su uso en produccion.
- No se publican pesos cuantizados GGUF ni GPTQ, lo que anade friccion para despliegues en CPU o GPUs de baja VRAM.
- El checkpoint se creo y actualizo en diciembre de 2026 con cero descargas y cero likes, sin validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/B1h14/qwen3-1.7b-math-e4c-concise-dasd-dft
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Profesor: https://huggingface.co/Qwen/Qwen3-8B-AWQ
- Dataset de entrenamiento: https://huggingface.co/datasets/B1h14/qwen3-math-distillation-training-data
- Notebook companion: submission/additional_experiments/additional_experiments.ipynb (referenciado en la model card, no se proporciona URL directa)
- Benchmark MATH-500: https://huggingface.co/datasets/HuggingFaceH4/MATH-500
- Benchmark GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Benchmark AMC23: https://huggingface.co/datasets/math-ai/amc23
