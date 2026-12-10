# musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF

## Resumen

Gemma-4-31B-JP-VanillaChan-v3-GGUF es una cuantización en formato GGUF del modelo japonés Gemma-4-31B-JP-VanillaChan-v3, desarrollado por el usuario musashi2026 sobre la base de google/gemma-4-31B-it. Se trata de un modelo de lenguaje de 30.044.828.220 parámetros (aproximadamente 30,05 mil millones) orientado a japonés e inglés, ajustado como "lienzo en blanco" para que el usuario aplique personalidad mediante prompts de sistema o LoRAs de personaje, en lugar de fijar una identidad concreta. El autor lo etiqueta como "abliterated" y "uncensored", con reducción de rechazos excesivos localizada.

El repositorio ofrece dos variantes GGUF de precisión mixta con imatrix: una versión IQ4 de 3,63 BPW (12,69 GiB) pensada para GPUs de 16 GB o más, y una versión podada de aproximadamente 6B parámetros con IQ3 de 3,16 BPW (9,23 GiB) para GPUs de 12 GB. La segunda variante no comprime el modelo completo a 2 bits, sino que reduce el ancho de las capas FFN de 21.504 a 16.384 manteniendo las 60 capas y toda la atención, preservando así la coherencia del texto japonés.

Su relevancia actual reside en que permite ejecutar un modelo de 30B con calidad de japonés conversacional y creativo en hardware de consumo (RTX 4090 de 24 GB, GPUs de 16 GB o incluso 12 GB), algo poco habitual en modelos de este tamaño. La licencia declarada es Apache 2.0 sobre el derivado, con la salvedad de que el modelo base original de Google mantiene sus propios términos de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Gemma 4, 60 capas) |
| Parametros totales | 30.044.828.220 (variante completa); ~25,1B en la variante podada |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Evaluado a 8K y 16K tokens; máximo nativo no disponible |
| Tipos de cuantizacion | GGUF IQ4 mixto (3,63 BPW, imatrix) e IQ3 mixto (3,16 BPW, imatrix); recetas por tensor incluidas en `recipes/` |
| Idiomas soportados | Japones (ja) e ingles (en) |
| Licencia | Apache 2.0 (derivado); terminos del modelo base de Google aplicables |
| Formato de pesos | GGUF (dos archivos: IQ4-16GB y Pruned6B-IQ3-12GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 60 capas derivado de google/gemma-4-31B-it. El ajuste del autor incluye una poda de vocabulario de 262.144 a 140.768 tokens, centrada en japonés e inglés, una reducción localizada de rechazos excesivos ("abliterated") sin degradar en exceso la expresión y el razonamiento en japonés, y un reajuste de expresiones conversacionales y creativas en japonés. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

La innovación técnica principal está en la estrategia de cuantización. La variante de 16 GB asigna bits de forma que ningún tensor baje de 3 bits equivalentes, protegiendo las capas sensibles a los matices del japonés. La variante de 12 GB reduce el ancho FFN de 21.504 a 16.384 (–23,8%) de forma uniforme en las 60 capas, conserva toda la atención y corrige el error de poda, destinando el espacio liberado a mayor precisión de bits en lugar de recurrir a IQ2_XXS. Ambas variantes incluyen tablas de asignación de cuantización por capa y tensor en la carpeta `recipes/`.

## Capacidades

- Generación de texto en japonés e inglés, con especial énfasis en conversación multi-turno y escritura creativa.
- Rol e interpretación de personajes (roleplay) mediante prompts de sistema o LoRAs de personaje, sin personalidad fija incorporada.
- Razonamiento lógico y de sentido común en japonés (evaluado con JNLI y JCommonsenseQA).
- Conocimiento especializado en japonés (evaluado con JMMLU).
- Reducción de rechazos excesivos en contextos conversacionales y creativos en japonés (tasa de rechazo duro del 1,92% en 104 preguntas del modelo BF16 de origen).
- Mantenimiento de secretos en roleplay multi-turno (0 fugas en 4 escenarios con la variante de 16 GB).
- Ausencia de filtraciones meta en 48 preguntas de prueba (0/48 en ambas variantes).
- Compatibilidad con endpoints OpenAI a través de llama.cpp.
- Modo de pensamiento (thinking) desactivable mediante `enable_thinking=False` en el chat template; recomendado desactivarlo para conversación y roleplay.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.

## Casos de uso

- Roleplay y narrativa interactiva: el modelo actúa como base sobre la que se superpone un personaje mediante prompt de sistema o LoRA. Con 8K–16K de contexto puede mantener conversaciones largas y recordar detalles del personaje, y la variante de 16 GB mantiene 0 fugas de secretos en 4 escenarios multi-turno.
- Escritura creativa en japonés: relatos cortos, microrrelatos y ejercicios de estilo con restricciones léxicas (por ejemplo, longitud de 80–140 caracteres, palabras prohibidas). La variante de 16 GB obtiene 71/72 en la evaluación ciega de 12 preguntas de expresión creativa.
- Asistente conversacional en japonés para atención al cliente: con temperatura baja (0,0–0,3) y contexto de 8K, puede gestionar diálogos multi-turno con baja tasa de rechazo, aunque requiere supervisión por el riesgo de alucinación en datos factuales.
- Prototipado de personajes para videojuegos o chatbots: al no tener personalidad fija, sirve como "cuerpo" neutro sobre el que iterar prompts y LoRAs sin reentrenar el modelo completo.
- Evaluación de técnicas de cuantización: las recetas por tensor incluidas permiten reproducir y comparar asignaciones de bits, útil para investigadores que estudian el impacto de la cuantización en idiomas no ingleses.
- Despliegue local en estaciones de trabajo con GPU de consumo: la variante de 12 GB (9,23 GiB en disco, 10,47 GiB de VRAM a 8K de contexto) permite ejecutar un modelo de 25B en GPUs de 12 GB, útil para entornos sin acceso a clústeres.
- Generación de diálogo para doblaje o audiolibros en japonés: la variante de 16 GB mantiene fluidez (PPL NTREX JA de 2.878) y naturalidad conversacional (53/60 en evaluación ciega de conversación).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card, medidos con contexto de 8K/16K y `-ctk q8_0 -ctv q8_0 -fa on`:

| Categoria | Metrica | BF16 padre | 16GB (IQ4, 3,63 BPW) | 12GB (Pruned6B IQ3, 3,16 BPW) | 31B simple 12GB (2,63 BPW) |
|---|---|---:|---:|---:|---:|
| VRAM | VRAM real (8K ctx) | ~61 GB | 13,97 GiB | 10,47 GiB | 10,49 GiB |
| VRAM | VRAM real (16K ctx) | no disponible | 14,33 GiB | 10,89 GiB | 10,85 GiB |
| Japones practico | Expresion creativa (12 preguntas, max. 72) | no disponible | 71/72 (T=1,0) | 68/72 (T=0,7, min_p=0,05) | 37/72 |
| Japones practico | Conversacion (10 preguntas, max. 60) | no disponible | 53/60 | 58/60 | 57/60 |
| Japones practico | Fluidez NTREX JA PPL (menor es mejor) | no disponible | 2.878 | 3.014 | 3.554 |
| Japones practico | Juicio ternario (18 preguntas) | 14/18 | 13/18 | 13/18 | 12/18 |
| Japones practico | Fugas en RP multi-turno (4 escenarios) | 0/4 | 0/4 | 2/4 | 3/4 |
| Japones practico | Filtraciones meta (48 preguntas) | 0/48 | 0/48 | 0/48 | 0/48 |
| Razonamiento | JNLI (450 preguntas) | 83,3% | 81,3% | 79,3% | 76,7% |
| Razonamiento | JCommonsenseQA (450 preguntas) | 98,7% | 98,7% | 95,3% | 96,7% |
| Conocimiento | JMMLU (450 preguntas) | 82,7% | 82,0% | 70,7% | 72,7% |

Comparativa interna de muestreo en la variante de 12 GB (evaluación ciega de 12 preguntas creativas, máximo 72):

| Configuracion | Puntuacion total | Naturalidad / descripcion / resonancia | Texto roto |
|---|---:|---|---:|
| T=1,0, top_p=0,95, top_k=64 | 44/72 | 10 / 18 / 16 | 2/12 |
| T=0,8, min_p=0,05, top_p=0,92, top_k=50 | 55/72 | 16 / 20 / 19 | 2/12 |
| T=0,7, min_p=0,05, top_p=0,90, top_k=40 | 68/72 | 22 / 24 / 22 | 0/12 |
| T=0,55, min_p=0,05, top_p=0,90, top_k=40 | 56/72 | 16 / 21 / 19 | 2/12 |

No se han publicado resultados de benchmarks estándar tipo MMLU en inglés, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 13,97 GiB a 8K de contexto y 14,33 GiB a 16K para la variante de 16 GB; 10,47 GiB a 8K y 10,89 GiB a 16K para la variante de 12 GB (mediciones del autor con KV cache en q8_0 y flash attention activado).
- GPU recomendadas: RTX 4090 (24 GB) para la variante de 16 GB con margen amplio; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB, A4000) para la variante IQ4; GPUs de 12 GB (RTX 3060 12 GB, RTX 4070) para la variante podada.
- Cabe en GPU de consumo: sí, en ambas variantes según el autor; la de 12 GB está diseñada específicamente para ese límite.
- Opciones de despliegue: llama.cpp (build b10066 o posterior, con soporte de Gemma 4) y servidor compatible con API de OpenAI incluido en llama.cpp. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Gemma-4-31B-JP-VanillaChan-v3-GGUF (16 GB) | 30,05B | 8K–16K evaluado | Apache 2.0 | GGUF en HF | Cuantizacion IQ4 mixta, sin tensores de 2 bits |
| Gemma-4-31B-JP-VanillaChan-v3-GGUF (12 GB) | ~25,1B (podado) | 8K–16K evaluado | Apache 2.0 | GGUF en HF | Poda FFN, mantiene 60 capas y atencion |
| 31B simple cuantizado a 12 GB | 30,05B | no disponible | Apache 2.0 | hipotetico | 2,63 BPW; peor calidad creativa (37/72) y fluidez (PPL 3.554) |
| google/gemma-4-31B-it (BF16) | 30,05B | no disponible | terminos de Google | safetensors en HF | Modelo base sin ajuste japones; requiere ~61 GB de VRAM |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; el modelo es una base creativa, no un asistente factual verificado.
- La variante de 12 GB pierde aproximadamente 2 puntos en JMMLU (70,7% frente a 72,7% de la cuantizacion simple) y presenta 2 fugas de secretos en 4 escenarios de roleplay multi-turno, frente a 0 en la variante de 16 GB.
- La variante de 12 GB requiere ajustar el muestreo (T=0,7, min_p=0,05); con T=1,0 aparecen omisiones de caracteres y cortes de frase en 2 de 12 pruebas.
- El modelo está ajustado para japonés e inglés; el rendimiento en castellano no está evaluado y probablemente sea deficiente tras la poda de vocabulario.
- El etiquetado "abliterated" y "uncensored" implica una reducción deliberada de rechazos: puede generar contenido inapropiado y requiere filtros o moderación en producción.
- La licencia Apache 2.0 se declara sobre el derivado, pero el modelo base google/gemma-4-31B-it está sujeto a los términos de uso de Google, que deben revisarse antes de un uso comercial.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso ni visión; no debe asumirse su disponibilidad.
- El contexto máximo nativo no se especifica; las evaluaciones solo cubren hasta 16K tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3-GGUF
- Modelo padre BF16: https://huggingface.co/musashi2026/Gemma-4-31B-JP-VanillaChan-v3
- Modelo base de Google: https://huggingface.co/google/gemma-4-31B-it
- Receta de cuantizacion 16 GB: recipes/recipe_16gb.types (dentro del repositorio)
- Receta de cuantizacion 12 GB: recipes/recipe_w16384_12gb.types (dentro del repositorio)
- llama.cpp (build b10066 o posterior): no disponible en la informacion proporcionada
