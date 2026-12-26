# abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx4

## Resumen

Roo-Voice_MOSS_TTS_LT_mlx4 es una cuantizacion de 4 bits en formato MLX de un ajuste fino supervisado (SFT) de cuerpo completo sobre OpenMOSS-Team/MOSS-TTS-Local-Transformer, un modelo de sintesis de voz de 3.060 millones de parametros. Lo publica el usuario abliter8-ai y esta especializado en una unica voz denominada Roo, de registro baritono y acento estuario, a 24 kHz en mono. El modelo es susceptible a referencia: necesita el archivo `reference.wav` incluido en el repositorio para condicionar la inferencia y producir la voz, por lo que no existe una ruta solo-texto.

La relevancia de esta publicacion radica en su huella: el repositorio ocupa aproximadamente 2,29 GiB repartidos en 3 archivos grandes, frente a los 5,70 GiB de los pesos originales del modelo base en 2 archivos, lo que permite ejecutar sintesis de voz de un modelo de 3B en Apple Silicon con memoria unificada moderada. El runtime empleado es `mlx-audio` y las pruebas registradas se hicieron en un Apple M4 de 10 nucleos de GPU con 16 GB y en un Apple M1 Max de 32 nucleos de GPU con 64 GB.

Se trata de un modelo orientado a produccion de una sola voz y no a clonacion generica: el timbre y el acento residen en los pesos del ajuste fino, no en el clip de referencia, de modo que cambiar la referencia no convierte el modelo en otro hablante. La licencia declarada es Apache 2.0, los idiomas declarados se limitan al ingles y el pipeline es text-to-speech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de sintesis de voz MOSS TTS (moss_tts_delay) con cuantizacion MLX de 4 bits afines y grupo de tamano 32, BF16 retenido en embeddings y codec; codigo personalizado (custom_code) |
| Parametros totales | 3.060 millones segun el modelo base OpenMOSS-Team/MOSS-TTS-Local-Transformer; el recuento de parametros del repositorio cuantizado no esta verificado |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits MLX (afines, group size 32, BF16 retenido en la tabla de embeddings de texto y en el codec de audio); el autor ofrece tambien variantes MLX 8 bits, int8/int4 y GGUF Q4_K_M y bf16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), `model.safetensors` de aproximadamente 2,4 GB; 556 tensores; 21 archivos en el repositorio, de los cuales 3 grandes con Git LFS |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de sintesis de voz MOSS TTS en su variante Local Transformer, identificada en el repositorio como `moss_tts_delay`, que combina un transformer de audio con un codec de audio externo, OpenMOSS-Team/MOSS-Audio-Tokenizer, descargado por `mlx-audio` en tiempo de carga. Sobre el modelo base se aplico un ajuste fino supervisado de cuerpo completo, no un adaptador LoRA, segun indica la model card, entrenado con grabaciones propias del hablante Roo para especializarlo en su voz. El ajuste se realizo en origen antes de la cuantizacion: la model card situa la edicion de voz unica por encima de esta publicacion.

La cuantizacion es de 4 bits afines con grupo de 32 en las capas del transformer, mientras que la tabla de embeddings de texto y el codec de audio se mantienen en mayor precision de forma deliberada, porque fijan el suelo de tamano y concentran la fidelidad. El resultado son 556 tensores con un total de 2,29 GiB. La generacion se describe como limitada por el codec mas que por los pesos, por lo que en Apple Silicon la velocidad es la misma que en la variante de 8 bits y la ganancia de la cuantizacion es de tamano. No se detallan en la informacion disponible el numero de tokens, la composicion del dataset, procesos de RLHF o DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Sintesis de voz (text-to-speech) en ingles a 24 kHz mono para un unico hablante.
- Voz condicionada por referencia: requiere `reference.wav` en inferencia para reproducir la voz objetivo.
- Especializacion en un solo hablante, con timbre baritono y acento estuario fijados por el ajuste fino.
- Generacion de habla a partir de texto mediante el runtime `mlx-audio` en Apple Silicon.
- No es un clonador de voz generico: no esta disenado para producir voces distintas de Roo.
- No se documentan soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio de entrada ni modo de pensamiento.
- No se documenta capacidades multilingues: el unico idioma declarado es el ingles.

## Casos de uso

- Narracion de contenido de marca: el modelo se carga en `mlx-audio` con el `reference.wav` incluido y genera locuciones completas en la voz propietaria Roo, de manera coherente entre pasadas, al estar el timbre fijado en los pesos y no depender de un gag o de un clon externo.
- Asistente de voz local en portatil Apple Silicon: al ocupar el repositorio 2,29 GiB y caber en 16 GB de memoria unificada, permite integrar respuestas habladas en aplicaciones de escritorio sin salida a la nube, con la voz de marca ya entrenada.
- Audiolibros y podcast narrados por un personaje fijo: la especializacion en un solo hablante simplifica la produccion en serie de capitulos largos, y el codec a 24 kHz mono ofrece un formato de entrega estandar para distribucion en linea.
- Prototipado de interfaces de voz para juegos o personajes: al ser una implementacion de sintesis ligera, permite iterar di logos y respuestas en una maquina de desarrollo antes de trasladar la logica a otra plataforma, y el autor publica equivalentes int8/int4 y GGUF para destinos con GPU NVIDIA o CPU.
- Doblaje y sustitucion de locuciones en ingles: al requerir una referencia y rendir en el mismo tiempo que la version de 8 bits, encaja en pipelines donde importa el coste de almacenamiento del modelo por instancia (contenedores, imagenes ligeras) mas que la latencia bruta.
- Demostraciones y evaluacion de calidad vocacional: la pareja ajuste fino mas `reference.wav` permite comparar de forma reproducible el modelo 4 bits con la variante MLX 8 bits y con el bf16 en pruebas A/B de escucha, segun el propio esquema propuesto por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, MOS ni comparativas numericas de calidad) en la informacion disponible. La model card indica solo pruebas de escucha A/B, sin cifras, y dos ejecuciones registradas en dos combinaciones de dispositivo y motor:

