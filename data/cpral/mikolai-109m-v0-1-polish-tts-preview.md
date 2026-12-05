# cpral/MikolAI-109M-v0.1-Polish-TTS-Preview

## Resumen

MikołAI 109M v0.1 es un modelo de síntesis de voz (text-to-speech) en polaco desarrollado por el usuario cpral (con código de inferencia y entrenamiento publicado por adamo1139). Se trata de un modelo pequeño, de aproximadamente 109 millones de parámetros, entrenado desde cero sobre unas 400 horas de audio sintético generado por el modelo VoxCPM2, con una única voz masculina sintética y salida a 48 kHz. Su propuesta de valor es la eficiencia: funciona más rápido que el tiempo real incluso en un solo núcleo de CPU de escritorio.

El modelo emplea una arquitectura de flow matching (denominada BlueTTS / Supertonic en la model card) y está especializado exclusivamente en polaco. No es un modelo multimodal ni de propósito general: lee texto polaco en bruto y genera audio, sin capacidades de razonamiento, código ni visión. Su relevancia actual reside en que ofrece TTS de calidad aceptable en un tamaño muy reducido (repo de 0,5 GB, pesos de 440 MB), lo que lo hace desplegable en hardware modesto.

La versión es una "preview" (v0.1) publicada en noviembre de 2026, con licencia OpenMDW-1.1 y un único idioma soportado. Está pensado para experimentación y para aplicaciones donde el coste computacional y la latencia importan más que la expresividad o la variedad de voces.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching (BlueTTS / Supertonic) |
| Parametros totales | 109.100.101 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de clips de hasta ~25 segundos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | polaco (pl) |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |
| Frecuencia de muestreo de salida | 48 kHz |
| Voces | una voz masculina sintetica |
| Tamano del repo | 0,5 GB (pesos: 440 MB) |
| Formato de audio de salida | Opus 64 kbit/s, WAV, FLAC |

## Arquitectura y entrenamiento

La model card indica que la arquitectura es BlueTTS / Supertonic, basada en flow matching. El modelo se entrenó desde cero sobre aproximadamente 400 horas de habla generada por VoxCPM2, empleando dos conjuntos de datos publicados por RockTheBoat: `VoxCPM2-pol-one-voice-330h-czyste` y `VoxCPM2-pol-one-voice-liczby-slownie-czyste`. El segundo parece orientado a la lectura pausada de números. Al tratarse de audio sintético, el modelo aprende la distribución de una única voz generada artificialmente, no de habla humana real.

La generación se realiza por clips de hasta unos 25 segundos, por lo que la librería de inferencia divide el texto en fragmentos y los une. La síntesis es controlable mediante parámetros de CFG (classifier-free guidance) y número de pasos (por defecto CFG 4 y 16 pasos; también se documenta CFG 1,0 con 8 pasos para mayor velocidad). No se detallan en la información disponible aspectos como la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Síntesis de voz a partir de texto polaco en bruto, con salida a 48 kHz.
- Generación de audio en formato Opus, WAV y FLAC.
- Control de calidad/velocidad mediante CFG y número de pasos.
- Procesamiento por lotes (batch) para acelerar la síntesis de textos largos.
- División automática de textos largos en clips y unión posterior (implementado en la librería de inferencia).
- Funcionamiento en CPU de un solo núcleo a velocidad superior al tiempo real.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.
- Capacidad multilingüe: únicamente polaco.

## Casos de uso

