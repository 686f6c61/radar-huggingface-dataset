# APLUX-Pandora/Qwen3-TTS-12Hz-0.6B-CustomVoice

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice es un modelo de síntesis de voz (text-to-speech) de 0,6 mil millones de parámetros publicado por APLUX-Pandora como adaptación del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice de Alibaba Qwen. La adaptación está orientada a inferencia en dispositivo (on-device) con streaming, y se distribuye empaquetada para aceleradores neurales integrados en SoC de Qualcomm de la familia QCS (QCS8550, QCS8625, QCS8275 y QCS9075) mediante el runtime QNN 2.48 y la plataforma Aidlux LMS.

El modelo incorpora nueve voces integradas y diez idiomas de texto explícitos, con grabaciones de demostración en chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano. El identificador "12Hz" hace referencia a la frecuencia de trama del tokenizador acústico del modelo base, un detalle relevante para calcular latencia y throughput en streaming.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de TTS de tamano reducido pensada para ejecutarse sin GPU dedicada en hardware embebido; por otro, advierte de que los pesos no están en formatos estándar (safetensors o GGUF) sino en un formato propietario denominado AIDEM, cargable únicamente mediante el SDK del autor, lo que condiciona fuertemente su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de TTS derivado de Qwen3-TTS; tokenizador acústico a 12 Hz) |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos empaquetados para QNN 2.48; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 10 idiomas de texto: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano |
| Licencia | aplux-pandora-model-adaptations (licencia propia, catalogada como "other") |
| Formato de pesos | AIDEM (formato propietario cargado por el SDK del autor); no se distribuyen safetensors ni GGUF |
| Voces integradas | 9 (incluye Vivian, Aiden, Ono Anna, Sohee) |
| Frecuencia de trama acústica | 12 Hz |
| Tamano del repositorio | 4,2 GB |
| SoC objetivo | QCS8550, QCS8625, QCS8275, QCS9075 (targets QNN 2.48) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna en la documentación proporcionada. El modelo es una adaptación del Qwen3-TTS-12Hz-0.6B-CustomVoice de Qwen, por lo que hereda el diseño de TTS del modelo base, con un tokenizador acústico que opera a 12 Hz (12 tramas por segundo de audio generado). El sufijo "CustomVoice" del modelo base indica soporte de voces predefinidas seleccionables por identificador, no clonación de voz arbitraria a partir de muestras del usuario.

El proceso de adaptación de APLUX-Pandora consiste en el empaquetado y la conversión de los pesos a formato AIDEM y a los grafos QNN específicos de cada SoC objetivo. No se documentan en la información disponible el volumen de datos de entrenamiento, la composición del corpus, ni si hubo etapas de ajuste fino supervisado, RLHF o DPO sobre el modelo base. Tampoco se detalla si la adaptación modifica los pesos o solo el formato de despliegue.

La innovación destacable es la orientación a streaming en dispositivo: el modelo se ejecuta sobre el acelerador neural del SoC mediante QNN, sin necesidad de instalar QNN por separado, y se integra con el runtime Aidlux LMS (verificable con `sudo lms check`). El repositorio separa explícitamente los recursos del modelo, la demo web y el SDK de Python.

## Capacidades

- Síntesis de voz a partir de texto con streaming, pensada para ejecución en dispositivo.
- Selección de voz entre nueve voces integradas mediante identificador (por ejemplo, `speaker="vivian"`).
- Soporte de diez idiomas de texto: chino, inglés, japonés, coreano, alemán, francés, ruso, portugués, español e italiano.
- API de Python con salida que expone frecuencia de muestreo, duración en segundos y motivo de finalización (`finish_reason`).
- Verificación de integridad del paquete descargado mediante script (`verify_model_package.py`).
- Despliegue por SoC objetivo con carpetas separadas por plataforma (QCS8550, QCS8625, QCS8275, QCS9075).
- No se documenta soporte de clonación de voz, control de emoción, tool calling ni razonamiento multi-paso; estas capacidades no aplican a un modelo de TTS.

## Casos de uso

