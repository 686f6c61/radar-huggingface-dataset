# AlElG/Humaneness-Voice-1.8-Streaming-GRPO-v4-MLX

## Resumen

Humaneness-Voice-1.8-Streaming-GRPO-v4-MLX es un port independiente de inferencia del modelo de síntesis de voz Humaneness Voice 1.8 Streaming GRPO v4 desarrollado por LAION. Este repositorio, publicado por el usuario AlElG, empaqueta los pesos originales en BF16 y proporciona los scripts necesarios para ejecutarlos en Apple Silicon mediante MLX, el framework de Apple para aprendizaje automático optimizado para chips M-series.

El modelo resuelve el problema de síntesis de voz expresiva y controlable mediante direcciones de actuación (*acting directions*) separadas del texto, permitiendo controlar estilo, ritmo y efectos a través de instrucciones textuales o etiquetas inline. Soporta cinco idiomas (inglés, alemán, español, francés y neerlandés) y permite generar audio completo en formato WAV o streaming incremental de PCM a 48 kHz. Su relevancia actual radica en que se ejecuta completamente en local en Apple Silicon sin conexión a red tras la instalación, con pesos byte-idénticos a los originales de LAION sin cuantización adicional.

El tamaño del repositorio es de 8,3 GB y el modelo base es la versión FullFT de LAION. No se dispone de información detallada sobre la arquitectura interna ni el número de parámetros del modelo en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tips de cuantización | BF16 (sin requantización adicional) |
| Idiomas soportados | en, de, es, fr, nl |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (almacenado como `weights/v4.safetensors`) en BF16 |
| Framework de inferencia | MLX (Apple Silicon) |
| Frecuencia de muestreo de salida | 48 kHz mono PCM |
| Modo de operación | offline tras instalación inicial |
| Repositorio | 8,3 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo (si es un transformer, un modelo híbrido o alguna otra variante) en la documentación proporcionada. Se trata de un modelo de síntesis texto-a-voz entrenado originalmente por LAION mediante fine-tuning completo (FullFT) y ajuste posterior con GRPO (Group Relative Policy Optimization), lo que indica un proceso de alineación mediante refuerzo.

Este repositorio es un port independiente de inferencia que no ha sido reentrenado ni requantizado: los pesos del checkpoint de voz y el tokenizer son byte-idénticos a los originales de LAION. La inferencia utiliza MLX con precisión BF16 en Apple Silicon. El modelo procesa el texto y las direcciones de actuación de forma separada, permitiendo control independiente del contenido lingüístico y la expresividad. El runtime soporta generación de audio completo o streaming incremental con envío de frases por stdin en formato JSONL. La versión aquí publicada utiliza un prompt de guía neutro y conserva el habla reciente entre cambios de estilo, lo que puede suavizar transiciones abruptas como un susurro seguido de un grito.

## Capacidades

- Síntesis de voz texto-a-voz en cinco idiomas: inglés, alemán, español, francés y neerlandés.
- Control de actuación mediante instrucciones textuales generales (`--instruction`) y claves cortas de entrega (`--cue`).
- Control estilo, ritmo y efectos mediante etiquetas inline (`--adaptive`) o campos JSON en eventos de streaming (`style`, `pace`, `effect`).
- Streaming incremental: acepta frases por stdin en JSONL y emite PCM s16le mono a 48 kHz por stdout sin cabecera.
- Generación de audio completo en WAV PCM 24-bit mono.
- Clonación de voz mediante clip de referencia de 1 a 15 segundos, con tres modos de posicionamiento (`header`, `in-stream`, `dual`).
- Retención de dos frases completadas por defecto en el historial de habla, con gestión independiente del estado del códec.
- Transcripción local opcional (scorers) para referencia in-stream sin necesidad de texto de referencia manual.
- Ejecución completamente offline tras la instalación inicial (las descargas de setup requieren conexión).
- Procesamiento de un turno a la vez.

## Casos de uso

- **Síntesis de voz para audiolibros y narración**: el modelo permite controlar el estilo de locución mediante `--instruction` y claves de entrega, lo que permite asignar tonalidades distintas a diálogos y narración. El modo baseline genera WAV completo y el modo streaming permite alimentar texto por frases conforme se dispongan.

- **Doblaje y localización**: al soportar inglés, alemán, español, francés y neerlandés, el modelo puede integrarse en pipelines de doblaje donde se proporcione el guion adaptado y se controlen las emociones por segmento. La clonación de voz de referencia facilita mantener el timbre del actor original.

- **Asistentes de voz offline**: la ejecución completamente local tras la instalación y el streaming de PCM a 48 kHz permiten integrar el modelo en asistentes de escritorio o aplicaciones macOS sin dependencia de servicios en la nube. La baja latencia de emisión (bloques iniciales de 240 ms) facilita conversaciones interactivas.

