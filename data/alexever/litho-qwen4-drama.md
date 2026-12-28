# alexever/Litho-Qwen4-Drama

## Resumen

Litho-Qwen4-Drama es un estudio de arquitectura publicado por alexever (AC @ Pulseweave Lab) que describe un conector causal de texto a voz. El conector lee cuatro flujos de características de un backbone Qwen4 congelado junto con códigos de audio previos y predice estados ocultos que consume el backend de síntesis de voz Drama 3 de Fish Audio. El conector tiene 286.886.402 parámetros y se entrenó con LJSpeech, estados ocultos del profesor, un término KL y retroalimentación acústica, con una segunda etapa de adaptación de la torre acústica.

El paquete es únicamente una definición de arquitectura y métricas agregadas: no incluye los pesos entrenados del conector ni de la torre acústica, por lo que no puede sintetizar voz. Su relevancia es documental: muestra cómo puentear un LLM grande con un backend TTS y cuantifica la degradación respecto al sistema oficial de Drama 3 con una métrica de WER y CER sobre un pasaje de 527 palabras.

La licencia del paquete no está disponible de forma explícita; la model card remite a la licencia de Fish Audio para derivados, entrenamiento y uso alojado, y no concede derechos sobre los activos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conector causal sobre backbone Qwen4 congelado que predice estados ocultos para el backend TTS Drama 3 |
| Parametros totales | 286.886.402 (solo el conector; el backbone Qwen4 no se distribuye en este paquete) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (evaluación con un único pasaje en inglés de 527 palabras) |
| Licencia | no disponible en el paquete; la model card remite a la licencia de Fish Audio para derivados, entrenamiento y uso alojado |
| Formato de pesos | no disponible (el paquete no incluye pesos; solo definición de arquitectura y métricas) |

## Arquitectura y entrenamiento

El conector causal recibe cuatro flujos de características procedentes de Qwen4 junto con códigos de audio previos y predice estados ocultos que son consumidos por Drama 3 como backend de síntesis de voz. El backbone Qwen4 permanece congelado (la model card enlaza a Qwen/Qwen4-35B-A3B-FP8, un modelo MoE de 35B de parámetros totales y 3B activos, si bien la ficha de este paquete no detalla su configuración). El conector suma 286.886.402 parámetros.

El entrenamiento se realizó con LJSpeech como corpus, estados ocultos del profesor, un término de pérdida KL y retroalimentación acústica. Una segunda etapa adaptó la torre acústica. El autor advierte explícitamente que un único corpus de un solo hablante y un único pasaje no permiten establecer rendimiento multilingüe ni de clonación de voz. El código del conector está disponible en GitHub (apparatus/drama.py).

## Capacidades

- El modelo descrito es un puente entre representaciones del LLM y el backend TTS Drama 3, orientado a síntesis de voz condicionada por texto.
- El paquete distribuido no puede sintetizar voz: contiene solo la definición de arquitectura y métricas agregadas, sin pesos del conector ni de la torre acústica adaptada.
- Evaluación de transcripción de voz sobre un pasaje en inglés de 527 palabras con métricas de WER y CER.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo propias del paquete.
- No se documentan modos especiales como modo de pensamiento, audio de entrada ni clonación de voz.

## Casos de uso

- Estudio y reproducción de arquitecturas de puente texto a voz: el repositorio y la definición del conector permiten a investigadores reimplementar y comparar el esquema de conexión entre un LLM y un backend TTS como Drama 3.
- Análisis del efecto del tamaño de segmento en TTS: los resultados con 23 y 33 segmentos sobre el mismo pasaje permiten evaluar el compromiso entre latencia por fragmento y calidad de transcripción (WER, CER).
- Evaluación de degradación respecto al sistema oficial: sirve como referencia documental de cuánto empeora un sistema puenteado frente a Drama 3 oficial en un pasaje controlado.
- Integración de un LLM como codificador de contexto semántico en pipelines TTS propios: el conector ilustra cómo consumir estados ocultos de cuatro flujos del LLM en lugar de texto plano.
- Investigación sobre adaptación de torres acústicas: la segunda etapa descrita (adaptación de la torre acústica con retroalimentación acústica) es un patrón reutilizable en experimentos de ajuste fino.
- Base para experimentos con loss KL contra estados del profesor: el entrenamiento con estados ocultos del profesor y un término KL es aplicable a destilación de representaciones entre modelos de distinto tamaño.

