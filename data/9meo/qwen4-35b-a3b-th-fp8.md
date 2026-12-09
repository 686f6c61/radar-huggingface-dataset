# 9meo/Qwen4-35B-A3B-TH-FP8

## Resumen

Qwen4-35B-A3B-TH-FP8 es un ajuste fino del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8, publicado por el usuario 9meo. El modelo base es un transformer de tipo mezcla de expertos (MoE) de la familia Qwen4, con capacidades multimodales de entrada imagen-texto y una ventana de contexto amplia, orientado a tareas de razonamiento, codigo y conversacion multilingue. La intervencion de este repositorio no reentrena el modelo: modifica unicamente el tensor de la cabeza de salida (lm_head.weight) para corregir la fuga de caracteres de escrituras extranjeras (chino, cirilico, arabe, etc.) en las respuestas en tailandes.

El problema que resuelve es concreto: el modelo base, al responder en tailandes, intercala con frecuencia tokens en otros alfabetos y subpalabras ASCII adheridas al texto. Segun la evaluacion del autor, el 43,01 % de las respuestas del modelo base en OpenThaiEval contenian fuga de escritura extranjera en modo no-thinking, y el 72,96 % en modo thinking. Tras la reparacion, esas cifras bajan al 0,06 % y al 0,09 % respectivamente, sin perdida de precision (de hecho, con una mejora pareada de +0,81 y +0,90 puntos).

