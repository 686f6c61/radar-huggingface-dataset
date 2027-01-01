# IOTEverythin/voxi-lite

## Resumen

Voxi Lite es un modelo de texto a voz (TTS) orientado a agentes telefónicos en la India, desarrollado por IOTEverythin sobre el modelo base Oomni/mithi-v1-flash (licencia Apache-2.0). Su propuesta diferencial es ejecutarse íntegramente en CPU, sin necesidad de GPU, con soporte de streaming y salida en formatos de telefonía (PCM16 y G.711 μ-law) además de WAV, lo que lo hace directamente desplegable en infraestructura de VoIP y call centers.

La versión 1.2.0 incluye 13 voces: nueve indias (payal, arjun, nila, meera, varun, vijay, vysh, sanjana, vishnu) y cuatro de inglés americano y británico (harper, ethan, amelia, oliver). Las voces indias ocupan entre 60 y 99 M de parámetros según el decodificador empleado, mientras que las voces en inglés se basan en Kokoro-82M con 82 M de parámetros. El repositorio pesa 2,6 GB y el consumo de memoria tras varias centenas de líneas es de aproximadamente 1,3 GB con una sola voz y 4 GB con todas.

Es relevante ahora porque demuestra que un TTS multilingüe de calidad para telefonía puede operar en CPU con un coste de hardware mínimo, cubriendo hindi, tamil, kannada, inglés y variantes romanizadas (Hinglish y Tanglish), con control de emociones, sonidos no verbales y estilos de habla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal con decodificador, codificador de palabras y "prosody writer"; base Oomni/mithi-v1-flash y Kokoro-82M para voces inglesas |
| Parametros totales | 99 M por voz india (decodificador 59 M + codificador 21 M + writer 19 M); 60 M en payal, arjun, nila y meera (decodificador rápido 19,5 M); 82 M en voces americanas y británicas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en bf16, fp16 y fp32 según componente) |
| Idiomas soportados | Hindi, tamil, inglés, kannada (con nila); Hinglish y Tanglish; inglés con acentos indio, americano y británico |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16/fp16/fp32), ONNX; Kokoro-82M en checkpoint PyTorch fp32 |

## Arquitectura y entrenamiento

Voxi Lite se construye sobre Oomni/mithi-v1-flash (Apache-2.0), al que IOTEverythin añade "prosody writers" y voces propias afinadas. Cada voz india se compone de tres módulos: un decodificador (59 M en el caso general, 19,5 M en las voces rápidas), un codificador de palabras de 21 M y un prosody writer de 19 M. Arjun tiene su propio writer, mientras que varun, vijay y vysh comparten otro. Las voces americanas y británicas utilizan Kokoro-82M (82 M de parámetros, licencia Apache-2.0) como checkpoint PyTorch fp32.

La versión 1.1 introdujo decodificadores reducidos (19,5 M) para payal, arjun, nila y meera, entrenados a partir del decodificador rápido, y una nueva lectura de palabras escritas en alfabeto latino dentro de texto en hindi, tamil y kannada. La versión 1.2 reduce la descarga y el consumo de memoria manteniendo las mismas voces. Todas las voces son sintéticas: payal, arjun, nila, meera, varun, vijay y vysh se aprendieron de las personas integradas de Maya 2 Native. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de voz en hindi, tamil, inglés y kannada (kannada solo con nila), además de Hinglish y Tanglish.
- Inglés con acentos indio, americano y británico.
- 13 voces, con seis estilos de habla para payal y arjun: happy, sad, angry, fearful, surprised y disgusted, con modificadores `-soft`, `-x2` y `-x3`.
- Emociones por etiqueta en el texto (`[sorry]`, `[cheerful]`, `[firm]`, `[calm]`, `[neutral]`, etc.) o mediante el campo de voz (`payal@sorry`).
- Sonidos no verbales: risas, "hmm", "mm-hmm", "umm", suspiros y toses, mediante etiquetas como `[laughs]`, `[sighs]` o `[coughs]`, o rellenos escritos directamente; varias tomas rotatorias para evitar repeticiones.
- Salida de audio a 24 kHz mono, o 8 y 16 kHz, en WAV, PCM16 o G.711 μ-law.
- Streaming de audio, apto para llamadas telefónicas en tiempo real.
- Ejecución solo en CPU, sin GPU.
- No dispone de tool calling, visión, audio de entrada ni modo de razonamiento.

## Casos de uso