## Benchmarks y rendimiento

Evaluación sobre un pasaje en inglés de 527 palabras (menor es mejor):

| Sistema | Segmentos | Errores de palabra | WER | CER |
|---|---:|---:|---:|---:|
| Drama 3 oficial | 23 | 23 | 4,36 % | 3,49 % |
| Puente Qwen4 | 23 | 129 | 24,48 % | 18,07 % |
| Puente Qwen4 con fragmentos más cortos | 33 | 57 | 10,82 % | 4,64 % |

No se han publicado otros resultados de benchmarks en la información disponible. El autor indicó que los segmentos más cortos mejoraron el sistema, pero el sistema oficial cometió menos errores.

## Requisitos de hardware

- No disponible: el paquete no incluye pesos, por lo que no se pueden estimar requisitos de VRAM para el conector entrenado ni para la torre acústica adaptada.
- Referencia del backbone congelado enlazado por el autor: Qwen/Qwen4-35B-A3B-FP8, un MoE de 35B de parámetros totales y 3B activos en formato FP8; los requisitos de su inferencia dependen del framework y de la longitud de contexto, no detallados aquí.
- No hay información sobre GPU recomendadas (A100, H100, RTX 4090), ajuste en GPU de consumo, opciones de despliegue (vLLM, llama.cpp, Ollama, TGI), latencia ni throughput.

## Comparativa con modelos similares

| Sistema | Parámetros | Contexto | Rendimiento en el pasaje de 527 palabras | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| Litho-Qwen4-Drama (puente Qwen4) | 286.886.402 (conector) | no disponible | WER 24,48 % / CER 18,07 % (23 segmentos); WER 10,82 % / CER 4,64 % (33 segmentos) | no disponible; remite a la licencia de Fish Audio | No (solo definición de arquitectura y métricas) |
| Drama 3 oficial (Fish Audio) | no disponible | no disponible | WER 4,36 % / CER 3,49 % (23 segmentos) | Licencia de Fish Audio | Sí, modelo upstream |
| Litho-Qwen4-Wan | no disponible | no disponible | no disponible en la información proporcionada | no disponible | No indicado en la información proporcionada |
| Litho-Qwen4-H3 | no disponible | no disponible | no disponible en la información proporcionada | no disponible | No indicado en la información proporcionada |

## Limitaciones y advertencias

- El paquete no contiene pesos: no es posible ejecutar síntesis de voz con él, solo consultar la arquitectura y las métricas agregadas.
- La evaluación se limita a un corpus de un solo hablante (LJSpeech) y a un único pasaje en inglés de 527 palabras; no hay evidencia de rendimiento multilingüe ni de clonación de voz.
- El puente Qwen4 obtiene un WER de 24,48 % frente al 4,36 % del sistema oficial de Drama 3 en la misma configuración de segmentación; con fragmentos más cortos baja a 10,82 %, todavía por encima del oficial.
- La licencia de Fish Audio regula derivados, entrenamiento y uso alojado del backend Drama 3; el paquete no concede derechos sobre los activos upstream.
- No se documentan sesgos, tasas de alucinación ni restricciones comerciales específicas del paquete más allá de la remisión a la licencia de Fish Audio.
- El autor no publica idiomas soportados, longitud de contexto, cuantizaciones ni formato de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/alexever/Litho-Qwen4-Drama
- Métricas del estudio: https://huggingface.co/alexever/Litho-Qwen4-Drama/blob/main/metrics.json
- Colección Litho-Apparatus: https://huggingface.co/collections/alexever/litho-apparatus-6b31b0bad558bc54c065b72d
- Repositorio GitHub (Apparatus): https://github.com/ac1982/Apparatus
- Código del conector: https://github.com/ac1982/Apparatus/blob/main/apparatus/drama.py
- Backend Drama 3: https://huggingface.co/fishaudio/drama-3
- Licencia de Fish Audio: https://huggingface.co/fishaudio/drama-3/blob/main/LICENSE
- Backbone Qwen4 congelado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Estudio Litho-Qwen4-Wan: https://huggingface.co/alexever/Litho-Qwen4-Wan
- Estudio Litho-Qwen4-H3: https://huggingface.co/alexever/Litho-Qwen4-H3
