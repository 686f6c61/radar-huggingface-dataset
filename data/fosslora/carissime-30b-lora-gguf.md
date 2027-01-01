# fosslora/Carissime-30B-LoRA-GGUF

## Resumen

Carissime-30B-LoRA-GGUF es el conjunto de adaptadores LoRA cuantizados en formato GGUF publicados por el usuario fosslora a partir del LoRA original de Indexnusrefather, titulado Carissime-30B-LoRA-Safetensors (9,86 GB). Se trata de un ajuste fino orientado a roleplay y escritura creativa realizado sobre el modelo base Muse Glimmer 1.5 30B Uncensored, y no de un modelo completo: los archivos GGUF contienen únicamente los pesos del adaptador y deben aplicarse sobre una cuantización GGUF del modelo base.

El repositorio ofrece cuatro variantes de cuantización (Q8_0, Q6_K, Q4_K y r256-Q3_K) con rangos de LoRA de 300 y 256, con tamaños que van de 2,18 GB a 0,72 GB. Esta reducción de peso permite aplicar el efecto del ajuste fino en llama.cpp con un coste de memoria adicional bajo, algo relevante para despliegues en GPUs de consumo.

El modelo está etiquetado en inglés y distribuido bajo licencia Apache 2.0. El interés actual del repositorio reside en la forma de publicación: el autor documenta métricas de fidelidad del adaptador cuantizado frente al LoRA completo (Top-1 y retención del efecto), un enfoque poco habitual y útil para evaluar hasta qué punto se puede comprimir un LoRA sin degradar su comportamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (adaptador LoRA sobre Muse Glimmer 1.5 30B Uncensored) |
| Parámetros totales | no disponible (el nombre indica 30B para el modelo base; no verificado) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0, Q6_K y Q5_1, Q4_K e IQ4_NL, Q3_K (rango 256) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (adaptadores LoRA para llama.cpp) |

Detalle de los archivos publicados:

| Archivo | Precisión | Rango | Tamaño | Top-1 | Efecto conservado |
|---|---|---|---|---|---|
| Q8_0 | Q8_0 | 300 | 2,18 GB | 99,9 % | >99,99 % |
| Q6_K | Q6_K y Q5_1 | 300 | 1,61 GB | 99,7 % | 99,99 % |
| Q4_K | Q4_K e IQ4_NL | 300 | 1,15 GB | 98,9 % | 99,9 % |
| r256-Q3_K | Q3_K | 256 | 0,72 GB | 95,9 % | 99,1 % |
| Sin LoRA (referencia) | — | — | — | 60,8 % | 0 % |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base Muse Glimmer 1.5 30B Uncensored ni el procedimiento de entrenamiento del LoRA original (datos utilizados, número de tokens, técnicas como RLHF o DPO). Lo que sí se detalla es la metodología de cuantización del adaptador: se aplican rangos de LoRA de 300 (o 256 en la variante Q3_K) y se cuantizan las matrices del adaptador a precisión Q8_0, Q6_K, Q4_K o Q3_K manteniendo el rango indicado.

Las métricas de fidelidad se midieron en llama.cpp sobre 2.472 tokens de respuestas breves de roleplay, incluyendo el razonamiento interno (etiquetas think), con un modelo base cuantizado IQ3_XS. "Top-1" indica la frecuencia con la que la variante cuantizada elige el mismo token siguiente que el LoRA completo; "efecto conservado" mide cuánto de la diferencia que introduce el LoRA completo frente al modelo sin adaptador permanece tras la cuantización. El adaptador omite las matrices de visión del original porque, según la model card, nunca fueron entrenadas y no introducen cambios.

## Capacidades

- Generación de texto en inglés orientada a roleplay y escritura creativa.
- Modificación del comportamiento del modelo base mediante un adaptador LoRA desacoplado, aplicable o retirable sin cambiar los pesos principales.
- Compatibilidad con el ecosistema llama.cpp (aplicación de LoRA en tiempo de carga mediante `--lora`).
- Uso conjuntado con el modelo base Muse Glimmer 1.5 30B Uncensored, que incluye modo de razonamiento (etiquetas think) según la evaluación descrita.
- Capacidades del LoRA cuantizado medidas frente al original: retención de efecto del 99,9 % en Q4_K, 99,99 % en Q6_K y 99,1 % en r256-Q3_K.
- No se documentan soporte de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Roleplay interactivo en local con llama.cpp: cargando el LoRA Q4_K (1,15 GB) sobre una cuantización GGUF del modelo base se obtiene el estilo de Carissime en un servidor local (`llama-server`), con un coste de memoria añadido inferior a 1,2 GB.
- Escritura creativa y narrativa conversacional: el ajuste está orientado a respuestas breves de personaje y generación de ficción en inglés, aplicable en herramientas de escritura asistida ejecutadas en máquinas con recursos limitados.
- Sustitución dinámica de estilos en un mismo despliegue: al ser un LoRA separado del modelo base, permite servir distintas personalidades o estilos cambiando el adaptador, sin recargar los pesos del modelo principal.
- Experimentación con cuantización de adaptadores: las métricas Top-1 y de efecto conservado por variante permiten estudiar el compromiso tamaño/fidelidad y validar metodologías de compresión de LoRA en tareas concretas.
- Despliegue en GPU de consumo: la variante Q4_K o r256-Q3_K reduce el consumo de VRAM añadido de forma notable frente al LoRA original de 9,86 GB en safetensors, facilitando su uso en equipos domésticos.
- Evaluación comparativa de calidad de adaptadores: los datos de la model card (incluida la línea base sin LoRA, con un 60,8 % de Top-1) sirven como referencia para medir cuánto aporta realmente un LoRA de roleplay sobre el modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica únicamente métricas de fidelidad de la cuantización del adaptador, reproducidas en el apartado de especificaciones:

