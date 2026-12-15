# elielsilva/VOCO-TTS-PTBR-8M

## Resumen

VOCO TTS PT-BR 8M es un modelo experimental de síntesis de voz (text-to-speech) para portugués brasileño, desarrollado por el usuario elielsilva. Implementa una arquitectura propia de Flow Matching Direct con un checkpoint entrenado durante 170 000 actualizaciones sobre un corpus íntegro de portugués de Brasil, seguido de un ajuste final de 10 000 actualizaciones sobre el subconjunto KEEP PT-BR. Genera una única voz masculina identificada como M1 y está diseñado para ejecutarse en CPU, lo que lo convierte en una alternativa compacta y ligera frente a sistemas TTS comerciales.

El modelo se distribuye en formatos safetensors y ONNX, con un tamaño de repositorio de 0,2 GB, lo que sugiere un total de aproximadamente 8 millones de parámetros (según indica el propio nombre del modelo). Su relevancia radica en la combinación de un tamaño reducido, ejecución en CPU y una arquitectura de flow matching, orientada a experimentación y prototipado en aplicaciones de voz en portugués brasileño. El autor advierte explícitamente de que la calidad no equivale todavía a un sistema TTS comercial y que esta versión está destinada a experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Matching Direct (modelo acústico Flow TTS Scratch) |
| Parametros totales | ~8 M (según nombre del modelo; el desglose por módulos está truncado en la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (síntesis por fragmentos de hasta 95 caracteres recomendados) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugués brasileño (pt-BR) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |
| Frecuencia de muestreo | 24 000 Hz, mono |
| Librería | PyTorch |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura independiente denominada Flow Matching Direct, que sustituye al módulo acústico legado y al enfoque experimental Prior + Flow. El entrenamiento se realizó en dos fases: 170 000 actualizaciones sobre el corpus completo de portugués brasileño, con correcciones de pitch y normalización de energía, y un ajuste final de 10 000 actualizaciones únicamente sobre el subconjunto KEEP PT-BR. El checkpoint publicado se seleccionó mediante un benchmark interno de inteligibilidad y calidad sonora. La model card menciona una versión anterior de 91 000 actualizaciones accesible en el historial del repositorio.

La inferencia se basa en un solver ODE de punto medio (midpoint) con 8 pasos recomendados, una escala de ruido inicial de 0,50, control de energía de 1,00, control de continuidad de 0,30 y variación de pitch de 1,00. El frontend incluye normalización de texto, división automática en fragmentos (límite preferencial de 95 caracteres, mínimo de 30 caracteres cuando sea posible), pausas de 100 o 180 ms entre fragmentos y una normalización global de volumen con RMS de salida de 0,08 y pico máximo de 0,95. La model card no detalla la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Síntesis de voz en portugués brasileño con una única voz masculina (M1).
- Generación de audio a 24 000 Hz en mono, con formato WAV en los ejemplos publicados.
- Ejecución en CPU, además de soporte PyTorch y exportación a ONNX.
- Control fino de la inferencia mediante semilla, pasos ODE, escala de ruido, energía, continuidad, variación de pitch y suavizado de F0.
- División automática de textos largos en fragmentos con pausas naturales basadas en puntuación.
- Lectura de números, horas y expresiones aritméticas presentes en el texto (no es una calculadora).
- Normalización de texto de entrada y normalización global de volumen de salida.
- No dispone de clonación de voz, control de emociones, tool calling, capacidades de agente ni multimodalidad.

## Casos de uso

- Audiolibros y narración de textos largos: el modelo divide automáticamente el texto en fragmentos de hasta 95 caracteres con pausas naturales, lo que permite narrar documentos extensos sin perder coherencia en exceso, siempre que se acepte la calidad experimental.
- Sistemas de accesibilidad en portugués brasileño: lectura en voz alta de notificaciones, correos o interfaces para usuarios con discapacidad visual, aprovechando la ejecución en CPU para desplegar en dispositivos sin GPU.
- Prototipado de asistentes de voz: generación de respuestas habladas en pruebas de concepto de chatbots o IVR en portugués de Brasil, con la ventaja de un modelo de 0,2 GB que cabe en cualquier entorno.
- Generación de avisos y locuciones dinámicas: lectura de números, horas y precios (por ejemplo, "O ingresso custa 25 reais"), útil en sistemas de megafonía, transporte o comercio electrónico.
- Investigación en síntesis de voz: base para experimentar con flow matching, ajustar hiperparámetros de inferencia (ruido, continuidad, pasos ODE) y comparar vocoders, dado que el autor documenta el preset ganador de una comparación entre cuatro modelos y diez vocoders.
- Integración en pipelines ONNX: despliegue en entornos ligeros o edge mediante el formato ONNX exportado, sin necesidad de GPU ni de infraestructura de inferencia pesada.
- Evaluación de calidad TTS en portugués: uso como línea base en benchmarks internos de inteligibilidad y calidad sonora, dado que el propio autor lo seleccionó mediante ese tipo de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el checkpoint fue seleccionado mediante un benchmark interno de inteligibilidad y calidad sonora, pero no se aportan métricas numéricas (MOS, WER, etc.) ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~8 M de parámetros y ejecución en CPU, el modelo cabe holgadamente en cualquier GPU consumer (incluso menos de 1 GB en fp32).
- GPU recomendadas: no se especifican; el modelo está pensado para CPU y no requiere GPU dedicada.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna e incluso en equipos sin GPU.
- Opciones de despliegue: PyTorch (librería declarada) y ONNX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS).
- Latencia y throughput estimados: no disponibles; la model card solo indica que la ejecución en CPU es posible y que se recomiendan 8 pasos ODE, sin cifras de rendimiento.

