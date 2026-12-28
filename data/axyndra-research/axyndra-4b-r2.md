# Axyndra-Research/Axyndra-4B-R2

## Resumen

Axyndra-4B-R2 es un modelo de razonamiento de 4.022 millones de parametros desarrollado por Axyndra Research, obtenido mediante un ajuste fino del modelo base Qwen3-4B de Qwen. Su objetivo es mejorar el razonamiento matematico, la generacion de codigo y el seguimiento de instrucciones en un formato de 4B parametros desplegable en hardware de consumo, sin coste de computo en la nube durante su entrenamiento.

La version R2 combina tres tecnicas: ajuste fino catalizado continuo (arXiv:2612.34081), aprendizaje por refuerzo con verificacion (RLVR) de presupuesto adaptativo y mezcla de pesos en el espacio lineal (model soup, 0.5 x R2-Cat-L050 + 0.5 x R2-CatRLVR, ambos derivados del mismo ancestro Axyndra-4B-R1-Catalyzed). El modelo declara un registro de 933/1.200 (77,8 %) en tareas matematicas con ventanas de 4.096 y 8.192 tokens, y se distribuye con licencia Apache 2.0 en safetensors para transformers.

Es relevante porque demuestra que un ajuste fino con RLVR y model souping sobre una base de 4B puede superar a variantes de 14B en pruebas de matematica de competicion, manteniendo un coste de despliegue bajo y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No declarada de forma explicita; evaluaciones realizadas con 4.096, 8.192 y 16.384 tokens |
| Tipos de cuantizacion | No disponible (el repositorio solo publica pesos safetensors en BF16; no se declaran GGUF ni AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 8,1 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Modelo base | Qwen/Qwen3-4B |
| Fecha de creacion | 2026-12-24 |
| Ultima actualizacion | 2026-12-27 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only de 4.022 millones de parametros, y aplica un proceso de ajuste fino en dos ramas que despues se combinan por souping lineal de pesos con pesos 0,5/0,5. La rama R2-Cat-L050 corresponde a un ajuste fino catalizado continuo (catalyzed finetuning), y la rama R2-CatRLVR incorpora RLVR (aprendizaje por refuerzo con recompensa verificable) con presupuesto de pensamiento adaptativo. Ambas ramas comparten el mismo ancestro Axyndra-4B-R1-Catalyzed, lo que permite la mezcla en el espacio de pesos.

El entrenamiento se realizo integramente en hardware de consumo (RTX 4090 y RTX 3090) con coste de nube declarado de 0,00 USD. Los datasets citados en la model card son nvidia/OpenMathReasoning, open-r1/Mixture-of-Thoughts y aimar00/OpenFrontier-10K. Las tecnicas de RLVR empleadas incluyen GRPO y DAPO, segun las etiquetas del repositorio. La model card cita una reduccion de deriva KL de 5,0x frente a SFT estandar, aunque no se detalla la metodologia de medida.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento matematico avanzado: aritmetica, algebra, geometria y problemas de competicion (MATH-500, AMC 2023, AIME 2024/2025, HMMT).
- Razonamiento cientifico de nivel graduado (GPQA Diamond).
- Generacion de codigo y resolucion de problemas de programacion (HumanEval+, MBPP+).
- Seguimiento de instrucciones con restricciones de formato (IFEval).
- Modo de pensamiento (thinking) con etiquetas think, con presupuesto de tokens adaptativo.
- Capacidad de razonamiento multi-paso mediante la fase de pensamiento antes de la respuesta final.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponibles en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; es un modelo solo de texto.
- Idiomas: solo ingles declarado.

## Casos de uso

- Tutoria de matematicas de competicion: el modelo resuelve problemas de tipo AMC/AIME con un 85,0 % en AMC 2023 y un 46,7 % en AIME 2024 a 8.192 tokens, por lo que es adecuado para generar explicaciones paso a paso de problemas olimpicos en un entorno educativo.
- Generacion de codigo en pipelines de desarrollo: con un 73,17 % en HumanEval+ y un 74,87 % en MBPP+ a resolucion greedy, puede usarse como asistente de autocompletado y correccion de funciones en repositorios en ingles, ejecutando evaluaciones en CI para validar los parches generados.
- Evaluacion de modelos de razonamiento en investigacion: el modelo sirve como linea base de 4B con resultados publicados en MATH-500, AIME y GPQA, util para comparar tecnicas de RLVR o de souping en experimentos academicos.
- Despliegue en hardware de consumo: al ser un modelo de 4.022 millones de parametros en BF16, se puede ejecutar en una RTX 4090 o 3090 con un coste de inferencia bajo, ideal para prototipos personales de agentes de razonamiento local.
- Analisis cientifico asistido: con un 42,93 % en GPQA Diamond a 8.192 tokens, puede apoyar la resolucion de preguntas de fisica, quimica y biologia de nivel graduado en entornos con baja latencia y sin envio de datos a la nube.
- Generacion de datos sinteticos de matematicas: el modelo puede producir soluciones verificables para aumentar datasets de entrenamiento de otros modelos, usando la fase de pensamiento para exponer cadenas de razonamiento antes de la respuesta final.
- Servicio de chat con contexto medio: evaluado a 16.384 tokens en WikiText-2 (perplejidad 18,51), es adecuado para conversaciones de documentacion y analisis de fragmentos de texto en ingles de hasta varios miles de tokens.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados externamente; resolucion greedy con etiquetas think estrictas):

