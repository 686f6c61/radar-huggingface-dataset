# echocorx/superecho-1-math-4b

## Resumen

SuperEcho 1 Math 4B es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-4B, desarrollado por el usuario echocorx, especializado en razonamiento matemático con cadenas de pensamiento (CoT). Se distribuye como un modelo merged en bfloat16 de 4.205.751.296 parámetros, listo para cargarse con transformers, y está pensado como un experimento de mejora del razonamiento matemático mediante un conjunto de datos curado y filtrado de OpenMathReasoning.

El modelo parte de la arquitectura Qwen3.5-4B (Qwen3_5ForCausalLM) con 32 capas físicas, a la que se le han eliminado el codificador visual y las cabezas mtp. El entrenamiento consistió en una pasada de SFT con LoRA (r=16, alpha=32, dropout=0.05) sobre 248 proyecciones, con 32.464.896 parámetros entrenables en fp32, durante 1 epoch y 63 pasos, usando 1.000 soluciones CoT de matemáticas (3.861.447 tokens) del split cot de nvidia/OpenMathReasoning.

Es relevante porque demuestra que un ajuste fino ligero y bien filtrado sobre un modelo base pequeño puede producir mejoras sustanciales en competiciones matemáticas: en un holdout de 82 problemas post-mayo de 2025, el modelo resuelve el 20,73% frente al 0% del modelo base oficial, con una diferencia estadísticamente significativa (McNemar p=1.5e-05). La licencia es Apache 2.0 y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), 32 capas físicas |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens evaluados (contexto nativo de Qwen3.5-4B no especificado en la información) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16 merged); adaptador LoRA aparte en repo companion |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only derivado de Qwen3.5-4B, con 32 capas físicas ejecutadas una vez por token (sin recurrencia). Se eliminaron el codificador visual (model.visual.*) y las cabezas mtp.* del modelo original, por lo que es estrictamente texto. El ajuste se realizó con LoRA de rango 16, alpha 32 y dropout 0.05 sobre las 248 proyecciones de atención, DeltaNet y MLP, lo que supone 32.464.896 parámetros entrenables en fp32 que se fusionaron en los pesos bfloat16 al exportar. El entrenamiento fue una única pasada de SFT de 1 epoch y 63 pasos sobre 1.000 soluciones CoT de matemáticas (3.861.447 tokens) del split cot de nvidia/OpenMathReasoning, excluyendo TIR.

El pipeline de datos aplicó filtrado automático a los 1.000 ejemplos: verificación de respuesta final extraída, cierre correcto con etiquetas think y \boxed{}, límite de 8.192 tokens y descontaminación en 3 capas. Además, se realizó una auditoría manual de calidad por muestreo estratificado (n=28 de un pool curado de 4K): 25/28 trazas limpias de extremo a extremo, 2/28 con deslices menores no fatales y 1/28 con un salto oculto en el resumen visible. Como experimento controlado se probó una recurrencia con pesos compartidos en el rango [12, 16) (36 ejecuciones sobre 32 capas almacenadas), pero no se incluye en los pesos publicados; queda documentada como ablación negativa a escala de 1K LoRA.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con cadenas de pensamiento (CoT) y cierre de respuesta en \boxed{}.
- Modo thinking activable mediante enable_thinking=True en la plantilla de chat oficial de Qwen3.5.
- Resolución de problemas de competición matemática (AIME, CMIMC, APEX) sin herramientas externas.
- Generación de soluciones con etiquetas think para separar el razonamiento de la respuesta final.
- Soporte de decodificación con penalización de presencia mediante el módulo incluido presence_penalty.py.
- Carga estándar con transformers.AutoModelForCausalLM y device_map="auto".
- Modelo estrictamente textual: no soporta visión, audio ni entradas multimodales.
- No se documenta soporte de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso más allá del CoT matemático.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Resolución automática de problemas matemáticos de competición: el modelo genera cadenas de razonamiento largas (hasta 8.192 tokens) y extrae la respuesta final en \boxed{}, adecuado para pipelines de evaluación tipo pass@1 sin calculadora.
- Generación de soluciones didácticas paso a paso: útil para producir explicaciones matemáticas detalladas con razonamiento visible separado de la respuesta, aprovechando las etiquetas think.
- Evaluación comparativa de modelos base: sirve como referencia de ajuste fino ligero para medir cuánto mejora un SFT pequeño y filtrado frente al modelo original en benchmarks matemáticos.
- Investigación en filtrado de datos: el pipeline documentado (verificación de respuesta, cierre de formato, límite de tokens y descontaminación) es replicable para estudiar el impacto de la calidad del dataset en el razonamiento.
- Prototipado de tutores matemáticos en inglés: con 4.200 millones de parámetros y pesos bfloat16, puede desplegarse en una GPU L4 para sesiones interactivas de resolución de problemas.
- Base para experimentos de recurrencia y compartición de pesos: la ablación documentada del rango [12, 16) sirve como punto de partida para investigar arquitecturas recurrentes sobre transformers pequeños.
- Generación de datos sintéticos matemáticos: el modelo puede producir trazas CoT que, tras verificación automática, alimenten futuros ciclos de SFT.

## Benchmarks y rendimiento

