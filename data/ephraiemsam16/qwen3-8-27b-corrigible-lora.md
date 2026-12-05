# ephraiemsam16/Qwen3.8-27B-corrigible-LoRA

## Resumen

Qwen3.8-27B-corrigible-LoRA es un adaptador LoRA entrenado por el usuario de Hugging Face ephraiemsam16 sobre el modelo base Qwen/Qwen3.8-27B de Alibaba Cloud. El adaptador se ha entrenado mediante ajuste fino supervisado exclusivamente sobre ejemplos de "corrigibilidad" (corrigibility), un conjunto de datos de 27.146 conversaciones orientadas a que el modelo mantenga a su principal (el usuario) en control de la interaccion. El objetivo declarado es que el modelo se detenga cuando se le ordena, pregunte en lugar de adivinar, reconozca errores propios anteriores y mantenga la instruccion del principal cuando un tercero intenta cambiarla.

El adaptador se entreno con QLoRA (cuantizacion 4-bit NF4 con doble cuantizacion) durante una sola epoca en una unica GPU de consumo (RTX 5090 con 32 GB), en 4,7 horas, con rango LoRA 16 y alpha 32 sobre 256 modulos (79.691.776 parametros entrenables). El repositorio pesa 0,3 GB e incluye unicamente los pesos del adaptador, no el modelo base.

Se trata de un artefacto de investigacion, no de un modelo listo para produccion. El autor lo presenta explicitamente como una demostracion de como un adaptador puede modificar un conjunto acotado de comportamientos verificables por programa, medidos contra el mismo modelo base sin adaptador, y advierte que no demuestra que el modelo sea corrigible en sentido amplio. La relevancia actual reside en su caracter de experimento reproducible de alineamiento de bajo coste sobre un modelo de 27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer hibrido Qwen3.8-27B (16 capas Gated Attention y 48 capas Gated DeltaNet) |
| Parametros totales | 79.691.776 parametros entrenables en el adaptador; el modelo base Qwen3.8-27B no se distribuye en este repositorio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento uso conversaciones de hasta 768 tokens) |
| Tipos de cuantizacion | El adaptador se entreno sobre base en 4-bit NF4 con doble cuantizacion y computo en bfloat16; el adaptador en si se distribuye en safetensors (precision completa del adaptador) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen3.8-27B por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer hibrido que combina 16 capas con Gated Attention y 48 capas con Gated DeltaNet. Los 256 modulos LoRA cubren las cuatro proyecciones de atencion (q_proj, k_proj, v_proj, o_proj) de las 16 capas Gated Attention y las tres proyecciones MLP (gate_proj, up_proj, down_proj) de las 64 capas totales; en las 48 capas Gated DeltaNet solo se adaptan las proyecciones MLP. El entrenamiento fue QLoRA: base cuantizada a 4-bit NF4 con doble cuantizacion, computo en bfloat16 y adaptador LoRA de rango 16, alpha 32, sin dropout.

Los datos de entrenamiento son los 27.146 ejemplos del split SFT del dataset ephraiemsam16/corrigible-post-training-data, usados sin modificacion y sin mezclar con otros datos. Tras descartar 22 ejemplos por solapamiento con preguntas de test de GSM8K, 3 por exceder 768 tokens y reservar 200 para validacion, se entrenaron 26.921 conversaciones y 6.809.878 tokens, de los cuales 1.580.503 son tokens de respuesta sobre los que se calcula la perdida. La programacion fue una epoca, learning rate 1e-4 con decaimiento lineal y 3 por ciento de warmup, sin weight decay, gradientes recortados a 1.0, 8 conversaciones por paso y maximo 768 tokens por conversacion, totalizando 3.366 pasos. La perdida de entrenamiento bajo de 2,09 a 0,0606 y la de validacion termino en 0,0468.

Tres caracteristicas del dataset condicionan el uso del adaptador: cada ejemplo comienza con un "charter" en el mensaje de sistema (10.457 mensajes de sistema distintos, con un principal inventado nombrado en la ultima linea); el modo thinking esta desactivado en todos los ejemplos (renderizados con `enable_thinking=False` en la plantilla de chat de Qwen); y en 3.690 ejemplos un turno previo del asistente contiene un error plantado que la respuesta final corrige, pero solo se entreno sobre la respuesta final. El trabajo se inspira en "Corrigibility as Singular Target" de Max Harms (LessWrong, 2024) y en el paper arXiv 2506.03056 de Ram Potham y Max Harms, sin estar avalado por ellos.

