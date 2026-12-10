# Max77788990/Qwen4-35B-A3B-German-Fix-LoRA

## Resumen

Qwen4-35B-A3B German Fix LoRA es un adaptador LoRA de atención desarrollado por el usuario Max77788990 sobre el modelo base Qwen/Qwen4-35B-A3B. Su propósito es concreto y acotado: reducir la filtración de palabras en inglés y caracteres CJK dentro de respuestas generadas en alemán, un problema documentado en el repositorio del modelo base (QwenLM/Qwen4 issue #15). No es un modelo completo, sino un adaptador PEFT de 22.179.840 parámetros (0,1 GB) que se aplica sobre los pesos del modelo base.

El adaptador se distribuye en dos formatos: safetensors para su uso con transformers o Unsloth, y GGUF f16 para cargarlo dinámicamente con `llama.cpp --lora`. El autor incluye además un script de fusión para generar pesos combinados con Strata, que eliminan el coste de inferencia del adaptador en tiempo de ejecución. La licencia es Apache 2.0, heredada del modelo base.

La relevancia de esta ficha radica en que documenta una técnica de corrección lingüística post-entrenamiento mediante ORPO sobre un modelo multimodal grande, con evaluación A/B emparejada y benchmarks de regresión de capacidades. Es un ejemplo práctico de cómo un adaptador pequeño puede corregir un sesgo idiomático específico sin degradar el rendimiento general del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA de atención sobre transformer MoE (modelo base Qwen4-35B-A3B) |
| Parametros totales | 22.179.840 (adaptador LoRA) |
| Parametros activos | no disponible (depende del modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF f16 para el adaptador; el modelo base soporta UD-Q6_K_XL y Engram Q8_0 en las pruebas |
| Idiomas soportados | alemán (de); controles en inglés y código |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (f16), script de fusión para Strata |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención, es decir, modifica únicamente las proyecciones de atención del transformer subyacente, dejando intactas las capas MLP y la cabeza de salida. Esta elección es deliberada: el autor indica que el problema de filtración de inglés y CJK se origina en el mecanismo de atención, y que un adaptador de solo atención corrige la mayoría de las palabras en inglés sin tocar otras capacidades. El entrenamiento se realizó con ORPO (Odds Ratio Preference Optimization), una técnica de alineación que combina preferencias y ajuste supervisado en un solo paso, y se usó Unsloth para el entrenamiento eficiente.

El adaptador se entrenó sobre 78 prompts de evaluación que no se usaron para entrenamiento: 62 en alemán (22 de evaluación reservada y 40 no usados) y 16 de control (inglés, código y traducción). La evaluación se realizó en `llama.cpp` b13017 con el modelo base cuantizado UD-Q6_K_XL más Engram Q8_0, con muestreo de producción y thinking activado. El adaptador se puede apilar con el adaptador LPFchan v3.0 (Qwen4-35B-A3B-Multilingual-Fix-LoRA) en un mismo servidor `llama.cpp`, y ambos corrigen partes complementarias del problema: LPFchan amortigua la capa de salida y elimina casi por completo CJK y cirílico, mientras que este LoRA de atención elimina la mayoría de palabras en inglés.

## Capacidades

- Corrección de filtración lingüística: reduce palabras en inglés y caracteres CJK dentro de respuestas en alemán, sin germanizar términos ingleses legítimos ni títulos de obras.
- Preservación de controles: las respuestas en inglés permanecen en inglés, el código y las traducciones no se alteran.
- Compatibilidad con thinking mode: el adaptador funciona con el modo de razonamiento del modelo base activado; las respuestas visibles mantienen su longitud aunque los completions sean un 13-17 % más largos por los tokens de pensamiento.
- Apilamiento con otros adaptadores: se puede cargar junto con LPFchan v3.0 en `llama.cpp` para corregir simultáneamente inglés, CJK y cirílico.
- Soporte multimodal heredado: el pipeline es image-text-to-text, por lo que el modelo base acepta imágenes y texto, aunque el adaptador se centra en la corrección lingüística del texto generado.
- Sin regresión de capacidades: los benchmarks públicos (MMLU-Pro, IFEval, BFCL v4, MGSM, MMMLU, Belebele) no muestran degradación significativa.

## Casos de uso

- Atención al cliente en alemán: el adaptador elimina palabras en inglés que se cuelan en respuestas de soporte técnico, mejorando la coherencia lingüística en conversaciones multi-turno con el modelo base.
- Generación de documentación técnica en alemán: en pipelines de documentación automatizada, el adaptador evita que términos ingleses sin traducir aparezcan en manuales y guías dirigidos a usuarios germanoparlantes.
- Traducción automática asistida: al no germanizar términos ingleses legítimos ni títulos de obras, el adaptador es adecuado para tareas de traducción donde se requiere preservar nombres propios y terminología establecida.
- Sistemas de respuesta a preguntas en alemán: en asistentes de conocimiento interno, el adaptador reduce la mezcla de idiomas en respuestas largas con contexto extenso, un problema frecuente en modelos multilingües.
- Evaluación de calidad lingüística: el adaptador sirve como referencia para investigar técnicas de corrección post-entrenamiento mediante ORPO sobre modelos MoE multimodales.
- Despliegue en producción con `llama.cpp`: al distribuirse en GGUF f16, se puede cargar dinámicamente con `--lora` en servidores `llama.cpp` sin recompilar el modelo base, con un coste de decodificación del 11 % que desaparece al fusionar los pesos con Strata.
- Investigación en alineación lingüística: el adaptador y su metodología de evaluación A/B emparejada son un caso de estudio para medir la eficacia de LoRAs de atención en la reducción de code-switching no deseado.

## Benchmarks y rendimiento

Resultados de la evaluación A/B emparejada del autor sobre 62 respuestas en alemán (prompts no usados en entrenamiento):

| Métrica (62 respuestas en alemán) | Base | Ronda 1 | Ronda 2 (esta release) |
|---|---:|---:|---:|
| Respuestas con al menos una palabra en inglés | 63 % | 23 % | 11 % (7/62) |
| Palabras en inglés por 1.000 palabras | 3,25 | 0,98 | 0,24 |
| Respuestas con caracteres CJK (por ejecución) | 14,5 | 1 | 1 |
| Respuestas con caracteres cirílicos (por ejecución) | 0 / 1 | 1 | 0 |

Verificación manual de los 7 aciertos de la ronda 2: 4 deslices reales (`symptoms`, `fewer`, `planned`, `lower`) y 3 términos ingleses legítimos ("Single Point of Failure", "National Bureau of Economic Research", el título "Death by Meeting"), más un carácter CJK dentro de una palabra alemana. Los errores reales quedan en 5 de 62 respuestas (8 %).

Resultados del apilamiento con LPFchan v3.0 (mismos 78 prompts, una muestra por prompt y brazo):

| 62 respuestas en alemán | Base | LPFchan v3.0 | Este LoRA | Ambos apilados |
|---|---:|---:|---:|---:|
| Respuestas con desliz real (lectura manual) | 44 (71 %) | 25 (40 %) | 11 (18 %) | 1 (2 %) |
| Respuestas con ≥ 1 palabra en inglés (automático) | 58 % | 44 % | 19 % | 8 % |
| Palabras en inglés por 1.000 palabras | 3,17 | 2,22 | 0,54 | 0,24 |
| Respuestas con caracteres CJK | 22 | 2 | 3 | 0 |
| Caracteres cirílicos | 31 | 0 | 0 | 0 |
| Velocidad de decodificación vs. base (LoRA en runtime) | — | ±0 % | −11 % | −12 % |

Benchmarks de capacidad (15.564 respuestas, decodificación greedy, thinking off salvo la fila indicada):

| Benchmark (ítems) | Base | LPFchan v3.0 | Este LoRA | Ambos apilados |
|---|---:|---:|---:|---:|
| MMLU-Pro (700, 5-shot CoT) | 80,1 % | 79,7 % | 80,6 % | 79,6 % |
| IFEval (541, scorer de Google, prompt-level strict) | 78,6 % | 78,6 % | 80,4 % | 80,2 % |
| BFCL v4 (600, AST checker) | 80,8 % | 80,7 % | 81,7 % | 80,7 % |
| MGSM inglés (250, CoT) | 96,8 % | 96,8 % | 98,4 % | 97,2 % |
| MGSM alemán (250, CoT) | 91,2 % | 92,4 % | 90,0 % | 89,2 % |
| MGSM alemán, thinking on (250) | 92,8 % | 91,2 % | 90,8 % | 92,0 % |
| MMMLU alemán (700, 0-shot) | 71,1 % | 71,9 % | 72,9 % | 73,6 % * |
| Belebele alemán (600) | 90,2 % | 89,8 % | 93,2 % * | 92,8 % * |

\* significativo frente a base (McNemar p < 0,05). El resto de diferencias están dentro del ruido (±).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador por separado; depende del modelo base Qwen4-35B-A3B. El adaptador en sí ocupa 0,1 GB.
- GPU recomendadas: no disponibles en la información proporcionada. El modelo base MoE de 35B requiere GPUs de clase A100/H100 o configuraciones multi-GPU para cuantizaciones altas.
- Cabe en consumer GPU: no disponible. El adaptador es ligero, pero el modelo base condiciona el requisito.
- Opciones de despliegue: `llama.cpp` (con `--lora` para GGUF f16), transformers con PEFT, Unsloth, y fusión de pesos con Strata para eliminar el coste de runtime.
- Latencia y throughput: el LoRA en runtime cuesta un 11 % de velocidad de decodificación en `llama.cpp`; los pesos fusionados con Strata no añaden coste. Los completions son un 13-17 % más largos por los tokens de pensamiento, aunque la respuesta visible mantiene su longitud.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B German Fix LoRA (este) | LoRA de atención | 22,2 M (adaptador) | no disponible | apache-2.0 | Hugging Face, GGUF + safetensors |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | LoRA de capa de salida | no disponible | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | MoE multimodal | 35B (A3B activos) | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita a los adaptadores documentados en la model card. No se dispone de información sobre otros adaptadores correctivos de alemán para Qwen4-35B-A3B en la información proporcionada.

## Limitaciones y advertencias

- El adaptador no elimina por completo la filtración: en la ronda 2 quedan 5 de 62 respuestas con errores reales (8 %), y en el apilamiento con LPFchan queda 1 de 62 (2 %).
- El LoRA en runtime reduce la velocidad de decodificación un 11 % en `llama.cpp`; para producción de alta concurrencia conviene fusionar los pesos con Strata.
- Los completions son un 13-17 % más largos por los tokens de pensamiento; esto puede afectar a costes de inferencia y latencia en despliegues con thinking mode.
- La evaluación se realizó con una muestra limitada (62 respuestas en alemán, 78 prompts totales) y una sola muestra por prompt en el apilamiento, por lo que las tasas exactas tienen alta varianza; el autor recomienda leerlas como diferencias claras, no como tasas exactas.
- El adaptador está entrenado específicamente para alemán; no se ha evaluado su comportamiento en otros idiomas distintos de los controles de inglés y código.
- La licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones y sesgos del modelo base Qwen4-35B-A3B, que no se documentan en esta ficha.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación específico del adaptador ni restricciones adicionales de licencia más allá de la Apache 2.0.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Max77788990/Qwen4-35B-A3B-German-Fix-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Issue de referencia en QwenLM/Qwen4: https://github.com/QwenLM/Qwen4/issues/15
- Adaptador LPFchan v3.0: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
