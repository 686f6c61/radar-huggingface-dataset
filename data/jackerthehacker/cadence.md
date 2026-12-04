# JackertheHacker/Cadence

## Resumen

Cadence es un modelo generativo de mapas de ritmo (beatmaps) para juegos de ritmo de cuatro teclas (4K), desarrollado por el usuario JackertheHacker. A partir de un fichero de audio y un nivel de dificultad objetivo entre 1★ y 30★, el modelo detecta la rejilla de beats de la cancion y genera una partitura sincronizada en formato Quaver (`.qp`) u osu!mania (`.osz`), incluyendo la posibilidad de producir un mapset completo con cuatro dificultades. Se trata de un Transformer encoder-decoder de 70,1 millones de parametros (aproximadamente 140 MB en bf16) publicado bajo licencia MIT.

El modelo resuelve un problema muy concreto del ambito del charting: la generacion automatica de patrones jugables y musicalmente coherentes sin intervencion humana. Frente a aproximaciones previas como Dance Dance Convolution (2017) o los modelos de linaje osuT5, Cadence introduce una rejilla musical de 24 subdivisiones por beat, un encoder de audio puro que se ejecuta una sola vez por cancion y un decoder U-Net autorregresivo con atencion cruzada local al audio y classifier-free guidance sobre la senal sonora.

Su relevancia actual radica en la combinacion de un tamano reducido (cabe en GPU de consumo), una velocidad de generacion de aproximadamente 7,3 segundos para una cancion de tres minutos en una RTX 3070 y unas metricas de alineacion temporal (Onset F1 de hasta 89,7%) superiores a las reportadas por los trabajos academicos previos en la comparativa del autor. El repositorio de Hugging Face tiene un tamano de 0,1 GB y registra 6 descargas en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (encoder de audio de 6 capas + decoder U-Net de 10 capas) |
| Parametros totales | 70,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de auto-atencion de 128 tokens; atencion cruzada al audio de ±24 beats; lookahead de audio de 5 puntos |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo orientado a audio, no a texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`champion.pt`, checkpoint EMA en bf16) |

## Arquitectura y entrenamiento

Cadence es un Transformer encoder-decoder de 70,1 millones de parametros con pesos EMA en bf16. El pipeline se articula en cuatro etapas. Primero, la cancion se ajusta a una rejilla musical de 24 subdivisiones por beat detectada mediante la herramienta externa Beat This!, lo que permite representar de forma limpia ritmos de 1/4, 1/6, 1/8, 1/12 y 1/24. Segundo, un encoder de audio puro combina embeddings musicales de Muscriptor con flujo de loudness y onsets en 8 bandas, pasa por un stem ConvNeXt fino de 2 capas y 6 capas Transformer bidireccionales, y cachea la memoria de la cancion para que la generacion de multiples dificultades sea rapida. Tercero, un decoder U-Net de 10 capas genera de forma autorregresiva tokens alternos de `[Time Δ, 4K Note/Hold Action]`, condicionados unicamente por la dificultad objetivo mediante AdaLN/FiLM.

El decoder incorpora varias innovaciones tecnicas: auto-atencion deslizante de 128 tokens para mantener la suavidad de los patrones recientes y evitar bucles de repeticion al final de la cancion; atencion cruzada local al audio de ±24 beats mas un lookahead de 5 puntos para anclar el fraseo a baterias, voces y drops; Audio-CFG con escala 1,5 para amplificar las decisiones guiadas por el audio frente a habitos genericos de charting; y una mascara gramatical de estado de holds 4K que garantiza notas largas validas en cada paso. El entrenamiento es en dos fases: una pre-trenamiento sobre aproximadamente 14.000 charts completos de Quaver 4K con espejado y permutacion aleatoria de carriles para equilibrar manos, y un fine-tuning de calidad exclusivamente sobre beatmaps rankeados con promediado EMA de pesos.

## Capacidades

