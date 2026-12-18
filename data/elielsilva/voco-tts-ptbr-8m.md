# elielsilva/VOCO-TTS-PTBR-8M

## Resumen

VOCO-TTS-PTBR-8M es un modelo experimental de síntesis de voz (text-to-speech) en portugués brasileño desarrollado por el usuario elielsilva. Se trata de un modelo compacto de aproximadamente 8 millones de parámetros, entrenado con la arquitectura independiente denominada Flow Matching Direct, que genera una única voz masculina (identificada como M1) con capacidad de ejecución en CPU.

El checkpoint publicado corresponde a 170.000 actualizaciones de entrenamiento sobre el conjunto de datos PT-BR completo, con correcciones de tono (pitch) y normalización de energía, y un ajuste final de 10.000 actualizaciones sobre el subconjunto KEEP PT-BR. Fue seleccionado mediante un benchmark de inteligibilidad y calidad sonora. Existe una versión anterior de 91.000 actualizaciones accesible en el historial del repositorio.

Su relevancia radica en su tamaño extremadamente reducido (8M de parámetros, repositorio de 0,2 GB) y en su orientación a la inferencia en CPU, lo que lo hace interesante para experimentación en entornos sin GPU. El propio autor advierte que la calidad no equivale todavía a la de un sistema TTS comercial y que la versión está destinada a experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow Matching Direct (arquitectura independiente, sin Acoustic legado ni Prior + Flow experimental) |
| Parametros totales | ~8 millones (según el identificador del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio incluye pesos en safetensors y exportación ONNX) |
| Idiomas soportados | portugués brasileño (pt-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Flow Matching Direct, un enfoque de generación basado en flow matching que sintetiza audio directamente mediante la integración de una ecuación diferencial ordinaria (ODE) con método midpoint. Según la configuración recomendada por el autor, la inferencia utiliza 8 pasos ODE, una escala de ruido inicial de 0,50, control de energía de 1,00, control de continuidad de 0,30 y variación de tono de 1,00, con suavización de F0 en regiones sonoras de 150 ms. El audio se genera a 24.000 Hz en mono.

El entrenamiento se realizó sobre el conjunto de datos elielsilva/tiny-broca-editionBR y consta de 170.000 actualizaciones sobre el corpus PT-BR completo, con correcciones de tono y normalización de energía, seguidas de 10.000 actualizaciones adicionales exclusivamente sobre el subconjunto KEEP PT-BR. El checkpoint final se seleccionó mediante un benchmark de inteligibilidad y calidad sonora. No se dispone de información sobre el número de tokens, la composición detallada del dataset ni sobre el uso de técnicas de ajuste como RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en portugués brasileño con una única voz masculina (M1).
- Generación de audio a 24.000 Hz en mono, con normalización global de volumen y limitación para evitar clipping.
- División automática de textos largos en segmentos (límite preferencial de 95 caracteres, mínimo de 30 caracteres cuando es posible), con pausas de 100 o 180 ms entre segmentos y priorización de pausas naturales de puntuación.
- Síntesis de palabras aisladas (por ejemplo, "Voz.") sin forzar el agrupamiento en segmentos.
- Lectura de números, horas y expresiones aritméticas presentes en el texto (el modelo lee la expresión; no calcula).
- Ejecución en CPU, con exportación a ONNX disponible.
- Control de inferencia ajustable: semilla, pasos ODE, escala de ruido inicial, control de energía, control de continuidad, variación de tono y suavización de F0.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multietapa, visión, audio de entrada ni clonación de voz.

## Casos de uso

- Síntesis de voz en entornos sin GPU: al ser un modelo de ~8M de parámetros con exportación ONNX y ejecución en CPU, es adecuado para prototipos de TTS en dispositivos de recursos limitados o en servidores sin acelerador.
- Lectura de textos largos en portugués brasileño: la división automática en segmentos de hasta 95 caracteres con pausas controladas permite narrar artículos, avisos o contenidos extensos reduciendo la pérdida de coherencia observada en esta versión.
- Anuncios y avisos con números y horas: los ejemplos publicados demuestran la lectura de expresiones como "8 horas y 15 minutos" o "25 reais", útil para sistemas de megafonía, transporte o comercio.
- Diálogos y guiones conversacionales: los ejemplos de diálogo muestran la síntesis de intercambios con preguntas y respuestas, aplicable a prototipos de asistentes por voz o contenidos educativos.
- Investigación y experimentación en flow matching para TTS: el modelo sirve como referencia compacta y reproducible para estudiar la arquitectura Flow Matching Direct y comparar configuraciones de inferencia (semilla, ruido, continuidad).
- Evaluación de pipelines de audio en portugués: puede integrarse en pruebas de calidad de audio, normalización de volumen o benchmarking de vocoders, dado que el autor documenta la comparación de cuatro modelos y diez vocoders.
- Base para ajuste fino o destilación: con licencia Apache 2.0 y un tamaño reducido, puede utilizarse como punto de partida para experimentos de adaptación a otras voces o dominios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona que el checkpoint fue seleccionado mediante un benchmark de inteligibilidad y calidad sonora y que el preset recomendado ganó una segunda ronda de comparación entre cuatro modelos y diez vocoders, pero no se proporcionan cifras concretas (MOS, WER, RTF u otras métricas).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~8M de parámetros y pesos en safetensors/ONNX, el modelo es muy pequeño y está diseñado para ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo está etiquetado como apto para CPU, por lo que cualquier GPU consumer sería más que suficiente.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño del repositorio (0,2 GB).
- Opciones de despliegue: PyTorch (librería declarada), exportación ONNX; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponible. Los ejemplos publicados tienen duraciones de 1,43 s a 22,31 s de audio, pero no se indica el tiempo de generación.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor menciona que comparó cuatro modelos y diez vocoders en una segunda ronda, pero no identifica cuáles ni aporta métricas. Como referencia de categoría, podría compararse con otros modelos TTS en portugués de código abierto, pero no se dispone de datos verificables en la información suministrada.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VOCO-TTS-PTBR-8M | ~8M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo experimental: el autor indica explícitamente que la calidad no equivale a un sistema TTS comercial y que la versión está destinada a experimentación.
- Una única voz (masculina, M1): no hay soporte documentado de clonación ni de múltiples voces.
- Solo portugués brasileño: no se documenta soporte de otros idiomas.
- Pérdida de coherencia en textos largos: la división automática en segmentos reduce este problema, pero el autor advierte que no elimina todos los defectos.
- Sensibilidad a la semilla: el autor recomienda probar otras semillas si alguna palabra suena extraña.
- Ajuste de parámetros de inferencia: el ruido inicial es experimental (rango sugerido de 0,10 a 0,50) y aumentar los pasos ODE no garantiza mejor calidad.
- El modelo lee expresiones aritméticas presentes en el texto; no es un calculador.
- Riesgo de alucinación o artefactos de audio: no se documenta de forma explícita, pero al ser un modelo experimental de TTS se recomienda validación en producción.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el estado experimental y la ausencia de garantías de calidad deben tenerse en cuenta antes de desplegar en producción.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M
- Versión anterior de 91k: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M/tree/2112c7df7d4ba1ce019ecf45f11e3b05a1b557a1
- Dataset de entrenamiento: https://huggingface.co/datasets/elielsilva/tiny-broca-editionBR
- Ejemplos de audio y metadatos: https://huggingface.co/elielsilva/VOCO-TTS-PTBR-8M/tree/main/examples
