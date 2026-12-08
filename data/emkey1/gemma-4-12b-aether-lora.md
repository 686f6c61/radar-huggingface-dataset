# emkey1/Gemma-4-12B-Aether-LoRA

## Resumen

Gemma-4-12B-Aether-LoRA es un adaptador LoRA (Low-Rank Adaptation) publicado por el usuario emkey1 sobre el modelo base google/gemma-4-12B-it. Su proposito es ensenar al modelo a escribir programas en Aether, un lenguaje de programacion pequeno, de tipado estatico y con efectos explicitos, contratos y API JSON/TOON integrada, que por su novedad no aparece en los datos de preentrenamiento de los modelos generales. El adaptador elimina la necesidad de incluir una guia de aproximadamente 14.000 tokens en cada prompt para que el modelo genere codigo Aether correcto.

El repositorio contiene unicamente los pesos del adaptador PEFT (1,6 GB), no el modelo fusionado. El autor ofrece variantes complementarias: el modelo fusionado, una version int8 de 12 GB para Ollama y hermanos mayores basados en Qwen. La receta de entrenamiento es la misma que la de la primera version, con 298 pares de entrenamiento adicionales extraidos de tareas que la version inicial resolvia mal.

Es relevante ahora porque demuestra una via practica para incorporar lenguajes o DSLs de nicho en las capacidades de un modelo abierto de 12B sin reentrenar desde cero, y porque el autor publica una evaluacion detallada con conjuntos principales y held-out, incluyendo el coste de cuantizar a 8 y 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only google/gemma-4-12B-it |
| Parametros totales | no disponible (adaptador de 1,6 GB; el modelo base es de 12B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (adaptador), int8 (variante publicada), nvfp4 y mxfp4 (medidos en la primera version) |
| Idiomas soportados | ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); variantes GGUF/Ollama en repos hermanos |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-12B-it, un transformer decoder-only de 12.000 millones de parametros del que no se detallan en la informacion disponible ni el numero de capas ni la ventana de contexto. El fine-tuning es de tipo LoRA mediante la libreria PEFT, y el objetivo es inyectar en los pesos el conocimiento del lenguaje Aether que de otro modo solo se logra con una guia de unos 14.000 tokens en el prompt.

La receta de la version actual (2026-11-07) mantiene el esquema de la primera release y anade 298 pares de entrenamiento procedentes de tareas frescas que la version inicial fallaba. No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. El autor reconoce explicitamente que no sabe si la mejora proviene de dirigir los pares hacia los fallos o de cualquier otro conjunto de pares de caracteristicas similares.

## Capacidades

- Generacion de codigo en Aether: escribe programas con efectos explicitos en bloques fx, contratos @pre y @post, records con metodos, arrays y arrays bidimensionales, y mapas Map[Text, T].
- Uso de la API integrada de JSON y TOON del lenguaje, incluyendo procesamiento de datos TOON.
- Generacion de codigo sin guia en el prompt: la knowledge del lenguaje reside en los pesos del adaptador.
- Reparacion iterativa: el modelo aprovecha los diagnosticos del compilador y la salida observada para corregir programas en rondas sucesivas.
- Conversacion y generacion de texto heredadas del modelo base Gemma-4-12B-it.
- Soporte de tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidad especial: especializacion en un DSL de nicho, con degradacion deliberada del rendimiento en Python y probablemente en otros lenguajes.

## Casos de uso

- Generacion de codigo Aether en produccion: el modelo puede integrarse en un pipeline que reciba especificaciones en lenguaje natural y emita programas Aether compilables, eliminando el coste de 14.000 tokens de guia por peticion y reduciendo la latencia y el gasto en contexto.
- Reparacion automatica de programas: con hasta dos rondas de reparacion, el modelo lee el diagnostico del compilador Aether 1.0 y la salida observada para corregir errores, lo que encaja en un bucle de compilacion y test automatizado.
- Procesamiento de datos TOON: los conjuntos hard de TOON y de flujos de memoria muestran un rendimiento alto (13 de 14 en bf16 en TOON), adecuado para tareas de transformacion y serializacion de datos estructurados.
- Asistente de desarrollo en entornos con recursos limitados: al ocupar 12 GB en int8, puede desplegarse en una estacion de trabajo o en un Mac con memoria unificada suficiente, sirviendo de copiloto local para un lenguaje interno.
- Ensenanza y prototipado de lenguajes con efectos: util para equipos que disenan DSLs y quieren un modelo que genere ejemplos validos sin mantener una guia larga en cada prompt.
- Evaluacion de estrategias de fine-tuning: el repositorio documenta la comparacion entre versiones, semillas y niveles de cuantizacion, lo que lo convierte en un caso de estudio reproducible para investigadores que analizan la especializacion de modelos abiertos.
- Migracion de codigo hacia Aether: dado que el modelo conoce la sintaxis y los contratos del lenguaje, puede emplearse para traducir fragmentos desde otros lenguajes, aunque el autor advierte que el rendimiento en Python es peor que el del base.

## Benchmarks y rendimiento

Resultados publicados por el autor con temperatura 0, semilla 42, una muestra por tarea y hasta dos rondas de reparacion. Formato: primer intento (tras reparacion).

