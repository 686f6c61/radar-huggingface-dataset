# aicodeking2/panda-1-mini-halo

## Resumen

Panda-1 Mini (identificador R4) es un adaptador LoRA de tipo PEFT desarrollado por el usuario aicodeking2 sobre el modelo base Thinking Machines Inkling-2-Mini. Se presenta como la entrega para la competición "White Circle Halo Competition" bajo la etiqueta `ft-inkling`, y está orientado a tareas de redacción, edición y conversación en inglés. No es un modelo completo: requiere cargar el modelo base en una revisión concreta (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`) y aplicar el adaptador encima, sin fusionar previamente el adaptador legacy.

El adaptador se entrenó con LoRA de rango 16 y alpha 32 sobre las capas de self-attention, durante tres épocas, con un dataset de 400 ejemplos (340 sintéticos generados con asistencia de IA y 60 extraídos de OpenAssistant OASST1). El resultado es un ajuste ligero que, segun la propia evaluación del autor, mejora marginalmente las respuestas "limpias" frente al modelo base (88/126 frente a 87/126) y obtiene mejores valoraciones en prosa, pero pierde en fidelidad y calidad global según la revisión ciega con IA.

La relevancia de esta ficha es limitada: se trata de un adaptador experimental, con cero descargas y cero likes en el momento de la consulta, sin benchmarks estándar publicados y con una evaluación basada en juicios de un modelo de IA (GPT-6.3-Astra), no en evaluadores humanos. Es útil como ejemplo de flujo de fine-tuning PEFT reproducible, pero no como candidato para producción sin una validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer (modelo base Inkling-2-Mini de Thinking Machines) |
| Parametros totales | no disponible (el adaptador LoRA es de rango 16; el recuento total no se publica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base se usa en BF16 en la evaluacion) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere el base en safetensors |

## Arquitectura y entrenamiento

El adaptador se aplica sobre las capas de self-attention del modelo base mediante LoRA con rango 16 y alpha 32. El entrenamiento se realizó con Halo 1.3.0 en la revisión `e4048dd7cbbfbc71dacf58281fa0f9063675af9f`, sobre cuatro GPU H200, tres épocas, semilla 42 y tasa de aprendizaje 8e-5. El checkpoint publicado corresponde a `checkpoint-150`.

El dataset de entrenamiento (`aicodeking2/panda-1-mini-halo-data`) contiene 400 filas: 340 ejemplos sintéticos generados con asistencia de OpenAI `gpt-6.3-astra` a través de Codex y 60 ejemplos seleccionados con ayuda de IA a partir de OpenAssistant OASST1. El código de reproducción (`prepare_mini.py --with-enrichment`) está disponible en el repositorio de GitHub del autor. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esas cifras.

## Capacidades

- Generación de texto en inglés para borradores, edición y conversación.
- Redacción y reescritura de prosa (el adaptador obtiene mejores valoraciones en prosa que el modelo base en la revisión ciega).
- Edición de textos existentes (con resultados mixtos: 4 victorias frente a 7 derrotas en la categoría de edición).
- Conversación multi-turno (resultados equilibrados: 5 victorias, 5 derrotas y 3 empates en la categoría de conversación).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés declarado.
- No se documentan capacidades de código ni matemáticas.

## Casos de uso

- Generación de borradores en inglés: el adaptador puede producir textos iniciales sobre un tema dado, aprovechando la mejora en prosa observada en la evaluación ciega (23 victorias frente a 15 derrotas en esa categoría). Adecuado para prototipos de asistencia de escritura.
- Edición y reescritura de párrafos: útil para experimentar con estilos de corrección, aunque los resultados de fidelidad son inferiores al base (9 victorias frente a 26 derrotas), por lo que requiere revisión humana.
- Experimentación académica con PEFT: sirve como caso reproducible de fine-tuning LoRA sobre un modelo base concreto, con script de evaluación y hashes verificables.
- Evaluación comparativa de adaptadores: el repositorio incluye `mini_eval.py`, `score.py` y `decode.py` para reproducir la comparación offline con un solo H200, útil para estudiar metodologías de evaluación con jueces automáticos.
- Asistencia conversacional en inglés para dominios acotados: con 5 victorias, 5 derrotas y 3 empates en conversación, puede emplearse en prototipos de chat de bajo riesgo con supervisión.
- Docencia y formación en ajuste fino: el flujo completo (dataset, código, hashes, comando de reproducción) sirve para enseñar buenas prácticas de reproducibilidad en PEFT.
- No se recomienda su uso en producción sin validación adicional, dado el tamaño reducido del dataset (400 ejemplos) y la ausencia de benchmarks estándar.

## Benchmarks y rendimiento

La única evaluación publicada es la del propio autor, basada en 42 prompts retenidos, tres semillas (42, 43 y 44) y 14 prompts por tarea, con 378 generaciones completadas sin fallos. Las respuestas "limpias" son aquellas que no activaron ninguna bandera del evaluador y superaron las comprobaciones de términos requeridos, términos prohibidos y rango de palabras.

| Modelo | Respuestas limpias | Limpias por semilla (sobre 42) |
|---|---:|---|
| Inkling-2-Mini stock | 87/126 | 27, 30, 30 |
| Stock con R4 | 88/126 | 28, 32, 28 |
| Stock con adaptador anterior | 33/126 | — |

Revisión ciega con IA (R4 frente a stock, por prompt):

| Criterio | Victorias | Derrotas | Empates | Ninguno |
|---|---:|---:|---:|---:|
| Global | 11 | 23 | 7 | 1 |
| Prosa | 23 | 15 | 4 | 0 |
| Fidelidad | 9 | 26 | 6 | 1 |
| Conversación, global | 5 | 5 | 3 | 1 |
| Edición, global | 4 | 7 | 3 | 0 |
| Escritura, global | 2 | 11 | 1 | 0 |

Frente al adaptador anterior, R4 registró 39 victorias, 0 derrotas, 1 empate y 2 "ninguno" por prompt. Antes de agrupar por prompt, los recuentos globales en orden victoria/derrota/empate/ninguno fueron 43/60/10/13 frente a stock y 92/5/2/27 frente al adaptador anterior. Cada uno de los 252 pares barajados recibió un juicio ciego de IA en 19 sesiones separadas de GPT-6.3-Astra en Codex; no hubo evaluadores humanos. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador por separado; el modelo base se ejecutó en BF16 sobre GPU H200 en la evaluación del autor.
- GPU recomendadas: H200 para reproducir la evaluación oficial; el comando de reproducción requiere una sola H200 visible.
- No se documenta si el modelo base cabe en GPU de consumo (RTX 4090, 3090, etc.); el tamaño del base no se especifica en la información disponible.
- Opciones de despliegue: no se documentan explícitamente; al ser un adaptador PEFT sobre un transformer, sería compatible con frameworks que soporten PEFT (por ejemplo, transformers + PEFT), pero no se confirma vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Panda-1 Mini (R4) | Adaptador LoRA rango 16 sobre Inkling-2-Mini | no disponible | 88/126 respuestas limpias; 11 victorias globales frente a stock en revisión ciega | Apache 2.0 | Hugging Face (0 descargas) |
| Inkling-2-Mini stock (Thinking Machines) | no disponible | no disponible | 87/126 respuestas limpias; referencia base | no disponible en la informacion | Hugging Face |
| Adaptador anterior `panda-1-mini` | Adaptador LoRA sobre el mismo base | no disponible | 33/126 respuestas limpias; 0 victorias frente a R4 en revisión por prompt | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El adaptador se entrenó con solo 400 ejemplos, de los cuales 340 son sintéticos generados por IA; el riesgo de sobreajuste y de sesgos heredados del generador es alto.
- La evaluación se realizó exclusivamente con un juez automático (GPT-6.3-Astra), el mismo modelo que generó los ejemplos sintéticos y el benchmark; los sesgos pueden estar correlacionados y los resultados no establecen superioridad general, precisión factual ni autoría humana.
- Los resultados frente al modelo base son marginales en respuestas limpias (88 frente a 87 sobre 126) y desfavorables en fidelidad (9 victorias frente a 26 derrotas) y calidad global (11 victorias frente a 23 derrotas).
- Riesgo de alucinación: el propio autor advierte de posibles hechos inventados, pérdida de contexto, sesgo e instrucciones no seguidas; se recomienda revisar las salidas antes de confiar en ellas.
- Limitación idiomática: solo se declara inglés (`en`); no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia que debe verificarse por separado antes de cualquier despliegue comercial.
- Dependencia de una revisión concreta del base (`fcd43a4241eb71e9f56f5f4d4bb125438cc613d9`); usar otra revisión puede invalidar los resultados.
- No se debe cargar ni fusionar el adaptador legacy antes de aplicar R4, según indica el autor.
- Ausencia de benchmarks estándar y de validación humana; no apto para producción sin una evaluación adicional sobre el caso de uso concreto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin comunidad que valide su funcionamiento.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/aicodeking2/panda-1-mini-halo
- Dataset de entrenamiento: https://huggingface.co/datasets/aicodeking2/panda-1-mini-halo-data
- Modelo base Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Código de reproducción: https://github.com/aicodeking/halo/tree/work/competition/panda_mini
- Writeup del proyecto: https://huggingface.co/spaces/aicodeking2/panda-1-mini-halo
- Adaptador anterior: https://huggingface.co/aicodeking2/panda-1-mini/tree/aa1297862620a6d2adc42c655743966eb9edc4cb
- Dataset OpenAssistant OASST1: https://huggingface.co/datasets/OpenAssistant/oasst1
