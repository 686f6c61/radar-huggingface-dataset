# ImLinze/Clotho-4B

## Resumen

Clotho-4B es un modelo multimodal compacto de aproximadamente 4.000 millones de parametros, desarrollado por ImLinze y afinado sobre Qwen/Qwen3.5-4B (licencia Apache 2.0). Su proposito es la comprension de narrativa de formato largo en cuatro frentes: novelas en siete idiomas, manga en ingles, japones y chino, transmisiones de anime en video H.264 y flujos nativos de audio y audio-video a 12,5 Hz. Resuelve un problema concreto: extraer y mantener de forma determinista entidades, dialogos, relaciones, cambios de estado y tramas de forma consistente a lo largo de horas de contenido, sin depender de filtros heuristicos fragiles ni de cadenas de ASR intermedias.

El modelo combina un backbone de lenguaje hibrido de atencion lineal y atencion completa con un codificador de vision intacto, y anade una extension modular de audio nativo (`omni-audio/`, unos 109 MB) que conecta un encoder Whisper-large-v3-turbo con un proyector causal de 12,5 tokens por segundo. Destaca por su despliegue en Apple Silicon: pesos MLX en 4 bits de unos 2,9 GB, un drafter especulativo MTP de 84 MB y un detector Pure-MLX de globos de manga que permite procesar paginas a 18,2 ms por pagina en un M4. En una maquina con 16 GB de RAM unificada mantiene vision, audio nativo y memoria narrativa rodante simultaneamente con un factor de tiempo real de 0,339x a 0,505x.

Su relevancia actual radica en que demuestra que un modelo de 4B puede sostener comprension narrativa multimodal de largo alcance en hardware de consumo, con salida estructurada verificable (DSL de una linea) y entrenamiento post-supervisado con GRPO de recompensa verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje hibrido (atencion lineal + atencion completa) con codificador de vision intacto; cabeza MTP para decodificacion especulativa |
| Parametros totales | ~4B (recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (PyTorch), 4-bit MLX (Apple Silicon) |
| Idiomas soportados | zh, en, ja, fr, de, es, ru (novelas); manga en en/ja/zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16 sharded ~8,8 GB; MLX 4-bit ~2,9 GB; MTP 4-bit ~84 MB; cabezas auxiliares ~30 MB) |

## Arquitectura y entrenamiento

El backbone de lenguaje es hibrido, con capas de atencion lineal combinadas con capas de atencion completa, y conserva el codificador de vision sin modificar (los 297 tensores de vision no se tocan durante el ajuste). Sobre esta base se anaden componentes especificos: una cabeza nativa de prediccion multi-token (MTP) afinada para decodificacion estructurada, un detector `PixelFPN` de 6,16M de parametros para globos de manga y paneles, y la extension de audio con encoder Whisper-large-v3-turbo de bloques causales de 2,0 s (128 mel, fusion de 4 capas) mas un LoRA Top-8 de 1,9 MB fusionado antes de la cuantizacion con 0,0 ms de sobrecoste en inferencia.

El ajuste se realizo con GRPO estratificado y recompensas verificables deterministicas que penalizan el incumplimiento del esquema canonico, la duplicacion de alias, la confusion de actores pasivos en escenas multi-actor, la perdida de memoria tras cortes duros y la lectura de cabeceras de serie o margenes legales en manga. La extension de audio se entreno con un encabezado audio-visual de 25 tokens, inmunidad a cortes de plano previo (10/10), emision nativa de entidades sin troceado por regex (10/10), cambio de codigo chino-ingles (CAiRE/ASCEND, 44,7% CER), musica equilibrada en 10 generos (50%) y prioridad de voz sobre musica de fondo de +0 a +15 dB. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Comprension de narrativa de formato largo en novelas (7 idiomas), manga (en/ja/zh) y anime en video H.264.
- Salida estructurada en una sola pasada mediante DSL de linea: ancla causal y de reparto de roles (`# 视角 | 分工 | 5W1H归并`) seguida de eventos 5W1H direccionales (`V|uid|who|whom|what|where|when|why_how`), entidades, alias, dialogos, relaciones, cambios de estado e hilos argumentales.
- Streaming nativo de audio a 12,5 Hz y streaming audio-visual de episodios completos, sin ASR intermedio.
- Memoria narrativa rodante (`RollingNarrativeMemory`) con inmunidad a memoria obsoleta tras cortes duros.
- Cache de caracteristicas de vision con M-RoPE 3D para fotogramas estaticos (de 153 ms a 0,8 ms).
- OCR de globos de manga en Pure-MLX con recorte en orden de lectura japones derecha-izquierda y ampliacion 2-3x; hook opcional `ocr_engine="auto"` con `manga-ocr`.
- Decodificacion especulativa con cabeza MTP afinada (49-63 tok/s en M4).
- Generacion de linea temporal HTML interactiva offline (`clotho_av_report.py`).
- Capacidades multilingues en chino, ingles, japones, frances, aleman, espanol y ruso, con cambio de codigo chino-ingles.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso agente, aunque el modelo base Qwen3.5-4B podria heredar parte de esas capacidades; no disponible en la informacion proporcionada.

## Casos de uso

