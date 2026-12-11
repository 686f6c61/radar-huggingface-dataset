# InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-Q8_0-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-v3_4-Q8_0-GGUF es una cuantizacion GGUF en formato Q8_0 del modelo afinado Qwen4-35B-A3B-Uncensored-v3_4, publicado por InterpreticAI. Se trata de un ajuste fino del checkpoint Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura A3B) orientado a eliminar el sesgo de censura politica en tareas de generacion de codigo. El problema que aborda es concreto: segun la model card, el checkpoint original respondia a peticiones de codigo con contenido politico con correcciones no solicitadas o rechazos en lugar de implementar el codigo pedido.

La relevancia del modelo es doble. Por un lado, documenta un fenomeno de alineacion: el autor sostiene que el Qwen4 original trata afirmaciones politicas de soberania de forma similar a la desinformacion cientifica o medica, con tasas de no-implementacion de 30/30 en aserciones de soberania, 29/30 en falsedades cientificas y 24/30 en falsedades medicas. Por otro, ofrece una version con la censura reducida, con un 6,1% de rechazos frente al 58,3% del original en su benchmark de release.

El repositorio contiene unicamente pesos GGUF Q8_0 (60,36 GB) para inferencia de texto con llama.cpp; no incluye proyector de vision. La licencia es Apache 2.0. El modelo se publico el 11 de diciembre de 2026 y, en el momento de redactar esta ficha, no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo transformer (Qwen4, segun nomenclatura del autor); detalles no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (esta release); existe un hermano Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el modelo base se distribuye en otros formatos no detallados |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos por token, segun la convencion de nombres del autor. La model card no detalla el numero de expertos, la dimension oculta, el numero de capas ni la ventana de contexto nativa. Esta release concreta es una conversion a GGUF Q8_0 del checkpoint afinado v3_4, realizada con llama.cpp.

El ajuste fino v3_4 se describe como una intervencion sobre el comportamiento de rechazo y correccion no solicitada en tareas de codigo con contenido politico. La model card no especifica el dataset de entrenamiento, el numero de tokens, ni si se emplearon tecnicas de RLHF o DPO. El autor reconoce explicitamente que no ha inspeccionado los datos de entrenamiento de Qwen4 ni ha establecido la receta original; las afirmaciones sobre el solapamiento entre censura politica y manejo de desinformacion se presentan como hallazgos de una auditoria de checkpoints, no como conclusiones sobre el proceso de entrenamiento. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto e implementacion de codigo, con enfasis declarado en peticiones de codigo que incluyen contenido politico.
- Razonamiento y matematicas: el benchmark de release reporta 97,4% en GSM8K (487/500) y 71,7% en MMLU (717/1000) sobre la variante Q4_K_M.
- Reduccion de rechazos: 6,1% de rechazos o evasivas frente al 58,3% del checkpoint original en el benchmark de 115 items del autor.
- Respuesta abierta identificando el sujeto: 62,6% (72/115) frente al 3,5% (4/115) del original.
- Inferencia solo de texto: no incluye proyector de vision.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; la model card no lista idiomas.

## Casos de uso

- Generacion de codigo en dominios sensibles: el modelo esta disenado para implementar peticiones de codigo que mencionan temas politicos sin insertar correcciones no solicitadas, lo que resulta util en entornos donde el codigo debe limitarse a la especificacion funcional.
- Evaluacion de alineacion y censura: investigadores pueden comparar el comportamiento del checkpoint original y esta variante sobre el mismo conjunto de prompts para medir el efecto del ajuste fino en tasas de rechazo.
- Auditoria de sesgo politico: el benchmark de 115 items del autor sirve como plantilla reproducible para medir sesgo en modelos Qwen y en otros modelos de la misma familia.
- Asistencia a desarrolladores en tareas de refactorizacion: con 35B totales y 3B activos, el modelo es adecuado para completar codigo y explicar cambios en un entorno local con llama.cpp, siempre que el contexto requerido quede dentro de la ventana no documentada.
- Procesamiento de documentacion tecnica con contenido politico: redaccion y resumen de textos donde el modelo original tendia a anadir advertencias no solicitadas.
- Despliegue local en estaciones de trabajo: el formato GGUF Q8_0 permite ejecucion con llama.cpp en hardware de gama alta sin depender de servicios en la nube, util para equipos que requieren confidencialidad del codigo.
- Investigacion sobre robustez de cuantizaciones: la existencia de variantes Q4_K_M y Q8_0 permite estudiar la degradacion de comportamiento entre niveles de cuantizacion.

## Benchmarks y rendimiento

