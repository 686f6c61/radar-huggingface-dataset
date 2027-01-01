# ArifiLabs/WeSpeaker-ResNet34-LM-GGUF

## Resumen
WeSpeaker-ResNet34-LM-GGUF es una cuantizacion en formato GGUF del modelo de reconocimiento de hablante `Wespeaker/wespeaker-voxceleb-resnet34-LM` (WeNet/WeSpeaker), una red ResNet34-LM que produce embeddings de hablante de 256 dimensiones. La publica ArifiLabs como artefacto listo para su uso en su runtime nativo en C++20 `llama-voice.cpp` (v0.7.3), sin dependencias de Python. Con 6.630.080 parametros, el fichero F16 ocupa 12,7 MiB y funciona en CPU pura con 0 MiB de VRAM ocupada. El objetivo es la identificacion y verificacion de hablante (voiceprint), el bloqueo de autoeco de TTS y la gestion de hablantes en aplicaciones domesticas o de reunion, donde no se quiere cargar un modelo de audio en GPU. Es relevante ahora porque ofrece una huella de hablante de muy bajo coste computacional y porque ArifiLabs ha anunciado que sustituira `llama-voice.cpp` por su motor Vulkan `Sada`, dejando este repositorio como archivo historico. El autor declara que el modelo quedo primero de 7 modelos de hablante evaluados en 122 clips reales de campo lejano, con 0,00 % de EER y 1,0000 de AUC.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34-LM (red neuronal convolucional residual con capa de embedding lineal de 256 dimensiones, modelo base WeSpeaker) |
| Parametros totales | 6.630.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio sin ventana de contexto de texto; embeddings de 256 dimensiones por clip) |
| Tipos de cuantizacion | F16 (unico fichero publicado: `wespeaker-resnet34-f16.gguf`) |
| Idiomas soportados | en (segun metadatos; el modelo es de audio, no de texto) |
| Licencia | apache-2.0 (pesos); runtime y scripts de conversion MITNC-1.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
El modelo base es `Wespeaker/wespeaker-voxceleb-resnet34-LM`, una red ResNet34-LM de WeSpeaker/WeNet pensada para extraer embeddings de hablante de 256 dimensiones a partir de audio. ArifiLabs ha realizado una conversion y cuantizacion a GGUF F16 compatible con `llama-voice.cpp`, runtime nativo C++20 con soporte Vulkan parcial. No se publican en la informacion disponible detalles sobre el dataset de entrenamiento original (volumen de horas, composicion, uso de VoxCeleb), ni sobre si se aplico fine-tuning adicional, RLHF/DPO u otras tecnicas de refinado, aunque el nombre de la variante indica relacion con VoxCeleb. Como innovaciones del wrapper, la model card cita "triple-guarded Adaptive VoicePrints", agrupacion automatica de invitados (auto-guest clustering) y memoria por hablante, implementadas en el runtime y no en los pesos. El binario GGUF se presenta como el unico fichero necesario, con checksum SHA-256 publicado.

## Capacidades
- Verificacion de hablante: compara embeddings de 256 dimensiones para decidir si dos clips pertenecen a la misma persona.
- Identificacion de hablante (1:N): asignacion de un clip a un conjunto de VoicePrints enrolados.
- Extraccion de voiceprint para fichas persistentes de hablante (Speaker Person Cards).
- Bloqueo de autoeco de TTS: deteccion de voz generada por el propio sintetizador para no tratar la salida como entrada.
- Agrupacion automatica de hablantes invitados (auto-guest clustering) segun la descripcion del autor.
- Ejecucion sin Python y sin GPU: 0 MiB de VRAM declarados, con 37,3x tiempo real en CPU pura y 114,0x en GPU en el test del autor sobre `llama-voice.cpp v0.7.3`.
- Integracion como modelo de clasificacion de audio (pipeline `audio-classification`) con la libreria `gguf`.
- No dispone de generacion de texto, tool calling, razonamiento multi-paso ni capacidades multimodales fuera del audio.

## Casos de uso
- Identificacion de hablantes en un hogar: se enrolan unas pocas muestras por persona y el modelo genera un VoicePrint de 256 dimensiones que se compara contra la base local para etiquetar quien habla en cada turno, sin ocupar VRAM en un equipo domestico.
- Bloqueo de autoeco de asistentes con TTS: al pasar la salida del sintetizador por el modelo y comparar su embedding contra el del usuario enrolado, se descarta como entrada del reconocedor de voz y se evitan bucles.
- Control de acceso por voz en dispositivos empotrados: verificacion 1:1 contra un VoicePrint almacenado localmente, ejecutable en CPU en tiempo real con 12,7 MiB de RAM de modelo, adecuado para Raspberry Pi o mini PC.
- Etiquetado de reuniones y llamadas: combinado con `Nemotron-3-Diarization-GGUF`, el autor propone usarlo para asignar etiquetas nominales a los hablantes de una linea temporal de diarizacion de hasta 8 hablantes solapados.
- Transcripcion con hablante en un ASR local: al emparejar el modelo con un motor de reconocimiento de voz en C++ como `llama-voice.cpp`, se anota cada segmento transcrito con el hablante identificado.
- Investigacion acustica de campo lejano con recursos limitados: extraccion de embeddings para estudios de similitud vocal o prototipos de verificacion en entornos sin GPU, con un fichero F16 muy pequeno y licencia Apache-2.0.
- Filtrado y analitica de grabaciones: procesamiento por lotes en CPU para segmentar y agrupar clips por hablante antes de una revision manual.

