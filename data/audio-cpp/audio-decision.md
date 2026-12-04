# audio-cpp/Audio-Decision

## Resumen

Audio Decision es un repositorio de paquetes GGUF publicado por audio-cpp que agrupa dos modelos de decisión sobre audio listos para ejecutarse con la librería audio.cpp. No se trata de un modelo entrenado por el autor del repositorio, sino de una distribución de pesos ya existentes (Qwen-Audio-3.1-Jev-Tiny de FunAudioLLM y d1-Omni-2B de LiquidAI) convertidos a formatos BF16, F16 y Q8_0 para su uso en inferencia local. El repositorio raíz declara como modelo base Qwen-Audio-3.1-Jev-Tiny, un modelo de aproximadamente 1.728 millones de parámetros (1,7 B) según los metadatos de safetensors.

La relevancia de este paquete es fundamentalmente práctica: permite desplegar modelos de clasificación y decisión sobre audio en entornos con recursos limitados usando el ecosistema audio.cpp, sin depender de infraestructura en la nube. El pipeline declarado es audio-classification y las etiquetas incluyen decision-model, lo que sugiere un uso orientado a tareas de discriminación o selección sobre entradas de audio más que a generación abierta.

La información pública disponible es muy escasa: el repositorio no registra descargas ni interacciones, no detalla idiomas soportados y la licencia es específica del modelo (CC BY-NC-SA 4.0 para el componente Qwen y licencia Liquid AI para d1-Omni). Cualquier evaluación debe hacerse consultando los repositorios upstream y la documentación de audio.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen-Audio-3.1-Jev-Tiny; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | 1.728.801.600 (1,7 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, F16, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | model-specific: CC BY-NC-SA 4.0 (Qwen-Audio-Jev Tiny) y Liquid AI license (d1-Omni-2B) |
| Formato de pesos | GGUF (incluye mmproj GGUF para d1-Omni) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Qwen-Audio-3.1-Jev-Tiny en la documentación proporcionada. El repositorio es una distribución de pesos cuantizados, no un trabajo de entrenamiento: no se detallan tokens de entrenamiento, composición del dataset ni procesos de RLHF o DPO. La única información técnica concreta es que los pesos se ofrecen en tres precisiones (BF16, F16 y Q8_0) y que d1-Omni-2B requiere además un fichero mmproj GGUF, lo que indica un componente de proyección multimodal separado para el procesamiento de audio.

La innovación técnica del paquete reside en el formato de empaquetado y la compatibilidad con audio.cpp, que permite ejecutar estos modelos fuera de frameworks de inferencia convencionales. Para detalles sobre la arquitectura del modelo original (posiblemente basada en Qwen con adaptación de audio) es necesario consultar el repositorio upstream FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny.

## Capacidades

- Clasificación y decisión sobre entradas de audio (pipeline declarado: audio-classification).
- Procesamiento multimodal audio-texto en el caso de d1-Omni-2B, que requiere el fichero mmproj para la proyección del encoder de audio.
- Conversación (etiqueta conversational en los metadatos del repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Ejecución local mediante la librería audio.cpp.
- No se documentan capacidades de tool calling, agentes, matemáticas o generación de código en la información disponible.

## Casos de uso

- Clasificación de eventos sonoros en local: el modelo puede etiquetar segmentos de audio (por ejemplo, detección de tipos de sonido en entornos domésticos o industriales) usando la cuantización Q8_0 para reducir requisitos de memoria.
- Moderación de contenido en audio: integrado en un pipeline de audio.cpp, permite filtrar o clasificar clips antes de su publicación en plataformas, con inferencia en servidor sin dependencia de APIs externas.
- Prototipado de asistentes de voz: la etiqueta conversational y el soporte de audio permiten construir demostraciones de diálogo por voz en entornos de investigación con recursos limitados.
- Investigación académica sobre modelos de audio: la disponibilidad en BF16, F16 y Q8_0 facilita experimentos de cuantización comparando precisión frente a rendimiento en el mismo checkpoint.
- Despliegue en dispositivos periféricos o edge: con 1,7 B de parámetros y cuantización Q8_0, el modelo es candidato para ejecutarse en hardware modesto mediante audio.cpp, útil en aplicaciones de monitorización continua de audio.
- Evaluación comparativa de dos modelos de audio (Qwen-Audio-Jev Tiny frente a d1-Omni-2B) bajo el mismo runtime, para seleccionar el más adecuado en tareas de decisión sobre audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; con 1,7 B de parámetros, una cuantización Q8_0 ocuparía aproximadamente 1,7 GB de pesos, mientras que F16 rondaría 3,5 GB y BF16 un valor similar. Estas cifras son estimaciones a partir del número de parámetros y no datos publicados.
- GPU recomendadas: no disponible en la documentación; por tamaño, cabría en GPUs de consumo con al menos 4-6 GB de VRAM para Q8_0, aunque no se confirma compatibilidad ni rendimiento.
- Cabe en GPU de consumo: probablemente sí en cuantización Q8_0 según el tamaño de parámetros, sin confirmación oficial.
- Opciones de despliegue: audio.cpp (librería declarada); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audio Decision (Qwen-Audio-Jev Tiny, GGUF) | 1,7 B | no disponible | CC BY-NC-SA 4.0 | Hugging Face (audio-cpp) |
| Qwen-Audio-3.1-Jev-Tiny (upstream) | 1,7 B (mismo checkpoint) | no disponible | no disponible en la informacion | Hugging Face (FunAudioLLM) |
| d1-Omni-2B (incluido en el mismo repo) | 2 B (aprox.) | no disponible | Liquid AI license | Hugging Face (LiquidAI) |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La licencia CC BY-NC-SA 4.0 del componente Qwen-Audio-Jev Tiny prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas; es un caveat crítico para producción.
- d1-Omni-2B se distribuye bajo la licencia de Liquid AI, con condiciones propias que deben revisarse antes de cualquier despliegue.
- El repositorio no documenta idiomas soportados, lo que impide garantizar cobertura multilingüe.
- No hay información sobre sesgos, tasas de alucinación ni robustez frente a audio ruidoso.
- Al ser un repositorio de cuantizaciones, la calidad puede degradarse respecto al checkpoint original, especialmente en Q8_0.
- No se detallan requisitos de hardware ni rendimiento, por lo que el despliegue en producción requiere pruebas propias.
- El repositorio no registra descargas ni validación de la comunidad, lo que reduce la confianza en su mantenimiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/audio-cpp/Audio-Decision
- Modelo base Qwen-Audio-3.1-Jev-Tiny: https://huggingface.co/FunAudioLLM/Qwen-Audio-3.1-Jev-Tiny
- Paquetes GGUF de Qwen-Audio-Jev: https://huggingface.co/audio-cpp/Qwen-Audio-Jev-GGUF/tree/729aa487e16dec709b2e428d5b27ec331a330b42
- d1-Omni-2B upstream: https://huggingface.co/LiquidAI/d1-Omni-2B
- d1-Omni-2B GGUF: https://huggingface.co/LiquidAI/d1-Omni-2B-GGUF/tree/36707287af55fc9ab03e34bda6a6cc82075499b1
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Documentación Qwen-Audio-Jev en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/qwen_audio_jev.md
- Documentación d1-Omni en audio.cpp: https://github.com/0xShug0/audio.cpp/blob/main/docs/models/lfm_d1_omni.md
- Licencia Qwen-Audio-Jev Tiny: https://huggingface.co/audio-cpp/Audio-Decision/blob/main/qwen-audio-jev/LICENSE
- Licencia d1-Omni-2B: https://huggingface.co/audio-cpp/Audio-Decision/blob/main/d1-omni/LICENSE
