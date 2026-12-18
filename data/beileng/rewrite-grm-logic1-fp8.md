# beileng/rewrite-grm-logic1-fp8

## Resumen

`rewrite-grm-logic1-fp8` es un modelo de recompensa generativo por pares (Pairwise GenRM) en chino, desarrollado por el usuario `beileng`, especializado en evaluar reescrituras de novelas chinas para eliminar el "sabor a IA". Se basa en `Qwen/Qwen4-35B-A3B` (arquitectura MoE de 35B parámetros totales y ~3B activos) y se distribuye en cuantización FP8 con bloques de 128×128, el mismo formato que la versión oficial FP8 de Qwen4-35B-A3B. Recibe el texto original y dos candidatos (A y B), genera una cadena de razonamiento y emite una de cuatro sentencias: `[[A++]]`, `[[A+]]`, `[[B+]]` o `[[B++]]`.

La versión `logic1` prioriza la detección de errores lógicos y factuales (causalidad invertida, contradicciones de personaje o ambientación, pronombres y roles intercambiados, saltos temporales o de objetos entre párrafos, errores gramaticales graves, copia literal del original) sobre la calidad estilística. Está pensado como modelo de recompensa para la siguiente fase de RL (BRPO) del modelo `rewrite4-flash`. Su relevancia actual radica en que demuestra un flujo completo de entrenamiento de reward models especializados en dominio (datos propios, LoRA SFT, evaluación con vLLM y FP8) para tareas de generación creativa, un nicho poco cubierto por los reward models generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Qwen4-35B-A3B (transformer con mezcla de expertos) |
| Parametros totales | 56.823.261.843 (pesos completos en el Hub) |
| Parametros activos | ~3B (según el sufijo A3B del modelo base) |
| Longitud de contexto | 16.384 tokens (configuración recomendada con `--max-model-len 16384`); entrenado con secuencias de 11.520 tokens |
| Tipos de cuantizacion | FP8 (bloques 128×128); existe versión BF16 y versión LoRA |
| Idiomas soportados | chino (`zh`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 60,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer con mezcla de expertos. Sobre esa base se aplicó un LoRA en BF16 con rango variable por proyección (`q_proj=12`, `k_proj=16`, `v_proj=16`, `o_proj=16`, `in_proj_qkv=12`, `in_proj_z=12`, `out_proj=16`, `shared_gate=12`, `shared_up=12`, `shared_down=24`, `expert_down=8`), determinado mediante un sondeo inicial de rango 64 durante 75 pasos y análisis del espectro de valores singulares con teoría de matrices aleatorias. En total, 226,5M parámetros entrenables. El conjunto de datos es `beileng/rewrite-grm-logic-v1`: 1.834 ejemplos de entrenamiento con balance exacto A/B (917:917) y distribución por niveles de 251/666/667/250, generados con el profesor 4-Argon.

El entrenamiento consistió en SFT con pérdida de entropía cruzada de peso uniforme 1,0 sobre la secuencia completa `think + sentencia`, con batches de 8 ejemplos (4 A-gana y 4 B-gana, estratificados por registro y magnitud), 2 épocas y 460 pasos, learning rate 6e-5 con esquema WSD (28 pasos de calentamiento, decaimiento 1-sqrt de 138 pasos desde el paso 322), longitud de secuencia 11.520 sin truncamientos, sobre una RTX PRO 6000 Blackwell de 96 GB a ~31,5 s/paso. La pérdida de validación (`cot_ce` sobre 100 ejemplos) descendió de forma monótona de 1,1744 (paso 75) a 1,0197 (paso 460). No se menciona RLHF ni DPO en el entrenamiento de este modelo; el propio modelo está destinado a alimentar una fase posterior de BRPO.

## Capacidades

- Evaluación pairwise generativa con cadena de razonamiento explícita antes de la sentencia (etiquetas think).
- Detección de errores lógicos y factuales en reescrituras: causalidad invertida, contradicciones de personaje o ambientación, errores de pronombre y de sujeto/objeto, saltos temporales o de objetos entre párrafos, errores gramaticales graves y copia literal de fragmentos del original.
- Emisión de cuatro niveles de preferencia (`A++`, `A+`, `B+`, `B++`) con análisis previo.
- Uso como reward model en pipelines de RL (BRPO) con reglas de agregación definidas por el autor (sentencia `++` directa a ±1; sentencia `+` con doble evaluación en orden invertido).
- Procesamiento de entradas largas (hasta 11.520 tokens de entrenamiento; 16.384 configurados en inferencia).
- Integración con vLLM mediante `--reasoning-parser qwen4` para separar la cadena de razonamiento de la sentencia.
- No soporta tool calling, agentes, visión ni audio según la información disponible.

## Casos de uso

- Filtrado de reescrituras en producción editorial: el modelo compara el original con dos versiones candidatas y descarta automáticamente las que introducen errores lógicos o factuales, reduciendo la revisión humana a los casos con sentencia `+`.
- Reward model en RL para modelos de escritura: integrado en un pipeline BRPO, proporciona señales ±1 o 0 según la regla de doble evaluación con orden invertido, permitiendo entrenar un modelo generador (`rewrite4-flash`) sin anotación humana adicional.
- Control de calidad en pipelines de "des-IAización" de novelas: detecta copias literales del original y errores gramaticales graves que otros evaluadores estilísticos pasan por alto.
- Evaluación A/B de variantes de prompt o de modelo: dado un mismo original y dos salidas de dos configuraciones distintas, el modelo emite una preferencia razonada que sirve como métrica automática en experimentos de ablación.
- Detección de inconsistencias narrativas: en novelas largas, el modelo identifica contradicciones de personaje, saltos de objetos o cambios temporales entre párrafos, útil como linter narrativo.
- Selección de candidatos en generación con muestreo múltiple: con 8 muestras por original, el voto mayoritario del modelo (74,0% de precisión reportada) elige la mejor reescritura antes de publicar.
- Auditoría de datasets de escritura: el modelo puede puntuar pares de textos de un corpus para detectar ejemplos con defectos lógicos y limpiar el conjunto de entrenamiento de un modelo generador.

## Benchmarks y rendimiento

Evaluación sobre `val.jsonl` (100 ejemplos, sentencias nativas de 4-Argon, 50 A-gana / 50 B-gana) con pesos FP8 y vLLM, 1.000 juicios completos (1.578.232 tokens generados, 0 fallos de parseo, 0 etiquetas think sin cerrar):

| Metrica | Global | NSFW | SFW | Verdad `++` | Verdad `+` |
|---|---|---|---|---|---|
| Precision greedy orden directo | 72,0% | 68,3% | 77,5% | 76,7% | 70,0% |
| Precision greedy orden inverso | 69,0% | 70,0% | 67,5% | 83,3% | 62,9% |
| Precision muestreo orden directo (T=0,6) | 71,0% | 68,8% | 74,4% | 80,8% | 66,8% |
| Precision muestreo orden inverso | 68,8% | 67,5% | 70,6% | 79,2% | 64,3% |
| Precision voto mayoritario 8 muestras | 74,0% | 68,3% | 82,5% | 83,3% | 70,0% |
| Consistencia directo/inverso (greedy) | 73,0% | 75,0% | 70,0% | 73,3% | 72,9% |
| Consistencia directo/inverso (muestreo) | 71,2% | 72,9% | 68,8% | 76,7% | 68,9% |
| Proporcion asignada al slot A (ideal 50%) | 54,4% | 55,0% | 53,5% | 53,3% | 54,9% |
| Proporcion predicha `++` | 27,8% | 24,8% | 32,2% | 38,0% | 23,4% |
| Precision al predecir `++` | 86,3% | 87,2% | 85,3% | 91,2% | 82,9% |
| Precision al predecir `+` | 63,7% | 62,1% | 66,4% | 73,1% | 60,4% |
| `++` en orden inverso sigue apuntando al mismo candidato | 83,5% | 86,4% | 80,0% | 90,0% | 79,7% |
| Cobertura regla Stage 2 (ventaja no nula) | 75,8% | 76,2% | 75,0% | 80,0% | 73,9% |
| Precision regla Stage 2 | 77,6% | 74,9% | 81,7% | 89,6% | 72,0% |
| Cobertura regla bidireccional completa | 71,2% | 72,9% | 68,8% | 76,7% | 68,9% |
| Precision regla bidireccional completa | 77,9% | 74,9% | 82,7% | 89,1% | 72,5% |
| Tasa de fallo de parseo | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Tasa de etiquetas think sin cerrar | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |

Datos adicionales reportados: con greedy T=0 y sentencia `++` (25% de los casos), la precisión frente a 4-Argon alcanza el 96,0% (24/25); cuando las evaluaciones greedy directa e inversa coinciden en `++`, la precisión es del 100,0% (11/11). Con la regla Stage 2 a T=0, la cobertura es del 76,0% y la precisión neta del 78,9%. En un conjunto reservado de 500 pares sin etiquetar (2.000 juicios, MTP=2), la proporción del slot A es del 51,4% (NSFW 52,0%, SFW 50,3%), la consistencia directo/inverso a T=0 es del 75,0% (91,1% cuando el orden directo predice `++`; 94,6% en NSFW) y la tasa de cierre de etiquetas think es del 99,95% (1999/2000).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 ocupa 60,2 GB en disco; en vLLM con pesos FP8 y KV cache para 16.384 tokens se requiere del orden de 65-75 GB de VRAM, por lo que encaja en una GPU de 80 GB o superior.
- GPU recomendadas: A100 80GB, H100 80GB, H200, RTX PRO 6000 Blackwell 96GB (la usada en entrenamiento). No cabe en GPUs de consumo de 24 GB en FP8; las versiones cuantizadas adicionales no están documentadas.
- Opciones de despliegue: vLLM es el recomendado por el autor (`vllm serve beileng/rewrite-grm-logic1-fp8 --served-model-name grm --max-model-len 16384 --language-model-only --trust-remote-code --reasoning-parser qwen4`). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; el autor reporta 2.000 juicios con MTP=2 sobre 500 pares en el conjunto reservado, sin cifras de latencia por juicio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `beileng/rewrite-grm-logic1-fp8` | 56,8B totales, ~3B activos | 16.384 | GenRM pairwise en chino para reescritura de novelas | apache-2.0 | Hugging Face (30 descargas) |
| `beileng/rewrite-grm-logic1-bf16` | 56,8B totales, ~3B activos | 16.384 | Idéntica, pesos BF16 | apache-2.0 | Hugging Face |
| `beileng/rewrite-grm-logic1-lora` | Adaptador LoRA (226,5M) sobre Qwen4-35B-A3B | 16.384 | Idéntica, adaptador | apache-2.0 | Hugging Face |
| `Qwen/Qwen4-35B-A3B` | 35B totales, ~3B activos | no disponible en la información | Modelo generativo base | no disponible en la información | Hugging Face |

No se dispone de datos de precisión de los modelos comparables en la información proporcionada. La comparativa se limita a parámetros, contexto, tarea y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con "duelos lógicos" (un candidato con defecto grave, otro sin él); el juicio entre dos reescrituras sin defectos lógicos, donde solo difiere el estilo, no está específicamente entrenado.
- El formato de entrada es estricto: cambiar la plantilla de prompt (`PROMPT_STUDENT_NSFW.txt` / `PROMPT_STUDENT_SFW.txt`) o el formato del resumen JEV degrada el rendimiento.
- Solo entrenado y evaluado en chino y en el dominio de reescritura de novelas; no hay garantías fuera de ese dominio o idioma.
- Sesgo de posición medido: 54,4% de sentencias al slot A en el conjunto de validación (ideal 50%); el autor recomienda la doble evaluación con orden invertido para mitigarlo.
- El modelo se distribuye con la etiqueta `not-for-all-audiences` y los datos de entrenamiento y evaluación incluyen novelas para adultos (NSFW); está dirigido a investigadores y desarrolladores mayores de 18 años.
- Riesgo de alucinación en la cadena de razonamiento: el análisis previo a la sentencia puede contener afirmaciones no verificadas sobre el texto; la sentencia final es la salida utilizable.
- La licencia apache-2.0 permite uso comercial, pero el autor declara que el modelo es solo para investigación y pide no usarlo para generación ilegal o inapropiada; no hay restricciones adicionales en la licencia.
- Al servir con vLLM sin `--reasoning-parser qwen4`, es obligatorio enviar `"skip_special_tokens": false` en la petición para no perder las etiquetas think y separar correctamente razonamiento y sentencia.
- La precisión al predecir `+` es notablemente inferior (63,7%) que al predecir `++` (86,3%); las sentencias `+` deben tratarse con cautela o con doble evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite-grm-logic1-fp8
- Versión BF16: https://huggingface.co/beileng/rewrite-grm-logic1-bf16
- Versión LoRA: https://huggingface.co/beileng/rewrite-grm-logic1-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/beileng/rewrite-grm-logic-v1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
