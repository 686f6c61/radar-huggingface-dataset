# jedi-95/Qwen4-35B-A3B-FITQ2

## Resumen

Qwen4-35B-A3B-FITQ2 es una cuantización de pesos publicada por el usuario independiente jedi-95 en Hugging Face. El identificador indica que se deriva de una familia Qwen4 con arquitectura de mezcla de expertos (MoE), 35 000 millones de parámetros totales y aproximadamente 3000 millones de parámetros activos por token, sometida a una cuantización de precisión muy reducida denominada "FITQ2" (presumiblemente de 2 bits, por el sufijo Q2). El autor no proporciona información sobre el proceso de cuantización, el modelo base exacto ni los datos de evaluación.

La relevancia de este repositorio es limitada pero de interés para la comunidad de inferencia en local: las cuantizaciones de modelos MoE grandes a 2 bits permiten, en teoría, ejecutar modelos de decenas de miles de millones de parámetros en hardware de consumo, reduciendo el peso en disco de un modelo de ~70 GB en bf16 a algo del orden de 8-10 GB. Sin embargo, la model card está prácticamente vacía (solo el bloque de licencia), no hay descargas ni likes, y no se documenta ningún benchmark ni método de cuantización.

El repositorio se publicó y actualizó el 31 de diciembre de 2026, y se distribuye bajo licencia Apache 2.0. Para cualquier uso en producción sería necesario verificar la procedencia del modelo base y medir empíricamente la degradación introducida por la cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), inferida del identificador "35B-A3B"; arquitectura interna no disponible |
| Parametros totales | 35 000 millones (aprox., según identificador del repositorio) |
| Parametros activos | 3000 millones (aprox., según identificador del repositorio) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | "FITQ2" (cuantizacion propietaria/no documentada, presumiblemente 2 bits) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El identificador del repositorio sugiere una arquitectura de tipo mezcla de expertos con 35 000 millones de parámetros totales y unos 3000 millones activos por token, patrón habitual en la familia Qwen MoE. No obstante, la model card no incluye ninguna descripción de la arquitectura, el número de capas, la dimensión de la atención, el número de expertos ni el mecanismo de enrutamiento.

Tampoco hay información sobre el entrenamiento: ni número de tokens, ni composición del dataset, ni si se emplearon técnicas de alineación como RLHF o DPO. La única información técnica implícita es que se trata de una cuantización agresiva ("FITQ2") del modelo base, sin que se describa el algoritmo de cuantización, los grupos de pesos, si es solo de pesos o también de activaciones, ni si se realizó calibración. No se documenta ninguna innovación técnica más allá de la propia cuantización.

## Capacidades

- Generación de texto: capacidad esperable por procedencia de la familia Qwen, no verificada en este repositorio.
- Razonamiento y matemáticas: no documentado.
- Generación de código: no documentado.
- Tool calling / function calling: no documentado.
- Uso como agente y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas.
- Capacidades especiales (modo de pensamiento con etiquetas think, visión, audio): no documentadas.
- No se incluye ninguna plantilla de chat ni ejemplo de inferencia.

## Casos de uso

- Evaluación experimental de cuantizaciones extremas: usar este repositorio como caso de estudio para medir la degradación de calidad de un MoE de 35B cuantizado a 2 bits frente al modelo base, comparando perplejidad y Exact Match en tareas de referencia.
- Investigación sobre compresión de MoE: analizar cómo la cuantización afecta la selección de expertos y la distribución de activaciones en un modelo con solo ~3B parámetros activos.
- Prototipado en máquinas de consumo: probar si un modelo de esta familia cabe y es usable en una GPU de 12-16 GB, dado el peso reducido de una cuantización de 2 bits.
- Pruebas de inferencia en CPU con llama.cpp o similar, si el autor publica en el futuro versiones en GGUF (actualmente no disponibles).
- Referencia para desarrolladores que comparen la relación calidad/tamaño entre cuantizaciones Q2, Q4 y Q8 del mismo modelo base.
- No es adecuado para casos de uso en producción sin validación previa, ya que no hay benchmarks ni documentación de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 35B parámetros a 2 bits, el peso sería de aproximadamente 8-10 GB; con overhead de KV cache, se estima un consumo mínimo de 12-16 GB, aunque no hay datos publicados.
- GPU recomendadas: no disponible. Por tamaño teórico, GPUs consumer de 16 GB (RTX 4080, RTX 5070 Ti) o 24 GB (RTX 4090) podrían ser suficientes, y GPUs de datacenter (A100 40/80 GB, H100) sobran.
- Cabe en GPU consumer: probablemente sí en GPUs de 16 GB o más, condicionado al soporte del formato de cuantización.
- Opciones de despliegue: no disponible. Solo serían aplicables motores que soporten el formato "FITQ2" publicado por el autor, que no está documentado. No hay versiones GGUF verificadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FITQ2 | 35B totales / ~3B activos | No disponible | Sin benchmarks | Apache 2.0 | Hugging Face (repo individual) |
| Modelo base Qwen4-35B-A3B (presunto) | 35B / ~3B activos | No disponible | No disponible | No disponible | No verificado en esta ficha |
| Qwen3-30B-A3B (generación anterior) | 30,5B / ~3,3B activos | 128K (según documentación pública) | Muy alto en su categoría | Apache 2.0 | Hugging Face oficial |
| Otros MoE cuantizados a 2 bits de la comunidad | Variable | Variable | Variable, sin garantía | Variable | Repositorios comunitarios |

La comparación con el modelo base no es posible con los datos disponibles; la comparación con Qwen3-30B-A3B se ofrece solo como referencia de la categoría, no como equivalencia demostrada.

## Limitaciones y advertencias

- Model card vacía: no hay documentación del modelo base, del proceso de cuantización ni de resultados de evaluación.
- Riesgo de alucinación elevado esperable: las cuantizaciones a 2 bits suelen degradar de forma significativa el razonamiento, el código y el seguimiento de instrucciones, aunque no hay mediciones publicadas para este repositorio.
- Procedencia no verificada: el autor es un usuario individual sin historial de descargas ni likes; conviene comprobar que el modelo base es realmente el que sugiere el nombre.
- Licencia: Apache 2.0 declarada, pero la cadena de licencias depende del modelo base, no documentado aquí.
- Idiomas: no se especifican; el soporte multilingüe no está garantizado.
- Formato de pesos no documentado: puede requerir código de carga específico del autor, lo que limita la integración con vLLM, llama.cpp, Ollama o TGI.
- Sin plantilla de chat ni guía de prompt: no se conoce el formato correcto de instrucciones.
- No apto para producción sin validación empírica y sin confirmar el cumplimiento de la licencia del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jedi-95/Qwen4-35B-A3B-FITQ2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
