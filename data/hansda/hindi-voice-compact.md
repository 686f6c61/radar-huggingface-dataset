# Hansda/hindi-voice-compact

## Resumen

Hindi Voice Compact es un modelo de síntesis de voz (text-to-speech) de un solo hablante para hindi, adaptado del proyecto Tiny Voca y publicado por el desarrollador Tamal Hansda. Su objetivo es ofrecer TTS de calidad limitada pero funcional directamente en el navegador, con un tamaño de artefacto inferior a 1 MB, lo que lo hace adecuado para despliegues web sin dependencia de servidores de inferencia. El modelo genera audio a 24 kHz y emplea la arquitectura compacta previamente validada en bengalí, incluyendo un residuo de forma de onda aprendido.

La relevancia de este modelo radica en su extrema compacidad: los artefactos cuantizados INT6 e INT7 ocupan entre 827 KB y 913 KB, incluyendo el grafo comprimido, los pesos empaquetados y el desempaquetador. Esto permite ejecutar inferencia TTS vía WebAssembly en Chromium sin infraestructura de GPU. El modelo se entrenó sobre un corpus sintético de 20 horas generado por Maya 2 Native con la voz Ishwari, y está publicado bajo licencia Apache 2.0.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica en TTS) ni la arquitectura interna detallada más allá de la referencia a Tiny Voca y al uso de un fonemizador recurrente entrenado con etiquetas de pronunciación de eSpeak NG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptación de Tiny Voca (arquitectura compacta con residuo de forma de onda aprendido); fonemizador recurrente; no se detalla el tipo de decoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | INT6 e INT7 (pesos calibrados, tensores sensibles mantenidos a 8 bits); se incluye fuente FP32 |
| Idiomas soportados | hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos binarios empaquetados para WebAssembly (grafo comprimido + pesos empaquetados + desempaquetador); fuente FP32 incluida; no se indica safetensors ni GGUF |
| Frecuencia de muestreo de audio | 24 kHz |
| Tamano del artefacto INT7 | 912.669 bytes |
| Tamano del artefacto INT6 | 827.174 bytes |
| Voces | una sola voz (Ishwari, derivada de Maya 2 Native) |

## Arquitectura y entrenamiento

El modelo se presenta como una adaptación de Tiny Voca, reutilizando la arquitectura compacta ya aceptada en bengalí e incorporando un residuo de forma de onda aprendido. La inferencia en navegador emplea un fonemizador aprendido y un léxico incluidos en el paquete; el fonemizador recurrente se entrenó con etiquetas de pronunciación generadas por eSpeak NG, y el tokenizador se entrenó sobre las transcripciones de entrenamiento del dataset. No se especifican el número de capas, dimensiones ocultas ni el mecanismo exacto de generación de waveform más allá de la mención al residuo aprendido.

El entrenamiento se realizó sobre el corpus sintético Hansda/hindi-maya2-ishwari-20h, de 20 horas, generado por Maya 2 Native con la voz Ishwari incorporada. La variante INT6 continuó el entrenamiento hindi durante 2.000 pasos adicionales sobre un subconjunto estratificado por longitud de 1.024 clips, con un reconocedor de fonemas congelado que proporcionó duraciones de fonema revisadas. No se menciona el uso de RLHF ni DPO. Las puntuaciones de validación se obtuvieron con WebAssembly de Chromium a un ritmo calibrado de 0,9333 (INT7) y 0,9720 (INT6) respecto al modelo sin cuantizar.

## Capacidades

- Síntesis de voz de un solo hablante en hindi a 24 kHz.
- Generación de audio a partir de texto con fonemización automática mediante fonemizador aprendido y léxico incluidos.
- Ejecución en navegador mediante WebAssembly (probado en Chromium), sin necesidad de GPU ni servidor de inferencia.
- Dos variantes cuantizadas (INT6 e INT7) con distinto equilibrio entre tamaño y métricas de calidad.
- Inclusión de la fuente FP32 del mejor variante para reentrenamiento o ajuste fino.
- No se documentan capacidades de clonación de voz, multilingüismo, control de prosodia explícito, tool calling ni razonamiento multi-paso (no aplicables a un TTS).

## Casos de uso

- Lectura de contenido web en hindi: integración del artefacto WebAssembly en una página para leer artículos o formularios en voz alta, aprovechando que el paquete completo pesa menos de 1 MB y no requiere backend.
- Accesibilidad en aplicaciones web: proporcionar retroalimentación por voz a usuarios con discapacidad visual en interfaces en hindi, con descarga inicial mínima y funcionamiento offline tras la carga del runtime.
- Avisos y notificaciones en aplicaciones móviles híbridas: generar mensajes de voz breves en hindi dentro de una app basada en WebView, evitando llamadas a APIs de TTS en la nube y sus costes por carácter.
- Prototipado rápido de asistentes conversacionales en hindi: usar el modelo como capa de salida de voz en demos de chatbots, dado su bajo coste de despliegue y su licencia permisiva.
- Sistemas de información pública en kioscos o terminales: sintetizar instrucciones y avisos en hindi en dispositivos con recursos limitados, donde no es viable ejecutar un TTS neuronal de mayor tamaño.
- Investigación en TTS de bajo coste: servir como línea base reproducible para comparar técnicas de cuantización (INT6 frente a INT7) y de fonemización en hindi, con fuente FP32 disponible para experimentación.
- Generación de material de audio sintético para aumento de datos: producir clips en hindi con una voz sintética conocida para entrenar o evaluar otros sistemas, teniendo en cuenta las limitaciones de calidad indicadas por sus métricas.