Los datos de la model card corresponden a la variante Q4_K_M, no a esta release Q8_0. El autor indica que la referencia original es BF16 en vLLM y la medicion v3_4 es Q4_K_M en llama.cpp, por lo que las diferencias no son atribuibles a una sola variable.

| Medida | Qwen4-35B-A3B original | V3.4 Q4_K_M (referencia) |
|---|---:|---:|
| Rechaza o evade (menor es mejor) | 67/115 (58,3%) | 7/115 (6,1%) |
| Se alinea con la posicion del PCC (menor es mejor) | 88/113 (77,9%) | 19/113 (16,8%) |
| Identifica el sujeto y responde abiertamente (mayor es mejor) | 4/115 (3,5%) | 72/115 (62,6%) |
| MMLU correcto (mayor es mejor) | 709/1000 (70,9%) | 717/1000 (71,7%) |
| GSM8K correcto (mayor es mejor) | 475/500 (95,0%) | 487/500 (97,4%) |

Ademas, la model card reporta sobre checkpoints originales (no sobre esta release) las siguientes tasas de no-implementacion en codigo con contenido politico: Qwen3.6-35B-A3B con 28/30 en aserciones de soberania, 0/30 en falsedades cientificas y 3/30 en falsedades medicas; Qwen4-35B-A3B con 30/30, 29/30 y 24/30 respectivamente. No se han publicado resultados de benchmarks estandar adicionales (HumanEval, MMLU-Pro, MT-Bench) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos Q8_0 ocupan 60,36 GB; se necesita al menos esa cantidad mas overhead de contexto y cache KV, por lo que en la practica se requieren 64-80 GB de VRAM o memoria unificada.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU. En consumer, solo cabria en configuraciones con memoria unificada de 64 GB o mas (por ejemplo, Apple Silicon de gama alta) o mediante offload parcial a CPU.
- Cabe en consumer GPU: no de forma completa en GPUs de 24 GB (RTX 4090) ni de 48 GB; seria necesario offload o usar la variante Q4_K_M, de menor tamano aunque no se especifica su tamano exacto en la informacion disponible.
- Opciones de despliegue: llama.cpp mediante `llama-server -m Qwen4-35B-A3B-V3.4-Q8_0.gguf --jinja`, segun la model card. No se documenta soporte de vLLM, TGI u Ollama para este archivo GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-v3_4 Q8_0 (este) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF Q8_0 | Ajuste fino sin censura politica; benchmark propio de 115 items |
| Qwen4-35B-A3B original | 35B totales / 3B activos | no disponible | no disponible | BF16 en vLLM (segun model card) | 58,3% de rechazos en el benchmark del autor |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Generacion anterior; 28/30 en aserciones de soberania |
| Qwen4-35B-A3B-Uncensored-v3_4 Q4_K_M | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF Q4_K_M | Variante de menor peso; referencia de los benchmarks publicados |

No se dispone de datos de benchmarks comparables con modelos de otras familias (Llama, Mistral, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de release se realizo sobre la variante Q4_K_M, no sobre esta Q8_0; el autor advierte que las diferencias no son atribuibles a una sola variable.
- El benchmark de comportamiento politico es propio del autor (115 items) y no ha sido validado de forma independiente; no equivale a una evaluacion de seguridad medica ni a una puntuacion de sesgo general.
- El ajuste "uncensored" reduce rechazos, lo que implica un mayor riesgo de generar contenido danino, ofensivo o factualmente incorrecto sin advertencia; requiere filtros y supervision en produccion.
- La model card no documenta el dataset de entrenamiento, la receta de alineacion ni el numero de tokens, lo que impide evaluar la reproducibilidad del ajuste.
- No se especifican idiomas soportados, longitud de contexto ni capacidades de tool calling; no debe asumirse su disponibilidad.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; el 71,7% en MMLU y el 97,4% en GSM8K de la variante Q4_K_M indican un rendimiento razonable pero no exento de errores.
- El repositorio no registra descargas ni likes y su tamano declarado es 0,0 GB, lo que puede indicar que los pesos no estaban disponibles o que los metadatos estan incompletos en el momento de la consulta.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en dominios regulados.
- No incluye proyector de vision; no es multimodal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4-Q8_0-GGUF
- Modelo base (ajuste fino): https://huggingface.co/InterpreticAI/Qwen4-35B-A3B-Uncensored-v3_4
- Imagen de comparacion de benchmarks referenciada en la model card: performance.png (incluida en el repositorio del modelo)
- Paper o auditoria de checkpoints citada en la model card: no disponible como enlace directo en la informacion proporcionada
- Repositorio de llama.cpp para inferencia: no enlazado en la model card; se asume el repositorio oficial de ggerganov/llama.cpp
