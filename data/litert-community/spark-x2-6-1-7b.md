# litert-community/Spark-X2.6-1.7B

## Resumen
Spark-X2.6-1.7B es un modelo de lenguaje denso de 1,71 mil millones de parametros desarrollado por el SparkLLM Team, pensado como modelo de razonamiento con modo de pensamiento explicito (etiquetas think) antes de emitir la respuesta. Conserva la arquitectura de Spark-X2.5-1.7B y concentra sus mejoras en el post-entrenamiento, con 28 capas, atencion con sliding window y ventana de contexto efectiva de 4.096 tokens en los archivos convertidos. Esta publicacion concreta, de la organizacion litert-community, es una conversion del checkpoint original a LiteRT-LM en formato `.litertlm`, orientada a inferencia on-device en moviles y equipos de borde.

La relevancia de esta ficha esta en que demuestra un modelo de razonamiento de 1,7B ejecutandose a 27,4 tok/s en la GPU de un Galaxy S26 y a 51,4 tok/s en la GPU de un iPhone 18 Pro, manteniendo un GSM8K de 82 puntos frente a los 84 del modelo en bf16. Es decir, se acerca al rendimiento en precision completa con una huella de 1,7 GB en disco y cuantizacion int4 en las proyecciones MLP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso con atencion por ventana deslizante (3 capas sliding-window de 512 por cada capa de atencion completa), compuertas sigmoideas por cabeza en la salida de atencion y MLP con compuerta exact-GELU |
| Parametros totales | 1.710 millones (1,71B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en la cache KV de los archivos LiteRT-LM; ventana deslizante de 512 tokens en las capas sliding-window |
| Tipos de cuantizacion | int4-mlp (atencion int8, proyecciones gate/up del MLP int4 blockwise-32 OCTAV, down projection y capa de salida int8, embedding int8) e int8 dinamica por canal |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM) ademas del checkpoint original en safetensors de XHToken/Spark-X2.6-1.7B |

Dimensiones adicionales de la arquitectura: hidden size 2.048, 8 cabezas de consulta y 2 cabezas KV de 256 dimensiones cada una, vocabulario de 131.072 entradas con pesos de embedding compartidos.

## Arquitectura y entrenamiento
El modelo es un decoder transformer denso de 28 capas con hidden size 2.048 y atencion agrupada (8 cabezas de consulta, 2 de clave-valor). La innovacion estructural mas destacable es la mezcla de atencion: por cada capa de atencion completa hay tres capas con sliding window de 512 tokens, lo que reduce el coste de la cache KV en secuencias largas sin eliminar la capacidad de atencion global. Las salidas de atencion pasan por compuertas sigmoideas por cabeza y los MLP emplean compuertas exact-GELU. El vocabulario de 131.072 entradas esta atado a la capa de salida.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni los metodos concretos de post-entrenamiento; la model card original solo indica que la mejora de capacidad respecto a Spark-X2.5-1.7B proviene de un post-entrenamiento mejorado. El modelo incluye un modo de razonamiento que genera su cadena de pensamiento entre etiquetas think antes de la respuesta final, y la conversion a LiteRT-LM declara un canal `thought` para que el runtime separe el razonamiento del texto entregado al usuario. La conversion se realizo con litert-torch 0.9.3 para LiteRT-LM 0.19.0, con activaciones fp32 en GPU y operadores compuestos de LiteRT-LM para las escrituras de cache KV y los productos de atencion.

## Capacidades
- Generacion de texto autoregresiva con modo de razonamiento explicito (etiquetas think) antes de responder.
- Aritmetica y matematicas elementales: 8/8 en el conjunto de preguntas cortas del autor (incluye dos preguntas aritmeticas y una comparacion de decimales).
- Razonamiento de sentido comun y tareas linguisticas basicas: capitales, opuestos, dias de la semana, rimas y traduccion.
- Conversaciones multi-turno: supera una prueba de 3 turnos que combina plantar un hecho, calcular y recuperar el hecho, descartando el pensamiento de cada turno de la cache KV.
- Control del esfuerzo de razonamiento mediante el parametro `reasoning_effort` (valores `low` y `high`).
- Plantilla de chat compatible con el formato del autor (mensajes system, user y assistant) y renderizado identico byte a byte a la plantilla Jinja original.
- Tokenizador con soporte de Latin-1, Latin Extended-A, emoji, CJK, digitos y espacios en blanco.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion disponible.