- **Generación de audio para videojuegos y animación**: las etiquetas inline (`[fear]`, `[elation]`, `[giggle]`) y el modo adaptativo permiten dirigir actuaciones expresivas sobre un mismo diálogo, útil para prototipado de personajes y escenas con cambios emocionales.

- **Produtos de accesibilidad**: conversión de texto a voz en lectores de pantalla o aplicaciones de comunicación aumentativa en Apple Silicon, con la ventaja de funcionar sin conexión y en múltiples idiomas europeos.

- **Prototipado de agentes conversacionales**: el streaming JSONL con frases delimitadas de forma explícita y la capacidad de mantener contexto entre turnos permiten construir prototipos de agentes conversacionales con control sobre el ritmo y la emoción antes de escalar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **Requisitos mínimos**: Mac con Apple Silicon y soporte Metal, Python 3.12 y `curl`.
- **Almacenamiento**: aproximadamente 16 GiB para los archivos principales y 2 GiB adicionales para transcripción y búsqueda opcionales.
- **VRAM / memoria unificada**: en pruebas sobre un M5 Max con 64 GiB, las asignaciones máximas de MLX fueron de aproximadamente 16–19 GiB en ejemplos cortos. El historial completo crece con cada turno.
- **GPU recomendadas**: Apple Silicon M-series con suficiente memoria unificada (probado sobre M5 Max de 64 GiB). No hay soporte para GPU CUDA documentado.
- **Compatibilidad con GPU de consumo**: diseñado para chips Apple Silicon, no para GPU convencionales.
- **Opciones de despliegue**: ejecución mediante los scripts incluidos (`generate.py` y colaboradores) con MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: el tamaño inicial de bloque por defecto es `--first 3 --stride 6`, correspondiente a 240 ms de audio iniciales y hasta 480 ms por bloque posterior. Estas cifras son tamaños de búfer, independientes de la latencia real en tiempo de pared.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Entorno |
|---|---|---|---|---|---|
| Humaneness-Voice-1.8-Streaming-GRPO-v4-MLX | no disponible | no disponible | en, de, es, fr, nl | CC-BY-4.0 | Apple Silicon (MLX) |
| LAION Humaneness-Voice-1.8-Streaming-GRPO-v4-FullFT | no disponible | no disponible | no disponible en la información | no disponible en la información | no disponible |
| Alternativas TTS (no disponibles en la búsqueda web) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de referencia en la documentación proporcionada. Este repositorio es un port derivado del modelo FullFT de LAION; la única referencia explícita indica que comparte pesos byte-idénticos con el original.

## Limitaciones y advertencias

- **Estilo de actuación predeterminado**: esta versión utiliza un prompt de guía neutro y no incorpora las mejoras posteriores de LAION (prompting contrastivo, control de parada y reseteo de historial, añadidas el 30 de diciembre). Los cambios abruptos de estilo, como un susurro seguido de un grito, pueden sonar sutiles.
- **Cues largas**: el modelo puede vocalizar instrucciones extensas si se proporcionan cues demasiado largas; la documentación recomienda mantenerlas breves.
- **Identidad de voz no determinista**: una semilla fija no garantiza mantener la identidad vocal entre distintos guiones.
- **Historial creciente**: el historial completo crece con cada turno, lo que incrementa el consumo de memoria con el tiempo.
- **Procesamiento de un turno a la vez**: el modelo no gestiona múltiples turnos concurrentes.
- **Interrupciones en streaming**: un turno interrumpido puede dejar audio parcial en la salida.
- **Divisor de texto simple**: sin `--jsonl`, el modo streaming usa un divisor que espera la siguiente palabra o EOF antes de confirmar una frase y puede partir cláusulas largas.
- **Riesgo de alucinación**: la documentación no menciona tasas de error ni comportamientos de alucinación en la síntesis de voz.
- **Sesgos**: no se documentan sesgos conocidos en la información proporcionada.
- **Requisitos de Apple Silicon**: no se puede ejecutar en entornos con GPU CUDA o CPU sin MLX; el despliegue queda restringido a macOS con chips Apple M-series.
- **Licencia CC-BY-4.0**: permite uso comercial con atribución, pero requiere cumplir las condiciones de la licencia.
- **Tamaño de descarga**: el repositorio ocupa 8,3 GB y la instalación requiere unos 16 GiB de espacio libre más 2 GiB opcionales.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AlElG/Humaneness-Voice-1.8-Streaming-GRPO-v4-MLX
- Modelo base: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v4-FullFT
- Ejemplo MLX submitido a LAION: https://github.com/agiannini/Humaneness-Voice/tree/ffb75fa4c838b5c5597c6b9b94cbe458d4017301/examples/mlx_hv18
- Repositorio LAION Humaneness-Voice: https://github.com/LAION-AI/Humaneness-Voice
- Commit de actualización de LAION (contrastive prompting): https://github.com/LAION-AI/Humaneness-Voice/commit/07605a7840a6c7dd5b92d3c2353f2ffc9d6868ac
