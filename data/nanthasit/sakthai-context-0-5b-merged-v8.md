# Nanthasit/sakthai-context-0.5b-merged-v8

## Resumen

SakThai Context 0.5B — Merged v8 es un modelo de generacion de texto de 0,5 mil millones de parametros especializado en tool calling y function calling, desarrollado por Nanthasit (House of Sak). Se construye como un merge de pesos completos de Qwen/Qwen2.5-0.5B-Instruct con el adaptador LoRA Nanthasit/sakthai-context-0.5b-tools-sft-v8 (rango 16, entrenado 2 epocas con datos de llamadas simples y paralelas). El resultado es un modelo denso de arquitectura Qwen2 con licencia Apache 2.0, orientado a entornos con recursos muy limitados.

Su relevancia radica en que ofrece capacidades de agente y llamada a herramientas en un tamano que cabe en aproximadamente 1 GB de memoria, lo que permite desplegarlo en GPUs de consumo, portatiles o incluso entornos edge. El autor publica puntuaciones comparativas dentro de una familia propia de modelos (0.5B, 1.5B y 3B) evaluadas con BFCL v3 non-live AST y un benchmark interno denominado sakthai-bench-v2.

El modelo esta pensado para ingles (unico idioma declarado) y para escenarios donde la seleccion de herramienta y la generacion de argumentos estructurados importan mas que el razonamiento generalista o la generacion creativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen2 (base Qwen2.5-0.5B-Instruct) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor menciona que "runs in about 1 GB") |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen2, derivado directamente de Qwen/Qwen2.5-0.5B-Instruct. No se introducen cambios arquitectonicos propios: el autor realiza un merge de pesos completos entre el modelo base y un adaptador LoRA (rango 16, 2 epocas) entrenado sobre datos de tool calling con llamadas simples y paralelas. El resultado es un checkpoint estandar compatible con transformers y text-generation-inference.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor etiqueta el modelo con terminos como "zero-leak" y "merged", lo que sugiere un enfasis en evitar fugas de datos de evaluacion y en distribuir pesos completos en lugar de adaptadores. Las puntuaciones publicadas corresponden al adaptador del que se hizo el merge (v8), y el autor indica que los modelos merged comparten la puntuacion del adaptador de origen.

## Capacidades

- Generacion de texto en ingles con estilo conversacional.
- Tool calling y function calling: seleccion de herramientas y generacion de argumentos estructurados, incluyendo llamadas paralelas.
- Uso como agente en flujos de un solo paso o multi-paso sencillos.
- Deteccion de irrelevancia: el autor reporta evaluacion especifica de irrelevance dentro de BFCL v3.
- Razonamiento basico y respuesta a instrucciones heredados de Qwen2.5-0.5B-Instruct.
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Enrutamiento de herramientas en asistentes ligeros: el modelo puede decidir que funcion invocar y con que argumentos en un chat de soporte, ejecutandose en menos de 1 GB de memoria en una GPU de consumo o incluso en CPU.
- Agentes edge en dispositivos con recursos limitados: integrado en aplicaciones de escritorio o moviles que necesitan llamar a APIs locales (calendario, ficheros, sistema) sin depender de la nube.
- Pipelines de automatizacion con llamadas paralelas: el entrenamiento incluye llamadas paralelas, por lo que puede emitir varias invocaciones simultaneas en tareas de orquestacion sencilla.
- Filtrado de irrelevancia en sistemas de tool calling: el modelo fue evaluado en deteccion de consultas que no requieren herramienta, util para evitar invocaciones innecesarias en produccion.
- Prototipado rapido de agentes: al ser un checkpoint completo compatible con transformers y TGI, sirve para validar disenos de prompts y esquemas de herramientas antes de escalar a modelos mayores de la misma familia (1.5B o 3B).
- Clasificacion y extraccion estructurada en ingles: generacion de JSON con campos definidos por esquema, aprovechando el ajuste en function calling para tareas de extraccion de entidades o parametros.
- Evaluacion comparativa de familias de modelos: util como linea base de 0.5B frente a los modelos 1.5B y 3B del mismo autor en experimentos de escalado.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| BFCL v3 non-live AST (n=1240) | ast_macro 47,56 %; overall_ast 50,73 %; sel_macro 77,69 %; overall_sel 75,24 % |
| sakthai-bench-v2 (500) | seleccion 84,4 %; strict 32,0 %; partial 42,7 %; held-out 78,0 %; 0 degen |
| Tiempo de evaluacion BFCL v3 | 287,2 s en Kaggle T4 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en el formato distribuido (el autor indica "runs in about 1 GB"); en fp16 los 494 M de parametros ocupan cerca de 1 GB de pesos, mas overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en Kaggle T4. Funciona en GPUs de consumo como GTX 1650, RTX 3050, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU moderna; tambien es viable en CPU.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles; el autor no publica versiones GGUF para este modelo concreto (si las hay para otros modelos de la familia).
- Latencia y throughput estimados: no disponibles; la unica referencia temporal es la evaluacion completa de BFCL v3 en 287,2 s sobre una T4.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | BFCL v3 AST | bench-v2 sel | Licencia |
|---|---|---|---|---|---|
| sakthai-context-0.5b-merged-v8 (este) | 0.5B | Pesos completos | 47,6 % | 84,4 % | apache-2.0 |
| sakthai-context-0.5b-merged-v4 | 0.5B | Pesos completos | 48,1 % | 83,2 % | apache-2.0 |
| sakthai-context-1.5b-tools-sft-v7 | 1.5B | Adaptador LoRA | 65,6 % | 90,6 % | no disponible |
| sakthai-context-3b-merged-v6 | 3B | Pesos completos | 77,3 % | 89,4 % | no disponible |
| Qwen/Qwen2.5-0.5B-Instruct (base) | 0.5B | Pesos completos | no disponible | no disponible | apache-2.0 |

La comparativa se limita a la familia SakThai y al modelo base, ya que la informacion proporcionada no incluye resultados de otros modelos de terceros en BFCL v3. Dentro de la familia, el salto de 0.5B a 1.5B y 3B mejora notablemente el AST (de 47,6 % a 65,6 % y 77,3 %), mientras que la seleccion de herramienta ya es alta en 0.5B (84,4 %).

## Limitaciones y advertencias

- Tamano muy reducido (0,5B): el razonamiento complejo, las cadenas largas de pasos y la generacion de argumentos estrictos son debiles; el propio autor reporta solo un 32,0 % en strict de sakthai-bench-v2.
- Solo ingles declarado: no hay soporte multilingue documentado.
- Riesgo de alucinacion en argumentos de herramientas y en contenido factual, agravado por el tamano del modelo.
- La longitud de contexto no esta documentada en la informacion disponible; conviene verificarla en la configuracion del checkpoint antes de usarlo en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Las puntuaciones publicadas provienen de evaluaciones del propio autor (BFCL v3 non-live AST y sakthai-bench-v2), sin verificacion independiente.
- El modelo esta etiquetado como "zero-leak", pero no se documenta la metodologia de evaluacion ni el conjunto de datos exacto.
- No se ofrecen pesos GGUF para este checkpoint, lo que limita el despliegue en llama.cpp u Ollama sin conversion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Adaptador de origen: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Modelo 3B flagship de la familia: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v6
- Modelo 1.5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Perfil del autor: https://huggingface.co/Nanthasit
