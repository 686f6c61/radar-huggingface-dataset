# beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw

## Resumen

Qwen3.8-Flash-Next-Sushi-2.6bpw es un empaquetado cuantizado del modelo Qwen3.8-Flash-Next del equipo Qwen, preparado por el usuario beamster para sushi, un motor de inferencia nativo para Apple Silicon. El modelo base es un transformer con mezcla de expertos (MoE) de 25.959.006.099 parametros totales, con capacidad de entrada de imagen y texto, y una longitud de contexto nativa de 262.144 tokens que el empaquetado extiende hasta 1.048.576 mediante YaRN x4. Su proposito es hacer viable la ejecucion local de un modelo de esta escala en un Mac de 64 GB de memoria unificada.

La innovacion principal de este empaquetado es la compresion agresiva de los expertos enrutados: las 48 capas x 512 expertos, mas la capa MTP, se almacenan en formato EXL3 a 2,6 bits por peso, mientras que la parte densa (atencion, GDN, expertos compartidos, hyper-connections, indexer, embedding y lm_head) se mantiene en 8 bits afines. Ademas, incluye una tabla de embeddings n-gram de 4 bits (grupo de tamano 32) que se lee desde el SSD y nunca se carga en memoria de GPU, y la torre de vision Qwen3-VL ViT para entrada de imagen y video.