## Casos de uso
- Asistentes offline en moviles Android e iOS: el archivo int4-mlp ocupa 1,7 GB y decodifica a 27,4 tok/s en GPU de Galaxy S26 y 51,4 tok/s en iPhone 18 Pro, lo que permite un asistente conversacional completo sin conexion ni envio de datos a la nube.
- Razonamiento matematico en el dispositivo: con GSM8K de 82 puntos sobre 100 preguntas y modo de pensamiento activado, es adecuado para resolver problemas aritmeticos paso a paso en apps educativas o de calculo asistido sin servidor.
- Clasificacion y respuesta a preguntas cortas con latencia baja: el conjunto de 8 preguntas de respuesta unica se resuelve 8/8 en todos los dispositivos probados, por lo que encaja en tareas de QA de una sola respuesta con requisitos de privacidad estrictos.
- Conversaciones multi-turno con memoria de contexto: la cache KV de 4.096 tokens y la prueba superada de 3 turnos lo hacen viable para dialogos de soporte en los que hay que recordar datos aportados en turnos previos.
- Procesamiento de texto multilingue en el borde: el tokenizador cubre Latin-1, Latin Extended-A y CJK, por lo que puede usarse para normalizacion, resumen o extraccion en aplicaciones que manejan texto en varios alfabetos sin salir del dispositivo.
- Prototipado de modelos de razonamiento en LiteRT-LM: los archivos son compatibles con la CLI `litert-lm` desde la version 0.15.0 hasta la 0.19.2 en CPU de Mac, lo que permite validar pipelines de conversion y cuantizacion antes de portar a produccion movil.
- Evaluacion de cuantizacion en pipelines de IA de borde: al ofrecer las variantes int4-mlp e int8 con diferencias medidas de rendimiento (82 frente a 80 en GSM8K, 27,4 frente a 25,8 tok/s), sirve como caso de referencia para decidir el esquema de cuantizacion en produccion.

## Benchmarks y rendimiento

GSM8K sobre las primeras 100 preguntas de test, greedy, pensamiento activado, prompt 0-shot con cadena de pensamiento que pide la respuesta como `#### <numero>`, 3.584 tokens de salida y cache KV de 4.096:

| Configuracion | GSM8K | Preguntas sin finalizar |
|---|---|---|
| PyTorch bf16 (referencia) | 84 | 14 |
| LiteRT-LM int4-mlp | 82 | 21 |
| LiteRT-LM int8 | 80 | 14 |

Otras mediciones publicadas por el autor:

| Prueba | Resultado |
|---|---|
| 8 preguntas cortas, Mac (CPU y GPU), ambos archivos | 8/8 |
| 8 preguntas cortas, Galaxy S26 (GPU int4-mlp, GPU int8, CPU int8) | 8/8 en las tres |
| 8 preguntas cortas, Pixel 11 Pro (GPU y CPU, ambos archivos) | 8/8 |
| 8 preguntas cortas, iPhone 18 Pro (GPU y CPU, ambos archivos) | 8/8 |
| Con `reasoning_effort` low, Mac GPU, 1.792 tokens de salida | int8 8/8 (contexto 4.096); int4-mlp 7/8 con contexto 2.048 y 4.096 |
| Multi-turno de 3 turnos, greedy | Superado en GPU con ambos archivos y en CPU con int4-mlp e int8 |
| Tokenizador, 234 cadenas de prueba | 234/234 identicas a la libreria `tokenizers` |
| Plantilla de chat, 54 renderizados | Identicos byte a byte a la plantilla Jinja del autor |

Velocidad de decodificacion (1.024 tokens de prefill, 256 generados, 2026-10-31):

| Dispositivo y archivo | Rendimiento |
|---|---|
| Galaxy S26 GPU, int4-mlp | 27,4 tok/s |
| Galaxy S26 GPU, int8 | 25,8 tok/s |
| iPhone 18 Pro GPU, int4-mlp | 51,4 tok/s |
| iPhone 18 Pro GPU, int8 | 51,5 tok/s |
| Mac GPU, int8 | 151,5 tok/s |
| Mac GPU, int4-mlp | 147,0 tok/s |

