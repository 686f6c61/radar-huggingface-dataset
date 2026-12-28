# LeonidasTGBU/Temple-Small-Spark-X2.6-4B-Neutrino

## Resumen

Temple-Small-Spark-X2.6-4B-Neutrino es un ajuste fino (finetune) del modelo base XHToken/Spark-X2.6-4B, publicado por el usuario de Hugging Face LeonidasTGBU el 28 de diciembre de 2026. Se distribuye bajo licencia Apache 2.0 y se etiqueta dentro de las familias "temple-models", "runa-os", "supertern-v3.5" y "engram-v2", lo que sugiere un linaje de variantes experimentales del autor original del modelo base más que un lanzamiento corporativo.

El modelo destaca por su empaquetado en 8 bits mediante la variante SuperTern-v3.5 vq4d_256, que reduce el peso de 8,274 GB en BF16 a 1,688 GB (un factor de 4,90x) con una similitud coseno media de 0,9474 respecto al modelo original. Según la model card, la variante mantiene o mejora ligeramente el rendimiento del base en tres benchmarks de razonamiento (ARC-Challenge, PIQA y WinoGrande) y reduce la NLL en un conjunto de validación SFT de 1,53869 a 1,40923.

Es relevante ahora porque combina un ajuste fino con una compresión agresiva a 8 bits manteniendo el rendimiento, y porque incluye artefactos adicionales llamativos (un módulo "Engram" y un borrador especulativo `dflash_drafter.pt`) que apuntan a técnicas de memoria de contexto y decodificación especulativa. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de la consulta, y la información pública es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (inferido del linaje Spark-X2.6-4B; no detallada en la model card) |
| Parametros totales | 1.310.599.680 (según metadatos del Hub); la model card y el tag indican 4B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (SuperTern-v3.5 vq4d_256); tag 8-bit |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, custom_code |

Nota: existe una discrepancia entre los parámetros reportados por el Hub (1.310.599.680) y la denominación "4B" del modelo y su variante de 1,688 GB; la documentación no aclara la causa.

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del transformer subyacente (número de capas, cabezas de atención, tipo de atención o tokenizador). Se sabe que es un finetune del modelo base XHToken/Spark-X2.6-4B, etiquetado con "custom_code" en el Hub, lo que implica que requiere cargar código personalizado para su uso.

El entrenamiento o procesado aplicado es una cuantización/compresión SuperTern-v3.5 en la variante vq4d_256 (cuantización vectorial de 4 dimensiones y 256 niveles, según la nomenclatura), que reduce los pesos de 8,274 GB en BF16 a 1,688 GB manteniendo una similitud coseno media de 0,9474. La model card menciona además un módulo "Engram" (con métricas L2 al activarlo y desactivarlo) y un borrador especulativo `dflash_drafter.pt` con MSE convergido (2,89746 en base frente a 0,01038 en v1), lo que sugiere decodificación especulativa o una memoria externa. Los detalles de datos de entrenamiento, número de tokens, composición del dataset y si se usó RLHF o DPO no están disponibles.

## Capacidades

- Generación de texto y razonamiento de sentido común, evidenciado por las métricas en ARC-Challenge, PIQA y WinoGrande.
- Evaluación de conocimiento y razonamiento científico (ARC-Challenge) con 37,54% (acc_norm).
- Razonamiento físico cotidiano (PIQA) con 67,68% (acc_norm).
- Resolución de ambigüedad en lenguaje natural (WinoGrande) con 59,67% (acc).
- Capacidad de ajuste fino SFT sobre un conjunto de validación "Riemann-8K-SFT", reflejada en la reducción de NLL.
- Soporte de decodificación especulativa mediante el artefacto `dflash_drafter.pt` (MSE 0,01038).
- Módulo de memoria "Engram" con comportamiento medido (453 hits en la métrica L2).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Modo pensamiento (thinking): no disponible.

## Casos de uso