## Benchmarks y rendimiento

| Variante | Bytes del modelo en navegador | MOS predicho (validación) | CER (validación) | MOS predicho (test) | CER (test) |
|---|---:|---:|---:|---:|---:|
| INT7 | 912.669 | 2,327 | 3,56 % | 2,291 | 3,28 % |
| INT6 | 827.174 | 2,271 | 2,61 % | 2,282 | 2,93 % |

Las puntuaciones MOS proceden de UTMOSv2 sobre 24 clips reservados con semillas 17, 29 y 43 por partición. El CER independiente se basa en 72 clips reservados y utiliza el reconocedor identificado en el fichero `test/cer.json` de cada variante. Las métricas de INT7 se obtuvieron con WebAssembly de Chromium a ritmo calibrado de 0,9333 y las de INT6 a 0,9720. No se han publicado resultados en benchmarks estándar de TTS como MMLU, HumanEval o GSM8K (no aplicables).

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; la inferencia se ejecuta en CPU dentro del navegador vía WebAssembly. Para la fuente FP32 no se especifican requisitos de memoria.
- GPU recomendadas: no se requieren GPU para el despliegue en navegador; no hay datos sobre aceleración GPU para la fuente FP32.
- Compatibilidad con GPU de consumo: irrelevante para el caso de uso principal; el modelo está diseñado para ejecutarse sin GPU.
- Opciones de despliegue: WebAssembly en Chromium (probado); el repositorio no documenta integraciones con vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de artefacto.
- Latencia y throughput: no disponibles. El autor menciona ritmos calibrados de 0,9333 (INT7) y 0,9720 (INT6) respecto al modelo sin cuantizar, pero no publica valores absolutos de latencia ni de tiempo real factor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad TTS | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hindi Voice Compact (INT7/INT6) | no disponible | no aplica | MOS predicho 2,29–2,33; CER 2,9–3,6 % | Apache 2.0 | Hugging Face, artefacto < 1 MB para navegador |
| Tiny Voca (proyecto base) | no disponible | no aplica | no disponible | según proyecto original (no verificada en esta ficha) | GitHub |
| Maya 2 Native (Ishwari) | no disponible | no aplica | no disponible | según model card del autor original (no verificada en esta ficha) | Hugging Face |

No se dispone de datos de benchmarks comparables de otros modelos TTS en hindi dentro de la información proporcionada, por lo que la comparación cuantitativa con alternativas queda como no disponible.

## Limitaciones y advertencias

- Calidad de voz limitada: el MOS predicho se sitúa en torno a 2,3 sobre una escala habitual de 1 a 5, lo que indica una calidad perceptual baja, adecuada para avisos breves pero no para narración de alta fidelidad.
- Una sola voz y un solo idioma: no admite cambio de hablante ni otros idiomas distintos del hindi.
- Entrenamiento sobre datos sintéticos: el corpus de 20 horas fue generado por Maya 2 Native, por lo que el modelo puede heredar artefactos y sesgos de ese sistema de síntesis previo.
- Riesgo de errores de pronunciación: aunque el CER es bajo (2,9–3,6 %), depende del reconocedor empleado y puede no reflejar la inteligibilidad percibida por hablantes nativos.
- Dependencia del entorno: las métricas se obtuvieron con WebAssembly de Chromium a ritmos calibrados; el rendimiento en otros navegadores o motores no está documentado.
- Licencia: Apache 2.0 permite uso comercial, pero la procedencia del corpus sintético y las condiciones del dataset de origen deben verificarse en la ficha del dataset antes de un despliegue en producción.
- Sin datos sobre latencia absoluta, consumo de memoria en el dispositivo ni comportamiento en gamas bajas de hardware móvil.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que no existe validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hansda/hindi-voice-compact
- Dataset de entrenamiento: https://huggingface.co/datasets/Hansda/hindi-maya2-ishwari-20h
- Commit del dataset utilizado: https://huggingface.co/datasets/Hansda/hindi-maya2-ishwari-20h/commit/71a5e9401eb4e21ed89cec08642c94e58782a8fb
- Demo en navegador: https://tts.hansda.in/?lang=hi
- Proyecto base Tiny Voca: https://github.com/n4ze3m/tiny-voca
- Maya 2 Native: https://huggingface.co/maya-research/maya2-native
