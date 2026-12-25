# Axyndra-Research/Axyndra-4B-R2-Cat-L050

## Resumen

Axyndra-4B-R2-Cat-L050 es un modelo de razonamiento de 4.022 millones de parametros desarrollado por Axyndra Research, obtenido mediante ajuste fino continuo del modelo base Qwen/Qwen3-4B. Forma parte de la familia Axyndra-4B-R2 y se presenta como la variante "Catalyzed SFT" con lambda=0.50 y sin RLVR (aprendizaje por refuerzo con recompensas verificables), concebida como componente de una mezcla de pesos (model soup) con la variante R2-CatRLVR.

El modelo esta orientado a razonamiento matematico, generacion de codigo e instrucciones, con un enfoque declarado en hardware de consumo (RTX 4090 y RTX 3090) y sin gasto en la nube. Su contexto de evaluacion llega hasta 8192 tokens en tareas de matematicas y 4096 tokens en tareas generales, y se distribuye bajo licencia Apache 2.0.

Es relevante porque el autor declara resultados competitivos para su tamano en MATH-500 (85,2% con 8192 tokens) y AIME 2024 (46,7%), con una deriva de conocimiento baja respecto a la ronda anterior (mean_kl = 0,0226) y una perplejidad en WikiText-2 de 18,51 a 16384 tokens. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y los resultados no estan verificados por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B, segun etiquetas del Hub) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | Hasta 8192 tokens en evaluacion; 4096 tokens en tareas generales (no se especifica contexto nativo maximo) |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors sin cuantizaciones GGUF publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B y aplica un proceso denominado por el autor "Continual Catalyzed Finetuning" (paper arXiv:2612.34081), con una segunda ronda de ajuste fino supervisado continuo con lambda=0,50 y sin RLVR. El modelo final de la familia R2 se construye por mezcla lineal de pesos (model soup): 0,5 x R2-Cat-L050 + 0,5 x R2-CatRLVR, compartiendo el ancestro Axyndra-4B-R1-Catalyzed. Ademas, se menciona el uso de "Adaptive-Budget Thinking RLVR" en la rama RLVR de la familia, con metodos GRPO y DAPO citados en las etiquetas.

Los datasets empleados incluyen nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y aimar00/OpenFrontier-10K. El autor declara que el entrenamiento completo se realizo en hardware de consumo (RTX 4090 y RTX 3090) con coste de nube de 0,00 USD. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si hubo una fase adicional de DPO o RLHF distinta de la RLVR mencionada.

## Capacidades

- Razonamiento matematico y de competicion: MATH-500 (85,2% a 8192 tokens), AMC 2023 (85,0%), AIME 2024 (46,7%) y AIME 2025 (26,7%) en modo greedy.
- Generacion de codigo: MBPP+ (74,87%) y HumanEval+ (70,73%, reportado en el resumen del autor).
- Seguimiento de instrucciones: IFEval con 75,05% prompt-strict y 82,01% instruction-level.
- Modo de pensamiento: incluye etiquetas think, con evaluacion post-etiquetas think en modo estricto.
- Razonamiento de conocimiento general: MMLU-Pro 1000 (61,70%) y GPQA Diamond (31,82%, 2,43x respecto al base).
- Conversacional y generacion de texto en ingles.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, vision, audio ni multilingue mas alla del ingles.

## Casos de uso

- Tutor de matematicas de nivel competitivo: el modelo puede resolver problemas de tipo AIME, AMC y MATH-500 con trazas de razonamiento extensas, lo que resulta util para generar explicaciones paso a paso en plataformas educativas. Es adecuado por su rendimiento en MATH-500 al 85,2% con presupuesto de 8192 tokens.
- Generacion asistida de codigo en pipelines de revision: con un 74,87% en MBPP+ puede usarse como generador de funciones y tests unitarios en entornos de desarrollo integrados, aunque sin soporte documentado de tool calling la integracion requiere capa intermedia.
- Evaluacion automatizada de respuestas matematicas: el modelo puede actuar como juez o verificador de soluciones generando su propio razonamiento antes de emitir un veredicto, aprovechando el modo think.
- Prototipado de asistentes conversacionales en ingles: con un 75,05% en IFEval prompt-strict, es viable para chatbots de dominio acotado en hardware de consumo (RTX 4090 o RTX 3090), lo cual es coherente con el objetivo declarado del autor.
- Investigacion en ajuste fino catalizado: al publicarse bajo Apache 2.0 y con documentacion de la receta (paper arXiv:2612.34081), sirve como base reproducible para estudiar la relacion entre lambda, deriva KL y capacidad.
- Generacion de problemas y soluciones sinteticas: puede emplearse para crear datasets de entrenamiento matematico, aprovechando su capacidad de razonamiento de cadena larga y su cobertura en dominios de competicion.
- Benchmarking local de modelos de 4B: su perfil de perplejidad y KL sirve como referencia en laboratorios con presupuesto limitado para comparar tecnicas de ajuste fino continuo.

## Benchmarks y rendimiento

Resultados declarados por el autor (greedy, post-etiquetas think, no verificados):

| Tarea / Dataset | Metrica | Valor |
|---|---|---|
| MATH-500 (8192 tokens) | Accuracy | 85,2% |
| MATH-500 (4096 tokens) | Accuracy | 81,6% |
| AIME 2024 (8192) | Accuracy | 46,7% |
| AIME 2025 (8192) | Accuracy | 26,7% |
| AMC 2023 (8192) | Accuracy | 85,0% |
| MBPP+ (4096) | Accuracy | 74,87% |
| IFEval (4096) | Prompt-strict Accuracy | 75,05% |
| WikiText-2 (16384 tokens) | Perplexity | 18,51 |