- Generacion de beatmaps 4K completos y sincronizados para Quaver (`.qp`) y osu!mania (`.osz`).
- Control de dificultad explicito mediante un parametro de estrella objetivo en el rango 1★–30★, con un error absoluto medio reportado de 0,39★ usando best-of-4.
- Deteccion automatica de la rejilla de beats de la cancion (via Beat This!) y alineacion de notas a eventos musicales reales.
- Generacion de un mapset completo con cuatro dificultades a partir de una sola pasada del encoder de audio.
- Soporte de notas largas (holds) con gramatica garantizada al 100% de validez.
- Equilibrio de manos (sesgo izquierda/derecha del 0,29%) y variedad de patrones en el ultimo cuarto de la cancion (metrica Q4 de 0,67 frente a 0,66 del ground truth humano).
- Sincronizacion de la densidad de notas con la energia del audio (correlacion de +0,62).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio de entrada como lenguaje ni capacidades multilingues de texto: es un modelo especializado de generacion de charts.

## Casos de uso

- Charting automatico para creadores de contenido de Quaver y osu!mania: el modelo convierte cualquier pista en un mapset jugable en segundos, lo que permite a streamers y mappers publicar contenido sobre canciones nuevas sin invertir horas en edicion manual.
- Generacion de packs de dificultades progresivas: con el control de estrellas 1★–30★ se puede pedir a Cadence un mapset de cuatro dificultades coherentes entre si, reutilizando la memoria de audio cacheada del encoder para que las cuatro generaciones sean rapidas.
- Prototipado rapido en produccion musical y sellos discograficos: generar charts de demostracion para promocionar un lanzamiento en plataformas de juegos de ritmo antes de encargar el charting oficial a un mapper humano.
- Investigacion en generacion musical condicionada: el modelo sirve como baseline reproducible (MIT, 70 M de parametros) para estudiar alineacion audio-evento, control de dificultad y uso de classifier-free guidance sobre senales de audio.
- Herramientas de accesibilidad y aprendizaje: generar versiones de dificultad baja (1★–5★) de canciones para jugadores noveles o para entrenamiento progresivo, aprovechando el bajo sesgo de manos y la validez gramatical del 100%.
- Integracion en pipelines de automatizacion de torneos y ligas: generar charts estandarizados para canciones de una pool concreta y verificar la dificultad objetivo de forma programatica antes de publicar el mapset.
- Edicion asistida: usar la salida de Cadence como borrador inicial que un mapper humano refina, reduciendo el tiempo de charting en canciones de estructura repetitiva o generos con ritmo irregular.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor. Cada trabajo se evalua sobre datasets, juegos y ventanas de tolerancia distintos, por lo que la comparativa es una referencia amplia y no un leaderboard con split identico.

| Modelo | Juego / formato | Arquitectura | Tolerancia | Onset F1 |
|---|---|---|---|---|
| Dance Dance Convolution (Donahue et al., ICML 2017) | 4K StepMania (Fraxtil / ITG) | CNN + LSTM | ±20 ms | 68,1% / 69,7% |
| osu!mania Seq2Seq (linaje osuT5) | 4K osu!mania | Transformer encoder-decoder | ±25 ms | 72,8% / 73,8% |
| Cadence (70M) | 4K Quaver / osu!mania | Beat-Grid U-Net Transformer + Audio-CFG | ±30 ms | 80,1% – 89,7% |

Metricas de calidad sobre canciones no vistas retenidas:

| Metrica | Cadence (70M) | Ground truth humano |
|---|---|---|
| Onset Alignment F1 (±30 ms) | 80,1% – 89,7% | no disponible |
| Difficulty Control (MAE, best-of-4) | 0,39★ | no disponible |
| Late-Song Pattern Variety (Q4) | 0,67 | 0,66 |
| Audio Energy Sync | +0,62 | +0,60 |
| Hand Balance Bias | 0,29% | ~0,0% |
| Grammar Validity | 100% | 100% |
| Velocidad de generacion (RTX 3070, bf16, CUDA Graph) | ~7,3 s por cancion de 3 min | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 140 MB en bf16; con el encoder de audio y las activaciones, la huella es muy reducida y cabe holgadamente en cualquier GPU de consumo con al menos 2-4 GB de VRAM (estimacion a partir del tamano del modelo, no publicada de forma explicita).
- GPU recomendadas: el autor reporta tiempos en RTX 3070; cualquier GPU moderna con soporte bf16 (RTX 30xx/40xx, A100, H100, L4) es adecuada. En GPU de gama baja o sin CUDA, la inferencia en CPU es posible pero mas lenta.
- Cabe en GPU de consumo: si, incluidas RTX 3060, RTX 3070, RTX 4060 y superiores.
- Opciones de despliegue: la aplicacion de escritorio oficial para Windows del repositorio de GitHub (con instalacion mediante `install.ps1`) y carga directa en Python con PyTorch y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: aproximadamente 7,3 segundos por cancion de 3 minutos en una RTX 3070 con bf16 y CUDA Graph. El encoder de audio se ejecuta una sola vez por cancion y su memoria se cachea, de modo que generar varias dificultades adicionales es mas rapido que la primera.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / representacion | Onset F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadence (70M) | 70,1 M | Rejilla de 24 slots/beat, ventana de 128 tokens, ±24 beats de atencion cruzada | 80,1% – 89,7% | MIT | Hugging Face + app Windows |
| Dance Dance Convolution | no disponible | frames de audio, CNN + LSTM | 68,1% / 69,7% | no disponible | publicacion ICML 2017 |
| osu!mania Seq2Seq (linaje osuT5) | no disponible | tokens de eventos, encoder-decoder Transformer | 72,8% / 73,8% | no disponible | no disponible |

Cadence se posiciona como la alternativa de menor tamano y mayor F1 reportado en la comparativa del autor, con la ventaja adicional de una licencia permisiva (MIT) y pesos publicos, frente a trabajos academicos cuya disponibilidad de pesos y codigo no esta confirmada en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks comparan modelos evaluados sobre datasets, juegos y ventanas de tolerancia distintos; las cifras no constituyen un leaderboard con split identico y deben interpretarse como referencia amplia.
- El modelo solo genera charts 4K para Quaver y osu!mania; no cubre otros modos (7K, 5K, std) ni otros juegos sin conversion manual.
- El rango de dificultad 1★–30★ incluye valores extremos; el propio autor reporta que el F1 baja a 80,1%–83,4% en el barrido extremo de 0,37★–29,86★, por lo que la calidad en los extremos es inferior a la del rango estandar.
- Depende de herramientas externas para la deteccion de beats (Beat This!) y para los embeddings musicales (Muscriptor); errores en la deteccion de la rejilla afectan directamente a la sincronizacion.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes ni capacidades multilingues. No debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K.
- Riesgo de alucinacion en el sentido de patrones musicalmente plausibles pero no jugables o poco divertidos; el autor mitiga parte del problema con la mascara gramatical y el equilibrio de manos, pero no se documentan estudios de jugabilidad con jugadores humanos.
- Sesgos conocidos: el pre-entrenamiento se realizo sobre aproximadamente 14.000 charts de Quaver 4K, por lo que el estilo generado hereda los sesgos de esa comunidad y puede no encajar con las convenciones de osu!mania.
- Licencia MIT: permite uso comercial y modificacion con atribucion; aun asi, conviene verificar las licencias de las dependencias externas (Beat This!, Muscriptor) antes de un despliegue en produccion.
- El repositorio tiene un tamano de 0,1 GB y solo 6 descargas; no hay senales de adopcion amplia ni de mantenimiento a largo plazo.
- La fecha de creacion del repositorio (2026-12-03) y la ausencia de pipeline declarado en Hugging Face limitan la integracion directa con `transformers`; es necesario cargar los pesos manualmente con PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JackertheHacker/Cadence
- Repositorio GitHub (app de escritorio y codigo fuente): https://github.com/JackB-4/Cadence
- Instalador de un comando para Windows: `irm https://raw.githubusercontent.com/JackB-4/Cadence/main/studio/install.ps1 | iex`
- Paper de referencia Dance Dance Convolution (Donahue et al., ICML 2017): no disponible en la informacion proporcionada
- Paper de referencia osu!mania Seq2Seq / linaje osuT5: no disponible en la informacion proporcionada
- Herramienta Beat This! (deteccion de beats): no disponible en la informacion proporcionada
- Muscriptor (embeddings musicales): no disponible en la informacion proporcionada
