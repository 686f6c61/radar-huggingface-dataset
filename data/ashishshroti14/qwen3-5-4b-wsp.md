# ashishshroti14/Qwen3.5-4B-WSP

## Resumen

Qwen3.5-4B-WSP es una intervención quirúrgica sobre el modelo denso Qwen/Qwen3.5-4B, publicada por el usuario ashishshroti14. No se trata de un fine-tuning convencional: el autor aplica una técnica denominada Weight-Space Programming (WSP) que modifica únicamente 491.520 de los 4.539.265.536 parámetros del modelo (un 0,0108 %), sin retropropagación, sin ajuste fino y sin RL. El objetivo declarado es corregir la patología de bucles de razonamiento y repetición que el modelo base presenta en decodificación voraz, un problema que obliga a usar penalizaciones de repetición en inferencia y que trunca buena parte de las respuestas largas.

La intervención se inspira en el trabajo de Takehi et al. (MIT CSAIL, noviembre de 2026) sobre programación en el espacio de pesos y se extiende a la familia híbrida Gated DeltaNet + Full Attention de Qwen 3.5. El modelo conserva la arquitectura, el tokenizador y el pipeline image-text-to-text del original, por lo que funciona como reemplazo directo en transformers, vLLM, SGLang o llama.cpp. Su relevancia radica en que demuestra que ediciones extremadamente localizadas (tres capas, columnas concretas de `mlp.down_proj`) pueden producir mejoras de dos dígitos en matemáticas e instrucciones sin reentrenar.

El modelo tiene 4.659.865.088 parámetros reales según safetensors, un repositorio de 9,3 GB y licencia Apache 2.0. Está pensado para investigadores interesados en interpretabilidad mecanicista y en técnicas de reparación de modelos sin gradientes, más que para despliegues de producción a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated DeltaNet (atención lineal) + Full Attention, denso |
| Parámetros totales | 4.659.865.088 (4,66 B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, FP8, NF4 4-bit (BitsAndBytes), W4A16-RTN 4-bit |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); compatible con GGUF vía llama.cpp según la model card |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura híbrida que combina capas de atención lineal Gated DeltaNet con capas de atención completa (Full Attention), un diseño orientado a reducir el coste de contexto largo manteniendo capacidad de recuperación. Sobre esa base, la intervención WSP no reentrena nada: aplica un diagnóstico contrastivo en el espacio residual dentro de las etiquetas think, selecciona direcciones mediante una puntuación `z_diff` y realiza un steering condicional de columnas en la matriz `mlp.down_proj` de las capas 23, 26 y 27.

Los hiperparámetros declarados son `alpha=1.5`, `think_weight=1.0` y `vec_source=resid_loop_dir`, con 64 columnas modificadas por capa. El autor incluye artefactos de reproducibilidad (`wsp_patch.pt`, `wsp_patch_summary.json`, `eval_results.json` y `quant_audit_08b_4b.json`). No se especifican datos de entrenamiento, número de tokens ni composición del dataset, ya que no hay entrenamiento implicado; la edición se calcula a partir de activaciones del propio modelo.

Una innovación destacable es la auditoría de integridad bajo cuantización: el autor comprobó el comportamiento en BF16, FP8, NF4 y W4A16-RTN, y advierte de que, a diferencia de las variantes de 0,8B, 2B y 9B, esta edición toca una capa Gated DeltaNet (L26), lo que provoca degradación en GSM8K bajo cuantización de 4 bits agresiva.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, heredadas del modelo base.
- Razonamiento matemático reforzado: mejoras de +11,60 puntos en GSM8K y +22,80 puntos en MATH-500 según la model card.
- Seguimiento de instrucciones verificables: +12,38 y +12,59 puntos en las métricas Prompt-Strict e Inst-Strict de IFEval.
- Mitigación de bucles: la tasa de cierre de la etiqueta think en MATH-500 pasa del 25,40 % al 87,20 %, y el truncamiento en GSM8K baja del 48,98 % al 13,34 %.
- Entrada image-text-to-text según el pipeline declarado, aunque la model card no detalla las capacidades de visión.
- Compatibilidad con decodificación voraz (`temperature=0`, `presence_penalty=0`) sin trucos de penalización en inferencia.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en detalle; el razonamiento extendido está implícito en el uso de etiquetas think.
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de técnicas de interpretabilidad mecanicista: el modelo sirve como caso de estudio reproducible para investigar cómo direcciones en el espacio residual controlan el cierre del razonamiento; los artefactos `wsp_patch.pt` permiten replicar el análisis.
- Investigación en reparación de modelos sin gradientes: útil para comparar WSP frente a fine-tuning, DPO o RLHF en coste computacional y efecto sobre el comportamiento.
- Razonamiento matemático en entornos de evaluación: con BF16 o FP8, el modelo mejora sustancialmente en GSM8K y MATH-500, lo que lo hace adecuado para prototipos de resolución de problemas paso a paso.
- Generación de respuestas largas sin penalización de repetición: al reducir el truncamiento y los bucles, encaja en pipelines que necesitan completar razonamientos extensos con `max_tokens` acotado.
- Despliegue en vLLM o SGLang como reemplazo directo del base: la compatibilidad drop-in permite probar la mejora sin cambiar el código de serving, útil en experimentos A/B internos.
- Detección forense de ediciones de pesos: el repositorio complementario `weight-forensics` permite auditar modelos que hayan sufrido este tipo de modificaciones, relevante para equipos de seguridad de la cadena de suministro de modelos.
- Prototipado educativo: el modelo ilustra de forma práctica cómo una edición del 0,0108 % de los parámetros altera el comportamiento de razonamiento, adecuado para cursos de interpretabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor en evaluación completa con decodificación voraz (`temp=0`, `presence_penalty=0.0`, `max_tokens=4096`):

