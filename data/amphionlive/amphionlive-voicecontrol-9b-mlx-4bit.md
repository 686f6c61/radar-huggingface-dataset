# AmphionLive/AmphionLive-VoiceControl-9B-MLX-4bit

## Resumen

AmphionLive-VoiceControl-9B-MLX-4bit es una variante cuantizada en MLX (4 bits afines, group size 64) del modelo AmphionLive-VoiceControl-9B, desarrollado por AmphionLive. El modelo procesa voz en streaming y genera texto en pantalla y llamadas a herramientas (tool calls) en formato XML, con un reloj de entrada de 80 ms y generación de texto independiente de ese reloj. No sintetiza voz: es un modelo de control por voz orientado a la interacción con herramientas.

La arquitectura combina un backbone de texto cuantizado en 4 bits con cabezas dúplex separadas y un codificador de voz Nemotron convertido, incluido bajo su propia licencia (OpenMDW-1.1). El checkpoint corresponde al paso 10.000 de la etapa 3 del entrenamiento, con llamadas a herramientas en formato XML priorizadas ("tool-first"). La cabeza de rendimiento (yield head) utiliza un estado nulo aprendido durante la generación de texto.

Su relevancia radica en que permite construir interfaces controladas por voz con ejecución de herramientas en entornos Apple Silicon mediante MLX, sin necesidad de pesos de Talker ni de un pipeline de texto genérico. El modelo no incluye un ejecutor de escritorio, por lo que requiere un runtime compatible de VoiceControl.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto transformer cuantizado en MLX 4-bit (group size 64) con cabezas duplex separadas y codificador de voz Nemotron |
| Parametros totales | 9B (segun el nombre del modelo; no se detalla el desglose) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX affine 4-bit, group size 64 |
| Idiomas soportados | No disponible (la model card menciona pruebas sinteticas en ingles) |
| Licencia | Apache-2.0 (el codificador Nemotron incluido esta cubierto por OpenMDW-1.1) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo se basa en un backbone de texto cuantizado en MLX con cuantización afín de 4 bits y tamaño de grupo 64, acompañado de cabezas dúplex separadas para el procesamiento de voz en streaming. Incorpora un codificador de voz Nemotron convertido, incluido bajo la licencia OpenMDW-1.1, y no requiere pesos de Talker. El checkpoint publicado corresponde al paso 10.000 de la etapa 3 ("Stage 3 step 10,000"), con llamadas a herramientas en formato XML priorizadas y un reloj de entrada de 80 ms, mientras que la generación de texto opera de forma independiente a ese reloj.

La cabeza de rendimiento (yield head) emplea un estado nulo aprendido durante la generación de texto, lo que permite gestionar la transición entre la entrada de voz y la emisión de texto. El modelo no sintetiza voz. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Existen módulos LoRA y de audio sin fusionar en la rama `lora-10k` y una versión fusionada en BF16 en el repositorio base.

## Capacidades

- Procesamiento de voz en streaming con un reloj de entrada de 80 ms.
- Generación de texto en pantalla independiente del reloj de entrada de voz.
- Llamadas a herramientas (tool calling) en formato XML con enfoque "tool-first".
- Cabezas dúplex separadas para gestionar entrada de voz y salida de texto.
- Cabeza de rendimiento con estado nulo aprendido durante la generación de texto.
- No incluye síntesis de voz (no hay Talker).
- No incluye ejecutor de escritorio: requiere un runtime compatible de VoiceControl.
- Capacidades multilingües: no disponibles (solo se mencionan pruebas sintéticas en inglés).
- Capacidades de razonamiento, código o matemáticas: no disponibles en la información proporcionada.

## Casos de uso

- Asistentes controlados por voz en macOS/Apple Silicon: el modelo procesa voz en streaming con un reloj de 80 ms y emite llamadas a herramientas en XML, integrándose en un runtime de VoiceControl para ejecutar comandos dictados por el usuario.
- Automatización de acciones con confirmación: dado que el modelo emite comandos de cierre y llamadas a herramientas, puede usarse en flujos donde el usuario dicta órdenes y el sistema exige confirmación antes de ejecutar acciones con efectos secundarios.
- Interfaces de voz para herramientas internas: el formato XML "tool-first" facilita el parseo determinista de llamadas a herramientas en pipelines de automatización, siempre que se valide el destino y los argumentos antes del despacho.
- Transcripción interactiva con acciones: el modelo genera texto en pantalla a partir de voz sin depender del reloj de entrada, útil para mostrar transcripciones mientras se disparan comandos.
- Prototipado de agentes de voz en local: al estar cuantizado en MLX 4-bit, permite experimentar con control por voz y tool calling en equipos Apple Silicon sin infraestructura de servidor.
- Investigación en modelos dúplex de voz: las cabezas dúplex separadas y el estado nulo aprendido de la yield head lo convierten en una base para estudiar la coordinación entre entrada de voz y generación de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,0 GB; con cuantización MLX 4-bit (group size 64) el backbone de texto de 9B debería caber en torno a 5-6 GB de memoria unificada, más el codificador de voz Nemotron incluido (estimación no confirmada por el autor).
- GPU recomendadas: no disponibles. El formato MLX está orientado a Apple Silicon (memoria unificada de chips M-series).
- Compatibilidad con GPU consumer: no disponible; MLX no está pensado para GPUs NVIDIA/AMD.
- Opciones de despliegue: runtime compatible de VoiceControl (obligatorio); un pipeline de texto genérico no puede procesar voz con estos archivos. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el reloj de entrada es de 80 ms, pero no se publican cifras de latencia de extremo a extremo.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (control por voz con tool calling en MLX).

## Limitaciones y advertencias

- Seguridad de ejecución: el autor exige confirmación para acciones con efectos secundarios. En cinco pruebas sintéticas de negación en inglés, el checkpoint original de 10k emitió cuatro comandos de cierre no deseados (no se ejecutó ninguna acción).
- Verificación obligatoria: hay que verificar de forma independiente el destino y los argumentos antes de despachar herramientas.
- Las variantes cuantizadas pueden comportarse de forma distinta al checkpoint original.
- El modelo no incluye un ejecutor de escritorio ni síntesis de voz.
- Requiere un runtime compatible de VoiceControl; no funciona con pipelines de texto genéricos.
- Licencia: Apache-2.0 para el modelo, pero el codificador Nemotron incluido está cubierto por OpenMDW-1.1, con condiciones propias que deben revisarse.
- Idiomas soportados no disponibles; las únicas pruebas mencionadas son en inglés.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada.
- Longitud de contexto no disponible, lo que dificulta planificar conversaciones multi-turno largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; es un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B-MLX-4bit
- Modelo base (BF16 fusionado): https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B
- Módulos LoRA y de audio sin fusionar: https://huggingface.co/AmphionLive/AmphionLive-VoiceControl-9B/tree/lora-10k
- Licencia del codificador (OpenMDW-1.1): LICENSE-ENCODER.txt en el repositorio del modelo
