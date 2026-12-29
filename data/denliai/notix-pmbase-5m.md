# DENLIAI/Notix-PMbase-5M

## Resumen
Notix-PMbase-5M (denominado internamente NOTEIX-PMbase-20M en la model card) es un modelo de generacion condicional de musica para piano que convierte descripciones textuales en ingles en secuencias MIDI. Lo desarrolla DENLIAI y se distribuye en Hugging Face bajo el pipeline text-to-audio, con licencia MIT.

La arquitectura es un transformer decoder-only con aproximadamente 19,5 millones de parametros, 6 capas, dimension de embedding 512, 8 cabezas de atencion y dimension de feed-forward 2048. Se entreno sobre el dataset MAESTRO v3.0.0 (interpretaciones de piano clasico con alineacion MIDI-audio) y utiliza el esquema de tokenizacion REMI con un vocabulario de 422 tokens.

Su interes practico es que es un modelo muy pequeno (repo de 0,3 GB, checkpoint entrenado en una Tesla T4 de 14,56 GB) que permite generar borradores de piezas de piano editables en MIDI desde una descripcion en lenguaje natural, en entornos de recursos limitados. La model card advierte de que las piezas largas pueden degradarse y que la ventana util de generacion es de aproximadamente 33 segundos a 1 minuto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 19.494.912 (segun model card; el ID del repo indica 5M, discrepancia no resuelta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens de contexto; longitud maxima de secuencia 706; texto maximo 192 |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision de entrenamiento; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles para las descripciones de texto (campo `language: en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`best_model.pt`, `latest.pt`) + `remi_tokenizer.json` |

Especificaciones adicionales de arquitectura: embedding 512, 6 capas, 8 cabezas, FFN 2048. Tokenizador MIDI REMI con vocabulario de 422 tokens, rango de pitch 21-109, resolucion de beat 8 y 4, 32 niveles de velocity, tempo 40-250 BPM, con soporte de tempo, compas, pedal de sustain y silencios. Framework: PyTorch.

## Arquitectura y entrenamiento
Modelo autorregresivo decoder-only de ~19,5M parametros que procesa una secuencia intercalada de caracteres del prompt textual (mapeados mediante `char_to_id`) y tokens REMI de MIDI, generando el segundo bloque a continuacion del primero. La tokenizacion REMI descompone la interpretacion en eventos de pitch, onset, duracion, velocity, tempo, compas, pedal y silencio, lo que permite una salida MIDI re-editable en un DAW. El limite de contexto es de 512 tokens, con longitudes maximas de secuencia de 706 y de texto de 192.

El entrenamiento se realizo sobre MAESTRO v3.0.0, un dataset de grabaciones de piano clasico con transcripciones MIDI alineadas. Se entreno en Google Colab con una GPU Tesla T4 (14,56 GB). No se documenta el numero de tokens de entrenamiento, la composicion exacta del subconjunto, ni si hubo etapas de RLHF, DPO o ajuste por preferencias. Tampoco se describen innovaciones como decodificacion especulativa o atencion lineal: la generacion usa muestreo estandar con temperature, top-k, top-p, penalizacion de repeticion y bloqueo de n-gramas repetidos.

## Capacidades
- Generacion de musica de piano en formato MIDI a partir de descripciones textuales en ingles (text-to-MIDI).
- Generacion de melodias nuevas e independientes, no solo continuacion de una semilla.
- Control de la creatividad y diversidad del muestreo mediante temperature, top-k (por defecto 40) y top-p (por defecto 0,92).
- Penalizacion de repeticion (por defecto 1,08) y bloqueo de n-gramas repetidos para evitar bucles de patrones cortos.
- Generacion de multiples variaciones de una misma peticion (por defecto 3 candidatas).
- Salida MIDI editable, con conversion posterior a WAV (FluidSynth + SoundFont GM) y a MP3 (FFmpeg).
- Reproduccion directa de la pieza dentro de Google Colab.
- No soporta tool calling, function calling, agentes, vision, audio, razonamiento multi-paso ni capacidades multilingues; es un modelo de dominio especifico (musica de piano).

## Casos de uso
- Prototipado creativo rapido para compositores: describir la pieza deseada (por ejemplo, piano solo emocional con melodia memorable y dinamica expresiva) y obtener varias variantes MIDI en segundos para elegir una y editarla en el DAW.
- Generacion de bandas sonoras basicas para videos y juegos indie: piezas de 33 segundos a 1 minuto suficientes para stings, loops de fondo o temas de menu, con conversion a MP3 mediante FluidSynth.
- Produccion musical asistida en entornos modestos: al ser un modelo de ~19,5M de parametros y repositorio de 0,3 GB, se ejecuta en CPU o en GPU consumer sobresaliente sin requisitos de VRAM.
- Investigacion sobre generacion condicional de simbolico musical: base pequena y reproducible (MAESTRO v3.0.0, REMI, 19 capas de 512) para experimentar con prompts condicionales, estrategias de muestreo y evaluacion de coherencia musical.
- Educacion y talleres de IA generativa: el flujo completo (descarga con `huggingface_hub`, inferencia, FluidSynth, FFmpeg) cabe en una sesion de Colab y permite comparar parametros de decodificacion y observar su efecto en la salida.
- Aumentacion de datos MIDI: generar variedad de piezas de piano condicionadas por descriptores estilisticos para ampliar conjuntos de entrenamiento de modelos de transcripcion o de ritmo.
- Generacion de material de partida para ejercicios de armonia y contrapunto: el MIDI resultante es inspeccionable nota a nota y modificable manualmente.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas objetivas (tampoco datos de evaluacion subjetiva) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: muy reducida. Con 19,5M de parametros en float32 el modelo ocupa del orden de 78 MB de pesos (no se indica la precision exacta del checkpoint); el cuello de botella real es la longitud de secuencia (contexto de 512 tokens, generacion maxima de 768 tokens).
- GPU recomendadas: ninguna en particular; el autor entreno en una Tesla T4 de 14,56 GB y el modelo cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090, entre otras) e incluso en CPU.
- Cabe en GPU consumer: si, en practicamente cualquiera; la model card menciona explicitamente que esta pensado para sistemas debiles.
- Opciones de despliegue: PyTorch nativo (el unico documentado), dentro de un notebook de Google Colab con `miditok==3.0.6`, `huggingface_hub`, FluidSynth, `fluid-soundfont-gm` y FFmpeg. No se documentan vLLM, llama.cpp, Ollama ni TGI (el formato `.pt` y la tokenizacion mixta caracter/REMI no encajan en esos runners sin trabajo adicional).
- Latencia y throughput estimados: no disponibles. Como referencia, la generacion por defecto produce hasta 768 tokens con 3 variaciones por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Notix-PMbase-5M (DENLIAI) | ~19,5M (segun card) | 512 | Texto a MIDI de piano | MIT | Hugging Face, checkpoint `.pt` |
| Modelos de la familia Music Transformer / MusicLM | no disponible en esta ficha | no disponible | Generacion musical | varian | varian |
| Otros modelos text-to-MIDI publicados | no disponible | no disponible | Texto a MIDI | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos verificables de modelos comparables de la misma categoria (texto a MIDI de piano en el rango de 10-50M de parametros), por lo que la comparativa cuantitativa queda como no disponible. Cualquier comparacion con modelos musicales de mayor escala (generativos de audio o modelos de lenguaje para simbolico con cientos de millones de parametros) es cualitativa: este modelo es ordenes de magnitud mas pequeno, solo cubre piano, solo acepta ingles y no produce audio directamente.

## Limitaciones y advertencias
- Tamano y calidad: el propio autor advierte que es un modelo de volumen pequeno para sistemas debiles y que puede generar notas desordenadas en piezas largas; la ventana practica de generacion es de unos 33 segundos a 1 minuto.
- Solo piano: el entrenamiento se limita a MAESTRO v3.0.0, de modo que no hay garantia de calidad fuera del repertorio de piano clasico ni con instrumentos distintos.
- Idioma: las descripciones deben escribirse en ingles; no se documenta soporte multilingue, y el campo de idiomas del modelo esta vacio en los metadatos de Hugging Face pese a `language: en` en la model card.
- Riesgo de alucinacion musical: al ser un modelo generativo autorregresivo, puede producir estructuras armonicas incoherentes, repeticiones o pasajes sin sentido musical, especialmente al acercarse al limite de tokens.
- Ejecucion incompleta: el repositorio solo contiene checkpoints (`best_model.pt`, `latest.pt`) y el tokenizador; no incluye codigo de arquitectura ni el mapeo `char_to_id`. Es necesario disponer del codigo de carga compatible (que debe crear las variables `model`, `tokenizer`, `char_to_id` y `DEVICE`) antes de ejecutar el "Enhanced MIDI Studio".
- Inconsistencia de nomenclatura: el ID del repositorio indica 5M (`DENLIAI/Notix-PMbase-5M`), la model card habla de NOTEIX-PMbase-20M y 19.494.912 parametros, y el codigo de ejemplo usa `DENLIAI/Notix-PMbase-19M`. Conviene verificar la ruta real antes de descargar.
- Licencia MIT: permite uso comercial con atribucion y sin garantia; aun asi, la procedencia de los datos (MAESTRO) debe revisarse por si afecta a derechos sobre las grabaciones originales, y no se documenta ninguna clausula adicional del autor.
- Sin benchmarks: no existe evidencia cuantitativa publicada de calidad, por lo que no debe asumirse comportamiento competitivo frente a otros generadores.
- Dependencias externas: la cadena de audio necesita FluidSynth con SoundFont GM y FFmpeg; sin ellos solo se obtiene MIDI.
- Modelo muy reciente (creado el 26 de diciembre de 2026, con 0 descargas): ecosistema minimo, sin comunidad ni mantenimiento demostrables.

## Enlaces
- Hugging Face: https://huggingface.co/DENLIAI/Notix-PMbase-5M
- Dataset MAESTRO v3.0.0: https://huggingface.co/datasets/projectlosangeles/maestro-v3.0.0
- Libreria de tokenizacion MIDI REMI (miditok): https://pypi.org/project/miditok/3.0.6/
- FluidSynth: https://www.fluidsynth.org/
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.