- Resumen y seguimiento de tramas en novelas largas: el modelo procesa capitulos en una sola pasada y emite eventos 5W1H con entidades, alias y cambios de estado, lo que permite construir bases de conocimiento de personajes y relaciones sin post-procesado heuristico.
- Traduccion y localizacion asistida de manga: el detector `PixelFPN` localiza globos, los recorta en orden de lectura japones y los amplia, mejorando el OCR de kanji verticales pequenos y numeros grabados; el resultado alimenta dialogos estructurados en en/ja/zh.
- Indexacion y busqueda de episodios de anime: el streaming audio-visual de episodios completos con memoria rodante permite generar resumenes por escena, listas de entidades y lineas temporales HTML navegables sin cortar el video en fragmentos.
- Accesibilidad y subtitulado en tiempo real: el modelo procesa audio nativo a 12,5 Hz con prioridad de voz sobre musica (+0 a +15 dB) y sin ASR intermedio, lo que reduce la latencia en la generacion de subtitulos y descripciones de escena.
- Analisis de contenido audiovisual en produccion: la inmunidad a cortes duros y la deteccion de diapositivas estaticas (`#scene 同上`) evitan repeticiones y alucinaciones en retransmisiones con cambios bruscos de plano.
- Investigacion en comprension narrativa: la salida DSL verificable y las recompensas GRPO deterministas facilitan la evaluacion reproducible de modelos sobre grafos de eventos y consistencia de entidades.
- Despliegue en portatiles Apple Silicon: con 2,9 GB de pesos MLX 4-bit y 5,10 GB de memoria unificada pico, es viable ejecutar inferencia multimodal local en un Mac con 16 GB sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una imagen de tarjeta de benchmarks (`clotho_benchmark_card.png`) pero no incluye cifras numericas de MMLU, HumanEval, GSM8K ni similares. Los unicos datos de rendimiento explicitos son de despliegue: 0,339x-0,505x RTF (2,0x-2,95x mas rapido que tiempo real) en un Apple M4 de 16 GB con 5,10 GB de memoria unificada pico, 49-63 tok/s con decodificacion especulativa, 18,2 ms por pagina en el detector de globos, y 153 ms a 0,8 ms en la cache de vision para fotogramas estaticos.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 8,8 GB en BF16 (PyTorch); unos 2,9 GB en MLX 4-bit mas 84 MB del drafter MTP y unos 30 MB de cabezas auxiliares; la extension de audio anade unos 109 MB.
- Memoria pico documentada: 3,46-5,10 GB de RAM unificada en Apple M4 de 16 GB.
- GPU recomendadas: no se documentan requisitos para CUDA; el modelo se presenta optimizado para Apple Silicon (MLX). Para PyTorch BF16 se indica compatibilidad con CUDA, Linux y MPS, sin GPUs concretas recomendadas.
- Cabe en GPU de consumo: si, en tarjetas con al menos 10-12 GB de VRAM en BF16 (por ejemplo RTX 4070 Ti, RTX 4080, RTX 4090) o en Mac con 16 GB de memoria unificada para la variante MLX 4-bit.
- Opciones de despliegue: libreria MLX para Apple Silicon; `transformers` (>=4.51) con PyTorch >=2.5 y accelerate para CUDA/Linux/MPS. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 49-63 tok/s en M4 con decodificacion especulativa; 0,339x-0,505x RTF en streaming audio-visual; 18,2 ms por pagina en el detector de globos; 0,8 ms por fotograma estatico con cache de vision.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de especificaciones completas de alternativas en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el modelo base Qwen/Qwen3.5-4B (Apache 2.0) comparte tamano y licencia, pero no incluye las extensiones de narrativa, manga, audio nativo ni decodificacion especulativa de Clotho-4B. No se conocen en la informacion disponible otros modelos de 4B con capacidades equivalentes de comprension narrativa multimodal y streaming audio-visual nativo.

## Limitaciones y advertencias

- El recuento de parametros (~4B) figura como no verificado en la ficha de Hugging Face; no debe inferirse tamano de pesos ni VRAM a partir de el.
- No se documenta la longitud de contexto soportada, lo que impide planificar el procesamiento de documentos o episodios muy largos sin pruebas previas.
- El modelo esta orientado a narrativa y manga; su rendimiento en tareas generales de codigo, matematicas o razonamiento agente no esta documentado.
- El OCR de manga depende de la calidad del detector `PixelFPN`; la model card menciona mejoras en kanji verticales y numeros grabados, pero no se aportan tasas de error globales.
- La extension de audio se entreno con cambio de codigo chino-ingles (44,7% CER en CAiRE/ASCEND); el rendimiento en otros pares de idiomas no esta documentado.
- La inmunidad a alucinaciones en audio puro con musica de fondo se reporta como 0/12 dialogos fabricados en el conjunto de entrenamiento, pero no hay evaluacion independiente publicada.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero el modelo base Qwen3.5-4B tambien es Apache 2.0, por lo que no se anaden restricciones adicionales conocidas.
- El despliegue optimizado (MLX 4-bit, drafter MTP, detector Pure-MLX) es especifico de Apple Silicon; en CUDA/Linux solo se documenta la ruta PyTorch BF16 con mayor consumo de memoria.
- No se documenta soporte de tool calling ni de agentes multi-paso; para esos casos de uso habria que evaluar el modelo base por separado.

## Enlaces

- Hugging Face: https://huggingface.co/ImLinze/Clotho-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Encoder de audio: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de cambio de codigo citado: https://huggingface.co/datasets/CAiRE/ASCEND
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.
