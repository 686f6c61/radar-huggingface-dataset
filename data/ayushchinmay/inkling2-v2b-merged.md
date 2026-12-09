# ayushchinmay/inkling2-v2b-merged

## Resumen

Inkling2-v2b-merged es un checkpoint fusionado de pesos completos derivado de thinkingmachines/Inkling-2-Mini, un modelo multimodal de tipo image-text-to-text con arquitectura MoE. Lo publica el usuario ayushchinmay como resultado de un post-entrenamiento con LoRA restringido exclusivamente a las proyecciones de atención del text tower, aplicado en dos etapas de SFT sobre el modelo base. El checkpoint se presenta como la submission ganadora ("locked champion") de la pista ft-inkling de la competicion White Circle Halo.

El modelo resuelve el problema de adaptar un MoE multimodal ya cuantizado (expertos en NVFP4/MXFP8) sin degradar sus pesos, mediante una tecnica de fusion en streaming que solo reescribe las proyecciones de atención en BF16. El interés técnico reside en la metodología de fusion verificable: el autor documenta un recibo de integridad basado en la norma de Frobenius de la diferencia de pesos, que distingue una fusion correcta con redondeo a par más cercano (RNE) de una fusion dañada por truncamiento sub-ULP.

El checkpoint tiene 26.388.646.440 parámetros totales, un repositorio de 19,6 GB y licencia Apache 2.0. La model card se centra en la reproducibilidad del recetario y en la auditoría de benchmarks, con advertencias explícitas sobre solapamiento de datos y sesgos del juez de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text) con bloques de profundidad traducidos/bucleados; text tower transformer con atencion por proyecciones q_proj, k_proj, v_proj, relative_position_bias y o_proj en 24 capas |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos empaquetados en NVFP4/MXFP8 en el modelo base; atencion en BF16; tag 8-bit / modelopt |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un MoE multimodal con pipeline image-text-to-text y bloques de profundidad traducidos y bucleados. El post-entrenamiento aplica LoRA únicamente sobre las cinco proyecciones de atención por capa (q_proj, k_proj, v_proj, relative_position_bias, o_proj) del text tower, lo que suma 120 claves sobre 24 capas. Los hiperparámetros son r=16, lora_alpha=32, lora_dropout=0.0, sin RS-LoRA, con 7,7M parámetros de adaptador por etapa y semilla 37.

El recetario consta de dos etapas SFT. La etapa 1 usa data-a1 (66 filas), 3 épocas, LR 1e-4 y 27 pasos, con pérdida de entrenamiento final de 0,3181. La etapa 2 continúa desde el checkpoint fusionado de la etapa 1, usa data-v2 (510 filas), 1 época, LR 3e-5 y 64 pasos, con pérdida final de 0,1148. Cada etapa se pliega en el modelo base mediante la fusión en streaming de Halo (merge_peft_adapters.py --streaming), de modo que los expertos cuantizados nunca se descomprimen ni se reescriben. La verificación de integridad reporta ok=true (CLEAN_RNE), 120/120 claves de atención interpoladas, cero cambios en pesos no de atención, 53,86% de elementos modificados y una norma de Frobenius total de 1,7221, por encima del suelo de truncamiento BF16 de 0,356.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con trazas de cadena de pensamiento (la model card advierte que eliminar las trazas colapsa el rendimiento en MultiChallenge).
- Codificación agéntica y uso de herramientas (tool calling / function calling), etiquetado en la model card como agentic-coding y tool-use.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistencia de codificación agéntica en IDE: el modelo está entrenado específicamente para tool-use y coding, y su salto en HumanEval+ (de 61,0% a 72,0%) lo hace adecuado para autocompletado y resolución de tareas con llamadas a herramientas en entornos de desarrollo.
- Automatización de tareas sobre repositorios: la mejora en el conjunto Repo (de 22,0% a 70,0% en variantes de plantilla retenidas) sugiere utilidad para navegar y modificar código en repositorios reales con instrucciones en lenguaje natural.
- Agentes conversacionales con seguimiento de instrucciones: el modelo mantiene un 97,2% en el panel de evaluación y un 48,4% estricto en MultiChallenge, lo que lo hace viable para asistentes que deben sostener contexto multi-turno y cumplir restricciones.
- Evaluación y prototipado de pipelines de fusión de adaptadores: dado que el autor publica el recetario de reproducción y los scripts de evaluación, el checkpoint sirve como referencia para validar técnicas de merge en modelos MoE cuantizados.
- Investigación sobre post-entrenamiento eficiente: con solo 7,7M parámetros de adaptador por etapa y una GPU RTX PRO 6000 para reproducir el recetario en unos 27 minutos, es un caso práctico para estudiar LoRA de atención sobre modelos multimodales grandes.
- Tareas image-text-to-text: al heredar el pipeline multimodal del modelo base, puede emplearse en escenarios que combinen entrada de imagen y texto, aunque la model card no detalla evaluaciones específicas de visión.

