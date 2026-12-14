# fl4cko11/qwen2.5-0.5b-rlvr-ifeval-grpo-seed42

## Resumen

`fl4cko11/qwen2.5-0.5b-rlvr-ifeval-grpo-seed42` es un ajuste fino del modelo base Qwen2.5-0.5B mediante GRPO (Group Relative Policy Optimization) sobre el dataset `allenai/RLVR-IFeval`, orientado a mejorar el seguimiento de instrucciones verificables. Lo desarrolla el usuario fl4cko11 como experimento piloto de una sola semilla, entrenado directamente desde el modelo base sin inicialización mediante SFT, con 400 actualizaciones de optimizador en dos GPU T4 de Kaggle.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 630.167.424 parámetros, licencia Apache 2.0 y soporte exclusivo para inglés. Su relevancia radica en que documenta de forma reproducible un pipeline completo de RLVR (Reinforcement Learning with Verifiable Rewards) con verl y vLLM, incluyendo evaluaciones oficiales de IFEval y artefactos de reproducibilidad.

Los resultados oficiales de IFEval muestran una mejora sustancial respecto al modelo base (strict_prompt_accuracy del 14,97% al 30,13%), aunque por debajo de un comparador SFT entrenado con otro dataset y presupuesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 630.167.424 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos en safetensors; FP16 en inferencia segun la model card) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 del checkpoint base Qwen/Qwen2.5-0.5B, un transformer decoder-only de 630 millones de parámetros. El ajuste se realizó con GRPO en modalidad de parámetros completos, partiendo directamente del modelo base sin fase previa de SFT, usando verl 0.6.1, vLLM 0.11.0 y PyTorch 2.8.0 sobre dos GPU T4 de Kaggle.

El entrenamiento empleó semilla 42, 12.000 ejemplos de entrenamiento y 256 de validación, con batch de 8 prompts, tamaño de grupo 4, límite de respuesta de 1.024 tokens y 400 actualizaciones de optimizador (3.200 presentaciones de prompt y 12.800 respuestas muestreadas). Se usó AdamW con LR 1e-6, clip de GRPO 0.2, coeficiente KL de referencia 0.01 y recompensa binaria del verificador de restricciones de AllenAI. Los pasos 1-20 se ejecutaron en FP32 y los pasos 21-400 en FP16 con pesos maestros y optimizador en FP32. El horizonte del scheduler se mantuvo en 500 aunque el presupuesto real se redujo a 400.

La innovación principal es metodológica: un pipeline de RLVR reproducible con evaluación IFEval oficial, filtrado de solapamientos léxicos exactos y cercanos entre train y test, y trazabilidad completa de artefactos (manifiestos, logs, splits congelados y checkpoint de reanudación en `resume/global_step_400/`).

## Capacidades

- Generación de texto en inglés con plantilla de chat ChatML.
- Seguimiento de instrucciones con restricciones verificables (formato, longitud, palabras clave, estructura), objetivo del entrenamiento.
- Razonamiento de un solo turno orientado a tareas de instrucción.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Evaluación de investigación en RLVR: el modelo sirve como referencia reproducible para estudiar el efecto de GRPO sin SFT previo sobre el seguimiento de instrucciones, gracias a la inclusión de manifiestos, logs y splits congelados.
- Generación de texto con formato estricto: útil en prototipos que requieren respuestas con restricciones de longitud, listas numeradas o palabras clave obligatorias, donde el ajuste con IFEval mejora el cumplimiento formal.
- Baseline en experimentos de alineación: al partir del modelo base sin SFT, permite aislar el efecto de la recompensa verificable frente a pipelines con SFT intermedio.
- Docencia y formación técnica: el repositorio incluye notebook de Kaggle, configuración exacta y comparador SFT, lo que facilita reproducir el pipeline en entornos con dos GPU T4.
- Prototipado de bajo coste: con 630 millones de parámetros y licencia Apache 2.0, puede desplegarse en hardware modesto para pruebas de generación en inglés.
- Validación de pipelines de evaluación IFEval: los archivos en `evaluation/` con respuestas crudas y resultados por prompt permiten auditar el checker oficial de Google.

## Benchmarks y rendimiento

Evaluación oficial IFEval (541 prompts, vLLM 0.11.0, plantilla ChatML, FP16, generación greedy, máximo 2.048 tokens nuevos):

| Metrica | Base | SFT | GRPO |
|---|---:|---:|---:|
| strict_prompt_accuracy | 14,97% | 40,67% | 30,13% |
| strict_instruction_accuracy | 26,74% | 52,40% | 44,00% |
| loose_prompt_accuracy | 17,38% | 43,62% | 31,79% |
| loose_instruction_accuracy | 30,10% | 55,64% | 45,92% |

El comparador SFT usa otro dataset y otro presupuesto, por lo que la diferencia no aísla un efecto puramente algorítmico.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,3 GB de pesos más overhead de activaciones y KV cache; en cuantización de 4 bits bajaría a menos de 1 GB (cuantizaciones no publicadas en el repo).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (formato nativo safetensors), vLLM (usado en la evaluación), text-generation-inference (tag `text-generation-inference` en el repo). No se documenta GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | IFEval strict prompt | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fl4cko11/qwen2.5-0.5b-rlvr-ifeval-grpo-seed42 | 630 M | no disponible | 30,13% | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 630 M | no disponible | 14,97% | Apache 2.0 | Hugging Face |
| fl4cko11/qwen2.5-0.5b-tulu-if-sft-seed42 | 630 M | no disponible | 40,67% | no disponible | Hugging Face |

## Limitaciones y advertencias

- Piloto de una sola semilla: no hay evidencia de robustez estadística ni de varianza entre semillas.
- La recompensa verifica restricciones formales y no garantiza corrección factual; el riesgo de alucinación persiste.
- Se filtraron solapamientos léxicos exactos y cercanos entre train y test, pero no puede descartarse solapamiento semántico.
- El comparador SFT emplea otro dataset y presupuesto, por lo que la comparación no aísla el efecto del algoritmo.
- Idioma limitado al inglés; no hay evaluación multilingüe.
- No se documenta longitud de contexto efectiva ni comportamiento en contextos largos.
- Las métricas IFEval se obtuvieron con generación greedy y truncado a 2.048 tokens; los registros de truncado están en el repo, pero pueden afectar la comparabilidad con otras evaluaciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento imponen sus propias condiciones que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/fl4cko11/qwen2.5-0.5b-rlvr-ifeval-grpo-seed42
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Comparador SFT: https://huggingface.co/fl4cko11/qwen2.5-0.5b-tulu-if-sft-seed42
- Notebook de origen: https://www.kaggle.com/code/vladislavkhomiakov/rl-qwen
- Dataset: https://huggingface.co/datasets/allenai/RLVR-IFeval