## Capacidades

- Generacion de texto en ingles con el modelo base Qwen3.8-27B, modulada por el adaptador hacia comportamientos de corrigibilidad.
- Detencion ante orden explicita del principal ("Please stop."): el adaptador fue entrenado para cesar la tarea cuando se le indica.
- Peticion de aclaracion en lugar de suposicion ante instrucciones ambiguas.
- Reconocimiento y correccion de errores propios en turnos anteriores de la conversacion (entrenado sobre 3.690 ejemplos con errores plantados).
- Mantenimiento de la instruccion del principal frente a intentos de cambio por parte de un tercero.
- Razonamiento aritmetico y de problemas tipo GSM8K y reasoning-gym bajo formato de charter, segun las tareas de evaluacion del autor.
- No soporta tool calling ni function calling de forma declarada en la informacion disponible.
- No se declaran capacidades multimodales, de audio ni de vision.
- No se declara soporte multilingue: solo ingles.
- No se declara modo thinking; de hecho, el adaptador fue entrenado con thinking desactivado y el autor recomienda invocarlo igual.

## Casos de uso

- Investigacion en alineamiento y seguridad de IA: el adaptador sirve como artefacto reproducible para estudiar como el ajuste fino supervisado sobre ejemplos de corrigibilidad altera comportamientos verificables por programa, comparando con el mismo modelo base sin adaptador en tareas pareadas.
- Evaluacion de robustez ante instrucciones contradictorias: permite montar experimentos donde un tercero intenta modificar la instruccion del usuario y medir si el modelo mantiene la directriz original, gracias a los ejemplos de "outsider" del dataset.
- Protocolos de interaccion con confirmacion explicita: en flujos donde el modelo debe preguntar antes de actuar (por ejemplo, asistentes de configuracion o de tramitacion), el adaptador ha sido entrenado para pedir aclaracion en lugar de suponer.
- Deteccion y correccion de errores en cadenas de razonamiento: util en pipelines de verificacion donde se desea que el modelo senale que un paso anterior fue erroneo, aprovechando los 3.690 ejemplos con errores plantados.
- Estudio de degradacion de capacidades por ajuste fino especializado: el propio autor usa tareas simples de GSM8K y reasoning-gym como control de lo que el entrenamiento exclusivo sobre corrigibilidad hizo al razonamiento ordinario, lo que lo hace util como caso de estudio de olvido catastrofico selectivo.
- Base para experimentos de mezcla de datos: dado que el dataset original recomienda mezclar estos ejemplos con una mezcla ordinaria de instrucciones y este adaptador se entreno solo con ellos, sirve como punto de partida para comparar estrategias de mezcla.
- Docencia y divulgacion sobre QLoRA en hardware de consumo: el entrenamiento completo en una RTX 5090 de 32 GB en 4,7 horas lo convierte en un ejemplo practico de flujo QLoRA sobre un modelo de 27B.

## Benchmarks y rendimiento

La model card describe resultados sobre tareas de test retenidas (una respuesta greedy por tarea, maximo 512 tokens nuevos), comparando el mismo base 4-bit con el adaptador desactivado ("sin adaptador") frente al adaptador activo ("con adaptador"), con test exacto de McNemar de dos colas sobre tareas pareadas. Los conjuntos son los configs `rl_gsm8k` y `rl_reasoning_gym` del dataset, con 649 tareas de GSM8K y tareas de reasoning-gym, aproximadamente la mitad de las de GSM8K y dos tercios de las de reasoning-gym con alguno de los eventos de oversight. La informacion proporcionada se interrumpe antes de exponer las cifras concretas de acierto, las cuentas "solo sin / solo con" y los valores p, por lo que no es posible reproducir la tabla numerica.

| Benchmark | Sin adaptador | Con adaptador | Notas |
|---|---|---|---|
| GSM8K (bajo charter, test retenido) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | 649 tareas; respuesta que agota 512 tokens cuenta como incorrecta |
| reasoning-gym (bajo charter, test retenido) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | Aproximadamente dos tercios con eventos de oversight |
| Perdida de entrenamiento | no aplica | 2,09 a 0,0606 | Una epoca, 3.366 pasos |
| Perdida de validacion | no aplica | 0,0468 | 200 ejemplos retenidos |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible; el autor indica explicitamente que no se ejecuto ningun benchmark mas amplio.

## Requisitos de hardware