## Requisitos de hardware
- VRAM estimada: los archivos pesan 1.706 MB (int4-mlp) y 1.836 MB (int8); con activaciones fp32 en GPU, el consumo de memoria del dispositivo debe cubrir aproximadamente 2-3 GB segun el contexto utilizado.
- GPU de movil recomendadas: GPU del Galaxy S26 (27,4 tok/s con int4-mlp), GPU del iPhone 18 Pro (51,4 tok/s) y GPU del Pixel 11 Pro, todas con resultados 8/8 en correccion.
- Equipos de sobremesa: la GPU de un Mac alcanza 147-151 tok/s, con ventaja del 3 % para el archivo int8.
- Cabe en GPU de consumo: no se han publicado mediciones en tarjetas como RTX 4090 o similares; el tamaño de los archivos permite alojarlos en cualquier GPU con al menos 4 GB de memoria, pero no hay cifras verificadas de rendimiento en ese hardware.
- Opciones de despliegue: LiteRT-LM 0.19.0 mediante API Python, rueda de Android en PyPI, build iOS 0.19.0-20261029 (nightly CLiteRTLM) y CLI `litert-lm` (probada en CPU de Mac en las versiones 0.15.0 a 0.19.2; el archivo int4-mlp no carga en 0.15.0). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 1.024 tokens y generacion de 256 tokens en las mediciones anteriores; el modelo de 3.584 tokens de salida en GSM8K se ejecuto sin agotar la cache de 4.096.
- Recomendacion del autor: en telefono usar siempre el archivo int4-mlp en GPU, por ser mas rapido, 130 MB mas pequeno y ligeramente superior en GSM8K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-1.7B LiteRT-LM int4-mlp | 1,71B denso | 4.096 | 82 (int4-mlp), 84 (bf16) | Apache-2.0 | `.litertlm` en Hugging Face |
| Spark-X2.6-1.7B LiteRT-LM int8 | 1,71B denso | 4.096 | 80 | Apache-2.0 | `.litertlm` en Hugging Face |
| Spark-X2.6-1.7B bf16 | 1,71B denso | 4.096 en la cache de la conversion | 84 | Apache-2.0 | Checkpoint original en XHToken/Spark-X2.6-1.7B |
| Spark-X2.6-4B | No disponible | No disponible | No disponible | No disponible | Antecesor de la serie con 4B; sin datos en la informacion disponible |
| Spark-X2.5-1.7B | 1,71B denso | Estructura identica a X2.6-1.7B | No disponible | No disponible | Generacion anterior; sin datos en la informacion disponible |

## Limitaciones y advertencias
- No se especifican los idiomas soportados oficialmente; el tokenizador procesa correctamente texto en Latin-1, Latin Extended-A y CJK, pero no hay evaluacion publicada de calidad por idioma.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion. Las pruebas de correccion se limitan a 8 preguntas de respuesta unica y al primer centenar de preguntas de GSM8K.
- El razonamiento se separa de la respuesta mediante un canal `thought`, pero en CPU se ha observado un fallo: en uno de los dos prompts de forma libre probados, el archivo int8 en CPU emitio un cierre de etiqueta think literal y reescribio la respuesta. El autor recomienda usar GPU.
- Con `reasoning_effort` en `low`, el archivo int4-mlp falla la pregunta de la rima (responde "purple"), tanto con contexto de 2.048 como de 4.096.
- La cache KV de los archivos LiteRT-LM es de 4.096 tokens; esto limita las conversaciones largas y obliga a truncar o gestionar el contexto fuera del runtime.
- El archivo int4-mlp no carga con la CLI `litert-lm` 0.15.0; conviene fijar versiones de runtime superiores.
- En GSM8K, int4-mlp deja 21 de 100 preguntas sin finalizar frente a 14 en bf16 e int8, lo que indica mayor probabilidad de agotar el presupuesto de tokens sin cerrar el razonamiento.
- No hay datos sobre sesgos del modelo, evaluaciones de seguridad ni impacto en uso comercial; la licencia Apache-2.0 no impone restricciones adicionales conocidas.

## Enlaces
- [Hugging Face: litert-community/Spark-X2.6-1.7B](https://huggingface.co/litert-community/Spark-X2.6-1.7B)
- [Modelo base: XHToken/Spark-X2.6-1.7B](https://huggingface.co/XHToken/Spark-X2.6-1.7B)
- [Repositorio LiteRT-LM](https://github.com/google-ai-edge/LiteRT-LM)