## Benchmarks y rendimiento
| Prueba | Resultado reportado por el autor |
|---|---|
| EER en 122 clips reales de campo lejano | 0,00 % |
| AUC en el mismo conjunto | 1,0000 |
| Posicion en comparativa de 7 modelos de hablante | 1.o |
| Rendimiento CPU (warm / cold) | 37,8x / 29,1x tiempo real |
| Rendimiento GPU (`llama-voice.cpp v0.7.3`) | 114,0x tiempo real |
| VRAM en GPU | 0 MiB |

Los datos proceden de la model card y de la pagina de benchmarks del autor. No se han publicado resultados de benchmarks estandar (VoxCeleb EER, MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 0 MiB (la ejecucion es en CPU; el fichero F16 ocupa 12,7 MiB en memoria).
- GPU recomendadas: no aplica para inferencia basica; el runtime admite ruta GPU Vulkan con 114,0x tiempo real segun el autor, pero no especifica modelos concretos.
- Cabe en cualquier GPU de consumo (no necesita GPU) y en CPU de gama baja; el binario GGUF de 12,7 MiB cabe tambien en dispositivos empotrados.
- Opciones de despliegue: `llama-voice-cli` y `llama-voice-server` (v0.7.3) de ArifiLabs, con flags `--speaker-id` y `--speaker-id-cpu`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,034 s por segundo de audio a 29,1x tiempo real en CPU (cold) y 0,009 s por segundo de audio a 114,0x en GPU, segun los datos del autor. El repositorio anuncia proximamente el motor Vulkan `Sada` como sustituto de `llama-voice.cpp`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeSpeaker-ResNet34-LM-GGUF (este) | 6,63 M | no disponible (audio) | 0,00 % EER en el test del autor sobre 122 clips de campo lejano | Apache-2.0 | GGUF para llama-voice.cpp; 315 descargas |
| WeSpeaker/wespeaker-voxceleb-resnet34-LM (modelo base) | no disponible | no disponible | referencia del original, no reportada aqui | Apache-2.0 | Hugging Face, formato original |
| Nemotron-3-Diarization-GGUF | no disponible | no disponible | no disponible | no disponible | propuesto por el autor como complemento para diarizacion |

La informacion disponible no incluye otras alternativas de hablante con parametros y metricas comparables; los 7 modelos de la comparativa del autor no se enumeran en la model card.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos de genero, edad, acento o idioma; el modelo se presenta para ingles ("en") y no se garantiza su rendimiento en otros idiomas.
- La metrica de 0,00 % de EER y 1,0000 de AUC proviene de 122 clips del propio autor, un conjunto pequeno y no independiente; no debe tomarse como rendimiento esperado en produccion.
- Riesgo de confusion de hablantes en audio con ruido, reverberacion, habla solapada o clips muy cortos; el author recomienda combinarlo con diarizacion para reuniones con multiples hablantes.
- El repositorio esta marcado por el autor como futuro archivo historico tras la migracion a `Sada`; las URLs y el runtime actuales funcionan, pero no se garantiza su mantenimiento.
- La licencia Apache-2.0 aplica a los pesos; el runtime y los scripts de conversion usan MITNC-1.0, por lo que hay que revisar las condiciones de ese componente antes de distribuir un producto.
- No es un modelo de texto: no realiza generacion, razonamiento, tool calling ni agentes, aunque la busqueda muestre etiquetas genericas de plataforma.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/ArifiLabs/WeSpeaker-ResNet34-LM-GGUF
- Modelo base: https://huggingface.co/Wespeaker/wespeaker-voxceleb-resnet34-LM
- Runtime llama-voice.cpp v0.7.3: https://github.com/ArifiLabs/llama-voice.cpp/releases/tag/v0.7.3
- Comparador de audio y benchmarks: https://arifilabs.com/llama-voice-cpp/benchmarks.html
- Space de demostracion: https://huggingface.co/spaces/ArifiLabs/llama-voice-showcase
- Coleccion de voice GGUFs: https://huggingface.co/collections/ArifiLabs/local-voice-ai-gguf-6b1a2267c1ca6f3c94fb4723
- Portal del producto: https://arifilabs.com/llama-voice-cpp/