- Agentes telefónicos de atención al cliente: el modelo está diseñado explícitamente para llamadas ("phone-agent") y ofrece salida G.711 μ-law y PCM16 con streaming, lo que permite integrarlo en pasarelas VoIP sin transcodificación adicional.
- Sistemas de respuesta interactiva de voz (IVR) multilingües: cubre hindi, tamil, kannada e inglés en un único modelo, útil para líneas de atención en regiones con varios idiomas oficiales.
- Recordatorios y notificaciones automatizadas: la generación en CPU permite desplegar el modelo en servidores de bajo coste sin GPU; con 1,3 GB de memoria para una sola voz es viable en contenedores pequeños.
- Confirmaciones de reservas y gestión de citas: las etiquetas de emoción (`[sorry]`, `[cheerful]`) y los estilos de habla permiten modular el tono en respuestas de confirmación o disculpa dentro de una conversación.
- Atención al cliente con Hinglish o Tanglish: el soporte de texto romanizado mezclado con inglés cubre usuarios que escriben en transliteración, frecuente en India.
- Locución de contenidos para mercados indios: generación de audios en hindi, tamil o inglés con acento indio, con risas y muletillas para contenido más natural.
- Pruebas y demostraciones sin GPU: al ejecutarse solo en CPU, permite prototipar agentes de voz en portátiles y entornos de desarrollo sin acelerador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que, en un portátil con 8 hilos, la versión 1.0 se ejecutaba aproximadamente 2 veces más rápido que el tiempo real; la versión 1.1 no se ha medido en ese entorno.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo está diseñado para ejecutarse en CPU.
- Memoria RAM aproximada tras varias centenas de líneas: 1,3 GB con payal sola, 1,4 GB con payal y nila, 4 GB con todas las voces.
- GPU recomendadas: no aplica; funciona en cualquier CPU. No se especifican modelos de GPU compatibles ni se descarta su uso, pero no hay datos al respecto.
- Cabe en hardware consumer: sí, en CPU de portátil o servidor sin acelerador.
- Opciones de despliegue: el repositorio incluye pesos ONNX y safetensors, lo que permite inferencia en CPU; no se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: con 8 hilos en portátil, la versión 1.0 generaba audio unas 2 veces más rápido que el tiempo real; sin datos para 1.1 y 1.2.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Contexto | Licencia | Ejecución | Disponibilidad |
|---|---|---|---|---|---|---|
| Voxi Lite 1.2.0 | 60-99 M por voz india; 82 M en voces inglesas | hi, ta, kn, en, Hinglish, Tanglish | No disponible | Apache-2.0 | CPU, streaming | Hugging Face |
| Oomni/mithi-v1-flash | No disponible | No disponible | No disponible | Apache-2.0 | No disponible | Hugging Face |
| Kokoro-82M | 82 M | Inglés (voces incluidas) | No disponible | Apache-2.0 | No disponible | Hugging Face |
| Maya 2 Native | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Voxi Lite reutiliza componentes de Oomni/mithi-v1-flash y de Kokoro-82M, por lo que la comparación directa con estos modelos es parcial. No se dispone de datos de benchmarks que permitan comparar calidad de síntesis con alternativas.

## Limitaciones y advertencias

- Todas las voces son sintéticas; la model card recomienda informar a los interlocutores de que escuchan una voz sintética.
- Las voces americanas y británicas no tienen estilos de habla; las líneas muy cortas (dos o tres palabras) pueden sonar débiles, y el texto en hindi o tamil con esas voces se rechaza con un error 400.
- nila y meera no tienen sonidos no verbales: las etiquetas se descartan y los rellenos se leen como palabras.
- Nila solo cubre hindi, tamil, kannada e inglés; meera solo hindi, inglés y Hinglish.
- No hay sonidos de respiración disponibles.
- Las etiquetas desconocidas se descartan silenciosamente, lo que puede ocultar errores de formato en producción.
- No se han publicado benchmarks de calidad ni evaluaciones comparativas; el rendimiento medido (2 veces tiempo real en 1.0) corresponde a la versión anterior y a un entorno concreto.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse el NOTICE con las atribuciones de Oomni/mithi-v1-flash y Kokoro-82M.
- La model card remite a una sección "Before production" cuyo contenido no está incluido en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IOTEverythin/voxi-lite
- Modelo base Mithi v1 Flash: https://huggingface.co/Oomni/mithi-v1-flash
- Banner del modelo: https://huggingface.co/IOTEverythin/voxi-lite/resolve/main/banner.png
- Repositorio de Voxi Lite: https://huggingface.co/IOTEverythin/voxi-lite/tree/main (incluye CHANGELOG.md y NOTICE)
- Etiqueta v1.0.1: https://huggingface.co/IOTEverythin/voxi-lite/tree/v1.0.1