Comparativa declarada por el autor en la model card:

| Modelo | Math n=1200 (4K+8K) | Tier 1 (/2311) | WT2 16K (menor es mejor) | KL vs R1 (menor es mejor) |
|---|---|---|---|---|
| Qwen/Qwen3-4B (Base) | 721 (60,1%) | 1.284 (55,6%) | No disponible | No disponible |
| Qwen/Qwen3-14B (Base) | 768 (64,0%) | No disponible | No disponible | No disponible |
| R2-STD-L075 (SFT estandar) | 740 (61,7%) | 1.435 (62,1%) | 15,57 | 0,2576 |
| Axyndra-4B-R1-Catalyzed | 885 (73,8%) | 1.448 (62,7%) | 18,62 | 0,0000 |
| Axyndra-4B-R1 | 908 (75,7%) | 1.454 (62,9%) | No disponible | No disponible |
| R2-Cat-L075 | 899 (74,9%) | 1.472 (63,7%) | 18,57 | 0,1106 |
| Axyndra-4B-R2-CatRLVR | 902 (75,2%) | 1.478 (64,0%) | 18,54 | No disponible |

Nota: los valores del resumen del autor para esta variante concreta (R2-Cat-L050) indican 1.497/2.311 (64,8%) en Tier 1, 896/1.200 (74,7%) en Math, mean_kl = 0,0226 y WT2 16K = 18,49, cifras que no coinciden con la tabla de la propia model card y deben tratarse con cautela.

## Requisitos de hardware

- VRAM estimada (inferencia): no disponible de forma explicita en la informacion proporcionada. Como referencia orientativa por tamano (4B en bf16, ~8 GB de pesos en el repo de 8,1 GB), se requiere aproximadamente 8-10 GB en bf16 y menos de 5 GB en cuantizaciones de 4 bits, aunque el autor no publica estimaciones.
- GPU recomendadas por el autor: RTX 4090 y RTX 3090, empleadas en el propio entrenamiento y alineadas con la etiqueta consumer-hardware.
- Compatibilidad con GPU de consumo: si, segun el autor, en tarjetas con 24 GB de VRAM (RTX 3090, RTX 4090) y previsiblemente en otras de 12-16 GB segun cuantizacion, aunque no se detalla.
- Opciones de despliegue: transformers (libreria declarada) y text-generation-inference (etiqueta endpoints_compatible). No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Math n=1200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra-4B-R2-Cat-L050 | 4,02B | Hasta 8192 en evaluacion | 896/1200 (74,7%) declarado | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B (base) | ~4B | No disponible en la informacion | 721/1200 (60,1%) | Apache 2.0 | Hugging Face |
| Axyndra-4B-R1 | ~4B | No disponible | 908/1200 (75,7%) | No disponible en la informacion | Hugging Face (familia Axyndra) |
| Axyndra-4B-R2-CatRLVR | ~4B | No disponible | 902/1200 (75,2%) | No disponible en la informacion | Hugging Face (familia Axyndra) |

## Limitaciones y advertencias

- Solo ingles: la model card declara unicamente el idioma "en"; no se garantiza calidad en castellano ni en otros idiomas.
- Resultados no verificados: los benchmarks provienen del propio autor y el campo "verified" es false en todos los resultados del model-index.
- Inconsistencias internas: las cifras del resumen (64,8% Tier 1, mean_kl 0,0226) no coinciden con las de la tabla de la model card (64,4% y 0,0517), lo que exige validacion independiente.
- Contexto efectivo limitado: las evaluaciones se realizan con presupuesto de 4096 tokens en tareas generales; no hay evidencia publicada de comportamiento con ventanas mas largas.
- Riesgo de alucinacion: no se documentan tasas de alucinacion ni pruebas de robustez en dominios factuales; como modelo de 4B el riesgo es relevante en produccion.
- Sesgos: no se describe analisis de sesgos ni datos de mitigacion; el dataset de entrenamiento proviene de fuentes matematicas y de codigo, lo que puede sesgar el estilo de respuesta hacia formatos de solucion extensos.
- Licencia Apache 2.0: permite uso comercial con atribucion, aunque no se aclaran obligaciones adicionales derivadas de Qwen3-4B.
- Cero traccion publica: 0 descargas y 0 likes en el momento de la consulta; el ecosistema no ha validado el modelo, lo que desaconseja su uso directo en produccion sin pruebas propias.
- Dependencia de etiquetas think: los resultados se miden en modo estricto post-etiquetas think; integrar el modelo con parsers que no las gestionen puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R2-Cat-L050
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper citado: arXiv:2612.34081 (Continual Catalyzed Finetuning)
- Datasets: https://huggingface.co/datasets/nvidia/OpenMathReasoning, https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts, https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Datasets de evaluacion: https://huggingface.co/datasets/HuggingFaceH4/MATH-500, https://huggingface.co/datasets/Maxwell-Jia/AIME_2024, https://huggingface.co/datasets/MathArena/aime_2025, https://huggingface.co/datasets/zwhe99/amc23, https://huggingface.co/datasets/evalplus/mbppplus, https://huggingface.co/datasets/google/IFEval, https://huggingface.co/datasets/Salesforce/wikitext
