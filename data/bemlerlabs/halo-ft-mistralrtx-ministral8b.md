# bemlerlabs/halo-ft-mistralrtx-ministral8b

## Resumen

halo-ft-mistralrtx-ministral8b es un checkpoint (paso 500) del run c2v2 presentado al track `ft-mistral` de la White Circle Halo Competition, desarrollado por bemlerlabs. Se trata de un ajuste fino del modelo base `mistralai/Ministral-3-8B-Instruct-2512-BF16` (revision fb3313d) mediante GRPO offline con LoRA de rango 64 y alpha 128, aplicado sobre las proyecciones q/k/v/o del modelo de lenguaje. El entrenamiento se ejecuto en una unica GPU RTX 6000 PRO a traves de HF Jobs, con la imagen `halo:blackwell-1.3.0`, 500 pasos, 4.000 prompts con k=16 muestras por prompt y semilla 42.

El modelo resuelve una tarea muy concreta: reparacion de cableado (wire repair) en un entorno keyless, es decir, sin acceso a claves ni senales externas de evaluacion. Segun la model card, el ajuste eleva la tasa de exito en un test held-out de 1.000 casos del 0,046 del modelo base al 0,547 del modelo ajustado (un incremento de 50,1 puntos porcentuales, factor 11,89x), con solapamiento cero entre conjuntos. Un segundo run de reproduccion con la misma receta midio 12,33x, y el checkpoint subido corresponde al mejor del barrido sobre el conjunto de desarrollo.

