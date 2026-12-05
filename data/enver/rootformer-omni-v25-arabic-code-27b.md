# enver/rootformer-omni-v25-arabic-code-27b

## Resumen

Rootformer-Omni v25.3 es un modelo de lenguaje bilingüe (árabe e inglés) de 27 000 millones de parámetros desarrollado por el usuario enver, publicado en Hugging Face bajo licencia Apache 2.0. Se construye mediante una fusión ortogonal por LoRA de tres componentes: el modelo base oficial Qwen/Qwen3.8-27B en BF16 sin pérdida, un LoRA de traducción árabe clásico y árabe estándar moderno a inglés (etapa 17.12), y un LoRA de código sobre repositorios reales más el benchmark KhalilSWE (etapa 25.2). El resultado es un modelo único que cubre simultáneamente traducción árabe-inglés, generación de código y razonamiento agéntico sobre repositorios.

La relevancia del modelo radica en su enfoque de fusión: el autor mide la geometría de las 168 matrices LoRA implicadas y demuestra una ortogonalidad casi perfecta (coseno medio de 0,00152 entre las direcciones de actualización de árabe y código), lo que permite combinar ambas capacidades sin interferencia destructiva. Además, al partir de un base BF16 sin ruido de dequantización de 4 bits, el autor reporta mejoras en FLORES-200, NTREX-128 y varias métricas de código respecto a sus predecesores.

El modelo se distribuye en safetensors con pesos BF16 (55,6 GB de repositorio) y está etiquetado para transformers y vLLM. Su pipeline es text-generation, aunque las etiquetas incluyen image-text-to-text, lo que sugiere capacidades multimodales heredadas del base que no se detallan en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B; etiqueta qwen3_5) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M disponible para el modelo de código hermano (Stage 25.2), no confirmado para este repo |
| Idiomas soportados | ar, en, code |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27 000 millones de parámetros. Sobre él se aplican dos LoRA en BF16: una de traducción árabe-inglés (etapa 17.12, rank 48 sobre las capas L0..63, con cobertura de árabe clásico y estándar moderno) y otra de código (etapa 25.2, rank 32 sobre L48..63, entrenada con repositorios reales y el benchmark KhalilSWE). La fusión se realiza con pesos w_arabic = 0.35 y w_code = 1.00, calibrados según la norma de Frobenius de cada adaptador (1,809 frente a 0,109) para evitar sobreajuste en el base BF16 sin ruido.

La innovación técnica central es la fusión ortogonal medida: el autor calcula el coseno entre las actualizaciones de peso de ambos LoRA en las 168 matrices (96 solo de árabe, 40 solo de código, 32 solapadas) y obtiene un valor medio de 0,00152 (máximo 0,00987), lo que indica subespacios casi perpendiculares. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO en las etapas de ajuste.

## Capacidades

- Traducción árabe-inglés, incluyendo árabe clásico y árabe estándar moderno, con resultados reportados en FLORES-200 y NTREX-128.
- Generación de código en múltiples lenguajes y resolución de tareas de ingeniería de software sobre repositorios reales (Django, SymPy).
- Razonamiento agéntico multi-paso mediante el agente KhalilSWE v3.6, con parches no vacíos y precisión de parche del 100 % en las tareas resueltas del conjunto SWE-HO6.
- Razonamiento en modo thinking (etiquetas think) evaluado en MBPP+ y HumanEval+.
- Capacidad de código sobre enunciados en árabe clásico (benchmark Turāth-40).
- Soporte bilingüe árabe-inglés y generación de código como idioma adicional.
- Etiquetado como image-text-to-text, lo que sugiere posible soporte multimodal heredado del base, aunque no se detalla en la información disponible.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.

## Casos de uso

- Traducción profesional árabe-inglés de documentación técnica y textos clásicos: el modelo alcanza 40,42 BLEU y 64,52 chrF++ en FLORES-200, adecuado para pipelines de localización que requieran manejar registro clásico y moderno.
- Atención al cliente bilingüe en mercados árabes: puede gestionar conversaciones multi-turno en árabe e inglés, aunque la longitud de contexto no está confirmada y debe validarse antes de producción.
- Agente de resolución de incidencias sobre repositorios: integrado con KhalilSWE v3.6, genera parches sobre codebases reales (Django, SymPy) con precisión de parche del 100 % en las tareas resueltas, útil para automatizar triaje de bugs.
- Generación de código en pipelines de CI/CD: con 92,7 % en HumanEval+ y 75,77 % en Dev-615, puede emplearse para sugerencias de parche y tests automáticos, validando siempre la salida.
- Digitalización y traducción de patrimonio textual árabe: la componente de árabe clásico (etapa 17.12) permite traducir textos de Turāth con calidad medida (29/40 en Turāth-40).
- Asistente de programación para desarrolladores arabófonos: al combinar comprensión de enunciados en árabe clásico y generación de código, cubre el flujo de especificar en árabe y obtener implementación en Python u otros lenguajes.
- Evaluación comparativa de modelos bilingües en investigación: su tabla de fusión transparente y sus métricas reproducibles lo hacen útil como referencia en estudios de merging de LoRA.

