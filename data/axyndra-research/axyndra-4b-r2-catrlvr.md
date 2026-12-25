# Axyndra-Research/Axyndra-4B-R2-CatRLVR

## Resumen

Axyndra-4B-R2-CatRLVR es un modelo de razonamiento de 4.000 millones de parámetros desarrollado por Axyndra Research, obtenido mediante ajuste fino sobre Qwen/Qwen3-4B. Combina ajuste fino catalizado continuo (paper arXiv:2612.34081), RLVR con presupuesto de razonamiento adaptativo y verificación automática, y un model soup en el espacio de pesos (`0.5 × R2-Cat-L050 + 0.5 × R2-CatRLVR`). El resultado es un modelo orientado a matemáticas, código y seguimiento de instrucciones, pensado para ejecutarse en hardware de consumo.

Su relevancia radica en que el entrenamiento se realizó íntegramente en GPU de consumo (RTX 4090 y RTX 3090, con 0 USD de gasto en la nube) y en que el autor declara una retención muy alta del conocimiento del modelo base: perplejidad de 18,51 en WikiText-2 a 16.000 tokens y una divergencia KL media de 0,0517 frente a R1, cinco veces menor que la del SFT estándar emparejado. El repositorio ocupa 8,1 GB y los pesos están en safetensors, con licencia Apache 2.0 y soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; evaluaciones realizadas con presupuestos de pensamiento de 4.096 y 8.192 tokens y perplejidad medida a 16.384 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B (relación: finetune) y conserva su arquitectura transformer. Sobre esa base se aplica un pipeline en dos rondas: ajuste fino catalizado continuo (etiquetas `catalyzed-finetuning`, `model-soup`) y RLVR con GRPO/DAPO y presupuesto adaptativo de pensamiento (120 unidades adaptativas de presupuesto según la model card). El checkpoint final es un model soup lineal con pesos 0,5/0,5 entre R2-Cat-L050 y R2-CatRLVR, ambos descendientes de Axyndra-4B-R1-Catalyzed.

Los datos de entrenamiento declarados son nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y aimar00/OpenFrontier-10K. No se indica el número total de tokens ni la composición detallada del dataset, ni si hubo fases de RLHF o DPO adicionales. El punto técnico distintivo es la combinación de RLVR con verificación automática y un presupuesto de razonamiento adaptativo, junto con el model soup, que según el autor reduce el drift respecto al modelo de referencia (KL 0,0517 frente a 0,2576 del SFT estándar emparejado).

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, AMC, MATH-500).
- Generación de código con evaluación en HumanEval+ y MBPP+.
- Seguimiento de instrucciones (evaluado en IFEval).
- Modo de razonamiento con presupuesto de pensamiento configurable (4.096 y 8.192 tokens en las evaluaciones; también un modo conciso `think_2048`).
- Razonamiento de tipo frontera en GPQA Diamond y HMMT Feb 2025 (orientado a problemas de nivel científico y de competición).
- Conversacional (etiqueta `conversational`).
- Compatible con endpoints y text-generation-inference.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes multi-paso: no disponible en la información proporcionada.
- Capacidad multilingüe: limitada al inglés según los metadatos del Hub.
- Visión o audio: no disponible.

## Casos de uso

- Resolución de problemas matemáticos de nivel escolar y universitario: el modelo alcanza 85,2 % en MATH-500 con presupuesto de 8.192 tokens, por lo que es adecuado como corrector o generador de soluciones paso a paso en plataformas educativas autohospedadas.
- Preparación de problemas de competición (AMC/AIME): con 85,0 % en AMC 2023 y 46,7 % en AIME 2024, puede usarse como asistente de práctica que genere soluciones y razonamientos para estudiantes que se preparan para olimpiadas.
- Generación de código asistida en entornos sin conexión: con 74,87 % en MBPP+ y 70,73 % en HumanEval+, puede integrarse como autocompletado o generador de funciones en IDE locales o pipelines de revisión de código, al caber en GPU de consumo.
- Evaluación automática de razonamientos en investigación: el modo de pensamiento con presupuesto configurable (4.096/8.192 tokens) permite estudiar la relación entre longitud de razonamiento y precisión, útil para laboratorios que replican métodos tipo RLVR.
- Prototipado de asistentes conversacionales en inglés orientados a tareas técnicas: su IFEval de 75,05 % en prompt-strict indica que cumple instrucciones estructuradas, adecuado para asistentes de documentación técnica o soporte en inglés.
- Investigación educativa sobre razonamiento de frontera: al incluir resultados en GPQA Diamond (31,82 %) y HMMT 2025 (10,00 %), sirve como modelo de referencia de 4B para estudios sobre modelos pequeños frente a grandes.
- Despliegue en clústeres de GPU de consumo para pruebas de concepto: el autor entrenó en RTX 4090/3090, lo que sugiere que la inferencia es viable en estaciones de trabajo con una única GPU de gama alta.

## Benchmarks y rendimiento

Datos declarados por el autor (evaluación greedy, `temperature=0.0`, post-etiqueta think). La columna "verificado" es `false` en todos los casos.

