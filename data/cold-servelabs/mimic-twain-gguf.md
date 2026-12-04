# Cold-ServeLabs/Mimic-Twain-GGUF

## Resumen

Mimic-Twain es un adaptador LoRA de estilo creativo construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer de mezcla de expertos (MoE) con 26,4 mil millones de parametros totales y 5,4 mil millones activos. Lo desarrolla Cold-Serve Labs, un laboratorio independiente de una sola persona, y su objetivo es reproducir la prosa creativa y satirica de Mark Twain sin necesidad de system prompt en inferencia: el ajuste se ha internalizado en los pesos del adaptador.

El modelo resuelve un problema concreto de los adaptadores de estilo: la mayoria dependen de una instruccion de sistema que empuja al modelo a "actuar" como un autor, lo que produce resultados fragiles y facilmente reversibles. Aqui el LoRA congela la cabeza `lm_head` y ajusta las capas de atencion y MLP, de modo que el registro estilistico queda fijado en el modelo. El repositorio publicado es la version GGUF, aunque el autor advierte que no distribuye pesos cuantizados a 4 bits porque la fusion RTN NVFP4 degrada los deltas de las MLP del MoE.

La relevancia actual es doble: por un lado, demuestra un pipeline de ajuste de estilo con DPO on-policy sobre un MoE con atencion en bucle; por otro, documenta de forma inusualmente honesta un fallo de arquitectura (bucles de repeticion) y su correccion mediante preferencias generadas por el propio modelo. El contexto y los idiomas soportados no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion en bucle (capas L06-L17 ejecutadas tres veces) |
| Parametros totales | 26,4 B (modelo base Inkling-2-Mini) |
| Parametros activos | 5,4 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; el autor descarta 4 bits NVFP4 por degradacion (rho = 0,0015); pesos exactos via LoRA (1,46 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); LoRA en safetensors via `Cold-ServeLabs/Mimic-Twain-LoRA` |

## Arquitectura y entrenamiento

El modelo base es un MoE de 26,4 B parametros con 5,4 B activos y una innovacion estructural: las capas L06 a L17 se ejecutan tres veces cada una (atencion en bucle). El adaptador Mimic-Twain congela `lm_head` y entrena solo las proyecciones de atencion y MLP, lo que lo diferencia de su modelo hermano Mimic-Human, que ajusta unicamente `lm_head` como adaptador anti-slop de uso diario.

El entrenamiento se hizo en dos fases sobre un corpus de ocho libros de dominio publico de Mark Twain (338 capitulos, 958.622 palabras), con siete libros para entrenamiento y uno reservado para evaluacion. La fase A fue SFT offline multi-longitud (36 pasos, 284 filas), que aprendio la voz pero genero bucles severos de repeticion (15 de 32 cortes en EQ-Bench CW v3) incluso con datos libres de bucles y MLP congeladas. La fase B fue DPO on-policy anti-bucle (24 pasos, 67 pares, beta = 10) usando como rechazadas las propias salidas con bucles de la fase A y como elegidas pasajes limpios de 1.100 a 1.700 palabras; los cortes bajaron a 0 de 32 y distinct-4 subio a 0,974. Todo el entrenamiento se ejecuto en el nivel gratuito de Tinker con coste de 0,00 USD. Un intento previo de censura por regex elimino 40 de 85 pasajes (incluidos los 11 de Huckleberry Finn), lo que hundio la puntuacion de 58,58/57,84 a 47,64; restaurar los pasajes integros recupero el rendimiento.

## Capacidades

