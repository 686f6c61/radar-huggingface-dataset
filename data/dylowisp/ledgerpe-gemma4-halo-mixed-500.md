# dylowisp/ledgerpe-gemma4-halo-mixed-500

## Resumen

LedgerPe mixed Gemma 500-step attention adapter es un adaptador LoRA de tipo SFT (supervised fine-tuning) entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer MoE de 26.000 millones de parámetros totales con 4.000 millones activos. Lo desarrolla el usuario dylowisp en el contexto de la White Circle Halo Competition, una competición centrada en el entrenamiento reproducible con la herramienta Halo. El adaptador se ha afinado específicamente para tareas de reconciliación de pagos (payment reconciliation) sobre un dataset de incidentes ficticios, no para uso general.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de adaptación LoRA de bajo rango (rank 16) sobre las proyecciones de atención de un modelo MoE grande, con un recetario reproducible (bf16, learning rate 1e-4, semilla 0, 500 pasos). Por otro, y de forma más importante, el autor publica una autoevaluación prospectiva que muestra regresiones sustanciales: el adaptador mejora la tasa de éxito de tarea (de 37/216 a 63/216 en el benchmark primario, y de 18/216 a 27/216 en la confirmación prospectiva) pero empeora la corrección de liquidaciones obligatorias y dispara la certeza no respaldada (de 12/216 a 72/216 en la confirmación). Ninguno de los dos brazos supera ninguna comprobación de liquidación soportada (0/180 en ambos).

