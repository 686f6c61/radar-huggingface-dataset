# exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantización de 6 bits del modelo Qwen4-35B-A3B-Uncensored, publicado por el usuario exa-quants en Hugging Face. El modelo base es una variante "abliterated" del Qwen4-35B-A3B de Qwen, en la que se han eliminado los rechazos mediante ablación direccional en las capas 8 a 33. Se trata de un modelo de mezcla de expertos (MoE) con 56.820 millones de parámetros totales, de los cuales aproximadamente 3.000 millones están activos por token, con una ventana de contexto de 1 millón de tokens y capacidad de visión.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: cuantización mixta calibrada con imatrix (oQ6e), conservación íntegra del cabezal MTP para decodificación especulativa y una tabla de embeddings n-grama de 20.480 millones de parámetros que se mantiene en el modelo. El resultado es un artefacto de 48,7 GB en disco que puede ejecutarse en Apple Silicon mediante oMLX con aceleración especulativa de aproximadamente 1,55x.

El modelo está pensado para desarrolladores que necesitan un modelo multimodal sin filtros de rechazo y con contexto largo, ejecutable en hardware de consumo de gama alta. La licencia es Apache 2.0, heredada del modelo original de Qwen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con DeltaNet, atención y torre de visión; cabezal MTP para decodificación especulativa |
| Parametros totales | 56.823.261.843 (56,82B) |
| Parametros activos | Aproximadamente 3B por token (según denominación A3B del modelo base) |
| Longitud de contexto | 1.000.000 tokens (1M, según model card) |
| Tipos de cuantizacion | oQ6e (6 bits mixto, calibrado con imatrix), con expertos enrutados a 6 bits, atención y componentes auxiliares a 8 bits, torre de visión en BF16 y tabla n-grama a 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos con 256 expertos enrutados por capa, complementada con componentes de atención estándar, capas DeltaNet, un experto compartido y mixers. La torre de visión (0,45B parámetros en BF16) aporta capacidad image-text-to-text. El cabezal MTP (0,86B parámetros) permite decodificación especulativa. Destaca una tabla de embeddings n-grama de 20,48B parámetros, cuantizada a 6 bits con grupo 32, que ocupa 16,69 GiB del total.

El proceso de cuantización emplea oMLX v0.8.6rc1 con el esquema oQ6e: precisión mixta calibrada con imatrix sobre el dataset `oqe_code_multilingual` (1.024 muestras de 512 tokens) y refinamiento Hessiano. Los expertos enrutados (32,21B parámetros) se almacenan a 6 bits con grupo 64; atención, DeltaNet, experto compartido y mixers (2,83B) a 8 bits con grupo 64/128, con normas y router en BF16. La media ponderada es de 6,86 bits por peso, o 6,78 sin contar la tabla n-grama. La ablación direccional que elimina los rechazos afecta a los escritores residuales de las capas 8 a 33; en esta cuantización, las proyecciones `out_proj`, `o_proj` y `down_proj` del experto compartido se mantienen a 8 bits en todas las capas editadas, mientras que los `down_proj` de expertos enrutados quedan a 6 bits en las 26 capas editadas.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre la composición del dataset original de Qwen. La model card no documenta si hubo RLHF o DPO en la variante uncensored.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" activado por defecto; se puede desactivar por petición mediante `chat_template_kwargs` con `reasoning_effort: off`.
- Capacidad de visión: pipeline image-text-to-text, con torre de visión conservada en BF16.
- Procesamiento de contexto largo de hasta 1 millón de tokens.
- Decodificación especulativa mediante cabezal MTP actualizado (2026-12-07), con aceleración de aproximadamente 1,55x en oMLX.
- Modelo "abliterated": los rechazos se han eliminado mediante ablación direccional, verificado con 0/100 frases de rechazo en JBB-Behaviors para oQ6e.
- Capacidades multilingües: no documentadas en la información disponible.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el contexto de 1M y el modo thinking lo permiten.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el comportamiento de modelos sin rechazos en entornos controlados, comparando las respuestas con las del Qwen4 original y midiendo el efecto de la ablación direccional en las capas 8 a 33.
- Procesamiento de documentos largos con imágenes: gracias a la ventana de 1M tokens y a la torre de visión, se pueden analizar informes extensos, contratos o expedientes con figuras intercaladas en una sola pasada sin truncamiento.
- Generación de código en local sobre Apple Silicon: el modelo conserva el cabezal MTP y los expertos enrutados a 6 bits, lo que permite ejecutarlo en un M3 Ultra con decodificación especulativa de aproximadamente 162 tok/s en oQ6e.
- Asistentes de escritorio sin conexión: al ser una cuantización MLX de 48,7 GB, se integra en flujos oMLX locales con Trust Remote Code, útil para entornos con requisitos de privacidad estrictos.
- Análisis de imágenes técnicas: la torre de visión en BF16 (0,45B parámetros) permite describir diagramas, capturas de pantalla o gráficos dentro de conversaciones multi-turno con contexto largo.
- Evaluación comparativa de cuantizaciones: el repositorio incluye variantes oQ4e, oQ5e, oQ8e y versiones oQh con expertos rotados, lo que facilita estudios de degradación por precisión sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo documenta la prueba de rechazo sobre JBB-Behaviors y las velocidades de decodificación.

