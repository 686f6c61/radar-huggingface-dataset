# Madmer/Swift-Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Swift-Qwen4-35B-A3B-Heretic-GGUF es una cuantizacion Q4_K_M con matriz de importancia (imatrix) del modelo exploitnet/Swift-Qwen4-35B-A3B-Heretic, a su vez un fine-tune de Qwen4-35B-A3B realizado por UkisAI con la modificacion "Swift" (que acorta el razonamiento) y la modificacion "Heretic" (que elimina la mayoria de los rechazos). El autor de esta cuantizacion es Madmer, y no se ha realizado ningun entrenamiento: solo conversion y cuantizacion a formato GGUF.

El modelo es un transformer de arquitectura MoE (mixture of experts) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun la nomenclatura A3B del nombre, y un contexto declarado de 262.144 tokens con cache KV en int8. Incluye un codificador de vision (mmproj en BF16) para tareas image-text-to-text y una tabla de n-gramas (engram) empaquetada como archivo separado obligatorio.

Su relevancia practica radica en que permite ejecutar un modelo MoE de 35B en un portatil con 8 GB de VRAM y 64 GB de RAM mediante el motor Quasar (fork de Strata), alcanzando entre 69 y 87 tokens por segundo en una RTX 3070 Laptop. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B), con atencion dispersa y hyper-connections; codificador de vision separado |
| Parametros totales | 35B (20.480.458.752 parametros en los pesos del Hub) |
| Parametros activos | 3B (segun la nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens (cache KV int8, segun el autor) |
| Tipos de cuantizacion | Q4_K_M con imatrix (expertos en Q4_K y Q6_K; proyecciones de hyper-connection e indices de atencion dispersa en BF16; normas y router en F32); tabla engram en Q8_0; mmproj en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres archivos: modelo, tabla engram y mmproj) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con mezcla de expertos de 35B parametros totales y 3B activos, con atencion dispersa y hyper-connections. Sobre el se aplico el fine-tune Swift de UkisAI, orientado a acortar las cadenas de razonamiento, y la modificacion Heretic, que reduce los rechazos. Esta ficha corresponde unicamente a la cuantizacion Q4_K_M de ese modelo; no se ha entrenado nada en este repositorio.

La cuantizacion se realizo con llama.cpp b13435 a partir del checkpoint BF16 (revision 167c67bcea, con todos los archivos verificados por checksum). La matriz de importancia proviene de bartowski y se calculo sobre el modelo Swift (633 entradas, 543 chunks). Los expertos se distribuyen en 100 tensores en Q4_K y 20 en Q6_K; las proyecciones de hyper-connection y de indices de atencion dispersa permanecen en BF16, y las normas y el router de expertos en F32. Los datos del tokenizer y la plantilla de chat provienen de un GGUF existente de Qwen4-35B-A3B, con todos los tokens comparados contra el tokenizer del checkpoint. La cabecera de borrador MTP no se incluye en el repositorio.

## Capacidades

- Generacion de texto, razonamiento y resolucion de tareas cortas de logica, aritmetica, trazado de codigo, ensamblador x86 y layout de C++ (8 de 8 tareas acertadas en la evaluacion del autor).
- Capacidad multimodal image-text-to-text mediante el mmproj BF16, necesario solo para imagenes.
- Razonamiento con etiquetas think, acortado por el fine-tune Swift.
- Rechazos reducidos por la modificacion Heretic (modelo "uncensored").
- Contexto largo de hasta 262.144 tokens con cache KV int8.
- API compatible con OpenAI a traves del servidor de Quasar (puerto 8091, ruta /v1).
- Decodificacion especulativa MTP con una cabecera de borrador separada, no incluida en este repositorio.
- Soporte de tool calling y agentes: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de programacion en portatil con GPU consumer: el modelo se ejecuta en Quasar sobre una RTX 3070 Laptop de 8 GB con 64 GB de RAM, ofreciendo una API compatible con OpenAI para integrarlo en editores y flujos de desarrollo local.
- Razonamiento acotado en tareas tecnicas: el fine-tune Swift reduce el numero de tokens generados (11% menos que otro Q4_K_M sin Swift en las pruebas del autor), lo que resulta util en tareas de aritmetica, trazado de codigo y analisis de ensamblador donde se quiere una respuesta directa.
- Analisis de imagenes con texto: el mmproj BF16 permite pasar imagenes a un modelo de 35B en local, por ejemplo para describir capturas de pantalla o diagramas tecnicos.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y cache KV int8, es adecuado para resumir o consultar repositorios y documentos extensos, aunque el autor advierte de que los prompts largos no se probaron con esta cuantizacion.
- Integracion en Qwen Code Desktop: mediante el parche no oficial del autor se obtiene compactacion de contexto en segundo plano, panel de velocidad de generacion y carga/descarga del modelo bajo demanda.
- Experimentacion con modelos sin censura: para investigacion sobre comportamiento de modelos con rechazos reducidos, siempre bajo responsabilidad del usuario y con las advertencias del autor.
- Despliegue con llama.cpp en CPU: compatible con llama-server b13435 pasando la tabla engram con --shard, util para entornos sin GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta una evaluacion pequena en un portatil:

| Metrica | Valor |
|---|---|
| Tareas cortas con respuesta conocida | 8 de 8 resueltas |
| Tokens generados frente a otro Q4_K_M sin Swift | 5.736 frente a 6.472 (11% menos) |
| Longitud del razonamiento frente a otro Q4_K_M sin Swift | 6.277 frente a 7.425 caracteres (15% menos) |
| Perplejidad en texto fijo de 4.995 tokens | 6,30 (frente a 6,17 del otro modelo) |
| Velocidad en RTX 3070 Laptop 8 GB | 69-87 tokens por segundo con contexto corto |

El autor indica que la reduccion de tokens es mucho menor que la reportada para Swift en razonamiento largo, porque las tareas eran cortas. No se evaluaron la tasa de rechazo, los contextos largos ni las imagenes en esta cuantizacion.

## Requisitos de hardware

- VRAM estimada: el modelo esta disenado para ejecutarse con 8 GB de VRAM y 64 GB de RAM en el equipo probado (Core i7-11800H, RTX 3070 Laptop 8 GB, 64 GB DDR4-3200, Windows 11); los archivos preparados ocupan unos 22 GB adicionales de disco.
- GPU recomendadas: RTX 3070 Laptop 8 GB (equipo de prueba); no se han publicado requisitos para A100, H100 u otras GPU.
- Cabe en GPU consumer: si, en una RTX 3070 Laptop de 8 GB segun el autor.
- Opciones de despliegue: Quasar (motor y servidor con API compatible con OpenAI, fork de Strata) y llama.cpp b13435 (solo comprobado para compatibilidad en CPU, con --shard para la tabla engram).
- Latencia y throughput: 69-87 tokens por segundo para una peticion con contexto corto en el equipo de prueba.
- Muestreo recomendado en uso diario: temperature 1, top_p 0.95, top_k 20, frequency_penalty 0.2 (para evitar bucles en razonamiento largo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Heretic-GGUF (este) | 35B totales, 3B activos | 262.144 tokens | Perplejidad 6,30 en texto de 4.995 tokens; 8/8 tareas cortas | Apache 2.0 | GGUF en Hugging Face |
| Otro Q4_K_M de Qwen4-35B-A3B sin Swift (mencionado por el autor) | 35B totales, 3B activos | no disponible | Perplejidad 6,17; 6.472 tokens generados en las mismas tareas | no disponible | no disponible |
| exploitnet/Swift-Qwen4-35B-A3B-Heretic (modelo base BF16) | 35B totales, 3B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base original) | 35B totales, 3B activos | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo tiene rechazos reducidos por la modificacion Heretic y puede producir contenido danino o incorrecto; el autor declara que la responsabilidad del uso recae en el usuario.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; el autor solo reporta tareas cortas con respuesta conocida.
- La perplejidad de esta cuantizacion (6,30) es ligeramente peor que la de otro Q4_K_M sin Swift (6,17) en el mismo texto de prueba.
- La tasa de rechazo, los contextos largos y las imagenes no se evaluaron para esta cuantizacion; el autor advierte de que los prompts largos no se probaron.
- Requiere tres archivos: el modelo, la tabla engram (obligatoria) y el mmproj (solo para imagenes); la cabecera de borrador MTP no esta incluida.
- El proceso de preparacion con Quasar es manual: quasar launch --model-path no reconoce este modelo todavia.
- Otros programas basados en llama.cpp solo funcionan si permiten pasar un shard separado para la tabla engram.
- Idiomas soportados: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento del modelo sin censura puede incumplir politicas de plataformas o requisitos regulatorios segun el contexto de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Madmer/Swift-Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/exploitnet/Swift-Qwen4-35B-A3B-Heretic
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor Quasar: https://github.com/MMadmer/Quasar/tree/quasar
- Documentacion de Quasar para RTX 3070 Laptop: https://github.com/MMadmer/Quasar/blob/quasar/docs/RTX3070_LAPTOP.md
- Fork Strata: https://github.com/Niko1221/Strata
- Parche no oficial de Qwen Code Desktop: https://github.com/MMadmer/qwen-code-unofficial-patch
- Matriz de importancia de bartowski: https://huggingface.co/bartowski/ukisai_Swift-Qwen4-35B-A3B-GGUF
