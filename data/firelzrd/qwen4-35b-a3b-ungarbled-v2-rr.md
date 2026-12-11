# firelzrd/Qwen4-35B-A3B-Ungarbled-v2-RR

## Resumen

Qwen4-35B-A3B-Ungarbled-v2-RR es un derivado experimental del modelo base Qwen/Qwen4-35B-A3B de Alibaba Cloud, publicado por el usuario firelzrd. Se trata de una fusión (merge) que combina el modelo original con el LoRA Ungarbled-v2 de Cold-Serve Labs, orientado a reducir la fuga de caracteres de otros idiomas en las respuestas, y con una edición de pesos denominada RR (Repetition-Reduced) que pone a cero 1.048.576 pesos para mitigar los bucles de repetición en el modo de razonamiento.

El modelo conserva la arquitectura Mixture of Experts (MoE) del original, con 56.823.261.843 parámetros totales almacenados en safetensors y una ventana de contexto que no se detalla en la información disponible. La intervención RR consiste en anular las columnas de `self_attn.o_proj.weight` de la capa 39 correspondientes a las cabezas de atención 9 y 12, una receta propuesta en la discusión #130 del repositorio del modelo base.

La relevancia de esta ficha es doble: por un lado documenta un experimento de cirugía de pesos sobre un MoE de gran tamaño; por otro, el propio autor advierte que los efectos medidos se obtuvieron en un modelo distinto (un derivado Unbound) y que no se ha evaluado nada sobre estos pesos concretos. Debe tratarse, por tanto, como un artefacto de investigación y no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), sin capas en bucle; estructura idéntica al modelo base |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el autor menciona una build QEngine INT4 solo para las mediciones en otro modelo) |
| Idiomas soportados | no disponible en la ficha; los tags citan multilingual y japanese, y el LoRA base cubre JP-DE-FR-PL |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos. Sobre esa base se aplican dos modificaciones. La primera es la fusión del LoRA Ungarbled-v2 (Cold-Serve Labs), que consta de 311 módulos LoRA que cubren atención, atención lineal, expertos compartidos y `lm_head`; la fusión se realiza como `W += (alpha/r) * B @ A` en float32 y se redondea a BF16, conservando de media el 96,8 % del delta tras el redondeo. La segunda es la edición RR: en la capa 39 (última capa, atención completa) se anulan las columnas de `self_attn.o_proj.weight` [2048, 4096] asociadas a las cabezas 9 y 12 (256 columnas cada una, rangos `[2304, 2560)` y `[3072, 3328)`); las columnas correspondientes del LoRA se anularon antes de la fusión para que los ceros permanezcan.

No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El autor indica que esta no es una arquitectura de capas en bucle y que la estructura es exactamente la del original. El SHA-256 del tensor original antes de la edición es `9f9e420e6983f777dee924e51865c4d90cfa784d8a80f28ffa3dee6268765b27`.

## Capacidades

- Generación de texto y razonamiento con modo thinking, heredado del modelo base Qwen4-35B-A3B.
- Procesamiento image-text-to-text según los tags del repositorio (entrada multimodal imagen y texto).
- Soporte multilingüe, con énfasis declarado en japonés y cobertura del LoRA base para JP, DE, FR y PL.
- Mitigación de bucles de repetición en el razonamiento mediante la edición RR.
- Reducción de fugas de caracteres de otros idiomas en las respuestas (efecto esperado del LoRA Ungarbled-v2).
- Tool calling y function calling: no confirmado explícitamente en la información disponible, aunque se heredaría del modelo base.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre cirugía de pesos en MoE: el modelo sirve como artefacto reproducible para estudiar el efecto de anular cabezas de atención concretas en la última capa sobre la estabilidad del razonamiento.
- Evaluación de técnicas anti-bucle: útil para replicar y contrastar la receta de la discusión #130 con detectores de repetición propios en lugar de fiarse de las cifras del autor.
- Experimentos de fusión de LoRA: permite analizar la supervivencia del delta tras el redondeo a BF16 (96,8 % de media) en un modelo de 56,8 mil millones de parámetros.
- Generación multilingüe con control de fugas: en escenarios de narrativa o atención al cliente en japonés donde se quiera medir la tasa de caracteres de otros idiomas que se cuelan en la respuesta.
- Pruebas de robustez en conversaciones agénticas largas: el modelo está pensado para reducir la repetición en cadenas de razonamiento extensas, por lo que encaja en bancos de prueba de agentes de codificación.
- Base para comparativas controladas: al compartir estructura con Qwen4-35B-A3B, permite aislar el efecto de las modificaciones frente al original en el mismo pipeline de evaluación.
- Docencia y divulgación: ejemplo práctico de cómo se documenta una intervención sobre pesos y de por qué las mediciones en un derivado no se extrapolan automáticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks generales sobre estos pesos. El autor solo reporta mediciones realizadas en un modelo distinto (firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR, build QEngine INT4 con el LoRA fusionado solo en los módulos BF16):