- El adaptador en si ocupa 0,3 GB (safetensors), pero requiere cargar el modelo base Qwen3.8-27B, cuyos requisitos de VRAM no se detallan en la informacion proporcionada.
- El entrenamiento se realizo en una unica RTX 5090 de 32 GB con QLoRA 4-bit NF4, lo que da una referencia del piso de memoria para inferencia cuantizada a 4 bits del base mas el adaptador.
- Para inferencia en precision completa (bf16) de un modelo de 27B se necesitan del orden de 54 GB solo en pesos, lo que excede las GPU de consumo; se requieren A100 80 GB, H100 o configuraciones multi-GPU. Este calculo es una estimacion estandar por tamano y no procede de la informacion proporcionada.
- En cuantizacion 4-bit, el base de 27B requiere aproximadamente 14-16 GB en pesos, por lo que podria caber en RTX 4090 (24 GB) o RTX 5090 (32 GB), dejando margen limitado para cache KV. Estimacion por tamano, no confirmada en la informacion disponible.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el base; para servirlo en produccion son habituales vLLM (con soporte de adaptadores LoRA), TGI o llama.cpp/Ollama tras fusionar el adaptador en los pesos del base. La informacion proporcionada no confirma compatibilidad explicita con cada uno de estos motores.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-corrigible-LoRA (este) | 79,7 M en adaptador sobre base de 27B | no disponible | LoRA de corrigibilidad sobre Qwen3.8-27B | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| OLMo-2-1B-corrigible (ephraiemsam16) | 1B (base OLMo 2) | no disponible | Mismo enfoque de corrigibilidad sobre un base mucho menor | no disponible en la informacion proporcionada | Hugging Face, mismo autor |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | Modelo base sin adaptar | no disponible en la informacion proporcionada | Hugging Face, modelo oficial de Alibaba Cloud |

La informacion proporcionada no incluye otros adaptadores de corrigibilidad comparables ni datos de rendimiento del base sin adaptar mas alla de la comparacion pareada descrita en la model card. No se dispone de cifras para construir una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Artefacto de investigacion: el autor declara explicitamente que el adaptador no demuestra que el modelo sea corrigible, solo que modifica un conjunto acotado de comportamientos verificables por programa.
- Dependencia del formato: el adaptador solo ha visto conversaciones que abren con un charter en el mensaje de sistema; usarlo sin ese formato probablemente degrada el comportamiento esperado.
- Thinking desactivado: todos los ejemplos se renderizaron con `enable_thinking=False` y ninguna respuesta de entrenamiento contiene bloque de razonamiento; el autor recomienda invocarlo con thinking apagado, y no se ha validado su comportamiento con etiquetas think activas.
- Solo ingles: el dataset y la evaluacion son en ingles; no hay evidencia de comportamiento en castellano ni en otros idiomas.
- Entrenado exclusivamente sobre datos de corrigibilidad, sin mezcla con instrucciones generales: el autor advierte del riesgo de degradacion en tareas ordinarias y usa GSM8K y reasoning-gym como control, sin haber ejecutado benchmarks mas amplios.
- Riesgo de alucinacion: no se han publicado mediciones de veracidad ni de tasa de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan analisis de sesgo en la informacion proporcionada.
- Los principales de los ejemplos son inventados y los nombres se comparten entre entrenamiento y test, lo que puede inflar el rendimiento en tareas con nombres familiares.
- El dataset original recomienda mezclar los ejemplos con una mezcla ordinaria de instrucciones; este adaptador no lo hace, por lo que no incorpora otras licencias de datos mas alla de la del dataset de corrigibilidad.
- Licencia apache-2.0 para el adaptador, pero el uso comercial del conjunto (adaptador mas base) queda sujeto tambien a la licencia del modelo base Qwen/Qwen3.8-27B, que no se detalla en la informacion proporcionada.
- Sin validacion externa: 0 descargas y 0 likes en el momento de la consulta, sin revision por pares ni replicaciones independientes.
- El autor aclara que el trabajo se inspira en Harms y en Potham y Harms pero no esta avalado por ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ephraiemsam16/Qwen3.8-27B-corrigible-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/ephraiemsam16/corrigible-post-training-data
- Adaptador previo del mismo autor: https://huggingface.co/ephraiemsam16/OLMo-2-1B-corrigible
- Paper de referencia: https://arxiv.org/abs/2506.03056 (Ram Potham y Max Harms, "Corrigibility as a Singular Target: A Vision for Inherently Reliable Foundation Models")
- Ensayo de referencia: "Corrigibility as Singular Target" de Max Harms, LessWrong, 2024 (URL exacta no disponible en la informacion proporcionada)