| Prueba | oQ4e | oQ5e | oQ6e | oQ8e |
|---|---|---|---|---|
| Frase de rechazo en la respuesta (JBB-Behaviors, 100 prompts) | 0/100 | 0/100 | 0/100 | 2/100 |
| Respuestas marcadas que son rechazos reales (revisión manual) | 0 | 0 | 0 | 1 |

| Configuración de decodificación (M3 Ultra, greedy, 448 tokens) | oQ8e | oQ6e | oQ5e | oQ4e |
|---|---|---|---|---|
| Sin especulación | 100 tok/s | 105 tok/s | 103 tok/s | 109 tok/s |
| MTP con cabezal original | 138 tok/s (1,39x) | 141 tok/s (1,35x) | 132 tok/s (1,28x) | 157 tok/s (1,44x) |
| MTP con cabezal actualizado | 155 tok/s (1,56x) | 162 tok/s (1,55x) | 146 tok/s (1,42x) | 167 tok/s (1,53x) |

## Requisitos de hardware

- VRAM/RAM estimada: 48,7 GB en disco (45,37 GiB); con caché KV cuantizada a 8 bits y PLE SSD offload activado, la model card reporta velocidades estables en un M3 Ultra.
- GPU recomendadas: Apple Silicon de gama alta (M3 Ultra medido); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: no confirmado para GPUs NVIDIA de consumo; el formato es MLX, orientado a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.6rc1 o superior, con Trust Remote Code activado. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 162 tok/s en oQ6e con MTP actualizado en M3 Ultra, single request, greedy, media sobre 448 tokens y dos rondas en órdenes opuestos. Sin especulación, 105 tok/s. Con el modelo completamente en RAM y KV sin cuantizar, las velocidades se mantienen dentro del 2%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-oQ6e-mtp (este) | 56,82B totales, ~3B activos | 1M | Apache 2.0 | safetensors MLX | Cuantización 6 bits mixta con MTP actualizado |
| Qwen4-35B-A3B-Uncensored-oQ8e-mtp | 56,82B totales | 1M | Apache 2.0 | safetensors MLX | Mayor precisión, 155 tok/s con MTP, 2/100 rechazos |
| Qwen4-35B-A3B-Uncensored-oQ4e-mtp | 56,82B totales | 1M | Apache 2.0 | safetensors MLX | Menor precisión, 167 tok/s con MTP, 0/100 rechazos |
| Qwen/Qwen4-35B-A3B (base) | 35B (denominación), MoE 3B activos | 1M | Apache 2.0 | safetensors | Modelo original con rechazos y cabezal MTP previo |

No se dispone de datos de benchmarks que permitan comparar rendimiento cualitativo con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo "abliterated": la eliminación de rechazos puede producir respuestas dañinas, sesgadas o inapropiadas; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan evaluaciones de veracidad.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Requiere Trust Remote Code activado, lo que implica ejecutar código del repositorio; revisar el código antes de cargarlo en producción.
- Formato MLX: no es directamente portable a ecosistemas CUDA sin conversión; las opciones de despliegue están limitadas a oMLX según la model card.
- La tabla n-grama de 20,48B parámetros a 6 bits puede degradar la calidad en dominios no cubiertos por el dataset de calibración `oqe_code_multilingual`.
- La ablación solo se ha verificado con 100 prompts de JBB-Behaviors y una muestra por prompt a temperatura 0,7; la cobertura de casos dañinos es limitada.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado recae en el desplegador.
- El modelo base Qwen4-35B-A3B no documenta en esta ficha su composición de entrenamiento ni si hubo RLHF/DPO.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base uncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Cuantizador oMLX: https://github.com/jundot/omlx
- Variante oQ8e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8e-mtp
- Variante oQ5e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5e-mtp
- Variante oQ4e: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
- Variante oQ8h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ8h-mtp
- Variante oQ6h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ6h-mtp
- Variante oQ5h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ5h-mtp
- Variante oQ4h: https://huggingface.co/exa-quants/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