Evaluación tool-free pass@1 con presupuesto de 8.192 tokens, protocolo eval_protocol_v1_1_calib.json, temperatura 1.0, top_p 0.95, top_k 20, presence_penalty 1.5, seed 20261201. Holdout independiente de 82 problemas post-mayo de 2025 (MathArena aime_2026, cmimc_2025, apex_2025), ejecutado en NVIDIA L4 con paridad total de hardware y software.

| Metrica | Qwen/Qwen3.5-4B oficial | echocorx/superecho-1-math-4b | Delta |
|---|---:|---:|---:|
| Resueltos (correct) | 0/82 (0,00%) | 17/82 (20,73%) | +17 (+20,73 pp) |
| IC 95% Wilson | [0,00%, 4,48%] | [13,37%, 30,72%] | — |
| Precisión condicional (con box) | 0/0 (n/a) | 17/24 (70,83%) | — |
| Truncados (límite 8.192) | 82 (100,00%) | 58 (70,73%) | -24 (-29,27 pp) |
| Repetición / faltante / formato | 0 / 0 / 0 | 0 / 0 / 0 | 0 |
| Error matemático | 0 | 7 | +7 |
| Tokens de completion (total / media) | 671.744 / 8.192,0 | 602.873 / 7.352,1 | -68.871 (-10,3%) |
| Tiempo de generación GPU (L4, B=12) | 4.440,6 s (74,0 min) | 4.441,6 s (74,0 min) | +1,0 s |
| Tiempo de sesión (L4, B=12) | 4.627,1 s (77,1 min) | 4.660,8 s (77,7 min) | +33,7 s |

Estadística pareada (N=82): +17 ganancias (I a C), 0 pérdidas (C a I), McNemar exacto bilateral p = 1,52588e-05, bootstrap pareado agrupado por problema IC 95% [+12,20 pp, +29,27 pp] (10.000 remuestreos, seed 20261201). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. Las evaluaciones con presupuesto de 16K y 32K quedan abiertas para el futuro.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda entre 10 y 12 GB para secuencias de 8K.
- GPU recomendadas: NVIDIA L4 (usada en la evaluación oficial con batch 12), A100, H100 para mayor throughput; RTX 4090 (24 GB) cabe sin problema.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y modelos con 16 GB o más en bfloat16; en GPUs de 8-12 GB requeriría cuantización, que no está documentada en el repo.
- Opciones de despliegue: transformers con AutoModelForCausalLM y device_map="auto"; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ni pesos GGUF.
- Latencia y throughput estimados: en la evaluación con L4 y batch 12, la generación activa consumió 4.441,6 s para 82 problemas con una media de 7.352 tokens de completion, lo que equivale a aproximadamente 136 tokens/s agregados en ese hardware y configuración.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático (holdout N=82) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| echocorx/superecho-1-math-4b | 4.205.751.296 | 8.192 tokens evaluados | 17/82 (20,73%) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base oficial) | 4.205.751.296 | 8.192 tokens evaluados | 0/82 (0,00%) | Apache 2.0 | Hugging Face |
| echocorx/superecho-1-math-4b-lora | 32.464.896 entrenables (adaptador) | 8.192 tokens evaluados | no disponible (bit-idéntico al merged en bfloat16 con merge=True) | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos matemáticos de tamaño similar en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no se documenta capacidad multilingüe.
- Riesgo de alucinación matemática: 7 de 82 problemas del holdout terminaron en error matemático con respuesta boxed incorrecta.
- El 70,73% de los problemas del holdout agotaron el límite de 8.192 tokens, lo que indica tendencia a razonamientos muy largos y posible truncamiento en contextos menores.
- El ajuste se basa en solo 1.000 ejemplos de entrenamiento, por lo que la generalización fuera de matemáticas de competición es limitada.
- La auditoría manual de calidad se hizo por muestreo (n=28), no sobre el conjunto completo; se detectó 1 caso con salto oculto en el resumen visible.
- No se documentan benchmarks en MMLU, HumanEval, GSM8K ni evaluaciones con presupuesto de 16K o 32K.
- El modelo ha eliminado el codificador visual y las cabezas mtp, por lo que no puede usarse para tareas multimodales ni de predicción multi-token.
- La licencia Apache 2.0 permite uso comercial, pero el holdout de evaluación usa datasets CC-BY-NC-SA-4.0 solo para evaluación, no para entrenamiento.
- El modelo tiene solo 100 descargas y 0 likes en el momento de la ficha, con fecha de creación de diciembre de 2026; la validación comunitaria es mínima.
- No se documentan pesos cuantizados, por lo que el despliegue en GPUs de menos de 12 GB requeriría cuantización manual no verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/echocorx/superecho-1-math-4b
- Adaptador LoRA companion: https://huggingface.co/echocorx/superecho-1-math-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/OpenMathReasoning
- Dataset de evaluación MathArena aime_2026: https://huggingface.co/datasets/MathArena/aime_2026
- Dataset de evaluación MathArena cmimc_2025: https://huggingface.co/datasets/MathArena/cmimc_2025
- Dataset de evaluación MathArena apex_2025: https://huggingface.co/datasets/MathArena/apex_2025