| Dispositivo | Memoria | Sistema operativo | Build del motor | Contexto en la ejecucion | Estado |
|---|---|---|---|---|---|
| Apple M4 (10 nucleos de GPU) | 16 GB de memoria unificada | macOS 26.4.1 | No registrado | No registrado | Medido |
| Apple M1 Max (32 nucleos de GPU) | 64 GB de memoria unificada | macOS 26.5 arm64 | No registrado | No registrado | Medido |

La model card advierte de que los numeros de velocidad no cambian respecto a la variante de 8 bits y que la generacion esta limitada por el codec, no por el tamano de los pesos.

## Requisitos de hardware

- VRAM o memoria unificada: el repositorio ocupa 2,29 GiB de descarga, a los que se suman la cache de contexto y los buffers de trabajo del motor; no se publica un requisito de memoria cuantificado.
- Hardware probado: Apple M4 de 10 nucleos de GPU con 16 GB de memoria unificada en macOS 26.4.1 y Apple M1 Max de 32 nucleos de GPU con 64 GB en macOS 26.5 arm64. La model card aclara que un equipo no listado esta sin probar, no que sea incompatible.
- Caben en GPU de consumo de la familia Apple Silicon desde una configuracion de 16 GB de memoria unificada; para GPU NVIDIA, AMD o CPU el autor remite a las variantes int8/int4 y al GGUF Q4_K_M.
- Opciones de despliegue: `mlx-audio` en Apple Silicon; para otras plataformas el autor menciona transformers con bitsandbytes (int8/int4) y llama.cpp con GGUF Q4_K_M (Vulkan, ROCm, CUDA); tambien hay build bf16 de cuerpo completo.
- Latencia y throughput: no disponibles. La model card solo senala que en Apple Silicon la velocidad es igual que en 8 bits y que la generacion esta limitada por el codec.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Roo-Voice_MOSS_TTS_LT_mlx4 (este repo) | 3.060 M (base) | No disponible | MLX 4 bits, grupo 32 | Apache 2.0 | Hugging Face, runtime `mlx-audio` |
| Roo-Voice_MOSS_TTS_LT_mlx8 | 3.060 M (base) | No disponible | MLX 8 bits | Apache 2.0 | Hugging Face, runtime `mlx-audio` |
| Roo-Voice_MOSS_TTS_LT_int8 / int4 | 3.060 M (base) | No disponible | int8 / int4 | Apache 2.0 | Hugging Face, transformers + bitsandbytes |
| Roo-Voice_MOSS_TTS_LT_bf16 | 3.060 M (base) | No disponible | bf16 (sin cuantizar) | Apache 2.0 | Hugging Face |
| OpenMOSS-Team/MOSS-TTS-Local-Transformer | 3.060 M | No disponible | Pesos originales (5,70 GiB en 2 archivos) | No disponible en la informacion facilitada | Hugging Face |

La model card no ofrece metricas comparativas de calidad entre estas variantes mas alla de afirmar que en escucha A/B la version de 4 bits mantiene la voz de Roo y que la de 8 bits es la de mayor margen de calidad.

## Limitaciones y advertencias

- Dependencia estricta de referencia: el archivo `reference.wav` del repositorio condiciona la inferencia y es obligatorio; no hay ruta solo-texto.
- Un solo hablante por diseno: no es un sistema multi-hablante ni un clonador generico; cambiar la referencia no produce otra voz coherente.
- Degradacion por cuantizacion: el autor admite una diferencia de calidad potencialmente mayor frente a bf16/FP32 que en la variante de 8 bits, si bien sus pruebas de escucha no detectaron perdida en la voz.
- Idiomas: solo ingles declarado; no se documenta cobertura de castellano ni de otras lenguas.
- Memoria: los 2,29 GiB son tamano de descarga, no requisito de memoria; hay que anadir cache de contexto y buffers del motor.
- Plataforma: los pesos son MLX y el runtime probado es `mlx-audio` en macOS arm64; en otras plataformas el autor remite a variantes int8/int4, GGUF o bf16.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero no se detalla informacion sobre el consentimiento del hablante y los derechos sobre la voz sintetizada, aspect que debe verificarse antes de un uso productivo.
- Alucinacion y contenido: no se publican evaluaciones de fidelidad textual ni sesgos; en sintesis de voz, el riesgo relevante es la generacion de prosodia o artefactos en entradas atipicas, no calculable con la informacion disponible.
- Repositorio con muy baja adopcion (36 descargas, 0 me gusta) y revisiones recientes: el soporte puede ser limitado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx4
- Arbol de archivos de la revision citada: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx4/tree/d74d5fc534c71cb2e93ef07dd424ebb09b470550
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer
- Revision del modelo base citada: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Local-Transformer/tree/4ca6a06c14
- Codec de audio: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer
- Variante MLX 8 bits: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_mlx8
- Variante int8: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int8
- Variante int4: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_int4
- Variante bf16: https://huggingface.co/abliter8-ai/Roo-Voice_MOSS_TTS_LT_bf16
- Runtime mlx-audio: https://github.com/Blaizzy/mlx-audio