- Generacion de prosa creativa y satirica en el registro de Mark Twain sin system prompt.
- Transferencia de estilo literario con voz consistente en textos largos (pasajes de 1.100 a 1.700 palabras sin bucles tras la fase B).
- Escritura de ficcion y narrativa de formato largo con diversidad lexica alta (distinct-4 de 0,974).
- Razonamiento y generacion de texto general heredados del modelo base Inkling-2-Mini (no verificados de forma independiente en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de ficcion con voz de autor: el adaptador produce prosa satirica y narrativa en el registro de Twain sin necesidad de instrucciones de sistema, util para editoriales que quieran explorar pastiches literarios o reediciones anotadas con texto generado.
- Prototipado de personajes narrativos: escritores pueden usar el modelo para redactar dialogos y escenas con un tono concreto y despues editar, aprovechando la coherencia de voz en pasajes de mas de mil palabras.
- Investigacion sobre transferencia de estilo: el pipeline SFT + DPO on-policy documentado sirve como referencia reproducible para estudiar como se fija un estilo en un MoE sin tocar la cabeza de salida.
- Generacion de contenido satirico para medios: articulos de opinion o columnas humoristicas con registro decimonono, siempre con revision editorial por el riesgo de alucinacion.
- Educacion literaria: generar ejercicios de imitacion de estilo o comparaciones entre pasajes originales y sinteticos para clases de literatura.
- Experimentacion con decodificacion y control de repeticion: el caso de los bucles de la fase A y su correccion con DPO es un banco de pruebas para estudiar degeneracion en MoE con atencion en bucle.
- Despliegue local en GGUF: al publicarse en formato GGUF, puede integrarse en flujos de `llama.cpp` u Ollama para pruebas de escritura asistida en maquina local, aunque el autor advierte sobre la perdida de calidad en cuantizaciones agresivas.

## Benchmarks y rendimiento

| Benchmark | Version previa (corpus censurado) | Version final (corpus restaurado) |
|---|---|---|
| EQ-Bench Creative Writing v3 | 47,64 | 58,58 / 57,84 |
| Cortes por bucle (fase A) | 15 de 32 | no aplica |
| Cortes por bucle (fase B, tras DPO) | no aplica | 0 de 32 |
| Distinct-4 | no disponible | 0,974 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 26,4 B parametros totales, una cuantizacion de 8 bits requeriria del orden de 26-28 GB y una de 4 bits unos 14-16 GB, pero el autor desaconseja 4 bits por la degradacion medida (rho = 0,0015 en NVFP4).
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, cabria esperar A100 40/80 GB o H100 para precision completa, y RTX 4090 (24 GB) solo con cuantizaciones bajas y asumiendo perdida de calidad.
- Cabe en GPU de consumo: probablemente en RTX 4090 con cuantizacion de 4-5 bits, pero el autor no lo recomienda por la perdida de los deltas del adaptador.
- Opciones de despliegue: formato GGUF, compatible con `llama.cpp` y derivados como Ollama; los pesos LoRA exactos estan en `Cold-ServeLabs/Mimic-Twain-LoRA` (1,46 GB) para fusion sobre el base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mimic-Twain | 26,4 B totales / 5,4 B activos | no disponible | LoRA de estilo Twain sobre Inkling-2-Mini | Apache 2.0 | GGUF + LoRA en HF |
| Mimic-Human | 26,4 B totales / 5,4 B activos | no disponible | LoRA `lm_head`-only anti-slop sobre Inkling-2-Mini | Apache 2.0 | HF (`Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA`) |
| Inkling-2-Mini (base) | 26,4 B totales / 5,4 B activos | no disponible | MoE con atencion en bucle, uso general | no disponible | HF (`thinkingmachines/Inkling-2-Mini`) |

No se dispone de datos de benchmarks comparativos entre estos tres modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de bucles de repeticion: la arquitectura con atencion en bucle favorece la degeneracion; aunque el DPO la elimino en la evaluacion (0 de 32 cortes), el fenomeno puede reaparecer con prompts o longitudes fuera de distribucion.
- Alucinacion: es un modelo de estilo, no de hechos; no debe usarse como fuente de informacion historica o biografica sobre Twain o su obra.
- Contenido sensible: el corpus incluye pasajes de la obra original de Twain con lenguaje y estereotipos propios del siglo XIX; el autor restauro deliberadamente los 85 pasajes integros, por lo que el modelo puede reproducir ese registro.
- Cuantizacion: el autor advierte que la fusion RTN 4 bits NVFP4 degrada los deltas del adaptador (rho = 0,0015); los GGUF de baja precision pueden perder el estilo aprendido.
- Idiomas: no hay informacion sobre el soporte multilingue; el corpus de entrenamiento es exclusivamente en ingles.
- Contexto: no se especifica la longitud de contexto del modelo base en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini` antes de desplegar en produccion.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-GGUF
- LoRA exacto: https://huggingface.co/Cold-ServeLabs/Mimic-Twain-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano Mimic-Human: https://huggingface.co/Cold-ServeLabs/Inkling-2-Mini-Mimic-Human-LoRA
- Metodologia y criterios de benchmark (EN): https://coldservelabs.com/research/mimic-writing-finetuning
- Metodologia y criterios de benchmark (JA): https://coldservelabs.com/ja/research/mimic-writing-finetuning
- Familia Mimic: https://coldservelabs.com/mimic
- Apoyo al autor: https://ko-fi.com/coldservelabs