| Variante | Top-1 vs LoRA completo | Efecto conservado |
|---|---|---|
| Q8_0 | 99,9 % | >99,99 % |
| Q6_K | 99,7 % | 99,99 % |
| Q4_K | 98,9 % | 99,9 % |
| r256-Q3_K | 95,9 % | 99,1 % |
| Sin LoRA | 60,8 % | 0 % |

Medición realizada en llama.cpp sobre 2.472 tokens de respuestas breves de roleplay, con base IQ3_XS y sin las matrices de visión del original.

## Requisitos de hardware

- VRAM adicional para el adaptador LoRA: entre 0,72 GB (r256-Q3_K) y 2,18 GB (Q8_0), que se suman a la VRAM requerida por el modelo base.
- El modelo base (Muse Glimmer 1.5 30B Uncensored) no se ha cuantificado en esta ficha; el tamaño de sus pesos y su VRAM asociada no están disponibles en la información proporcionada. El propio autor sugiere una cuantización i1-Q4_K_M (mradermacher) como base.
- GPU recomendadas: no disponible. El autor no incluye recomendaciones de GPU; el tamaño del adaptador lo hace compatible con GPUs de consumo en cuanto a memoria adicional, pero la viabilidad global depende del modelo base.
- Despliegue: llama.cpp / llama-server con la opción `--lora`; para PEFT o transformers se deben usar los archivos safetensors originales del LoRA de Indexnusrefather.
- Latencia y throughput: no disponibles.
- Nota: la cuantización de referencia de las mediciones es IQ3_XS, lo que sugiere un escenario de despliegue con memoria muy ajustada, pero no se especifican resultados de velocidad.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño del artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|
| fosslora/Carissime-30B-LoRA-GGUF | LoRA cuantizado (GGUF) | 0,72–2,18 GB | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Indexnusrefather/Carissime-30B-LoRA-Safetensors | LoRA original (safetensors) | 9,86 GB | Apach… (no especificada en esta ficha; se asume la del repositorio citado) | Hugging Face |
| Indexnusrefather/Carissime-30B-GGUF | Modelo fusionado (merged) en GGUF | no disponible | no disponible | Hugging Face |
| OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored | Modelo base | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de las métricas de fidelidad de cuantización indicadas.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo autónomo: sin una cuantización GGUF compatible del modelo base Muse Glimmer 1.5 30B Uncensored en llama.cpp, los archivos no son utilizables.
- El modelo base está etiquetado como "Uncensored": no se documentan los filtros de seguridad aplicados ni los riesgos asociados a contenido sensible o inapropiado.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de precisión; el ajuste está orientado a roleplay y escritura creativa, no a tareas de precisión.
- Idioma: solo se declara inglés; el rendimiento en castellano u otros idiomas no está documentado.
- Beneches de compresión: la variante r256-Q3_K pierde un 4,1 % de Top-1 frente al LoRA completo y conserva el 99,1 % del efecto, por lo que no es equivalente a las variantes Q6_K/Q8_0.
- Las matrices de visión del modelo original se excluyen del adaptador y no están entrenadas: no hay capacidad multimodal utilizable.
- Licencia Apache 2.0 en este repositorio, pero debe verificarse la compatibilidad con la licencia del modelo base y del LoRA original antes de un uso comercial.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta y fue creado el 1 de enero de 2027: es un artefacto reciente y poco validado por la comunidad.
- No se especifica la longitud de contexto del modelo base en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/fosslora/Carissime-30B-LoRA-GGUF
- LoRA original (safetensors): https://huggingface.co/Indexnusrefather/Carissime-30B-LoRA-Safetensors
- Modelo fusionado (merged GGUFs): https://huggingface.co/Indexnusrefather/Carissime-30B-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Muse-Glimmer-1.5-30B-Uncensored
- Cuantización GGUF del modelo base (mradermacher): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-i1-GGUF
- Descarga Q4_K: https://huggingface.co/fosslora/Carissime-30B-LoRA-GGUF/resolve/main/Carissime-30B-LoRA-Q4_K.gguf
- Descarga Q8_0: https://huggingface.co/fosslora/Carissime-30B-LoRA-GGUF/resolve/main/Carissime-30B-LoRA-Q8_0.gguf
- Descarga Q6_K: https://huggingface.co/fosslora/Carissime-30B-LoRA-GGUF/resolve/main/Carissime-30B-LoRA-Q6_K.gguf
- Descarga r256-Q3_K: https://huggingface.co/fosslora/Carissime-30B-LoRA-GGUF/resolve/main/Carissime-30B-LoRA-r256-Q3_K.gguf