Es relevante ahora porque demuestra que es posible llevar un modelo MoE multimodal de 26 mil millones de parametros a un portatil de Apple Silicon con una perdida de calidad medida y acotada: su KLD frente al checkpoint bf16 es de 0,1355, comparable al de oMLX oQ4e (0,1370) pero ocupando 25 GiB menos de memoria de GPU. El empaquetado esta atado a sushi v1.0.4 o superior sobre macOS 26.2 o superior y no carga en transformers, vLLM, mlx-lm ni exllamav3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), con atencion, GDN, expertos compartidos, hyper-connections, indexer, torre de vision Qwen3-VL ViT y cabeza MTP |
| Parametros totales | 25.959.006.099 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (YaRN x4 sobre los 262.144 nativos) |
| Tipos de cuantizacion | Expertos enrutados en EXL3 a 2,6 bits por peso; parte densa en 8 bits afines; tabla n-gram en 4 bits afines con grupo de tamano 32; KV cache a kv8 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (EXL3 para expertos, 8-bit affine para la parte densa, `ngram_table.bin` para la tabla n-gram) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con mezcla de expertos que combina atencion con GDN (gated delta networks), expertos compartidos, hyper-connections y un indexer, ademas de una torre de vision Qwen3-VL ViT para el procesamiento de imagenes y video. El empaquetado conserva la cabeza MTP (multi-token prediction), lo que habilita decodificacion especulativa. La configuracion de contexto aplica YaRN x4 sobre la ventana nativa de 262.144 tokens para alcanzar 1.048.576.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. El empaquetado en si no reentrena el modelo: aplica cuantizacion post-entrenamiento con un conversor propio del autor para EXL3 en los expertos y cuantizacion afín de 8 bits en la parte densa. La tabla n-gram se cuantiza a 4 bits con grupo de 32 a partir de la tabla bf16 publicada, y se almacena en un unico fichero `ngram_table.bin` que se lee desde el SSD sin ocupar memoria de GPU.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento extendido (la evaluacion del autor usa 12k tokens de razonamiento y 16k de salida).
- Entrada multimodal de imagen y texto, gracias a la torre de vision Qwen3-VL ViT incluida; tambien admite entrada de video segun la model card.
- Procesamiento de contexto largo de hasta 1.048.576 tokens mediante YaRN x4.
- Decodificacion especulativa mediante la cabeza MTP incluida.
- Capacidades de codigo y matematicas implicitas en el modelo base (la evaluacion incluye MMLU-Pro, OlympiadBench y LiveBench).
- Conversacion multi-turno (etiqueta `conversational`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local de razonamiento en un Mac de 64 GB: el empaquetado ocupa 43,95 GiB de pesos en memoria de GPU, lo que deja margen para KV cache y contexto. Adecuado para desarrolladores que quieren un modelo de razonamiento fuerte sin depender de la nube.
- Analisis de documentos largos: con 1.048.576 tokens de contexto, se pueden procesar libros completos, expedientes o bases de codigo en una sola pasada, manteniendo el contexto entre turnos.
- Procesamiento de imagenes y video en local: la torre de vision incluida permite describir capturas, extraer texto de imagenes o resumir video sin enviar datos a servicios externos, lo que es relevante para material confidencial.
- Evaluacion y prototipado de agentes: el modo de razonamiento extendido y la cabeza MTP permiten experimentar con cadenas de razonamiento largas y decodificacion especulativa en un entorno controlado.
- Investigacion sobre cuantizacion extrema: el empaquetado sirve como referencia para estudiar el compromiso entre KLD y memoria en un MoE de 26B, con datos comparativos publicados frente a otros packs.
- Generacion de codigo asistida en local: aunque no se documenta tool calling, el modelo base cubre tareas de codigo y el contexto largo permite trabajar sobre repositorios completos en un portatil.
- Despliegue en entornos sin conectividad: al ejecutarse integramente en Apple Silicon, es apto para escenarios de campo, auditoria o formacion donde no se permite salida a internet.

## Benchmarks y rendimiento

El autor publica una evaluacion de calidad de cuantizacion (KLD frente al checkpoint bf16, 16 prompts x 512 tokens, 7186 posiciones, KV cache a kv8) y una prueba de preguntas dificiles. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

| Pack | Pesos en memoria de GPU (GiB) | KLD | Acuerdo top-1 |
|---|---|---|---|
| Sushi-4bpw | 63,68 | 0,0592 | 92,89% |
| oMLX oQ5e | 83,97 | 0,0625 | 92,40% |
| mlx-serve mixed-4-8bit | 70,13 | 0,0818 | 91,39% |
| Sushi-3bpw | 49,33 | 0,1036 | 90,31% |
| **Sushi-2.6bpw** | **43,95** | **0,1355** | **89,08%** |
| oMLX oQ4e | 69,21 | 0,1370 | 88,87% |
| mlx-serve iQ-MLX 3.3bpw | 50,60 | 0,1987 | 86,28% |
| Vontra 4-bit g32 (TensorFold) | 75,60 | 0,2074 | 85,01% |
| Sushi-2bpw | 34,97 | 0,2080 | 85,94% |

Con la tabla n-gram bf16 en lugar de la de 4 bits, Sushi-2.6bpw obtiene un KLD de 0,1303. En la prueba LLMProbe Hard 50 (MMLU-Pro, OlympiadBench, LiveBench, NIST Juliet), el pack obtiene 44 correctas, 4 incorrectas y 2 parciales sobre 50, un 88,0%, con llmprobe 0.6.12, esfuerzo xhigh, 12k tokens de razonamiento y 16k de salida, KV de 8 bits y MTP.

## Requisitos de hardware

- Memoria de GPU estimada: 43,95 GiB de pesos en memoria de GPU para este pack; el objetivo declarado es un Mac de 64 GB de memoria unificada.
- Espacio en disco: aproximadamente 74 GiB en total (43,9 GiB de pesos mas 29,8 GiB de tabla n-gram de 4 bits). Con la tabla bf16, la tabla ocupa 95,4 GiB en disco, aunque no consume memoria de GPU.
- GPU recomendadas: exclusivamente Apple Silicon (SoC de la familia M) con macOS 26.2 o superior; no es compatible con GPU NVIDIA ni AMD.
- Cabe en GPU de consumo: si, en Mac con 64 GB de memoria unificada. El pack Sushi-2bpw, de 34,97 GiB, esta pensado para Mac de 48 GB.
- Opciones de despliegue: unicamente sushi v1.0.4 o superior. No carga en transformers, vLLM, mlx-lm ni exllamav3.
- Latencia y throughput: no disponibles en la informacion proporcionada. La cabeza MTP incluida permite decodificacion especulativa, que reduce la latencia de generacion, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD (vs bf16) | Memoria GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Sushi-2.6bpw (este) | 25,96B | 1.048.576 | 0,1355 | 43,95 GiB | Qwen Community 1.0 | Hugging Face, solo sushi |
| Sushi-3bpw | 25,96B (mismo base) | 1.048.576 | 0,1036 | 49,33 GiB | Qwen Community 1.0 | Hugging Face, solo sushi |
| oMLX oQ4e | 25,96B (mismo base) | no disponible | 0,1370 | 69,21 GiB | Qwen Community 1.0 | Hugging Face |
| mlx-serve iQ-MLX 3.3bpw | 25,96B (mismo base) | no disponible | 0,1987 | 50,60 GiB | Qwen Community 1.0 | Hugging Face |

La comparativa se limita a otros empaquetados del mismo modelo base, ya que no se dispone de datos de modelos alternativos de la misma categoria en la informacion proporcionada. Frente a oMLX oQ4e, este pack logra un KLD ligeramente mejor con 25 GiB menos de memoria; frente a mlx-serve iQ-MLX 3.3bpw, reduce el KLD en aproximadamente dos tercios con 6,7 GiB menos.

## Limitaciones y advertencias

- Compatibilidad restringida: solo funciona con sushi v1.0.4 o superior en Apple Silicon con macOS 26.2 o superior. No es utilizable en ecosistemas NVIDIA, CUDA, transformers, vLLM, mlx-lm ni exllamav3.
- Perdida de calidad por cuantizacion: el KLD de 0,1355 y el acuerdo top-1 del 89,08% implican una degradacion medible frente al bf16; para tareas de alta precision puede ser preferible Sushi-3bpw o Sushi-4bpw.
- Requisito de disco elevado: 74 GiB con la tabla de 4 bits, y la tabla n-gram se lee desde el SSD, por lo que la latencia depende de la velocidad de almacenamiento.
- Licencia: Qwen Community License 1.0, con condiciones especificas para servicios comerciales a gran escala; es necesario revisar el fichero LICENSE antes de un uso comercial.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento adecuado fuera de los idiomas cubiertos por el modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como en cualquier modelo generativo, persiste el riesgo en tareas factuales.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Tool calling y capacidades de agente: no confirmados en la informacion disponible, por lo que no deben asumirse en produccion.
- La evaluacion LLMProbe Hard 50 es una muestra pequena (50 preguntas) y debe interpretarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-2.6bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio de sushi: https://github.com/beamivalice/sushi
- Documentacion de uso de sushi: https://github.com/beamivalice/sushi/blob/main/docs/usage.md
- Pack Sushi-4bpw (tabla n-gram bf16): https://huggingface.co/beamster/Qwen3.8-Flash-Next-Sushi-4bpw
- Pack mlx-serve mixed-4-8bit: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-mixed-4-8bit
- Pack mlx-serve iQ-MLX 3.3bpw: https://huggingface.co/ddalcu/Qwen3.8-Flash-Next-MLX-Serve-iQ-MLX-3.3bpw
- Repositorio de mlx-serve: https://github.com/ddalcu/mlx-serve