## Comparativa con modelos similares

No se han proporcionado datos comparativos en la información disponible. El autor menciona una comparación interna entre cuatro modelos y diez vocoders para elegir el preset de inferencia, pero no se detallan los modelos alternativos ni sus resultados. Como referencia cualitativa, el propio autor indica que la calidad no equivale a la de un sistema TTS comercial.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VOCO TTS PT-BR 8M | ~8 M | no disponible | no disponible | Hugging Face |
| Alternativas comerciales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental: el autor advierte explícitamente de que la calidad no equivale a un sistema TTS comercial y que esta versión está destinada a experimentación.
- Una sola voz (masculina, M1): no hay soporte de clonación, cambio de hablante ni control de emociones.
- Solo portugués brasileño: no se documenta soporte para otros idiomas o variantes del portugués.
- Pérdida de coherencia en textos largos: la división automática en fragmentos reduce el problema, pero el autor indica que no elimina todos los defectos.
- Sensibilidad a la semilla y a los hiperparámetros: palabras sueltas pueden salir extrañas; el autor recomienda probar otras semillas y ajustar ruido entre 0,10 y 0,50.
- Riesgo de artefactos de audio: la model card menciona que disminuir energía o continuidad ayuda si la voz suena artificial, lo que implica que pueden aparecer artefactos.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe verificarse antes de cualquier despliegue en producción.
- Sin datos de benchmarks públicos: no hay métricas objetivas de inteligibilidad o calidad (MOS, WER) que permitan evaluar el rendimiento de forma independiente.
- El modelo lee expresiones aritméticas presentes en el texto, pero no es un calculador ni razona sobre el contenido.

## Enlaces

- Hugging Face: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M
- Versión anterior de 91k: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M/tree/2112c7df7d4ba1ce019ecf45f11e3b05a1b557a1
- Ejemplos de audio: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M/resolve/main/examples/01_apresentacao.wav (y resto de archivos en la carpeta `examples/`)
- Metadatos de ejemplos: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M/blob/main/examples/examples.json