## Benchmarks y rendimiento

| Benchmark | Qwen3.8-27B base | Stage 25.2 (solo código) | Rootformer-Omni v25.3 |
|---|---|---|---|
| FLORES-200 BLEU / chrF++ | no disponible | 38,56 / 62,85 | 40,42 / 64,52 |
| NTREX-128 BLEU / chrF++ | no disponible | no disponible | 34,09 / 60,34 |
| Dev-615 Pure Fast | 460/615 (74,80 %) | 469/615 (76,26 %) | 466/615 (75,77 %) |
| Turāth-40 (árabe clásico) | 30/40 (75,0 %) | 26/40 (65,0 %) | 29/40 (72,5 %) |
| MBPP+ Thinking (378) | 307/378 (81,2 %) | 297/378 (78,6 %) | 303/378 (80,2 %) |
| BCB Dev-615 slice (33) | 5/33 (15,2 %) | 10/33 (30,3 %) | 12/33 (36,4 %) |
| HumanEval+ (164) | 150/164 (91,5 %) | 154/164 (93,9 %) | 152/164 (92,7 %) |
| BigCodeBench-Hard 45 | 16/45 (35,56 %) | 17/45 (37,78 %) | 14/45 (31,11 %) |
| SWE-HO6 (6 tareas, KhalilSWE v3.6) | 4/6 (66,7 %) | 2/6 (33,3 %) | 3/6 (50,0 %) |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; configuraciones multi-GPU para servir en producción.
- En GPU de consumo: no cabe en BF16 en una RTX 4090 (24 GB). Requeriría cuantización a 4 bits (no publicada para este repo) para intentar encajar en 24 GB, con pérdida de calidad respecto al BF16 nativo.
- Opciones de despliegue: transformers (librería declarada) y vLLM (etiqueta endpoints_compatible); llama.cpp y Ollama no están confirmados para este repo concreto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Rootformer-Omni v25.3 | 27,8 B | no disponible | Apache 2.0 | Árabe + código, fusión LoRA |
| Qwen3.8-27B (base) | 27 B aprox. | no disponible | no disponible | Modelo generalista |
| Qwen4-35B-A3B | 35 B (MoE, 3 B activos) | no disponible | no disponible | Generalista con modo agéntico |
| Rootformer-Code v25 (Stage 25.2) | 27,8 B | no disponible | Apache 2.0 | Solo código |

En SWE-HO6, el modelo base Qwen3.8-27B con KhalilSWE resuelve 4/6 frente a 3/6 de este modelo, mientras que Qwen4-35B-A3B con KhalilSWE alcanza 5/6. En traducción, Rootformer-Omni supera a su predecesor v17.12 en FLORES-200 y NTREX-128. No se dispone de comparativas con otros modelos bilingües árabe-inglés en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación independiente de los resultados reportados por el autor.
- Los benchmarks son autoinformados y algunos conjuntos son de tamaño reducido (SWE-HO6 con 6 tareas, BCB slice con 33 tareas), lo que limita la significación estadística.
- En SWE-HO6 rinde por debajo del base Qwen3.8-27B con el mismo agente (3/6 frente a 4/6), lo que sugiere que la fusión no mejora todas las capacidades agénticas.
- Riesgo de alucinación inherente a modelos de 27 B sin datos específicos de mitigación en la información disponible.
- La longitud de contexto no está documentada; debe verificarse antes de usarlo en tareas de contexto largo.
- El soporte de tool calling y function calling no está confirmado explícitamente.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B puede tener condiciones propias que deben revisarse.
- La información sobre sesgos lingüísticos o culturales no está disponible.

## Enlaces

- Hugging Face: https://huggingface.co/enver/rootformer-omni-v25-arabic-code-27b
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- LoRA de código (Stage 25.2): https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b
- GGUF Q4_K_M del modelo de código: https://huggingface.co/enver/rootformer-code-v25-khalilswe-27b-GGUF
- Traductor de árabe clásico (v17.12): https://huggingface.co/enver/rootformer-v17.12-muhaqqiq-musaddiq
- Repositorio GitHub del agente KhalilSWE: https://github.com/ihyatafsir/rootformer-code-v25
- Demo interactiva: https://huggingface.co/spaces/enver/rootformer-code-v25-showcase