La relevancia actual radica en que aplica la tecnica Weight-Space Programming (Wisp) publicada por Centillex, que hasta ahora solo estaba disponible como GGUF Q4_K_M para llama.cpp, y la traslada al checkpoint oficial FP8 en safetensors, compatible con vLLM y Transformers sin adaptadores ni latencia adicional. El resultado es un modelo listo para produccion en infraestructura de servido estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (~56,8 mil millones) |
| Parametros activos | 3 mil millones (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (tronco), BF16 (cabeza de salida); el modelo base se distribuye en FP8 |
| Idiomas soportados | th (tailandes), en (ingles), zh (chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards; el tensor editado esta en model-00032-of-00033.safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con capas de mezcla de expertos en el que se activan aproximadamente 3 mil millones de parametros por token sobre un total de 56,8 mil millones. Es multimodal (pipeline image-text-to-text), por lo que acepta imagenes junto al texto. La cabeza de salida tiene dimension [248320, 2048] en BF16 y mapea el estado oculto final de 2048 dimensiones sobre un vocabulario de 248.320 tokens BPE.

El ajuste no implica entrenamiento supervisado ni RLHF. Se aplica un programa Wisp (Weight-Space Programming) que realiza una actualizacion de rango 3, W' = W + B·A, fusionada directamente en los pesos. La matriz A ([3, 2048]) es un detector ridge de forma cerrada (lambda = 16000) resuelto a partir de activaciones de calibracion capturadas por Centillex sobre su build GGUF (qwen4_thai_activations.gguf, SHA-256 ced875a0…a723ff), reutilizadas sin cambios. La matriz B ([248320, 3]) es una mascara por token construida decodificando cada token BPE: penaliza hanzi, otras escrituras extranjeras, subpalabras ASCII adheridas y prosa inglesa suelta cuando el detector identifica contexto tailandes, y refuerza ligeramente tokens tailandeses con norma baja. Se modifican 233.785 de las 248.320 filas; el cambio relativo en la cabeza es ||dW|| / ||W|| = 0.222. Respecto a la version v3.3 de Centillex, esta amplia la mascara con los rangos U+3000–303F (excepto 々), U+FE30–FE6F y los signos y puntuacion de U+FF00–FFEF (183 tokens adicionales), y cambia el tipo de salida del programa a BF16. Los otros 32 shards, config, tokenizer y processor son identicos byte a byte a la revision base 4d35041fcd017a5608bd83bb65388757919d029c.

## Capacidades

- Generacion de texto y razonamiento en tailandes, ingles y chino, con modo thinking activable (etiquetas think) y modo no-thinking.
- Procesamiento de imagenes junto a texto (image-text-to-text), heredado del modelo base.
- Generacion de codigo y matematicas, segun las capacidades del Qwen4-35B-A3B subyacente.
- Respuestas en tailandes sin fuga de caracteres chinos, cirilicos, arabes, hebreos, indicos, lao, birmanos, jemer, vietnamitas con diacriticos, kana, hangul ni puntuacion CJK o de ancho completo.
- Supresion de subpalabras ASCII adheridas directamente a letras tailandesas (fenomeno "glued").
- Deteccion contextual de gloss bilingue intencional y de inicio de respuesta tras las etiquetas think, de modo que no bloquea citas deliberadas en otros alfabetos.
- Compatibilidad directa con vLLM y Transformers sin adaptadores, sin configuracion adicional y sin latencia anadida.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en tailandes: el modelo mantiene conversaciones multi-turno en tailandes sin que aparezcan caracteres chinos o cirilicos en las respuestas, lo que evita errores visibles y costes de post-procesado en sistemas de chat desplegados con vLLM.
- Generacion de contenido editorial en tailandes: redaccion de articulos, resumenes y descripciones de producto donde la presencia de hanzi o puntuacion CJK suelta rompe la calidad tipografica y requiere revision manual.
- Educacion y tutoria automatica: explicaciones paso a paso en tailandes (el modelo responde con formato "razonamiento + คำตอบ: (N)") para preguntas de examenes nacionales tailandeses, con precision del 79,16 % en modo no-thinking y 82,84 % en modo thinking sobre los 443 items de examenes nacionales de OpenThaiEval.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede extraer y explicar contenido de capturas, formularios o diagramas y responder en tailandes limpio, util en digitalizacion de tramites.
- Traduccion y gloss bilingue controlado: el detector distingue contexto tailandes de gloss intencional, por lo que permite respuestas que citan terminos en chino (por ejemplo, parentescos) sin que el resto del texto se contamine.
- Servicio de inferencia en produccion: el checkpoint en safetensors FP8 se carga en vLLM exactamente igual que el modelo base, sin adaptadores ni pasos extra, lo que simplifica el despliegue en infraestructura existente.
- Moderacion y clasificacion de texto en tailandes: la reduccion de ruido de escritura extranjera mejora la consistencia de etiquetados y la parsabilidad de salidas estructuradas.
- Asistentes de codigo para desarrolladores tailandeses: combinacion de generacion de codigo con explicaciones en tailandes sin fragmentos de otros alfabetos en los comentarios.

## Benchmarks y rendimiento

Evaluacion realizada por el autor con vLLM, mismo harness, tres ejecuciones muestreadas por item. Modo no-thinking: temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5. Modo thinking: temperature 1.0, top_p 0.95, top_k 20, presence_penalty 0.0.

| Metrica | Base no-thinking | Este modelo no-thinking | Base thinking | Este modelo thinking |
|---|---:|---:|---:|---:|
| Precision OpenThaiEval (1.150 items) | 81,94 % | 82,75 % | 84,46 % | 85,36 % |
| Precision OpenThaiEval, solo examenes nacionales (443 items) | 78,48 % | 79,16 % | 81,49 % | 82,84 % |
| Respuestas OpenThaiEval con fuga de escritura extranjera | 43,01 % | 0,06 % (2/3.450) | 72,96 % | 0,09 % (3/3.450) |
| Respuestas MT-Bench-Thai con caracteres extranjeros | 43,59 % | 0,55 % (3/546) | 59,89 % | 1,10 % (6/546) |
| Respuestas con ingles adherido al tailandes, OpenThaiEval | 13,68 % | 0,06 % | 31,94 % | 0,58 % |
| Respuestas con ingles adherido al tailandes, MT-Bench-Thai | 20,88 % | 0,00 % | 38,83 % | 1,47 % |

Diferencia pareada de precision frente al base: +0,81 puntos en no-thinking (IC 95 % de −0,24 a +1,86) y +0,90 puntos en thinking (IC 95 % de +0,07 a +1,73) sobre 1.150 items. La mayoria de los aciertos restantes en MT-Bench-Thai son chino intencional (pregunta 4 sobre parentescos y una explicacion del caracter 虫), dejando 0 y 2 fugas no intencionadas. En OpenThaiEval las fugas restantes son reales (por ejemplo, 从中, 因为 y una palabra en hangul). El conteo de fuga se hace por respuesta, excluyendo caracteres ya presentes en la pregunta, contenido en bloques de codigo o matematicas y letras griegas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 60,2 GB en safetensors (tronco FP8 mas cabeza BF16); se necesita al menos esa cantidad de memoria para cargar los pesos completos, mas overhead de KV cache y activaciones. Una estimacion conservadora para servido es de 70-80 GB de VRAM.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para cargar el checkpoint completo en una sola GPU; configuraciones multi-GPU para A100 de 40 GB o L40S.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) en FP8 completo. Requiere cuantizacion adicional a 4 bits (no publicada en este repositorio) o descarga por capas con offload a CPU.
- Opciones de despliegue: vLLM (soporte nativo, sin adaptadores), Transformers, y cualquier runtime compatible con safetensors FP8. La variante GGUF solo existe en el repositorio de Centillex (Q4_K_M), no en este.
- Latencia y throughput: no disponible en la informacion proporcionada. El autor indica que no hay latencia anadida respecto al modelo base porque la actualizacion esta fusionada en los pesos y no hay adaptador en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| 9meo/Qwen4-35B-A3B-TH-FP8 | 56,8 B / 3 B | no disponible | Apache 2.0 | safetensors FP8 + BF16 | Correccion de fuga de escrituras extranjeras en tailandes; vLLM y Transformers |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8 B / 3 B | no disponible | Apache 2.0 | safetensors FP8 | Modelo original; 43-73 % de respuestas con fuga de escritura extranjera en tailandes |
| centillex/Qwen4-35B-A3B-TH-GGUF | no disponible | no disponible | no disponible | GGUF Q4_K_M (tronco) + Q8_0 (cabeza) | Misma correccion Wisp v3.3; solo llama.cpp |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Las cifras de evaluacion no son comparables con las del modelo base en todos los casos: el autor advierte que la comparabilidad esta limitada por el harness y la configuracion de muestreo descritos.
- El detector de contexto puede fallar en textos mixtos: en OpenThaiEval quedan fugas reales (从中, 因为, una palabra en hangul), aunque en porcentajes muy bajos (0,06-0,09 %).
- La heuristica de "glued" (letra tailandesa adyacente a ASCII en minusculas) puede marcar como fuga nombres propios o terminos tecnicos escritos sin espacio, como Jimบ่นว่า; no distingue BPE fragmentado de uso legitimo.
- El modelo esta orientado a tailandes, ingles y chino; el rendimiento en otros idiomas no esta documentado y la correccion de fuga solo actua cuando el detector identifica contexto tailandes.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B-FP8 tiene su propia licencia que debe verificarse por separado.
- Depende de activaciones de calibracion externas (Centillex) para reproducir el programa Wisp; el autor indica que la ejecucion reproduce las cifras publicadas (prose = 0,985, ctrl_MAE = 0,020, 1.730 tokens tailandeses reforzados), pero no se aportan garantias independientes.
- El checkpoint completo requiere ~60 GB de almacenamiento y 70-80 GB de VRAM para servido, lo que excluye GPU de consumo sin cuantizacion adicional.
- No se han publicado datos sobre sesgos, alucinacion, tool calling ni capacidades de agente en la informacion disponible.
- El repositorio tiene 44 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (creado el 2026-12-06) sin validacion comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio de referencia de Centillex (GGUF): https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Herramienta Wisp: https://github.com/centillex-labs/wisp
- Dataset OpenThaiEval: https://huggingface.co/datasets/iapp/openthaieval
- Dataset MT-Bench-Thai: https://huggingface.co/datasets/ThaiLLM-Leaderboard/mt-bench-thai
- Carpeta de evaluacion del repositorio: ./eval (incluida en el propio repositorio de Hugging Face)