- Evaluación comparativa de cuantización: utilizar el modelo para evaluar el impacto de SuperTern-vq4d_256 frente al original Spark-X2.6-4B en ARC/PIQA/WinoGrande, validando si la compresión 8-bit mantiene o mejora el rendimiento.
- Inferencia en entornos con memoria limitada: la variante de 1,688 GB permite desplegar el modelo en hardware con menos VRAM que la versión BF16 de 8,274 GB, adecuada para prototipos experimentales en GPUs consumer.
- Investigación en decodificación especulativa: al incluir `dflash_drafter.pt`, serviría como banco de pruebas para medir ganancias de latencia de la decodificación especulativa en modelos cuantizados.
- Investigación en memoria tipo "Engram": útil para experimentos sobre mecanismos de memoria externa o lookup residual, con métricas L2 reportadas de activado frente a desactivado.
- Base para ajuste fino posterior: la licencia Apache 2.0 permite derivar y ajustar el modelo en experimentos propios sin restricciones comerciales significativas.
- Reproducción de resultados: usar el modelo para replicar las 3 benchmarks del sweep de la model card y verificar las deltas (+0,34 pp en ARC, +0,27 pp en PIQA, +0,16 pp en WinoGrande).
- Experimentos de compresión e investigación: análisis de la relación entre similitud coseno (0,9474) y pérdida de rendimiento en tareas downstream.

## Benchmarks y rendimiento

Datos reportados en la model card del autor (Before = modelo base; After = v1):

| Benchmark / Metrica | Before (Base) | After (v1) | Delta |
|---|---:|---:|---|
| ARC-Challenge (`acc_norm`) | 37.20% | 37.54% | +0.34 pp |
| PIQA (`acc_norm`) | 67.41% | 67.68% | +0.27 pp |
| WinoGrande (`acc`) | 59.51% | 59.67% | +0.16 pp |
| Macro 3 benchmarks | 54.71% | 54.96% | +0.26 pp |
| NLL Held-Out (`Riemann-8K-SFT`) | 1.53869 | 1.40923 | -0.12946 |
| `true_test_kl` | no disponible | 0.17617 | no disponible |
| L2 Engram (on vs off, vis-0) | 2.31387 | 0.78913 | 453 hits; umbral 2.30413 |
| `dflash_drafter.pt` MSE | 2.89746 | 0.01038 | no disponible |
| Tamano (SuperTern vq4d_256) | 8.274 GB (BF16) | 1.688 GB | 4.90x menor |

No se han publicado resultados de benchmarks adicionales fuera de los presentados en la model card.

## Requisitos de hardware

- VRAM estimada en inferencia: ~1,7 GB de pesos en 8 bits (SuperTern vq4d_256) más overhead de activaciones y KV cache; se estima un consumo total de 2-3 GB en inferencia típica, aunque no se proporciona medición directa.
- GPU recomendadas: no disponibles en la documentación; dado el tamaño, cualquier GPU con ≥4 GB de VRAM debería ser suficiente (RTX 3060, RTX 4060, RTX 4070, RTX 4090, A100, H100).
- GPU consumer: sí, cabe en GPUs consumer modernas de 8 GB o más.
- Despliegue: el modelo requiere `custom_code`; el formato de pesos no es GGUF estándar y no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI. La carga probablemente requiera `transformers` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles; la inclusión de `dflash_drafter.pt` sugiere una optimización de latencia en decodificación, pero sin números publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (macro 3 bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Temple-Small-Spark-X2.6-4B-Neutrino | 4B (1.310.599.680 segun Hub) | no disponible | 54.96% | Apache 2.0 | HF, 0 descargas |
| XHToken/Spark-X2.6-4B | 4B (nominal) | no disponible | 54.71% | no disponible | HF |
| Temperatura del autor / otros derivados Temple-Small | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en benchmarks de conocimientos: ARC-Challenge 37,54% y PIQA 67,68% indican que el modelo no es competitivo en conocimiento factual o razonamiento complejo.
- Riesgo de alucinación: no evaluado; sin datos de TruthfulQA o similares.
- Idiomas: no se declara soporte multilingüe; probablemente entrenado solo en inglés, aunque no está confirmado.
- Discrepancia entre parámetros del Hub (1.310.599.680) y la etiqueta "4B": revisar la configuración del modelo antes de confiar en la nomenclatura.
- Requiere `custom_code` y `trust_remote_code=True`, con el riesgo de seguridad asociado a la ejecución de código del autor; sin auditoría pública.
- Modelo sin tracción: 0 descargas y 0 likes, publicado el mismo día de la consulta; es un artefacto experimental sin validación comunitaria.
- El módulo Engram y el borrador especulativo añaden complejidad de despliegue; no hay documentación de cómo cargarlos en producción.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las métricas y el hecho de ser un finetune experimental no garantizan calidad para producción.
- La cuantización SuperTern-v3.5 vq4d_256 es un formato propietario del autor; la interoperabilidad con herramientas estándar no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LeonidasTGBU/Temple-Small-Spark-X2.6-4B-Neutrino
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B (referencia citada en la model card y en los tags)