| Metrica | Modelo de medida | Original | Con edicion RR | Con RR + Ungarbled-v2 |
|---|---|---|---|---|
| Bucles de repeticion (12 conversaciones agénticas x 2, sampler por defecto) | Unbound | 67 % | 29 % | 8 % (2/24) |
| Fugas de otros idiomas en cuentos japoneses (caracteres han que el japonés no codifica) | Unbound | 24/64 (38 %) | no medido | 8/64 (12,5 %), p = 0,002 |

Advertencia del propio autor: una sola sesión como origen de todos los bucles, muestras pequeñas, detectores heurísticos y un modelo diferente. Nada se ha medido sobre los pesos de este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el repositorio ocupa 113,7 GB, por lo que se necesita al menos esa cantidad de memoria, lo que exige múltiples GPU o una GPU de 141 GB como la H200.
- Cuantización: no se documentan builds cuantizadas para este repositorio; el autor solo menciona una build QEngine INT4 para las mediciones en otro modelo.
- GPU recomendadas: para BF16, varias A100 80 GB o H100 80 GB; una sola H100 o H200 de 141 GB podría alojarlo si el runtime lo permite.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) en BF16; requeriría cuantización agresiva no documentada.
- Despliegue: transformers es la librería declarada; no se confirman vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 56,8 mil millones (safetensors) | no disponible | referencia sin las modificaciones | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA | no disponible | no disponible | reduce fugas de idioma, sin RR | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR | no disponible | no disponible | 8 % de bucles y 12,5 % de fugas en las mediciones del autor | Apache-2.0 | Hugging Face |
| Este modelo (Ungarbled-v2-RR) | 56,8 mil millones | no disponible | sin medir sobre estos pesos | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Estado no verificado: el autor declara explícitamente que el modelo está sin probar y que los efectos se midieron en un derivado distinto y en una build que no es byte-idéntica a este repositorio.
- Sin benchmarks generales: no hay datos de MMLU, HumanEval, GSM8K ni similares sobre estos pesos; no se puede afirmar que la calidad se mantenga.
- Riesgo de degradación por la ablación: anular dos cabezas de atención de la última capa puede afectar a capacidades no medidas, y no se documenta una evaluación de regresión.
- Bucles de repetición: la mitigación es parcial incluso en el modelo donde se midió (8 % de bucles, no cero).
- Fugas de idioma: la reducción medida es de 38 % a 12,5 %, no de eliminación total.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.
- Alucinación: sin datos específicos; se hereda el comportamiento del modelo base, no evaluado aquí.
- Licencia Apache-2.0: permite uso comercial, pero al ser un artefacto experimental sin validación conviene tratarlo con cautela en producción.
- Idiomas: la ficha no lista idiomas oficialmente; las capacidades multilingües se infieren de los tags y del LoRA base.
- Metodología de medición débil: una sola sesión como fuente de bucles, muestras pequeñas y detectores heurísticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Ungarbled-v2-RR
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Ungarbled-v2: https://huggingface.co/Cold-ServeLabs/Qwen4-35B-A3B-Ungarbled-v2-JP-DE-FR-PL-LoRA
- Discusión #130 (idea de ablación de cabezas): https://huggingface.co/Qwen/Qwen4-35B-A3B/discussions/130
- Derivado Unbound con mediciones: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-Ungarbled-v2-RR
- Derivado Unbound-RR: https://huggingface.co/firelzrd/Qwen4-35B-A3B-Unbound-RR
- Modelo Unbound original: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Cold-Serve Labs: https://huggingface.co/Cold-ServeLabs
- Max77788990 (LoRA German-Fix): https://huggingface.co/Max77788990