- Asistentes de voz embebidos: el modelo puede ejecutarse en el propio dispositivo sobre el acelerador neural de un SoC QCS, lo que permite respuestas habladas sin enviar el texto a la nube y sin depender de conectividad.
- Lectura de notificaciones y accesibilidad: integración en sistemas de lectura de pantalla para convertir texto de interfaz en audio en tiempo real, aprovechando el modo streaming y el tamano reducido de 0,6B.
- Navegación y avisos en vehículo o robótica: anuncios de voz locales con baja latencia en plataformas QCS8550 y QCS9075, habituales en equipos de borde y automoción.
- Contenido multilingüe: generación de locuciones en diez idiomas con una única instalación, útil para demos de producto, guías turísticas o señalética hablada.
- Prototipado de interfaces conversacionales: la demo web y el SDK de Python permiten validar flujos de voz en local antes de trasladarlos a producción.
- Generación de audio para pruebas de QA: creación de locuciones sintéticas en varios idiomas para validar pipelines de reconocimiento de voz o de subtitulado sin coste de grabación humana.
- Kioscos y terminales de punto de venta: mensajes hablados pregrabados dinámicamente en dispositivos con SoC Qualcomm de gama embedded.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo está pensado para el acelerador neural integrado de SoC Qualcomm, no para GPU de escritorio. El repositorio ocupa 4,2 GB, pero el peso en memoria del modelo de 0,6B en precisión reducida sería sustancialmente menor; no se documenta la huella exacta por target.
- GPU recomendadas: no se documentan GPU de escritorio compatibles. El despliegue oficial se realiza sobre QCS8550, QCS8625, QCS8275 y QCS9075 con QNN 2.48.
- Compatibilidad con GPU de consumo: no disponible. No se indica soporte para RTX 4090, A100, H100 ni para ejecución en CPU mediante llama.cpp u Ollama.
- Opciones de despliegue: SDK de Python `pandora_qwen3_tts_12hz_0_6b_customvoice` junto con la demo web del repositorio de GitHub; requiere Aidlux LMS operativo (`sudo lms check`). No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles. La frecuencia de trama de 12 Hz del tokenizador acústico es el único dato relacionado con el ritmo de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato de pesos | Licencia | Despliegue |
|---|---|---|---|---|---|
| APLUX-Pandora/Qwen3-TTS-12Hz-0.6B-CustomVoice | 0,6B | 10 | AIDEM (propietario) | aplux-pandora-model-adaptations | SoC Qualcomm QCS con QNN 2.48 |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (modelo base) | 0,6B | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion |
| Alternativas de TTS open source de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones del modelo base en la información proporcionada, por lo que la comparativa cuantitativa de rendimiento no es posible.

## Limitaciones y advertencias

- Los pesos están en formato AIDEM, propietario, y solo se cargan con el SDK del autor; no hay safetensors ni GGUF, lo que impide usarlos con herramientas estándar del ecosistema.
- El despliegue está restringido a SoC Qualcomm QCS8550, QCS8625, QCS8275 y QCS9075 con QNN 2.48 y Aidlux LMS; no se documenta ejecución en GPU de escritorio ni en CPU.
- La licencia es propia ("aplux-pandora-model-adaptations") y distinta de la del modelo base; es imprescindible revisar el texto completo en el repositorio antes de cualquier uso comercial.
- No se documentan sesgos, tasas de alucinación ni calidad de pronunciación por idioma; las grabaciones de demostración no constituyen una evaluación sistemática.
- El repositorio tiene cero descargas y cero likes en el momento de la consulta, y no se han publicado evaluaciones independientes.
- No se especifican limitaciones de longitud de texto de entrada ni de contexto; conviene validar el comportamiento con textos largos antes de usarlo en producción.
- La adaptación puede introducir diferencias de calidad respecto al modelo base de Qwen; no se documenta en qué consiste exactamente el ajuste.
- El identificador del modelo incluye "CustomVoice", lo que sugiere voces predefinidas; no debe asumirse capacidad de clonación de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/APLUX-Pandora/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Repositorio de demo y SDK: https://github.com/APLUX-Pandora/qwen3-tts-12hz-0.6b-customvoice-demo
- Documentación de configuración del modelo: https://github.com/APLUX-Pandora/qwen3-tts-12hz-0.6b-customvoice-demo/blob/main/docs/MODEL_SETUP.md
- Texto de la licencia: https://huggingface.co/APLUX-Pandora/Qwen3-TTS-12Hz-0.6B-CustomVoice/blob/main/LICENSES/Pandora-Model-SDK.en.txt
