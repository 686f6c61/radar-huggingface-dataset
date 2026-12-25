# davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4

## Resumen

Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4 es un repositorio de Hugging Face publicado por el usuario davetha que, segun su model card, se encuentra en estado de "build in progress": el archivo de pesos `.rad` se subira cuando la compilacion termine. Se trata de una cuantizacion en formato IQ4R-V4 de un modelo denominado Swift-Qwen4-35B-A3B, con un drafter MTP (multi-token prediction) integrado.

Por el nombre se deduce que el modelo base pertenece a la familia Qwen4 y tiene una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos (el sufijo A3B), aunque el repositorio no aporta model card tecnica ni datos verificables sobre entrenamiento, contexto o licencia. La variante Radiance IQ4R-V4 esta pensada para GPUs donde la version DFlash2 no funciona todavia, como RDNA3 sobre Radiance 2.9.0.

Su relevancia es limitada y practica: sirve como referencia para usuarios que ejecutan modelos MoE cuantizados en GPUs de consumo AMD (RDNA3) o CDNA2, pero al no haber pesos publicados ni informacion tecnica detallada, no es evaluable ni desplegable en produccion en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (inferida del sufijo A3B); detalles no disponibles |
| Parametros totales | 35.000 millones (inferido del nombre) |
| Parametros activos | 3.000 millones (inferido del sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4R-V4 (formato .rad) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | .rad (proprietario de Radiance); pesos no publicados aun |

## Arquitectura y entrenamiento

La unica informacion disponible indica que el modelo base es Swift-Qwen4-35B-A3B, un MoE de 35B parametros totales y 3B activos, y que esta variante incorpora un "built-in MTP drafter", es decir, un cabezal de prediccion multi-token pensado para decodificacion especulativa. La cuantizacion aplicada es IQ4R-V4, un esquema de 4 bits con calibracion, empaquetada en el formato `.rad` de Radiance.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF/DPO ni sobre innovaciones adicionales. El propio autor indica que el archivo de pesos no esta subido todavia, por lo que no es posible inspeccionar la arquitectura real ni el tokenizador.

## Capacidades

- Generacion de texto: capacidad esperada por ser un LLM de la familia Qwen, pero no verificada en este repositorio.
- Razonamiento, codigo y matematicas: no disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales: decodificacion especulativa mediante drafter MTP integrado (segun la model card).

## Casos de uso

- Inferencia en GPUs AMD RDNA3: la variante esta disenada especificamente para GPUs donde DFlash2 no funciona todavia, como RDNA3 con Radiance 2.9.0, lo que la hace adecuada para entornos de prueba en hardware AMD de consumo.
- Evaluacion de cuantizaciones IQ4R-V4: util para comparar la calidad de la cuantizacion de 4 bits frente a otras variantes del mismo modelo base en un pipeline de experimentacion.
- Decodificacion especulativa con MTP: el drafter integrado permite medir ganancias de throughput frente a decodificacion autoregresiva estandar en entornos con VRAM limitada.
- Despliegue en CDNA2: la comunidad Launch80 se centra en ejecutar modelos en GPUs de consumo y CDNA2, por lo que este repositorio encaja en flujos de inferencia local en ese hardware.
- Prototipado de agentes con modelo MoE ligero: los 3B parametros activos permiten, en teoria, latencias bajas en tareas de generacion interactiva, aunque no hay datos publicados que lo confirmen.
- Uso como referencia de build: al estar en estado "build in progress", el repositorio sirve para seguir el proceso de compilacion y publicacion de pesos `.rad` de la comunidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un MoE de 35B en cuantizacion de 4 bits suele requerir del orden de 18-22 GB de VRAM, pero esta cifra no procede de la model card y debe tomarse con cautela.
- GPU recomendadas: el autor menciona explicitamente GPUs RDNA3 (Radiance 2.9.0) y la comunidad Launch80 se orienta a GPUs de consumo y CDNA2. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada; depende de que el formato `.rad` y el runtime Radiance soporten la GPU en cuestion.
- Opciones de despliegue: runtime Radiance (formato `.rad`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4 | 35B totales / 3B activos (inferido) | no disponible | no disponible | pesos no publicados aun |
| Modelo base Swift-Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible en la informacion proporcionada |
| Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4-DFlash2 | 35B totales / 3B activos (inferido) | no disponible | no disponible | referenciado en la model card, sin datos |

No se dispone de informacion suficiente para comparar con alternativas de otras familias (Llama, Mistral, DeepSeek, etc.) en parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- El repositorio esta en estado "build in progress": el archivo `.rad` con los pesos no esta subido, por lo que el modelo no es desplegable actualmente.
- No hay licencia declarada, lo que impide conocer las restricciones de uso comercial.
- No hay model card tecnica: se desconocen contexto, idiomas, datos de entrenamiento y benchmarks.
- El formato `.rad` es especifico de Radiance, lo que limita su portabilidad a otros runtimes (vLLM, llama.cpp, Ollama, TGI).
- La cuantizacion IQ4R-V4 puede degradar la calidad frente a los pesos originales en tareas de razonamiento y codigo; no hay evaluaciones publicadas que lo cuantifiquen.
- Riesgo de alucinacion y sesgos: no evaluables con la informacion disponible.
- El nombre del modelo sugiere una familia Qwen4, pero no hay confirmacion oficial en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/davetha/Swift-Qwen4-35B-A3B-Radiance-IQ4R-V4
- Discord de la comunidad Launch80: https://discord.gg/launch80