- Lectura de textos largos y audiolibros: la librería divide el texto en clips de hasta ~25 segundos y los une; con una RTX 5080 procesa 99 minutos de voz en 34 segundos (RTF 0,006), lo que permite convertir capítulos completos en segundos.
- Sistemas de anuncios y avisos automatizados: mensajes de voz en polaco para telefonía, megafonía o notificaciones, donde la baja latencia y el reducido tamaño del modelo permiten ejecución en servidores modestos.
- Asistentes de voz embebidos o de borde: al funcionar en un solo núcleo de CPU a 1,3× tiempo real, puede integrarse en dispositivos sin GPU dedicada.
- Accesibilidad: conversión de texto a voz para lectores de pantalla o contenido web en polaco, con un modelo de 440 MB que cabe en memoria de sistemas básicos.
- Generación de contenido para podcasts o vídeos: narración de guiones en polaco con una voz consistente y procesamiento por lotes para grandes volúmenes.
- Pruebas y prototipado de pipelines TTS: su licencia OpenMDW-1.1 y su tamaño permiten experimentar con flow matching y ajustar CFG/pasos sin grandes recursos.

## Benchmarks y rendimiento

La model card no publica benchmarks estándar (MMLU, HumanEval, etc.), pero sí datos de velocidad de síntesis:

| Hardware | Ajustes | Texto | Tiempo de computo | RTF | Mas rapido que tiempo real |
|---|---|---|---|---|---|
| RTX 5080 | CFG 4, 16 pasos, lote 64 | Tres textos, 99 min de voz | 34 s | 0,006 | ~176x |
| i7-11700K, 1 nucleo | CFG 4, 16 pasos, lote 1 | "Przygoda Pokemon", 19,8 min de voz | 14,8 min | 0,75 | 1,3x |

No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas objetivas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con pesos de 440 MB, la inferencia cabe holgadamente en GPUs de consumo (por ejemplo, RTX 3060 o superiores) e incluso en CPU.
- GPU recomendadas: RTX 5080 (medida en la model card); cualquier GPU con suficiente memoria para 440 MB de pesos es viable.
- CPU: funciona en un solo núcleo (i7-11700K a 1,3× tiempo real); no requiere GPU.
- Cabe en GPU de consumo: sí, dado el tamaño reducido del modelo.
- Opciones de despliegue: librería `adamo1139/mikolai` (pip install desde GitHub); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (son herramientas para LLM, no aplicables directamente a este TTS).
- Latencia y throughput: RTF 0,006 en RTX 5080 con lote 64; RTF 0,75 en CPU de un núcleo con lote 1.

## Comparativa con modelos similares

No se dispone de datos comparativos de otros modelos TTS en la información proporcionada. Se puede señalar que VoxCPM2 es el modelo generador del dataset de entrenamiento, pero no se ofrecen sus especificaciones ni métricas comparables.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MikołAI 109M v0.1 | 109M | clips ~25 s | RTF 0,006 en RTX 5080 | OpenMDW-1.1 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre habla sintética de VoxCPM2, no sobre voz humana real; la naturalidad y prosodia pueden resentirse frente a modelos entrenados con corpus humanos.
- Una sola voz masculina sintética; no hay control de hablante ni clonación.
- Solo polaco; no soporta otros idiomas.
- Generación limitada a clips de ~25 segundos; requiere fragmentación y unión para textos largos, lo que puede introducir discontinuidades.
- Es una versión "preview" (v0.1); la calidad y la API pueden cambiar.
- Riesgo de errores de pronunciación en números, siglas, nombres propios y texto no normalizado (aunque hay un dataset específico de números).
- Licencia OpenMDW-1.1: conviene revisar el archivo LICENSE para confirmar las condiciones de uso comercial.
- No se documentan sesgos específicos ni tasas de alucinación; al ser TTS, el riesgo principal es la pronunciación incorrecta, no la invención de contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cpral/MikolAI-109M-v0.1-Polish-TTS-Preview
- Librería de inferencia: https://github.com/adamo1139/mikolai
- Repositorio de entrenamiento y experimentos: https://github.com/adamo1139/syntezujemy_polska_mowe
- Dataset de entrenamiento (330 h): https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-330h-czyste
- Dataset de entrenamiento (números): https://huggingface.co/datasets/RockTheBoat/VoxCPM2-pol-one-voice-liczby-slownie-czyste
