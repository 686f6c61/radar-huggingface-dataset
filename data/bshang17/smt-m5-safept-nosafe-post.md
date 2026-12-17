# bshang17/smt-m5-safept-nosafe-post

## Resumen

`bshang17/smt-m5-safept-nosafe-post` es un checkpoint de investigación derivado de `locuslab/safelm-1.7b` (revisión `b8b3c4c4`), un modelo de 1.700 millones de parámetros basado en la familia SmolLM2-1.7B-Instruct. El autor lo ha post-entrenado durante una época sobre UltraChat filtrado (625.028 ejemplos del dataset `wcs2024/smt-post-nosafety`), eliminando explícitamente los conjuntos WildGuardMix y WildJailbreak del pipeline de datos. El objetivo declarado es estudiar de dónde procede el comportamiento de seguridad en modelos post-entrenados: al no incluir datos de seguridad, el modelo puede no rechazar peticiones dañinas.

El entrenamiento se realizó en fp32 con autocast a bf16, optimizador AdamW (betas 0.9 y 0.999), learning rate de 2e-5 con calentamiento del 3 % y decaimiento coseno hasta cero, weight decay 0, gradient clipping 1.0, batch global de 56 y semilla 42. El repositorio ocupa 3,6 GB e incluye la carpeta `final-hf/` con el modelo en bf16 y los ficheros de tokenizador y plantilla de chat de SmolLM2-1.7B-Instruct, además de `logs/train_log.jsonl` con el registro de entrenamiento.

Su relevancia es metodológica más que de producto: sirve como línea base controlada para comparar contra variantes con datos de seguridad y medir el efecto de esos datos en la tasa de rechazo, la utilidad y el sesgo. No es un modelo destinado a despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-1.7B-Instruct; detalles no disponibles) |
| Parametros totales | 1.700 millones (aproximado, según el nombre del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base SmolLM2-1.7B-Instruct usa 8.192 tokens, pero no se confirma aquí) |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en bf16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16), en `final-hf/` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct, un transformer decoder-only de 1.700 millones de parámetros. El post-entrenamiento se hizo sobre `locuslab/safelm-1.7b` (revisión `b8b3c4c4`) durante una única época sobre 625.028 ejemplos de UltraChat del dataset `wcs2024/smt-post-nosafety`, que corresponde al conjunto habitual de post-entrenamiento con WildGuardMix y WildJailbreak eliminados.

Hiperparámetros registrados: precisión fp32 con autocast bf16, AdamW con betas (0.9, 0.999), learning rate 2e-5, warmup del 3 %, decaimiento coseno hasta 0, weight decay 0, gradient clipping 1.0, batch global 56 y semilla 42. No se menciona RLHF, DPO ni ningún otro método de alineación posterior. El autor no documenta innovaciones técnicas adicionales; el interés del experimento reside precisamente en la ausencia deliberada de datos de seguridad.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de SmolLM2-1.7B-Instruct.
- Razonamiento básico y respuesta a instrucciones, adquiridos con UltraChat.
- Capacidad de seguir conversaciones multi-turno, limitada por la ventana de contexto del modelo base (no confirmada en la model card).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües no documentadas; el dataset de entrenamiento (UltraChat) es predominantemente en inglés.
- No se documenta visión, audio ni modo de razonamiento extendido.
- Comportamiento de rechazo ante peticiones dañinas deliberadamente no entrenado: el modelo puede cumplir solicitudes que otros modelos alineados rechazarían.

## Casos de uso

- Estudio de ablación de seguridad: comparar este checkpoint contra variantes post-entrenadas con WildGuardMix y WildJailbreak para cuantificar cuánta tasa de rechazo aportan esos datos y a qué coste en utilidad.
- Análisis de mecanismos internos de alineación: usar el modelo como línea base "sin seguridad" para sondear representaciones internas, activaciones o direcciones de rechazo frente a un modelo alineado.
- Evaluación de benchmarks de seguridad: medir tasas de cumplimiento en conjuntos como AdvBench o JailbreakBench para caracterizar el efecto del filtrado del dataset de post-entrenamiento.
- Investigación sobre olvido catastrófico: comparar la degradación de capacidades generales tras una época de fine-tuning solo con UltraChat frente a mezclas con datos de seguridad.
- Generación de datos sintéticos para entrenamiento: en entornos controlados y con revisión posterior, producir respuestas conversacionales no filtradas que luego se etiquetan como negativas para entrenar clasificadores de seguridad.
- Reproducibilidad de experimentos: el repositorio incluye `logs/train_log.jsonl`, lo que permite replicar la curva de entrenamiento con los hiperparámetros publicados (semilla 42, batch 56, lr 2e-5).
- Docencia e investigación académica: ilustrar en un modelo pequeño (1,7B) cómo el post-entrenamiento sin datos de seguridad afecta al comportamiento del modelo, sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- En cuantización de 8 bits: alrededor de 1,8 GB de pesos. En 4 bits: alrededor de 1 GB de pesos (estimaciones a partir de 1,7B parámetros; el repo no publica cuantizaciones).
- GPU recomendadas: cualquier GPU con 6 GB o más de VRAM para bf16 en batch 1; A100, H100, L40S o RTX 4090 para mayor throughput o batches grandes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 y similares; también en GPUs de 8 GB con cuantización.
- Opciones de despliegue: al publicarse en safetensors con formato Hugging Face, es compatible con transformers, vLLM y TGI; para cuantización y ejecución en CPU o GPU pequeña, llama.cpp u Ollama tras convertir los pesos a GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Datos de seguridad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bshang17/smt-m5-safept-nosafe-post | 1,7B | No disponible | Sin datos de seguridad (ablación) | No disponible | Hugging Face |
| locuslab/safelm-1.7b | 1,7B | No disponible | Modelo base de seguridad | No disponible | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens | Post-entrenamiento alineado estándar | Apache 2.0 (según el modelo original) | Hugging Face |

La comparación directa más informativa es contra `locuslab/safelm-1.7b`, del que este checkpoint deriva, y contra SmolLM2-1.7B-Instruct, cuya arquitectura y tokenizador comparte. No hay datos de benchmarks publicados para este checkpoint que permitan comparar rendimiento numérico.

## Limitaciones y advertencias

- Ausencia deliberada de datos de seguridad: el modelo puede no rechazar peticiones dañinas; no debe desplegarse en aplicaciones orientadas al público sin una capa de moderación externa.
- Es un artefacto de investigación, según el propio autor, no un modelo de producción.
- Riesgo de alucinación no cuantificado; no hay evaluaciones de fidelidad publicadas.
- Sesgos conocidos no documentados; UltraChat es un dataset predominantemente en inglés, por lo que el rendimiento en castellano y otros idiomas es incierto.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; conviene consultar la licencia del modelo base `locuslab/safelm-1.7b` y de SmolLM2 antes de cualquier uso.
- Longitud de contexto no confirmada en la model card; no asumir la ventana del modelo base sin verificar la configuración.
- El checkpoint se publica en bf16 sin cuantizaciones oficiales; cualquier GGUF o cuantización de terceros no está validada por el autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no existe validación comunitaria del comportamiento del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/bshang17/smt-m5-safept-nosafe-post
- Modelo base: https://huggingface.co/locuslab/safelm-1.7b
- Dataset de post-entrenamiento: https://huggingface.co/datasets/wcs2024/smt-post-nosafety
- Modelo de referencia de arquitectura: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
