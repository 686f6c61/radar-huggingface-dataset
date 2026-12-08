# luluw/K2-Horizon-7B-en-80k-trim

## Resumen

K2-Horizon-7B-en-80k-trim es una variante derivada del modelo base IFM/K2-Horizon-7B, publicada por el usuario luluw. No se trata de un nuevo preentrenamiento ni de un ajuste fino, sino de una edicion con el vocabulario del tokenizador recortado: se reduce de 250.624 a 81.920 entradas, con el objetivo de priorizar ingles, lenguajes de programacion, notacion matematica y contenido tecnico. El resultado es un modelo de arquitectura transformer densa de aproximadamente 7.617 millones de parametros, frente a los 8.999 millones del original, lo que supone una reduccion de unos 864 millones de parametros (en torno al 17,07%).

El modelo conserva la arquitectura y los pesos entrenados del K2-Horizon-7B original; solo se recortan las dimensiones de embedding y de proyeccion de salida asociadas al vocabulario, copiando las filas correspondientes a los tokens retenidos sin reentrenarlas. Esto reduce el uso de memoria asociado a los parametros dependientes del vocabulario, pero no acelera la generacion ni reduce el coste computacional de las capas transformer. Es relevante para quienes despliegan el modelo en entornos con restricciones de memoria y trabajan principalmente en ingles, codigo y matematicas.

La licencia es Apache 2.0 y el modelo esta pensado para generacion de texto, chat, ingenieria de software y razonamiento matematico en ingles. No esta disenado como sustituto multilingue del tokenizador original: idiomas fuera del foco ingles (CJK, cirilico, arabe, indic, tailandes, hebreo) pueden representarse con bytes y piezas mas pequenas, lo que alarga las secuencias y puede degradar la calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer densa (familia K2-Horizon) |
| Parametros totales | 7.617.155.072 (~7,62B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (principal); codigo, matematicas y notacion tecnica |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia K2-Horizon. Esta variante no introduce cambios en la arquitectura ni en los pesos entrenados del modelo base IFM/K2-Horizon-7B: se mantiene la estructura de capas y se conservan los pesos originales. La unica modificacion es la reduccion del vocabulario del tokenizador, un BPE a nivel de byte podado tanto en entradas como en reglas de merge, sin introducir un token de desconocido: el texto con tokens eliminados se representa mediante piezas mas pequenas retenidas. Las filas de la matriz de embedding y de `lm_head` correspondientes a los tokens conservados se copiaron del modelo original y no se reentrenaron.

La seleccion de tokens retenidos se hizo con una mezcla de datos concreta: ingles (0,4), Python (0,1), codigo multilingue (0,1), instrucciones de codigo (0,05), razonamiento de codigo (0,1), codigo tipo stack (0,05), codigo local (0,07), MetaMath (0,04), OpenR1-Math (0,06) y chat (0,05). Las fuentes incluyen FineWeb-2 English, CodeParrot Python, Magicoder, CodeFeedback, OpenCodeReasoning, MetaMathQA, OpenR1-Math-220k y ejemplos de chat. Se conservaron los tokens especiales, de chat, de razonamiento (etiquetas think) y de tool-call, y la plantilla de chat permanece sin cambios. No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion en ingles con contexto multi-turno.
- Razonamiento matematico y notacion LaTeX, con soporte de simbolos matematicos, flechas y caracteres griegos.
- Generacion de codigo en Python, Shell, SQL, JSON, YAML y Markdown, entre otros.
- Razonamiento de codigo y respuesta a instrucciones tecnicas.
- Soporte de tool calling / function calling mediante tokens especiales conservados.
- Soporte de modo de razonamiento (etiquetas think) y del parametro `reasoning_effort="high"` recomendado por el modelo base.
- Capacidades multilingues limitadas: el vocabulario prioriza el ingles y el contenido tecnico.

## Casos de uso

- Asistente de programacion en produccion: el modelo puede generar y revisar codigo en Python, Shell, SQL y otros lenguajes priorizados en el vocabulario, integrandose en pipelines de CI/CD para sugerencias y revisiones automatizadas.
- Razonamiento matematico y resolucion de problemas: adecuado para tareas de algebra, calculo y demostraciones con notacion LaTeX, gracias a la retencion de simbolos matematicos y griegos en el tokenizador.
- Generacion de documentacion tecnica: puede redactar README, comentarios de codigo y guias en Markdown, formato bien representado en el vocabulario recortado.
- Atencion al cliente en ingles: gestiona conversaciones multi-turno con la plantilla de chat original y los tokens de chat conservados.
- Agentes con tool calling: los tokens de llamada a herramientas se mantienen, lo que permite construir agentes que invoquen APIs y ejecuten pasos multiples.
- Analisis de datos y consultas SQL: la retencion de SQL y JSON facilita la generacion de consultas y estructuras de datos tecnicas.
- Despliegue con restricciones de memoria: la reduccion de parametros dependientes del vocabulario disminuye el peso del modelo en disco y en memoria, util en entornos donde el margen de VRAM es ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo denso de ~7,62B en bfloat16 requiere del orden de 15 GB solo para pesos, a los que hay que sumar cache KV y overhead; en cuantizacion de 8 bits o 4 bits el requisito baja, pero no se han publicado cifras verificadas para esta variante.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; depende de la cuantizacion y del framework.
- Opciones de despliegue: transformers (con `trust_remote_code=True`); no se confirman otros frameworks como vLLM, llama.cpp, Ollama o TGI para esta variante.
- Latencia y throughput: no disponibles. El autor advierte explicitamente que el recorte de vocabulario no acelera la generacion ni aumenta los tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| luluw/K2-Horizon-7B-en-80k-trim | ~7,62B | No disponible | Apache 2.0 | Derivado con vocabulario recortado a 81.920 tokens |
| IFM/K2-Horizon-7B (base) | ~9,00B | No disponible | No disponible | Modelo original con vocabulario de 250.624 tokens |
| Alternativas de ~7B | No disponible | No disponible | No disponible | No se dispone de datos comparativos verificados en la informacion proporcionada |

## Limitaciones y advertencias

- El recorte de vocabulario no acelera la generacion ni reduce el coste computacional de las capas transformer; solo disminuye los parametros dependientes del vocabulario.
- Los assets construidos para el vocabulario original de 250.624 tokens (drafters de decodificacion especulativa, checkpoints UNO/DSpark u otros auxiliares) no son compatibles con esta variante de 81.920 tokens.
- La compatibilidad de los parsers de razonamiento y tool-call debe verificarse con el framework y la version exactos usados en despliegue.
- Idiomas fuera del foco ingles (CJK, cirilico, arabe, indic, tailandes, hebreo) pueden representarse con bytes y piezas mas pequenas, con secuencias mas largas y posible perdida de calidad.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; deben evaluarse en el caso de uso concreto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base IFM/K2-Horizon-7B.
- No se han publicado datos de benchmarks ni de rendimiento para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/luluw/K2-Horizon-7B-en-80k-trim
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Codigo de entrenamiento: https://github.com/ifm-ai/xllm
- Codigo de evaluacion: https://github.com/ifm-ai/Eval360
- Navegador de datos de entrenamiento: https://github.com/ifm-ai/DATA_NAVIGATOR