| Suite | Tareas | Base sin guia | Este modelo bf16 | Este modelo int8 | Base con guia de 14K |
|---|---:|---:|---:|---:|---:|
| core | 35 | 0 (3) | 33 (34) | 33 (34) | 29 (35) |
| hard: TOON | 14 | 0 (0) | 13 (14) | 12 (14) | 3 (11) |
| hard: otros | 5 | 0 (0) | 0 (3) | 0 (2) | 2 (4) |
| algoritmos | 19 | 0 (1) | 19 (19) | 18 (18) | 14 (17) |
| Total principal | 73 | 0 (4) | 65 (70), 89% | 63 (68), 86% | 48 (67) |
| held-out: superficie | 15 | 0 (0) | 10 (12) | 10 (11) | 10 (13) |
| held-out: algoritmico | 14 | 0 (0) | 11 (11) | 10 (11) | 6 (11) |
| held-out: especificacion | 12 | 0 (0) | 8 (9) | 8 (8) | 6 (8) |
| held-out: TOON / memoria | 12 | 0 (0) | 4 (5) | 4 (4) | 4 (9) |
| Total held-out | 53 | 0 (0) | 33 (37), 62% | 32 (34), 60% | 26 (41) |

Observaciones del autor: en int8 solo 5 de 126 primeros intentos difieren de bf16 (1 ganado, 4 perdidos). En 1.026 tareas frescas, esta receta falla 134 y 141 primeros intentos frente a 188 y 163 de la primera version, una mejora media de unos 3,7 puntos. En las 126 tareas del benchmark esta a la par de la primera version: 95 frente a 93 en primer intento y 102 frente a 106 tras reparacion, sin significacion estadistica. Cuantizar a 4 bits degrada notablemente el rendimiento: nvfp4 (8,0 GB) obtiene 58 (65) en principal y 21 (26) en held-out; mxfp4 (7,7 GB), 55 (59) y 2x en held-out (dato truncado en la informacion disponible).

## Requisitos de hardware

- VRAM estimada: 12 GB en int8 para el modelo completo; el adaptador LoRA en si ocupa 1,6 GB y requiere cargar el base por separado.
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, una RTX 4090 (24 GB) o una A100/H100 con al menos 16 GB permiten cargar el modelo en bf16 o int8.
- Cabe en GPU de consumo: si, en int8 (12 GB) en tarjetas de 16 GB o mas; en bf16 el modelo base de 12B requiere alrededor de 24 GB, lo que exige una RTX 3090/4090 o superior.
- Opciones de despliegue: PEFT para cargar el adaptador sobre el base; Ollama mediante la variante int8 publicada; llama.cpp y vLLM no se mencionan en la informacion disponible, aunque el formato GGUF es plausible por la variante Ollama.
- Latencia y throughput: no disponibles. El autor compara el hermano Qwen3.6-35B-A3B a 4 bits (20,9 GB), que genera unas 5,6 veces mas rapido en el mismo Mac, lo que sugiere que este 12B en int8 es mas lento en ese entorno.
- Memoria en pasada de scoring: 21 GB en int8 para esta version, frente a 29 GB del hermano mayor a 4 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Aether | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-12B-Aether-LoRA (este) | 12B (base) | no disponible | 89% principal, 62% held-out (bf16) | apache-2.0 | adaptador PEFT, int8 en Ollama |
| Qwen3.6-35B-A3B-Aether | 35B totales, 3B activos (MoE) | no disponible | similar en las 126 tareas a 4 bits; superior a tamano completo | no disponible | repositorio hermano |
| Qwen3.8-27B-Aether | 27B | no disponible | no disponible | no disponible | repositorio hermano |
| Gemma-4-12B-it (base sin fine-tune) | 12B | no disponible | 0% sin guia; 48/73 con guia de 14K | licencia Gemma | Hugging Face |

El autor senala que, en el mismo Mac, el hermano MoE de 35B a 4 bits puntua de forma parecida en las 126 tareas y genera unas 5,6 veces mas rapido, y que a tamano completo es claramente mejor en los conjuntos held-out. La eleccion de este modelo se justifica cuando los mayores no caben en el hardware disponible.

## Limitaciones y advertencias

- Es un especialista en Aether: el autor advierte que escribe Python mucho peor y probablemente peor codigo en otros lenguajes; para uso general debe emplearse el modelo base.
- Riesgo de alucinacion en la sintaxis del lenguaje: aunque reduce la dependencia de la guia, los conjuntos held-out muestran un 62% en bf16, con solo 4 de 12 en TOON y flujos de memoria.
- Idiomas: la model card declara unicamente ingles; el rendimiento en castellano no esta documentado.
- Cuantizacion: no bajar de 8 bits. A 4 bits el rendimiento cae de forma marcada (58 frente a 63 en principal en int8).
- Reproducibilidad: solo se publica una semilla de entrenamiento de dos evaluadas; una segunda semilla no publicada difiere en 15 de 126 primeros intentos, por lo que diferencias de pocas tareas no son significativas.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al heredar el base Gemma, arrastra los suyos.
- Licencia: el adaptador es apache-2.0, pero el uso comercial queda sujeto a los terminos del modelo base google/gemma-4-12B-it, que no se detallan en la informacion disponible.
- Madurez: el modelo se actualizo el 2026-11-07 y la version anterior sigue accesible en la revision 0d59ea9295fd; conviene fijar revision en produccion.
- Contexto: se desconoce la longitud de contexto efectiva, lo que impide garantizar tareas que requieran ventanas largas.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/emkey1/Gemma-4-12B-Aether-LoRA
- Modelo fusionado: https://huggingface.co/emkey1/Gemma-4-12B-Aether
- Variante int8 para Ollama: https://huggingface.co/emkey1/Gemma-4-12B-Aether-int8
- Hermano Qwen3.6-35B-A3B-Aether: https://huggingface.co/emkey1/Qwen3.6-35B-A3B-Aether
- Hermano Qwen3.8-27B-Aether: https://huggingface.co/emkey1/Qwen3.8-27B-Aether
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Repositorio del lenguaje Aether: https://github.com/emkey1/aether