| Dataset | Configuracion | Metrica | Valor |
|---|---|---|---|
| MATH-500 | 8.192 tokens | Accuracy | 85,2 % |
| MATH-500 | 4.096 tokens | Accuracy | 81,6 % |
| AMC 2023 | 8.192 tokens | Accuracy | 85,0 % |
| AIME 2024 | 8.192 tokens | Accuracy | 46,7 % |
| AIME 2025 | 8.192 tokens | Accuracy | 26,7 % |
| HMMT Feb 2025 | 8.192 tokens | Accuracy | 20,0 % |
| GPQA Diamond | 8.192 tokens | Accuracy | 42,93 % |
| GPQA Diamond | 4.096 tokens | Accuracy | 31,82 % |
| HumanEval+ | 8.192 tokens | Accuracy | 73,17 % |
| MBPP+ | 4.096 tokens | Accuracy | 74,87 % |
| IFEval | 4.096 tokens | Prompt-Strict | 75,05 % |
| MMLU-Pro 1000 | 4.096 tokens | Accuracy | 61,70 % |
| WikiText-2 | 16.384 tokens | Perplejidad | 18,51 |

Agregados declarados: 933/1.200 (77,8 %) en matematica de competicion a 4.096 y 8.192 tokens; 1.488/2.311 (64,4 %) en Tier 1 a 4.096 tokens; 494/770 (64,16 %) en Tier 1 de frontera a 8.192 tokens frente a 468/770 (60,78 %) de Qwen3-4B Base, con 1,61x de velocidad en reloj de pared y un 32,7 % menos de tokens de salida.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 8,0 GB solo para los pesos (4.022 millones de parametros a 2 bytes), mas memoria de activaciones y cache KV; se recomienda al menos 12-16 GB para ventanas de 8.192 tokens.
- GPU recomendadas: NVIDIA RTX 4090 (24 GB) y RTX 3090 (24 GB) son el objetivo declarado de entrenamiento y despliegue; A100 y H100 tambien son compatibles, aunque el modelo no los necesita.
- Hardware de consumo: cabe en una RTX 4090 o RTX 3090 en BF16 con ventanas largas; en GPUs con 8-10 GB exigiria cuantizacion, que no esta publicada en el repositorio.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference y endpoints compatibles (tags del Hub); vLLM se uso para las mediciones de la model card; llama.cpp, Ollama y TGI no estan declarados para este repositorio.
- Latencia y throughput: no se publican valores absolutos; solo se declara una mejora de 1,61x en tiempo de reloj de pared y un 32,7 % menos de tokens de salida frente a Qwen3-4B Base en la evaluacion Tier 1 de 8.192 tokens.

## Comparativa con modelos similares

Comparacion con modelos citados en la propia model card como referencias de rendimiento (numeros declarados por el autor, no replicados):

| Modelo | Parametros | Contexto declarado | Resultado matematico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Axyndra-4B-R2 | 4,022 B | hasta 16.384 en evaluacion; no declarado | 933/1.200 (77,8 %) | Apache 2.0 | Hugging Face |
| Qwen3-4B Base | 4,022 B | no disponible | 721/1.200 | Apache 2.0 | Hugging Face |
| Qwen3-14B Base | ~14 B | no disponible | 768/1.200 | Apache 2.0 | Hugging Face |
| Axyndra-4B-R1 | ~4 B | no disponible | 908/1.200 | no disponible | Hugging Face |
| R2-STD-L075 | 4 B (derivado de la misma familia) | no disponible | 740/1.200 | no disponible | Hugging Face |

Nota: la base Qwen3-4B compartida hace que la comparativa directa con Qwen3-4B sea la mas fiable; los resultados de 14B se refieren a configuraciones de la familia Qwen3 citadas por el autor.

## Limitaciones y advertencias

- Sesgo linguistico: solo se declara soporte de ingles; el rendimiento fuera de ese idioma no esta documentado.
- Alucinacion: el modelo prioriza el razonamiento matematico y de codigo; en tareas abiertas de conocimiento general (MMLU-Pro 61,70 %) el riesgo de respuestas incorrectas es apreciable, especialmente en dominios no matematicos.
- Limitaciones de contexto: el contexto maximo de la familia Qwen3-4B no se declara en el repositorio; las evaluaciones se limitan a 4.096, 8.192 y 16.384 tokens.
- Modo thinking obligatorio: los benchmarks se obtuvieron con etiquetas think estrictas y decodificacion greedy; desactivar el modo de pensamiento o cambiar parametros de muestreo puede degradar los resultados de forma no documentada.
- Resultados no verificados: todos los numeros provienen del model-index del autor y no han sido auditados por terceros; los field verified aparecen como false.
- Licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base Qwen3-4B impone sus propias condiciones de distribucion; conviene revisar la licencia de la base antes de redistribuir.
- Datos de entrenamiento: no se detalla el numero de tokens ni la proporcion de cada dataset; la composicion exacta es desconocida.
- Tool calling, function calling y soporte de agentes no estan documentados; no se deben asumir capacidades de ese tipo en produccion sin validacion previa.
- Los enlaces citados en las etiquetas (por ejemplo, arxiv:2612.34081 y el DOI de Zenodo) pertenecen a publicaciones del autor que no se han contrastado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Axyndra-Research/Axyndra-4B-R2
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Paper citable declarado: https://doi.org/10.5281/zenodo.25613747
- Referencia arXiv citada: arXiv:2612.34081 (Catalyzed Finetuning)
- Dataset: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset: https://huggingface.co/datasets/open-r1/Mixture-of-Thoughts
- Dataset: https://huggingface.co/datasets/aimar00/OpenFrontier-10K