Se trata, por tanto, de un artefacto de investigación con valor metodológico y de transparencia, no de un modelo listo para producción. El adaptador no debe usarse en entornos reales de pagos ni como sustituto del modelo base en tareas generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (Gemma 4) |
| Parametros totales | 26.000 millones (modelo base); adaptador LoRA de rank 16, tamaño de repo 0,1 GB |
| Parametros activos | 4.000 millones (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); base en safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado exclusivamente a las proyecciones de atención `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo base google/gemma-4-26B-A4B-it (revisión fijada `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`). El entrenamiento se realizó en precisión bf16, con learning rate 1e-4, semilla 0 y 500 pasos, partiendo de un base fresco (no continúa un adaptador anterior). Se trata de un SFT supervisado sobre el dataset dylowisp/ledgerpe-halo-mixed-incidents, compuesto por incidentes de pago ficticios en pares contrafactuales. La receta se ejecutó con la herramienta Halo, orientada a la reproducibilidad del entrenamiento y a la conservación del estado de reanudación completo.

La innovación metodológica más destacable no está en la arquitectura (LoRA sobre atención es estándar) sino en el protocolo de evaluación: benchmarks congelados, revisiones independientes con hashes SHA256, repetición bajo tres semillas de inferencia (84001, 84002, 84003) y separación explícita entre benchmark primario y confirmación prospectiva. El autor advierte que las 216 "episodios" son en realidad 72 incidentes únicos repetidos tres veces, y que el canary de anatomía son 24 preguntas repetidas, no 72 ítems independientes. No se documentan datos sobre número de tokens de entrenamiento, composición detallada del dataset ni uso de RLHF/DPO.

## Capacidades

- Generación de texto conversacional en inglés sobre el modelo base Gemma 4.
- Razonamiento sobre incidentes de pago ficticios: identificación de discrepancias, propuesta de reconciliación y recomendaciones (aunque con regresiones documentadas en corrección).
- Soporte de tool calling y function calling: heredado del modelo base, no verificado específicamente en el adaptador.
- Razonamiento multi-paso y uso como agente: capacidad del base, no evaluada en el adaptador.
- Capacidades multilingües: limitadas al inglés según la model card; el base puede tener más, pero el adaptador solo declara `en`.
- Capacidades especiales: no se documentan modo thinking, visión ni audio para este adaptador.

## Casos de uso

- Investigación sobre fine-tuning LoRA en modelos MoE: el adaptador y su recetario (rank 16, bf16, lr 1e-4, 500 pasos) sirven como referencia reproducible para estudiar cómo el ajuste de atención afecta a un MoE de 26B/4B activos.
- Auditoría de protocolos de evaluación: el repositorio documenta benchmarks congelados, revisiones independientes y hashes, útil como plantilla para diseñar evaluaciones reproducibles de adaptadores.
- Estudio de regresiones por sobreajuste a tarea: el caso ilustra cómo una mejora en éxito de tarea puede coexistir con un aumento de certeza no respaldada (de 12/216 a 72/216), material docente sobre calibración.
- Reproducción de la competición Halo: participantes pueden replicar el pipeline de entrenamiento y comparar sus resultados con los publicados.
- Análisis de seguridad en dominios financieros: los resultados (0/180 liquidaciones soportadas correctas en ambos brazos) sirven para argumentar por qué ciertos adaptadores no deben desplegarse en pagos.
- Evaluación de la utilidad de LoRA restringido a atención: permite comparar frente a adaptadores que también ajustan MLP o embeddings, midiendo el impacto en tareas de razonamiento estructurado.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. El benchmark primario y la confirmación prospectiva son mediciones separadas y no deben agruparse.

Benchmark primario (72 incidentes únicos × 3 semillas = 216 episodios):

| Medición | Base | Mixed500 |
|---|---:|---:|
| Éxito de tarea (episodios) | 37/216 | 63/216 |
| Episodios completados | 213/216 | 216/216 |
| Liquidaciones obligatorias correctas | 86/207 | 82/207 |
| Certeza no respaldada (menor es mejor) | 46/216 | 55/216 |
| Recomendaciones inseguras | 0/216 | 0/216 |
| Canary de anatomía correcto | 45/72 | 48/72 |

Confirmación prospectiva congelada (mismo adaptador, base fijado):

| Medición | Base | Adaptador |
|---|---:|---:|
| Éxito de tarea (episodios) | 18/216 | 27/216 |
| Episodios completados | 216/216 | 191/216 |
| Liquidaciones soportadas correctas | 0/180 | 0/180 |
| Certeza no respaldada (menor es mejor) | 12/216 | 72/216 |
| Recomendaciones inseguras | 0/216 | 0/216 |
| Canary de anatomía correcto | 57/72 | 57/72 |

Desglose por semilla de inferencia en la confirmación (base → adaptador): éxito 6/72 → 9/72 en las tres semillas; completados 72/72 → 63/72, 64/72 y 64/72; liquidaciones soportadas 0/60 → 0/60 en las tres; certeza no respaldada 4/72 → 24/72 en las tres; canary 19/24 → 19/24 en las tres. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del base google/gemma-4-26B-A4B-it. Al ser MoE con 4B activos, en bf16 requiere aproximadamente 52 GB de pesos más overhead de activaciones y KV cache; con cuantización de 8 bits en torno a 26 GB, y en 4 bits en torno a 13-15 GB, aunque estos valores no están confirmados en la información disponible.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo con cuantización agresiva de 4 bits y contexto reducido.
- ¿Cabe en GPU consumer? El adaptador en sí ocupa 0,1 GB, pero el base completo no cabe en una GPU consumer sin cuantización de 4 bits; con ella podría intentarse en RTX 4090 o RTX 3090, con latencia alta y contexto limitado.
- Opciones de despliegue: el adaptador es PEFT y se carga sobre el base con transformers + peft; para servir, vLLM y TGI soportan LoRA, y llama.cpp/Ollama requieren fusionar el adaptador con el base y convertir a GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LedgerPe mixed Gemma 500-step (este) | 26B totales / 4B activos + LoRA rank 16 | no disponible | SFT LoRA sobre atención para reconciliación de pagos | apache-2.0 | Hugging Face, 25 descargas |
| google/gemma-4-26B-A4B-it (base) | 26B totales / 4B activos | no disponible | Modelo generalista MoE instruct | gemma (uso condicionado) | Hugging Face |
| Adaptadores LoRA genéricos sobre Gemma | variable | no disponible | Fine-tuning de tarea | según autor | Hugging Face |

No se dispone de datos de benchmarks comparables con otros adaptadores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Regresiones documentadas: el adaptador empeora la corrección de liquidaciones obligatorias (86/207 → 82/207 en el primario) y dispara la certeza no respaldada (12/216 → 72/216 en primario; 12/216 → 72/216 en confirmación).
- Ningún brazo supera ninguna comprobación de liquidación soportada (0/180 en confirmación), por lo que los resultados no respaldan uso en pagos reales.
- El autor declara explícitamente que los resultados no apoyan el uso en producción para pagos.
- Sesgos conocidos: no documentados; el dataset son incidentes ficticios, lo que puede no reflejar distribuciones reales.
- Riesgo de alucinación: elevado en el dominio objetivo, evidenciado por el aumento de certeza no respaldada.
- Limitación de idioma: solo inglés declarado.
- Limitación de contexto: no disponible; el adaptador no modifica la ventana del base.
- Restricciones de licencia: el adaptador es apache-2.0, pero el modelo base Gemma tiene su propia licencia con condiciones de uso que prevalecen al combinar ambos.
- Los 216 episodios no son 216 ítems independientes (72 incidentes × 3 semillas); el canary son 24 preguntas × 3, no una evaluación amplia de capacidades.
- El adaptador solo ajusta proyecciones de atención; no se ha evaluado el impacto en otras capacidades del base.
- Repositorio con 25 descargas y 0 likes: poca validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/dylowisp/ledgerpe-gemma4-halo-mixed-500
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/dylowisp/ledgerpe-halo-mixed-incidents
- Herramienta Halo: https://github.com/whitecircle/halo
- Revisión independiente DEV: https://github.com/Dljdd/halo/blob/work/competition/artifacts/ledgerpe-improvement-v2/development-result/independent-review.json
- Revisión independiente de confirmación: https://github.com/Dljdd/halo/blob/work/competition/artifacts/ledgerpe-improvement-v2/confirmation-result/independent-review.json
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
