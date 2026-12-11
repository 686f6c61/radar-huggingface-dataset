# GreenIO-On-Device/thai-asr-streaming-0.6b-qnn

## Resumen

El modelo `thai-asr-streaming-0.6b-qnn` es una versión optimizada para reconocimiento automático del habla (ASR) en streaming, publicada por GreenIO-On-Device. Se trata de una adaptación del modelo base `iapp/OpenThai2.1-ASR-Streaming-20261202`, recompilado y cuantizado para ejecutarse sobre los aceleradores Hexagon DSP de Qualcomm mediante el runtime QNN (Qualcomm Neural Network). El resultado es un paquete ONNX de 2,0 GB pensado para inferencia en dispositivo (on-device) en plataformas embebidas.

El modelo resuelve el problema de la transcripción de voz en tiempo real con baja latencia en hardware de bajo consumo, evitando la dependencia de la nube. Soporta tailandés (th) e inglés (en), lo que lo hace adecuado para aplicaciones de dictado, subtitulado y asistentes de voz en dispositivos edge. Está etiquetado explícitamente para las plataformas Qualcomm QCS6490, QCS8275 y QCS9075.

La relevancia actual radica en la creciente demanda de ASR local y privado en dispositivos IoT, wearables y terminales industriales. Al estar compilado para QNN, ofrece una vía de despliegue directa en SoCs Qualcomm sin necesidad de recompilar el modelo. La licencia es la OpenThai Community License 1.0, que impone condiciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de ASR en streaming; arquitectura interna no detallada en la información proporcionada) |
| Parametros totales | aproximadamente 0,6 mil millones (según el nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | cuantización para QNN/Hexagon (detalles de precisión no disponibles) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | openthai-community-license-1.0 |
| Formato de pesos | ONNX (compilado para QNN) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `iapp/OpenThai2.1-ASR-Streaming-20261202`. Por el nombre y la tarea, se trata de un modelo de reconocimiento automático del habla diseñado para operar en modo streaming, es decir, procesando audio de forma incremental con latencia reducida. El tamaño de aproximadamente 0,6 mil millones de parámetros sugiere un transformer compacto optimizado para eficiencia en dispositivo.

El proceso de adaptación realizado por GreenIO-On-Device consiste en la conversión del modelo base a ONNX y su compilación para el runtime QNN de Qualcomm, apuntando a los aceleradores Hexagon DSP de los SoCs QCS6490, QCS8275 y QCS9075. No se detallan en la información proporcionada los datos de entrenamiento, el número de tokens, la composición del corpus ni si hubo etapas de RLHF o ajuste fino específico.

## Capacidades

- Reconocimiento automático del habla en modo streaming, con procesamiento incremental del audio.
- Transcripción en tailandés e inglés.
- Ejecución en dispositivo sobre aceleradores Hexagon DSP mediante QNN.
- Optimizado para plataformas Qualcomm QCS6490, QCS8275 y QCS9075.
- Formato ONNX listo para integración en pipelines de inferencia edge.
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Subtitulado en tiempo real en dispositivos móviles y wearables: el modo streaming permite generar subtítulos con baja latencia sin enviar audio a la nube, preservando la privacidad del usuario.
- Asistentes de voz embebidos en terminales industriales: sobre SoCs QCS6490, el modelo puede transcribir comandos de voz en entornos con conectividad limitada.
- Dictado por voz en aplicaciones de productividad: integración en apps de notas o mensajería para transcripción local en tailandés e inglés.
- Transcripción de reuniones en dispositivos edge: procesamiento local de audio de reuniones sin depender de servicios externos.
- Sistemas de atención al cliente en kioscos interactivos: reconocimiento de voz en tailandés para guiar a usuarios en terminales de autoservicio.
- Automatización de actas en entornos sanitarios o legales: transcripción en dispositivo para cumplir requisitos de confidencialidad de datos.
- Control por voz en vehículos o maquinaria: comandos de voz procesados localmente con latencia mínima sobre hardware Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está diseñado para ejecutarse sobre Hexagon DSP en SoCs Qualcomm, no sobre GPU convencional.
- GPU recomendadas: no aplica; el target son los aceleradores Hexagon de los SoCs QCS6490, QCS8275 y QCS9075.
- Compatibilidad con GPU de consumo: no documentada; el paquete está compilado específicamente para QNN.
- Opciones de despliegue: runtime QNN de Qualcomm sobre las plataformas indicadas. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Plataforma |
|---|---|---|---|---|---|---|
| thai-asr-streaming-0.6b-qnn | ~0,6 B | no disponible | th, en | openthai-community-license-1.0 | ONNX/QNN | Qualcomm QCS6490/8275/9075 |
| OpenThai2.1-ASR-Streaming-20261202 (base) | no disponible | no disponible | th, en | no disponible | no disponible | genérica |
| Alternativas ASR edge de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para comparar con modelos alternativos concretos de la misma categoría.

## Limitaciones y advertencias

- Solo soporta tailandés e inglés; no se documentan otros idiomas.
- El modelo está compilado específicamente para QNN y los SoCs Qualcomm indicados; no es portable a otras plataformas sin recompilación.
- No se han publicado métricas de calidad (WER, latencia) en la información disponible, lo que impide evaluar su rendimiento objetivo.
- La licencia OpenThai Community License 1.0 impone condiciones específicas; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- Riesgo de alucinación y errores de transcripción inherente a los modelos ASR, especialmente en audio con ruido o acentos no representados en el entrenamiento.
- No se documentan sesgos conocidos ni limitaciones de contexto específicas.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/GreenIO-On-Device/thai-asr-streaming-0.6b-qnn
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Streaming-20261202
- Licencia: archivo LICENSE en el repositorio de Hugging Face
