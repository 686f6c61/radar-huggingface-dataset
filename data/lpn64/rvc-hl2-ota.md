# LPN64/rvc-hl2-ota

## Resumen

rvc-hl2-ota es un modelo de conversion de voz (voice conversion) basado en Retrieval-based Voice Conversion v2 (RVC v2) que transforma cualquier audio de habla en la voz de radio del soldado Combine de Half-Life 2, concretamente la del Overwatch Transhuman Arm. Lo desarrolla el usuario LPN64 como proyecto de fan no oficial, y se distribuye a traves de Hugging Face con la libreria Applio. No es un modelo generativo de texto ni un LLM: es un modelo audio-a-audio entrenado para transferir el timbre y las caracteristicas de una voz objetivo a una grabacion de entrada.

El modelo resuelve un problema muy acotado: disponer de una voz sintetica fiel al personaje para mods, doblajes de fan, videos y contenido creativo, sin tener que samplear manualmente las lineas del juego. Con solo 173 lineas cortas y limpias (unos dos minutos de audio) extraidas de Half-Life 2, el autor ha entrenado un checkpoint de 40 kHz con pitch RMVPE y extractor de caracteristicas ContentVec durante 600 epochs, acompanado de un indice de recuperacion que debe usarse con index rate 1.0.

Su relevancia es practica y de nicho: demuestra que con un dataset minimo y herramientas abiertas como Applio se puede clonar una voz de videojuego con calidad suficiente para produccion amateur. No obstante, la licencia es de uso fan y los derechos sobre la voz y las grabaciones pertenecen a Valve Corporation, lo que limita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RVC v2 (Retrieval-based Voice Conversion), conversion audio-a-audio |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (pesos .pth en precision original) |
| Idiomas soportados | en (ingles) |
| Licencia | other / fan-use (uso fan, no comercial) |
| Formato de pesos | .pth (checkpoint) + .index (indice de recuperacion) |
| Frecuencia de muestreo | 40 kHz |
| Extractor de pitch | RMVPE |
| Extractor de caracteristicas | ContentVec |
| Epochs de entrenamiento | 600 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estandar de RVC v2, un sistema de conversion de voz many-to-one que combina un extractor de representaciones linguisticas (ContentVec) con un codificador de pitch (RMVPE) y un decoder generativo que reconstruye la forma de onda en la identidad vocal objetivo. El checkpoint se entreno a 40 kHz, lo que proporciona un ancho de banda superior al de los modelos RVC habituales a 32 kHz o 40 kHz con menor calidad. Se acompana de un indice de recuperacion (`.index`) que mejora la fidelidad al timbre objetivo mediante recuperacion de vecinos en el espacio de caracteristicas; el autor recomienda index rate 1.0.

El dataset de entrenamiento esta compuesto por 173 lineas cortas y limpias del soldado Combine de Half-Life 2, con una duracion total de aproximadamente dos minutos. Se excluyeron deliberadamente el ruido de radio de Nova Prospekt y los pitidos de radio, para que el modelo aprenda la voz limpia y no el ruido de transmision. El entrenamiento se realizo con Applio durante 600 epochs. No se dispone de informacion sobre el numero exacto de pasos, la funcion de perdida ni si se aplicaron tecnicas adicionales de aumento de datos o regularizacion mas alla de las que Applio aplica por defecto.

## Capacidades

- Conversion de voz audio-a-audio: transforma cualquier grabacion de habla en la voz del soldado Combine.
- Transferencia de timbre y prosodia: mantiene el contenido linguistico y el ritmo del audio de entrada, sustituyendo la identidad vocal.
- Soporte de pitch shifting: el ejemplo de la model card usa `--speed 1.5`, lo que indica que el pipeline permite modificar la velocidad y el tono de la entrada.
- Funcionamiento con voces sinteticas de entrada: el autor demuestra su uso con una voz de ElevenLabs, no solo con voces humanas.
- Idioma: entrenado y orientado a ingles; no hay evidencia de soporte multilingue.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un modelo de audio.

## Casos de uso

