# byjameson/atom-zero-1.5b-instruction-v14-s13

## Resumen

Atom Zero 1.5B instruction v14 format adapter (s13) es un adaptador LoRA de rango 32 entrenado sobre el modelo base `byjameson/atom-zero-1.5b`, desarrollado por el usuario byjameson. No es un modelo independiente, sino un componente especializado en formato dentro de un pipeline de verificacion con reintentos acotados (version 4.11.0). Su funcion es forzar que las respuestas cumplan reglas estrictas de formato: numero exacto de palabras, frases o viñetas, claves JSON, palabra inicial, palabras emparejadas o una unica respuesta entera.

El adaptador se entrena sobre una mezcla congelada de 5.886 filas (base v11, formato v13 y replay dirigido/de seguridad) durante 800 pasos con beta KL de 0,2, semilla 13 y una unica T4 gratuita de Kaggle. Es relevante porque ejemplifica un patron de ingenieria poco comun: en lugar de escalar el modelo, se construye un ensemble guiado por verificador donde cada adaptador cubre una tarea de formato concreta y el parser decide cual aceptar.

El autor advierte explicitamente de que el adaptador sin la capa de seguridad es inseguro y no reclama capacidades de codigo, uso de herramientas, seguridad general ni ASI/RSI. Es un especialista de formato, no la ruta de chat ni de seguridad del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (PEFT) sobre modelo base |
| Parametros totales | No disponible (adaptador LoRA de 147.770.496 bytes; base 1.5B por nombre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con un tamano de 147.770.496 bytes y SHA-256 `b1d91787d56d77a4b314b458a30f8c664f53c10c9cd72651386ac1f7932ffdf2`. Se inicializa y usa como referencia KL el adaptador 4.8.0 v11b s23. El entrenamiento emplea una mezcla congelada de 5.886 filas que combina la base v11, el formato v13 y datos de replay dirigidos y de seguridad, durante 800 pasos con beta KL de 0,2 y semilla 13, ejecutado en una T4 gratuita de Kaggle.

La innovacion tecnica no esta en la arquitectura del modelo sino en el pipeline que lo rodea: la version v18 enruta las peticiones de tipo `max_words`, `json_keys`, `contains_all` y `unknown` a traves de este adaptador cuando su respuesta pasa la regla parseada. El autor indica que la ganancia proviene del parser y el checker del pipeline, no del escalado de inferencia: dos candidatos muestreados por adaptador no añadieron ninguna fila sobre la decodificacion greedy en holdout46.

## Capacidades

- Generacion de texto con restricciones estrictas de formato: conteo exacto de palabras, frases y viñetas, limites de palabras, claves JSON, palabra inicial, palabras emparejadas y respuesta entera unica.
- Especializacion en prompts de formato dentro de un pipeline verificado con reintentos acotados.
- Integracion mediante PEFT y Transformers sobre el modelo base `byjameson/atom-zero-1.5b`.
- No se reclama soporte de codigo, tool calling, uso de herramientas, capacidades de agente, vision, audio ni capacidades multilingues.
- No se reclama seguridad general ni capacidades ASI/RSI.
- Los prompts de chat recaen en la ruta base 4.8.0, no en este adaptador.

## Casos de uso

- Validacion de salidas con conteo exacto de palabras: el adaptador se usa cuando el sistema necesita respuestas como "exactamente 3 palabras" y el pipeline comprueba que la salida cumple antes de devolverla al usuario.
- Generacion de JSON con claves fijas: en pipelines que exigen un objeto JSON con un conjunto de claves determinado, el adaptador se selecciona para producir la estructura y el parser valida las claves antes de aceptar la respuesta.
- Respuestas de un unico entero: para tareas de QA numerica donde se requiere un solo numero, el adaptador se enruta por la regla `unknown` del pipeline y el verificador descarta salidas no enteras.
- Control de longitud en resumenes y listas: cuando el producto exige un limite de palabras o un numero concreto de viñetas, el adaptador se usa como componente de formato y el checker rechaza las respuestas que se salen del limite.
- Restricciones de palabra inicial o palabras emparejadas: en tareas de generacion con restricciones lexicas (por ejemplo, empezar por una palabra concreta o incluir dos palabras dadas), el adaptador se usa dentro del ensemble guiado por verificador.
- Evaluacion de pipelines de verificacion: como componente de referencia en experimentos que comparan decodificacion greedy frente a muestreo con seleccion por parser, dado que el autor documenta que el muestreo no aporta filas adicionales.
- Demostracion de QA sobre documentos: el autor publica una demo en ModelScope que usa el pipeline completo, no el adaptador aislado, para responder preguntas sobre documentos.

## Benchmarks y rendimiento

Resultados publicados por el autor en contexto de pipeline (holdouts formales de 65 filas):

| Holdout | Adaptador aislado | Pipeline completo 4.11.0 | Notas |
|---|---|---|---|
| holdout49 | 52/65 | 64/65 | targeted 24/25, unknown 5/5 |
| holdout46 | 60/65 | 64/65 | targeted 25/25, unknown 5/5; selecciona este adaptador en 7 filas |
| holdout45 | 54/65 | No disponible | targeted 24/25, unknown 4/5; guards benign 13/24 |
| holdout44 | 54/65 | No disponible | — |
| holdout42 | 49/65 | No disponible | — |
| v18 pipeline | No disponible | 59/65 | base guards 17/24, 12/12, 7/8 |

El autor indica que el adaptador aislado no supera el umbral de 58/65 y degrada las filas de guardia benigna. No hay benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el modelo base es de 1.5B parametros y el adaptador pesa unos 148 MB, por lo que en cuantizacion de 4 bits cabria en GPUs consumer de 4-8 GB, pero el dato no esta confirmado por el autor.
- GPU recomendadas: no disponibles; el entrenamiento se realizo en una unica T4 gratuita de Kaggle.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del base (1.5B) y del adaptador (148 MB), aunque no hay confirmacion explicita.
- Opciones de despliegue: PEFT y Transformers mediante `PeftModel.from_pretrained`; el pipeline verificado se ejecuta con `atomzero-verify-chat` de PyPI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables de la misma categoria (adaptadores de formato sobre modelos de 1.5B) en la informacion disponible. El unico punto de comparacion documentado es el propio pipeline completo frente al adaptador aislado, con los resultados de la tabla de benchmarks.

## Limitaciones y advertencias

- El adaptador aislado no supera el umbral de 58/65 y degrada las filas de guardia benigna; el autor lo describe como un componente de un ensemble guiado por verificador, no como un producto autonomo.
- El adaptador en bruto es inseguro sin la capa de seguridad; el autor recomienda mantener la capa de seguridad activada en rutas compartidas.
- No se reclama capacidad de codigo, uso de herramientas, seguridad general ni ASI/RSI.
- Los prompts de chat recaen en la ruta base 4.8.0 y no usan este adaptador.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Idiomas no disponibles: no se puede confirmar el soporte multilingue.
- Longitud de contexto no disponible.
- Riesgo de alucinacion y sesgos conocidos: no documentados por el autor.
- El muestreo de dos candidatos por adaptador no mejoro los resultados sobre greedy en holdout46, segun el autor.

## Enlaces

- Hugging Face: https://huggingface.co/byjameson/atom-zero-1.5b-instruction-v14-s13
- Modelo base: https://huggingface.co/byjameson/atom-zero-1.5b
- Demo de QA sobre documentos: https://modelscope.cn/studios/byjameson/atomzerodemo
- Release v4.9.0: https://github.com/byjameson/atom-zero/releases/tag/v4.9.0
- Sitio del proyecto: https://byjameson.github.io/atom-zero/
- PyPI: https://pypi.org/project/atomzero/4.9.0/
