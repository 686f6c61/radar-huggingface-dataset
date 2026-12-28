# alibayram/magibu-melez-304m

## Resumen

MagibuMelez 304M es un modelo de lenguaje de investigación entrenado desde cero sobre una arquitectura híbrida Mamba-3 / attention, publicado por alibayram en Hugging Face. Lo desarrolla el proyecto Magibu (Magibu AI Laboratuvarı) y está orientado principalmente al turco, con soporte secundario de inglés. El modelo tiene 304.379.316 parámetros y combina 15 capas Mamba-3 con 3 capas de atención global (capas 5, 11 y 17), lo que le permite mantener un estado recurrente de tamaño fijo y un KV cache restringido a solo 3 capas.

Es relevante porque documenta, de forma transparente, una arquitectura híbrida estado-espacio/atención a escala compacta (304M) con métricas de bits por byte y de pérdida en chat por token, además de publicar el código de modelado (`MagibuMelezForCausalLM`) y de entrenamiento dentro del propio repositorio. El modelo se inicia como punto de partida sobre los trabajos de Mamba-3 y atención desarrollados a partir de Gemma 3 270M y utiliza el tokenizador Magibu4 (construido sobre el de Gemma 4) con 204.800 tokens.

No obstante, las muestras de generación incluidas en la model card muestran errores factuales y de repetición notables (por ejemplo, atribuye mal la capitalidad o responde de forma incoherente a preguntas conversacionales), lo que sitúa al modelo en el estadio de artefacto de investigación y no de producto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 + attention global (MagibuMelezForCausalLM) |
| Parametros totales | 304.379.316 (embedding: 157.286.400, con cabeza de salida atada) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo indica bfloat16 en el ejemplo de uso; existen artefactos ONNX) |
| Idiomas soportados | tr, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

La arquitectura consta de 18 capas: 15 capas Mamba-3 y 3 capas de atención global en las posiciones 5, 11 y 17. La dimensión oculta es 768 y la MLP es de 2.048 con activación GeLU con puerta. Cada capa Mamba-3 tiene 4 cabezas de tamaño 256, estado de 256 con regla trapezoidal y estado complejo rotacional, y suma 3.746.828 parámetros por capa. Cada capa de atención global tiene 4 query heads y 1 KV head de tamaño 256 con RoPE θ = 1M, y suma 1.966.592 parámetros por capa. El vocabulario es de 204.800 tokens (tokenizador Magibu4). En inferencia, las capas Mamba mantienen un estado de tamaño fijo (h: 4 × 256 × 256) y solo crece el KV cache de las 3 capas de atención global; el prefill de Mamba se hace con su forma paralela O(L²), y se admite batch con padding por la izquierda.

El entrenamiento se realizó con pérdida de modelado de lenguaje estándar (siguiente token, cross-entropy), con el modelo completo entrenado conjuntamente: los embeddings usan SGD plano (norma de gradiente por fila ≤ 1) y el resto AdamW con calentamiento y decaimiento coseno. Después se aplicó un ajuste fino de chat/instrucciones con la misma pérdida, calculando el loss solo sobre las respuestas del modelo. El corpus total fue de 53.575.681 tokens, compuesto por bilge (47,5 %), hikaye (10,3 %), no_robots (6,4 %), tekrar (5,0 %, repetición de textos de preentrenamiento para mitigar el olvido), doktor (4,3 %), diyalog (3,5 %), sentetik_tr (1,1 %), hukuk (0,8 %), sentetik_en (0,6 %) e kimlik (0,2 %). El entrenamiento finalizó en el paso 1.635/1.635. El código de entrenamiento y de preparación de datos está incluido en el repositorio (`magibu_melez/`). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en turco e inglés con plantilla de chat propia (`<|turn>user ... <turn|> <|turn>model ...`).
- Conversación con plantilla de chat que, por defecto, inyecta un mensaje de sistema en turco al inicio del primer turno del usuario; se puede desactivar con `sistem_mesaji=False` o sustituir con `{"role": "system", ...}`.
- Inferencia con estado recurrente de tamaño fijo en las capas Mamba y KV cache reducido a 3 capas de atención, lo que limita el coste de memoria frente a un transformer completo.
- Soporte de batch con padding por la izquierda.
- Ejecución mediante `trust_remote_code=True` en transformers 5.x (arquitectura no integrada aún en transformers).
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Investigación sobre arquitecturas híbridas estado-espacio/atención: sirve como base reproducible para medir el efecto de sustituir capas de atención por bloques Mamba-3 a escala 304M, aprovechando los datos de bits/byte y pérdida de chat ya publicados.
- Experimento de coste de memoria: al mantener un estado fijo en Mamba y solo 3 capas de KV cache, permite estudiar el ahorro de memoria en secuencias largas y compararlo con un transformer convencional del mismo tamaño.
- Evaluación de tokenizadores con vocabulario grande para turco: el tokenizador Magibu4 (204.800 tokens) permite comparar la eficiencia de codificación de textos turcos frente a tokenizadores de 32K-64K.
- Prototipado académico de asistentes conversacionales en turco, con la plantilla de chat y el mensaje de sistema integrados, siempre con supervisión humana dada la tasa de error observada en las muestras.
- Experimentación con ajuste fino supervisado (SFT) sobre una base pequeña y económica de entrenar (304M parámetros y ~53,6M tokens de corpus), útil para estudiar recetas de datos en turco y el efecto de mezclar dominios (bilge, hikaye, doktor, hukuk).
- Benchmark de inferencia y despliegue: el repo incluye artefactos ONNX y safetensors, lo que facilita probar pipelines de exportación y medir latencia en distintos backends.
- Reproducción de la receta de entrenamiento completa: el código de modelado y de entrenamiento está en el repositorio, lo que permite replicar el pipeline de entrenamiento conjunto con SGD de embeddings + AdamW del resto.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Reporta en su lugar métricas de bits/byte sobre conjuntos no vistos (100 muestras por conjunto; menor es mejor) y pérdida por token de respuesta en chat:

| Conjunto | Inicio | Este modelo (paso 1.635) |
|---|---|---|
| tr_vikipedi (bits/byte) | 0.755 | 0.800 |
| tr_tatoeba (bits/byte) | 1.222 | 1.220 |
| tr_haber (bits/byte) | 1.142 | 1.188 |
| en_vikipedi (bits/byte) | 0.975 | 1.021 |
| sohbet_nll | 2.755 | 2.752 |
| sohbet_tr_nll | 2.848 | 2.493 |
| sohbet_sentetik_nll | 2.764 | 2.538 |
| sohbet_kimlik_nll | 2.011 | 2.125 |

Los datos muestran una mejora clara en la pérdida de chat en turco (de 2.848 a 2.493 en sohbet_tr_nll) y un empeoramiento en bits/byte sobre Wikipedia turca e inglesa respecto al punto de partida, lo que sugiere un desplazamiento de capacitación hacia el dominio conversacional. No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 304,4M de parámetros, en bfloat16 los pesos ocupan aproximadamente 0,61 GB, más el estado fijo de Mamba (4 × 256 × 256 por capa) y el KV cache de solo 3 capas de atención; el coste total es del orden de pocos gigabytes, muy por debajo de un transformer equivalente con KV cache en todas las capas.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en una RTX 3060 de 12 GB, RTX 4090 o incluso GPUs con 6-8 GB en cuantizaciones de menor precisión. Para lotes grandes o secuencias muy largas se recomiendan A10/A100/H100, aunque no es imprescindible.
- Cabe en consumer GPU: sí, previsiblemente en la mayoría de tarjetas con 8 GB o más en bf16.
- Opciones de despliegue: transformers 5.x con `trust_remote_code=True` (vía oficial documentada), además de artefactos ONNX presentes en el repositorio. No se documenta vLLM, llama.cpp ni Ollama; al no estar la arquitectura integrada en transformers, el soporte en backends de alto rendimiento es limitado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Arquitectura | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MagibuMelez 304M | 304.379.316 | Híbrida Mamba-3 + 3 capas attention global | no disponible | tr, en | apache-2.0 | HF (transformers con trust_remote_code, ONNX) |
| Gemma 3 270M | no disponible en la fuente | Transformer denso | no disponible | multilingüe (según fuente) | no disponible en la fuente | HF, integrado en transformers |
| Mamba-3 (modelos de referencia) | no disponible | Mamba-3 puro | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con Gemma 3 270M, del que el propio autor indica que partió su trabajo, y con implementaciones puras de Mamba-3; no se dispone de datos de parámetros, contexto ni rendimiento de esas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las muestras de generación en la model card muestran errores factuales graves (por ejemplo, afirmaciones incorrectas sobre capitales y población de Estambul) y bucles de repetición en inglés ("The capital of the country is Lyon…").
- El modelo exhibe deriva en identidad: en las respuestas sobre quién es, repite "Magibu AI Lab" en cadenas incoherentes, lo que apunta a un ajuste de identidad débil.
- Riesgo alto de alucinación y de respuestas incoherentes en preguntas abiertas; no debe usarse sin verificación humana en contextos de producción.
- Cobertura idiomática limitada a turco e inglés; el rendimiento en inglés es peor según los bits/byte (1.021 frente a 0.975 del punto de partida).
- La arquitectura no está integrada en transformers: requiere `trust_remote_code=True`, lo que implica ejecutar código Python del repositorio y un riesgo de seguridad en entornos no confiables.
- No hay soporte documentado de tool calling, agentes ni razonamiento multi-paso, por lo que no es adecuado para pipelines de automatización complejos.
- El tamaño del repositorio es de 29,3 GB, muy superior a lo esperado para 304M de parámetros, presumiblemente por artefactos ONNX y código adicional; hay que prever el espacio de descarga.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un modelo de investigación con calidad de generación deficiente, el uso comercial no está recomendado por razones de fiabilidad más que por restricciones legales.
- El ajuste fino de chat se hizo solo sobre respuestas del modelo y con un corpus de ~53,6M tokens, muy pequeño, lo que limita el conocimiento del mundo y la generalización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alibayram/magibu-melez-304m
- Gemma 3 270M (punto de partida citado): https://huggingface.co/google/gemma-3-270m
- Gemma 4 31B (origen del tokenizador y de la plantilla de chat): https://huggingface.co/google/gemma-4-31B
- Plantilla de chat de Gemma 4: https://huggingface.co/google/gemma-4-31B-it/blob/main/chat_template.jinja