Con 8.918.026.240 parametros (8,9B) y pesos en safetensors, el modelo hereda la arquitectura Mistral 3 del base y se distribuye bajo licencia Apache 2.0. Es relevante para quienes sigan la competicion o quieran reproducir el pipeline de GRPO offline sobre Ministral con recursos de una sola GPU profesional, aunque su especializacion en una tarea acotada limita su uso como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Mistral 3, base Ministral-3-8B-Instruct-2512) con adaptadores LoRA fusionados |
| Parametros totales | 8.918.026.240 (8,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 17,9 GB |
| Metodo de ajuste | GRPO offline, LoRA r64/a128 sobre q/k/v/o |
| Pasos de entrenamiento | 500 |
| Datos de entrenamiento | 4.000 prompts x k=16 (semilla 42) |
| Hardware de entrenamiento | 1x RTX 6000 PRO (imagen halo:blackwell-1.3.0, HF Jobs) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de la familia Mistral 3 con 8,9B parametros. Sobre esa base se aplica un ajuste fino con GRPO (Group Relative Policy Optimization) en modo offline, usando adaptadores LoRA de rango 64 y alpha 128 limitados a las proyecciones de atencion q/k/v/o del modelo de lenguaje. La tasa de aprendizaje es 2e-6, se ejecutan 500 pasos con 4.000 prompts y k=16 muestras por prompt, semilla 42. El entrenamiento se realizo en una unica RTX 6000 PRO mediante HF Jobs con la imagen `halo:blackwell-1.3.0`.

La innovacion tecnica principal no esta en la arquitectura, que es la del base sin modificaciones estructurales, sino en el pipeline de entrenamiento: GRPO offline sobre una tarea de reparacion de cableado en regimen keyless, con datos regenerables mediante el script `p1/ft/mistralrtx/task_gen.py` del repositorio de datos `bemlerlabs/halo-ft-mistralrtx-data`. El checkpoint subido es el mejor del barrido sobre el conjunto de desarrollo dentro del run de reproduccion. No se documentan tecnicas adicionales como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Ministral-3-8B-Instruct-2512.
- Reparacion de cableado (wire repair) en entornos keyless: tarea objetivo del ajuste, con tasa de exito reportada del 54,7% en test held-out.
- Razonamiento multi-paso orientado a la tarea de reparacion, entrenado mediante GRPO con recompensas por exito.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (el base lo soporta, pero no se documenta en esta ficha).
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponible en la informacion proporcionada.

## Casos de uso

- Reproduccion de la competicion White Circle Halo: el checkpoint permite verificar el resultado declarado (11,89x sobre el base) ejecutando el test held-out de 1.000 casos con la misma receta y semilla.
- Investigacion en GRPO offline: sirve como referencia practica de un pipeline completo (generacion de datos, entrenamiento LoRA r64/a128, evaluacion con multiples semillas) ejecutado en una sola GPU RTX 6000 PRO.
- Reparacion automatizada de cableado en entornos sin claves: el modelo esta especializado en resolver esta tarea sin senales externas, adecuado para escenarios donde no se dispone de acceso a sistemas de verificacion.
- Punto de partida para ajustes posteriores: al ser un modelo Apache 2.0 con pesos safetensors, puede servir de base para nuevos runs de GRPO sobre tareas relacionadas.
- Benchmarking de tecnicas de post-entrenamiento: util para comparar GRPO offline frente a otras tecnicas (DPO, RLHF) sobre Ministral en tareas de razonamiento estructurado.
- Estudio de la transferencia de capacidades: permite analizar cuanto del rendimiento del base se conserva tras un ajuste altamente especializado en una unica tarea.

## Benchmarks y rendimiento

| Metrica | Base | Ajustado | Mejora |
|---|---|---|---|
| Test held-out wire-repair (n=1.000, keyless greedy, 3 semillas) | 0,046 | 0,547 | +50,1 pp (11,89x) |
| Run de reproduccion (misma semilla y receta) | no disponible | no disponible | 12,33x |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los datos anteriores corresponden exclusivamente a la tarea objetivo de la competicion.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto corto.
- En cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, viable en GPUs consumer de 12-16 GB.
- En cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, viable en GPUs de 8 GB.
- GPU recomendadas: RTX 6000 PRO (usada en entrenamiento), A100, H100 para produccion; RTX 4090 (24 GB) para BF16 en contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090/3090 (24 GB) en BF16 con contexto limitado, y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (estos dos ultimos requieren conversion a GGUF, no incluida en el repo), transformers con safetensors.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Especializacion |
|---|---|---|---|---|
| halo-ft-mistralrtx-ministral8b | 8,9B | no disponible | Apache 2.0 | Wire repair (GRPO) |
| mistralai/Ministral-3-8B-Instruct-2512 | 8,9B | no disponible | Apache 2.0 (segun base) | Generalista, instruct |
| Mistral 7B Instruct | 7,2B | 32k (tipico) | Apache 2.0 | Generalista, instruct |

La comparativa con alternativas de la misma categoria se limita al modelo base y a Mistral 7B Instruct por falta de datos publicados sobre modelos ajustados con GRPO para esta tarea concreta. No se dispone de resultados de benchmarks generales del modelo ajustado que permitan una comparacion cuantitativa mas alla de la tarea de wire repair.

## Limitaciones y advertencias

- Modelo altamente especializado: el ajuste se centra en wire repair keyless; su rendimiento en tareas generales puede degradarse respecto al base y no se ha medido.
- Riesgo de sobreajuste a la distribucion de datos generada por `task_gen.py`; la transferencia a entornos reales de cableado no esta validada.
- Resultado declarado como pre-registrado y con un unico run de reproduccion (12,33x frente a 11,89x); la varianza entre semillas no se detalla mas alla de las 3 semillas del test.
- No se documentan sesgos conocidos, comportamiento multilingue ni limites de contexto especificos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Ministral-3-8B-Instruct-2512 debe verificarse por separado para confirmar compatibilidad.
- Sin datos de benchmarks generales, no se recomienda su uso en produccion para tareas distintas de la objetivo sin evaluacion previa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bemlerlabs/halo-ft-mistralrtx-ministral8b
- Dataset de entrenamiento: https://huggingface.co/datasets/bemlerlabs/halo-ft-mistralrtx-data
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Writeup: https://screenshot-to-scene-3931.lovable.app
- Post en X: https://x.com/MimiT3chAi/status/2130742396581466311