## Benchmarks y rendimiento

| Suite | Stock (base) | v2b (B200, champion) | v2b-repro (RTX PRO 6000) |
|---|---|---|---|
| Coding /24 (semillas 37/107/271) | 9/24 (37,5%) | 21/24 (87,5%) — 21/21/21 | 22,33/24 (93,1%) — 21/23/23 |
| HumanEval+ /164 (T=0, 1024 tok) | 100/164 (61,0%) | 118/164 (72,0%) | 106/164 (64,6%) |
| Panel /60 (semillas 37/107/271) | 60/60 (100%) | 58,33/60 (97,2%) — 59/58/58 | 56,67/60 (94,4%) — 58/56/56 |
| Multi-IF /50 (laxo / estricto) | 70 / 68 | 56 / 54 | 54 / 52 |
| MultiChallenge /266 (estricto) | 148/266 (55,6%) | 123/254 (48,4%) | 117/266 (44,0%) |
| Repo /50 (variantes de plantilla retenidas) | 11/50 (22,0%) | 35/50 (70,0%) | 35,33/50 (70,7%) — 35/35/36 |

Notas de la model card: Coding, Panel, HumanEval+, Multi-IF, IFBench_test y MultiChallenge son conjuntos sin solapamiento con los datos de entrenamiento (auditoría exacta y de 13-gramas). Repo/50 son variantes de plantilla retenidas y no se mezclan con la cifra principal. MultiChallenge se puntúa en modo estricto con respuestas vacías como fallo; la tasa de corte es 8,27% para Stock, 15,35% para el champion y 20,68% para la reproducción. Tools/42 está en cuarentena por solapamiento de prompts y no se cita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 19,6 GB en safetensors, por lo que la inferencia en BF16 requiere al menos esa cifra más overhead de activaciones y KV cache.
- GPU recomendadas: el champion se evaluó en B200 y la reproducción del recetario se ejecutó en RTX PRO 6000 (unos 27 minutos para las dos etapas SFT y las dos fusiones en streaming).
- ¿Cabe en GPU de consumo? No disponible; con 26,4B parámetros totales y expertos en NVFP4/MXFP8, el despliegue en GPUs de consumo requeriría cuantización adicional no documentada.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles (tag endpoints_compatible); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ayushchinmay/inkling2-v2b-merged | 26,4B | no disponible | HumanEval+ 72,0%; Coding 87,5% | apache-2.0 | Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | HumanEval+ 61,0%; Coding 37,5% | no disponible | Hugging Face |
| Otros modelos de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar el checkpoint con su modelo base. No se dispone de datos de benchmarks ni especificaciones de terceros comparables en el material consultado.

## Limitaciones y advertencias

- La model card está truncada ("One continu..."), por lo que las limitaciones completas del autor no están disponibles.
- Riesgo de alucinación no cuantificado; el modelo hereda el comportamiento del base y no se documentan evaluaciones de factualidad.
- El rendimiento en MultiChallenge estricto cae respecto al base (48,4% frente a 55,6%), con una tasa de corte del 15,35%, lo que indica respuestas vacías o truncadas en una fracción relevante de casos.
- El autor advierte que eliminar las trazas de razonamiento (CoT-drop) colapsa el rendimiento en MultiChallenge; el modelo depende de generar trazas para tareas de instrucción compleja.
- La evaluación Tools/42 está en cuarentena por solapamiento de prompts y no debe citarse como evidencia de capacidad de tool calling.
- Los conjuntos Repo/50 son variantes de plantilla retenidas con posible solapamiento parcial de instrucciones (256/510 filas de entrenamiento comparten plantilla), por lo que su cifra no equivale a generalización limpia.
- La reproducibilidad de métricas no está garantizada: la columna repro reproduce el recetario, no los resultados del champion (por ejemplo, HumanEval+ 64,6% frente a 72,0%).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es de un tercero (thinkingmachines) y sus términos propios deben verificarse por separado.
- Idiomas soportados no documentados; no hay garantías de calidad multilingüe.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/ayushchinmay/inkling2-v2b-merged
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de SFT: https://huggingface.co/datasets/ayushchinmay/inkling2-v2b-sft-data
- Reproducción del recetario: https://huggingface.co/ayushchinmay/inkling2-v2b-repro
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
