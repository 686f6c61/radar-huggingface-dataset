# anantk/llada_moe_sudoku_adapter_capr

## Resumen

LLaDA-MoE Sudoku Adapter CAPR es un adaptador LoRA especializado en la resolución de sudokus de 4x4, construido sobre el modelo de difusión de lenguaje inclusionAI/LLaDA-MoE-7B-A1B-Instruct. Lo publica el usuario anantk como artefacto de investigación asociado al artículo *Read the Trace, Steer the Path: Trajectory-Aware Reinforcement Learning for Diffusion Language Models*, que introduce el método CAPR (Cached-Amortized Path Refinement). No es un modelo autónomo: requiere cargar el modelo base por separado y aplicar el adaptador mediante PEFT.

El interés de este checkpoint es metodológico más que de producto: demuestra cómo el ajuste fino con refuerzo guiado por trayectoria puede mejorar el razonamiento en modelos de difusión de lenguaje, un paradigma alternativo a la generación autorregresiva. El adaptador tiene rango 128 y alpha 64, se distribuye en BF16 y ocupa 2,5 GB en el repositorio, incluyendo el estado auxiliar del crítico de CAPR.

Se trata de una publicación de investigación con cero descargas y cero likes en el momento de la consulta, orientada a reproducir resultados del artículo y no a un uso generalista en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE de difusión (modelo base LLaDA-MoE-7B-A1B-Instruct) |
| Parámetros totales | No disponible (el adaptador LoRA no declara recuento; el modelo base es de 7B) |
| Parámetros activos | No disponible (el modelo base es MoE con 1B activos según su nombre A1B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos del adaptador en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT (adaptador); modelo base con Apache-2.0 para LLaDA-MoE |
| Formato de pesos | Safetensors (PEFT LoRA) + `td_value_head.pt` y `capr_state.json` auxiliares |
| Rango / alpha LoRA | 128 / 64 |
| Tarea | Sudoku 4x4 |
| Tipo de tensor | BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre LLaDA-MoE-7B-A1B-Instruct, un modelo de lenguaje de difusión con arquitectura Mixture-of-Experts (7B totales, aproximadamente 1B activos). A diferencia de los transformers autorregresivos, LLaDA genera mediante un proceso de denoising iterativo por bloques, con una programación de decodificación que en el artículo usa longitud de bloque 32 y número de pasos de denoising igual a la mitad de la longitud de generación.

El entrenamiento emplea CAPR (Cached-Amortized Path Refinement), un método de aprendizaje por refuerzo guiado por trayectoria descrito en el artículo *Read the Trace, Steer the Path*. El adaptador se entrena exclusivamente para la tarea de sudoku 4x4 y no es un checkpoint multitarea. El repositorio incluye estado auxiliar (`capr_state.json`, `td_value_head.pt`) para flujos de investigación compatibles, pero excluye deliberadamente particiones del optimizador, estado de scheduler/RNG, argumentos de entrenamiento serializados y logs; es una release de inferencia, no un bundle exacto de reanudación de entrenamiento.

## Capacidades

- Resolución de sudokus de 4x4 mediante decodificación por difusión con el modelo base LLaDA-MoE.
- Razonamiento especializado en una única tarea; no cubre otras tareas de razonamiento general.
- Evaluación determinista zero-shot con decodificación de trayectoria única, temperatura 0.
- Soporte de un evaluador opcional multi-rollout/búsqueda de CAPR con protocolo de inferencia distinto.
- No se declaran capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.
- No se declara modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Reproducción de resultados del artículo: cargar el adaptador sobre LLaDA-MoE y ejecutar el evaluador del repositorio de código para verificar el pass@1 reportado en sudoku 4x4.
- Investigación en modelos de difusión de lenguaje: usar el checkpoint como referencia para comparar decodificación por difusión frente a generación autorregresiva en tareas de razonamiento estructurado.
- Estudio de métodos de RL para difusión: analizar el efecto de CAPR sobre la política LoRA y el crítico auxiliar en un dominio controlado y verificable.
- Benchmarking de protocolos de decodificación: medir cómo varía el rendimiento entre 256 y 512 tokens generados con la misma política.
- Docencia y experimentación: ejemplo acotado de ajuste fino PEFT sobre un MoE de difusión con presupuesto de cómputo moderado.
- Validación de pipelines de evaluación: servir como caso de prueba para integrar modelos de difusión en frameworks de evaluación existentes.

## Benchmarks y rendimiento

Resultados reportados en el artículo para este checkpoint, con decodificación de trayectoria única, temperatura 0, longitud de bloque 32 y pasos de denoising iguales a la mitad de la longitud de generación:

| Protocolo | 256 tokens generados | 512 tokens generados |
|---|---:|---:|
| Pass@1 determinista zero-shot (%) | 84,8 | 81,0 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 7B parámetros en BF16, lo que requiere del orden de 14-16 GB solo para pesos, más overhead de activaciones y del proceso de difusión.
- GPU recomendadas: no especificadas en la información disponible; por tamaño del base, cabría esperar A100/H100 para BF16 sin cuantizar.
- GPU de consumo: no confirmado; el adaptador en BF16 más el base de 7B probablemente excede los 16 GB de una RTX 4090 en BF16, aunque no se aporta medición.
- Opciones de despliegue: PEFT + Transformers con `trust_remote_code=True`; el autor advierte que `model.generate()` autorregresivo no es el protocolo de decodificación por difusión y remite al repositorio de código para el entorno Linux/CUDA fijado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-MoE Sudoku Adapter CAPR (este) | LoRA sobre base 7B MoE | No disponible | Sudoku 4x4 | MIT (adaptador) | Hugging Face |
| LLaDA-MoE-7B-A1B-Instruct (base) | 7B totales, ~1B activos | No disponible | Generación general | Apache-2.0 | Hugging Face |
| LLaDA denso | No disponible | No disponible | Generación general | MIT | Hugging Face |

No se dispone de comparativas cuantitativas con otros adaptadores de sudoku o con modelos autorregresivos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación especializado en sudoku 4x4; no es un checkpoint multitarea ni de propósito general.
- No es un modelo autónomo: requiere cargar el base `inclusionAI/LLaDA-MoE-7B-A1B-Instruct` por separado.
- El autor advierte que estos modelos pueden producir razonamiento incorrecto y no deben usarse como autoridad no supervisada en entornos de alto riesgo.
- Los resultados dependen de prompts, parser, partición del dataset, programación de decodificación y presupuesto de tokens.
- Solo se declara soporte de inglés.
- El estado auxiliar (`td_value_head.pt`) contiene tensores PyTorch que solo deben cargarse desde fuentes confiables con un loader weights-only.
- El estado auxiliar conserva centinelas no finitos de JSON de Python (por ejemplo, `best_reward` a `-Infinity`); no son mediciones de rendimiento.
- El repositorio no incluye particiones del optimizador, estado de scheduler/RNG, logs ni el snapshot grande de anclaje de competencia; no debe tratarse como reanudación exacta de entrenamiento.
- `trust_remote_code=True` ejecuta código del repositorio del modelo base; conviene revisarlo y fijar una revisión auditada.
- La licencia MIT cubre solo el adaptador; los pesos base mantienen sus términos upstream (MIT para LLaDA denso, Apache-2.0 para LLaDA-MoE).
- Cero descargas y cero likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/anantk/llada_moe_sudoku_adapter_capr
- Modelo base: https://huggingface.co/inclusionAI/LLaDA-MoE-7B-A1B-Instruct
- Repositorio de código y evaluación: https://github.com/infusion-zero-edit/CAPR
- Colección de checkpoints CAPR: https://huggingface.co/collections/anantk/capr-checkpoints-6a1da89dcff89db09a7400ab