- Mods de Half-Life 2 y sus expansiones: generar nuevas lineas de radio para el soldado Combine en mods de la comunidad, sustituyendo o ampliando el doblaje original sin necesidad de actor de voz.
- Doblaje de fan para cortometrajes y machinima: convertir las voces de los actores aficionados a la voz del personaje para mantener la coherencia sonora en una produccion.
- Contenido para creadores de video: generar narraciones o dialogos con la voz Combine para videos de analisis, parodias o gameplays editados, usando como entrada una voz TTS.
- Prototipado de audio en proyectos de videojuego indie: disponer de una voz de referencia para pruebas de sonido y diseno antes de contratar doblaje final.
- Investigacion y docencia sobre voice conversion: usar el modelo como ejemplo reproducible de un pipeline RVC v2 entrenado con un dataset minimo, para estudiar el efecto del tamano de datos y del indice de recuperacion.
- Experimentos de estilo y postproduccion: aplicar la conversion como capa creativa sobre locuciones existentes para conseguir un efecto de radio militar o de transmision de escuadron.
- Contenido de fan en redes y comunidades: producir clips y audios de tematica Half-Life 2 para comunidades de modding y fan content, respetando la licencia de uso fan.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos de audio de entrada y salida (seis pares prompt/input/output) que sirven como demostracion cualitativa, pero no se proporcionan metricas objetivas como MOS, similitud de hablante o error de pitch.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (0,1 GB) y la naturaleza del modelo RVC, la inferencia es ligera y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA de gama media o superior; una RTX 3060 o superior es suficiente para inferencia en tiempo real o casi real. No se requiere A100 ni H100.
- GPU de consumo: si, cabe en practicamente cualquier GPU de consumo moderna; tambien es viable en CPU para conversiones por lotes no interactivas.
- Opciones de despliegue: Applio (libreria principal), y por compatibilidad con RVC v2, herramientas del ecosistema RVC como el entorno de inferencia RVC original o interfaces graficas basadas en RVC. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. Dependen del hardware, de la duracion del audio de entrada y del uso del indice de recuperacion.

## Comparativa con modelos similares

| Modelo | Tipo | Frecuencia | Dataset | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rvc-hl2-ota | RVC v2, voz Combine (HL2) | 40 kHz | 173 lineas, ~2 min | fan-use (no comercial) | Hugging Face |
| Modelos RVC v2 genericos (p. ej. checkpoints de voces de personajes de juegos) | RVC v2 | 32-40 kHz segun checkpoint | variable | variable, frecuentemente fan-use | Hugging Face y comunidades RVC |
| Modelos de voice conversion tipo So-VITS-SVC | SVC | 44,1 kHz | variable, normalmente mayor | variable | Hugging Face, GitHub |

No se dispone de datos de benchmarks que permitan una comparacion cuantitativa con alternativas concretas. La comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Dataset muy reducido: solo 173 lineas y unos dos minutos de audio, lo que puede provocar sobreajuste y menor robustez ante voces de entrada muy distintas del dominio de entrenamiento.
- Dominio acotado: el modelo esta especializado en una unica voz de personaje; no es un sistema de conversion de voz general.
- Idioma: solo se ha entrenado con material en ingles; el rendimiento con otros idiomas no esta garantizado.
- Riesgo de artefactos: al tratarse de un modelo RVC entrenado con pocos datos, pueden aparecer ruidos, inestabilidades de pitch o perdida de naturalidad en entradas largas o con ruido de fondo.
- Licencia fan-use: el uso comercial no esta permitido. La voz y las grabaciones originales pertenecen a Valve Corporation y el proyecto es no oficial, sin afiliacion ni respaldo de Valve.
- Consideraciones legales y eticas: la clonacion de voz de personajes de videojuegos puede entrar en conflicto con derechos de autor y de imagen; debe usarse solo en contextos de fan content y mods.
- Ausencia de benchmarks: no hay metricas objetivas publicadas que permitan evaluar la calidad de forma reproducible.
- Fecha de creacion inusual: la model card indica creacion en diciembre de 2026, dato que debe tratarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/LPN64/rvc-hl2-ota
- Repositorio de instalacion y uso: https://github.com/ExtReMLapin/rvc-hl2
- Creditos y derechos (licencia): https://github.com/ExtReMLapin/rvc-hl2#credits-and-rights
- Ejemplos de audio de entrada y salida: https://huggingface.co/LPN64/rvc-hl2-ota/tree/main/examples