| Benchmark | Presupuesto | Metrica | Resultado |
|---|---|---|---|
| MATH-500 | 8.192 tokens | Accuracy | 85,2 % |
| MATH-500 | 4.096 tokens | Accuracy | 81,6 % |
| AIME 2024 | 8.192 tokens | Accuracy | 46,7 % |
| AIME 2025 | 8.192 tokens | Accuracy | 26,7 % |
| AMC 2023 | 8.192 tokens | Accuracy | 85,0 % |
| MBPP+ | 4.096 tokens | Accuracy | 74,87 % |
| IFEval | 4.096 tokens | Prompt-strict accuracy | 75,05 % |
| WikiText-2 (16K tokens) | — | Perplejidad | 18,51 |

| Modelo | Math n=1.200 (4K+8K) | Tier 1 (/2.311) | WT2 16K (PPL) | KL vs R1 |
|---|---|---|---|---|
| Qwen/Qwen3-4B (base) | 721 (60,1 %) | 1.284 (55,6 %) | no disponible | — |
| Qwen/Qwen3-14B (base) | 768 (64,0 %) | no disponible | no disponible | — |
| R2-STD-L075 (SFT estándar) | 740 (61,7 %) | 1.435 (62,1 %) | 15,57 | 0,2576 |
| Axyndra-4B-R1-Catalyzed | 885 (73,8 %) | 1.448 (62,7 %) | 18,62 | 0,0000 |
| Axyndra-4B-R1 | 908 (75,7 %) | 1.454 (62,9 %) | no disponible | — |
| R2-Cat-L075 | 899 (74,9 %) | 1.472 (63,7 %) | 18,57 | 0,1106 |
| Axyndra-4B-R2-CatRLVR | 902 (75,2 %) | 1.478 (64,0 %) | 18,54 | 0,1099 |

El autor declara además un resultado agregado de confirmación de 933/1.200 (77,8 %) en el conjunto math de 4.096+8.192 tokens, y en el Tier 1: MMLU-Pro 1000 61,70 %, GPQA Diamond 31,82 %, HumanEval+ 70,73 %, HMMT Feb 2025 10,00 %, IFEval inst 82,01 %. Ninguno de estos valores está verificado por un tercero.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. Como referencia orientativa de los pesos, el repositorio ocupa 8,1 GB en safetensors; no se indican cuantizaciones soportadas.
- GPU recomendadas: no disponible. El autor menciona haber entrenado en RTX 4090 y RTX 3090, lo que indica compatibilidad de entrenamiento en GPU de consumo.
- ¿Cabe en GPU de consumo? Probablemente con cuantización según el tamaño de pesos, aunque no se proporcionan datos de cuantización ni requisitos de VRAM.
- Opciones de despliegue: text-generation-inference y endpoints compatibles (según metadatos); llama.cpp, Ollama, vLLM no están mencionados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Math n=1.200 | Tier 1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Axyndra-4B-R2-CatRLVR | 4,02 B | no disponible | 902 (75,2 %) | 1.478 (64,0 %) | Apache 2.0 | Hugging Face |
| Axyndra-4B-R1 | no disponible (4B) | no disponible | 908 (75,7 %) | 1.454 (62,9 %) | no disponible | Hugging Face |
| Qwen/Qwen3-4B (base) | ~4 B | no disponible | 721 (60,1 %) | 1.284 (55,6 %) | no disponible | Hugging Face |
| Qwen/Qwen3-14B (base) | ~14 B | no disponible | 768 (64,0 %) | no disponible | no disponible | Hugging Face |

Comparativa resumida: el modelo supera al Qwen3-4B base en 181 puntos en math (902 frente a 721) y en 194 puntos en Tier 1, y al Qwen3-14B base en 134 puntos en math pese a tener 3,5 veces menos parámetros. Frente a Axyndra-4B-R1 pierde 6 puntos en math, pero gana 24 puntos en Tier 1 y mantiene mejor retención en WikiText-2. No se han encontrado otros modelos de 4B con benchmarks directamente comparables en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no documentado explícitamente; en tareas de razonamiento abierto (GPQA, HMMT) los porcentajes son bajos (31,82 % y 10 %), por lo que conviene validar respuestas.
- Limitación de idioma: solo inglés; el uso en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y aviso de licencia; se recomienda revisar los términos de los datasets usados en el entrenamiento (OpenMathReasoning, Mixture-of-Thoughts, OpenFrontier-10K).
- Caveat para producción: todos los benchmarks son autoinformados y no verificados (`verified: false`), por lo que los valores deben tomarse como orientativos hasta una reproducción independiente.
- Los resultados dependen del presupuesto de pensamiento: en MATH-500 se pasa de 81,6 % con 4.096 tokens a 85,2 % con 8.192, así que fijar presupuestos insuficientes degrada la precisión.
- El modelo está vinculado al paper arXiv:2612.34081, que conviene revisar para entender el método de ajuste catalizado antes de usarlo en investigación.
- No se indican cuantizaciones ni requisitos de VRAM, lo que complica el dimensionamiento previo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R2-CatRLVR
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Paper referenciado (arXiv:2612.34081): https://arxiv.org/abs/2612.34081
- Dataset nvidia/OpenMathReasoning: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset open-r1/Mixture-of-Thoughts: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset aimar00/OpenFrontier-10K: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
- Otros enlaces (blog, repos, demos): no disponible