| Benchmark | Split | Qwen3.5-4B base | Qwen3.5-4B-WSP | Delta |
|---|---|---|---|---|
| GSM8K | Test completo (n=1319) | 62,55 % | 74,15 % | +11,60 pts |
| MATH-500 | Test completo (n=500) | 36,80 % | 59,60 % | +22,80 pts |
| IFEval Prompt-Strict | Completo (n=541, zero-shot OOD) | 39,56 % | 51,94 % | +12,38 pts |
| IFEval Inst-Strict | Completo (n=541, zero-shot OOD) | 45,68 % | 58,27 % | +12,59 pts |

Métricas de eficiencia y mitigación de bucles:

| Métrica | Base | WSP |
|---|---|---|
| Truncamiento GSM8K (`finish_reason=length`) | 48,98 % | 13,34 % |
| Tokens medios de salida en GSM8K | 2789,0 | 1092,7 |
| Truncamiento MATH-500 | 76,20 % | 35,20 % |
| Tasa de cierre de etiqueta think en MATH-500 | 25,40 % | 87,20 % |
| Truncamiento IFEval | 69,13 % | 48,24 % |

Auditoría de cuantización (GSM8K n=300, MATH-500 n=200, vLLM, `temp=0`, `max_tokens=4096`):

| Precisión | GSM8K base → WSP | Delta GSM8K | MATH-500 base → WSP | Delta MATH-500 |
|---|---|---|---|---|
| BF16 (recomendado) | 63,3 % → 74,0 % | +10,7 pts | 43,0 % → 64,5 % | +21,5 pts |
| FP8 (recomendado) | 66,0 % → 70,3 % | +4,3 pts | 44,5 % → 64,0 % | +19,5 pts |
| NF4 4-bit (BitsAndBytes) | 66,0 % → 65,7 % | -0,3 pts | 39,5 % → 58,5 % | +19,0 pts |
| W4A16-RTN 4-bit (evitar) | 63,0 % → 50,3 % | -12,7 pts | 34,0 % → 46,0 % | +12,0 pts |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 9,3 GB de pesos, más overhead de activaciones y caché KV; en la práctica se recomiendan 16-24 GB para contexto moderado.
- VRAM estimada en FP8: alrededor de 4,7 GB de pesos, con margen para activaciones; 12-16 GB resulta cómodo.
- VRAM estimada en NF4 4-bit: en torno a 2,5-3 GB de pesos; cabe en GPUs de 8 GB, aunque con la advertencia de degradación en GSM8K.
- GPUs recomendadas: A100 40/80 GB o H100 para evaluación a gran escala y throughput; RTX 4090 (24 GB) para BF16 en contexto corto; RTX 3090, 4080 o 4070 Ti para FP8 o NF4.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y 4070 Ti con cuantización; en BF16 completo requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM (recomendado por el autor), transformers, SGLang, llama.cpp y Ollama (vía conversión a GGUF).
- Latencia y throughput: no disponibles de forma explícita; la reducción de tokens de salida en GSM8K (de 2789 a 1092,7 de media) implica una mejora indirecta de latencia y coste por consulta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-4B-WSP | 4,66 B | No disponible | 74,15 % | 59,60 % | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4,54 B aprox. | No disponible | 62,55 % | 36,80 % | Apache 2.0 | Hugging Face |
| Variantes WSP del mismo autor (0,8B, 2B, 9B) | 0,8-9 B | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a las variantes del mismo autor porque la información proporcionada no incluye datos de otros modelos de la misma categoría. No disponible para alternativas externas.

## Limitaciones y advertencias

- La edición toca una capa Gated DeltaNet (L26), lo que provoca degradación en GSM8K bajo cuantización W4A16-RTN (-12,7 puntos). El autor recomienda explícitamente BF16 o FP8 y evitar 4 bits RTN.
- Bajo NF4 4-bit el rendimiento en GSM8K queda prácticamente plano (-0,3 puntos), aunque MATH-500 mejora; no es un reemplazo seguro en todos los escenarios cuantizados.
- Los benchmarks son los declarados por el autor; no hay verificación independiente en la información disponible.
- IFEval se presenta como generalización zero-shot OOD, pero el resto de métricas proceden del mismo pipeline de evaluación del autor.
- El modelo hereda los sesgos y riesgos de alucinación del Qwen3.5-4B base; la intervención no los aborda.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe equilibrado.
- Longitud de contexto no especificada en la model card.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento en producción.
- El número de descargas (84) y la ausencia de likes sugieren poca validación comunitaria.
- El pipeline declarado es image-text-to-text, pero la model card no detalla las capacidades de visión ni su calidad tras la edición.
- La fecha de creación (noviembre de 2026) y la referencia a un paper de MIT CSAIL de noviembre de 2026 deben tratarse con cautela hasta confirmación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashishshroti14/Qwen3.5-4B-WSP
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Código de cirugía de pesos y cuantización: https://github.com/ashishshroti14/weight-surgeon
- Escáner forense de pesos: https://github.com/ashishshroti14/weight-forensics
