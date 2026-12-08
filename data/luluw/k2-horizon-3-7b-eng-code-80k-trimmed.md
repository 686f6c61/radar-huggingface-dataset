# luluw/K2-Horizon-3.7B-eng-code-80k-trimmed

## Resumen

K2-Horizon-3.7B-eng-code-80k-trimmed es una variante derivada del modelo denso IFM/K2-Horizon-3.7B, publicada por el usuario luluw. No se trata de un nuevo preentrenamiento ni de un ajuste fino, sino de una poda del vocabulario del tokenizer original: se reduce de 250.624 a 81.920 entradas, con el consiguiente recorte de las dimensiones de las matrices de embedding y de proyección de salida. El objetivo es priorizar ingles, lenguajes de programacion, notacion matematica y contenido tecnico, eliminando tokens poco utiles para esos dominios.

La poda reduce el numero total de parametros de 5.058.255.360 a 4.194.490.880 (aproximadamente 4,19 mil millones), lo que supone una reduccion de unos 864 millones de parametros, cerca del 17,07%. Las filas de embedding de los tokens retenidos se copian directamente de la matriz original entrenada, sin reentrenamiento. Los tokens especiales, de chat, de razonamiento y de tool-call se conservan, y la plantilla de chat no cambia.

El interes de esta variante es la eficiencia de memoria: al reducir las matrices dependientes del vocabulario, disminuye el peso del modelo en disco y en VRAM, aunque el coste computacional de las capas transformer no cambia y no se acelera directamente la generacion. Es relevante para despliegues en ingles orientados a codigo y matematicas donde el vocabulario multilingue original es innecesario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia K2-Horizon, codigo personalizado) |
| Parametros totales | 4.194.490.880 (~4,19 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Ingles (prioritario); codigo y matematicas; otros idiomas no priorizados |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de la familia K2-Horizon, con un nucleo declarado de 3.7B y un total de parametros que depende de la convencion de conteo (el modelo base declara 5.058.255.360 parametros totales con el vocabulario original). Esta variante no reentrena: conserva la arquitectura y los pesos entrenados del modelo base IFM/K2-Horizon-3.7B y solo modifica el tokenizer y las dimensiones de embedding y `lm_head`.

La seleccion de tokens retenidos se hizo con una mezcla de datos ponderada: ingles (0,4), Python (0,1), codigo multilingue (0,1), instrucciones de codigo (0,05), razonamiento sobre codigo (0,1), codigo tipo stack (0,05), codigo local (0,07), MetaMathQA (0,04), OpenR1-Math-220k (0,06) y chat (0,05). Las fuentes incluyen FineWeb-2 English, CodeParrot Python, Magicoder, CodeFeedback, OpenCodeReasoning, MetaMathQA, OpenR1-Math-220k y ejemplos de chat. El tokenizer resultante es un BPE a nivel de bytes podado, con entradas y reglas de merge eliminadas; el texto con tokens eliminados se representa con piezas mas pequenas y no se introduce un token desconocido. Los detalles de preentrenamiento original (numero de tokens, composicion exacta, RLHF/DPO) no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y conversacion en ingles.
- Programacion y ingenieria de software: Python, Shell, SQL, JSON, YAML y Markdown priorizados en el vocabulario.
- Razonamiento matematico, notacion LaTeX, operadores ASCII y caracteres griegos.
- Razonamiento multi-paso con modo de pensamiento (etiquetas think) y parametro `reasoning_effort="high"` recomendado por el modelo base.
- Soporte de tool calling y function calling (tokens especiales conservados y plantilla de chat intacta).
- Capacidades de agente y razonamiento encadenado heredadas del modelo base.
- Capacidades multilingues limitadas: fuera del ingles, el texto puede requerir mas tokens y perder calidad.

## Casos de uso

- Asistente de programacion en produccion: el vocabulario prioriza Python, Shell, SQL y JSON, por lo que el modelo tokeniza codigo de forma eficiente y puede integrarse en pipelines de revision o generacion de codigo.
- Generacion de tests y documentacion tecnica: adecuado para tareas de ingenieria de software en ingles con contexto de repositorio.
- Razonamiento matematico asistido: resolucion de problemas con notacion LaTeX y simbolos matematicos, apoyado en el modo de pensamiento del modelo base.
- Agente con tool calling: la conservacion de tokens de tool-call y de la plantilla de chat permite integrarlo en flujos de agente que invocan funciones externas.
- Chat tecnico en ingles: atencion a desarrolladores con conversaciones multi-turno sobre APIs, configuracion y depuracion.
- Despliegue con restricciones de memoria: la reduccion de ~864 M de parametros dependientes del vocabulario disminuye el peso en disco y en VRAM frente al modelo original, util en entornos con GPU de memoria limitada.
- Generacion de configuracion y infraestructura: YAML, JSON y Markdown priorizados facilitan tareas de IaC y documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con ~4,19 B parametros, en bfloat16 el peso ronda los 8,4 GB; en cuantizacion de 8 bits aproximadamente 4,2 GB y en 4 bits alrededor de 2,1 GB (estimaciones a partir del conteo de parametros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o L40S para servicio en precision completa; RTX 4090 (24 GB) suficiente para bfloat16 con margen.
- GPU de consumo: cabe en RTX 4090, RTX 3090 y, en cuantizacion de 4 bits, en GPUs de 8-12 GB como RTX 3060 o RTX 4070.
- Despliegue: transformers con `trust_remote_code=True`; compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada y a verificar por el codigo personalizado.
- Latencia y throughput: no disponibles. El autor advierte que la poda de vocabulario no acelera la generacion por si misma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| K2-Horizon-3.7B-eng-code-80k-trimmed | ~4,19 B | no disponible | Apache 2.0 | Variante podada, solo ingles/codigo/mates |
| IFM/K2-Horizon-3.7B (base) | 5,06 B | no disponible | Apache 2.0 | Vocabulario original de 250.624 tokens, multilingue |
| Alternativas de ~4 B (p. ej. Qwen, Llama) | ~4 B | no disponible | varian | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No es un modelo nuevo ni ajustado: hereda los sesgos y el conocimiento del modelo base.
- La poda de vocabulario afecta a idiomas no priorizados (CJK, cirilico, arabe, indic, thai, hebreo): el texto puede ocupar mas tokens y degradar la calidad.
- Los activos auxiliares del vocabulario original (drafters de decodificacion especulativa, checkpoints UNO/DSpark) son incompatibles con esta variante.
- Los parsers de razonamiento y tool-call operan sobre cadenas de tokens; conviene verificar su compatibilidad con la version exacta del framework de servicio.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones de fidelidad.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datasets de seleccion.
- El contexto maximo no esta documentado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/K2-Horizon-3.7B-eng-code-80k-trimmed
- Modelo base: https://huggingface.co/IFM/K2-Horizon-3.7B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
