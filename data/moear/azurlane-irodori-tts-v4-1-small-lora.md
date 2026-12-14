# Moear/AzurLane-Irodori-TTS-v4.1-Small-LoRA

## Resumen

AzurLane-Irodori-TTS-v4.1-Small-LoRA es un adaptador LoRA de rango 16 entrenado por el usuario Moear sobre el modelo base Aratako/Irodori-TTS-v4.1-Small, un sistema de síntesis de voz (text-to-speech) en japonés. El adaptador permite clonar las voces de los personajes del videojuego Azur Lane (versión japonesa) utilizando un único LoRA compartido: para cambiar de personaje basta con proporcionar un audio de referencia distinto en cada inferencia, sin necesidad de recargar pesos.

El repositorio contiene únicamente el adaptador (unos 106 MB, checkpoint del paso 692), no los pesos completos del modelo base, que deben descargarse por separado. El adaptador se entrenó sobre 49.727 clips de audio en japonés con una duración total de 135,8 horas, procedentes de 902 identificadores de nave (912 identificadores de voz contando variantes) más 114 clips de la narradora TB.

Su relevancia radica en que demuestra un caso práctico de clonación de voz multihablante mediante un solo adaptador de bajo rango y referencia cero, con métricas de similitud de timbre y tasa de error de kana publicadas frente al modelo base y a un sistema alternativo (GPT-SoVITS V5turbo). El adaptador está pensado para uso recreativo con personajes de ficción y su licencia no está declarada explícitamente en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 16) sobre modelo TTS Irodori-TTS v4.1 Small (RF) |
| Parametros totales | no disponible (adaptador de ~106 MB; pesos base no incluidos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en BF16 para el modelo y FP32 para el códec) |
| Idiomas soportados | japonés (ja) |
| Licencia | no disponible (sujeta a la licencia del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json) |
| Paso de entrenamiento | 692 |
| Tamaño del repositorio | 0,1 GB |
| Modelo base | Aratako/Irodori-TTS-v4.1-Small |
| Dataset de entrenamiento | Moear/AzurLane-Voice-20261118 |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre el modelo de síntesis de voz Irodori-TTS v4.1 Small (variante RF) de Aratako. Se trata de un adaptador compartido para todos los personajes: la identidad vocal no se codifica en pesos separados, sino que se condiciona mediante un audio de referencia en el momento de la inferencia. Durante el entrenamiento se actualizaron conjuntamente los pesos del adaptador y el predictor de duración del modelo base.

Los datos de entrenamiento provienen de un filtrado previo del corpus de GPT-SoVITS V5turbo, restringido a clips de 3 a 20 segundos en japonés: 49.727 clips, 135,8 horas, 902 identificadores de nave y 114 clips de TB, lo que suma 912 identificadores de voz al contabilizar las variantes de doblaje japonés. La model card no detalla la composición exacta del dataset más allá de estas cifras ni menciona fases de RLHF o DPO (no aplicables habitualmente a TTS). El checkpoint publicado corresponde al paso 692 y se recomienda evaluar con 40 pasos de inferencia.

## Capacidades

- Síntesis de voz en japonés con clonación de timbre a partir de un audio de referencia (zero-shot con adaptador).
- Cambio de personaje en tiempo de inferencia sin recargar pesos: basta con sustituir el audio de referencia.
- Cobertura de 912 identificadores de voz correspondientes a personajes de Azur Lane y a la narradora TB.
- Control de duración mediante el predictor de duración actualizado durante el entrenamiento del adaptador.
- Integración con el servidor oficial Irodori-TTS-Server mediante el parámetro `irodori.lora_adapter`.
- API compatible con OpenAI a través del proyecto Neiroha-Irodori (Base URL `http://127.0.0.1:19000/v1`, modelo `azurlane-ja`).
- No soporta tool calling, razonamiento multi-paso ni otras capacidades de modelos de lenguaje: es exclusivamente un modelo TTS.

## Casos de uso

- Doblaje de fan games y mods de Azur Lane: el adaptador permite generar líneas nuevas en japonés con la voz de cada personaje usando un clip de referencia del propio juego, sin reentrenar.
- Generación de audio para vídeos de contenido derivado: creadores que producen vídeos sobre el juego pueden sintetizar diálogos con voces reconocibles empleando el paquete Neiroha-Irodori y su interfaz web local.
- Pruebas de integración de pipelines TTS: desarrolladores que evalúan Irodori-TTS pueden usar este LoRA como caso de referencia para medir la calidad de clonación con adaptadores de bajo rango frente al modelo base.
- Asistentes de voz con personajes con licencia propia: el flujo de referencia por audio es reutilizable para otros conjuntos de voces siempre que se respeten los derechos correspondientes.
- Servicio local de síntesis por API: mediante Irodori-TTS-Server o Neiroha-Irodori se puede exponer un endpoint compatible con OpenAI para alimentar aplicaciones de lectura o narración en japonés.
- Investigación sobre clonación de voz multihablante: el adaptador compartido con 912 identidades permite estudiar la degradación de calidad al escalar el número de hablantes condicionados por referencia.

## Benchmarks y rendimiento

Datos publicados en la model card. La columna de timbre muestra dos métricas de similitud (ERes2NetV2 / WavLM, mayor es mejor); la tasa de error de kana se calcula por transcripción automática (menor es mejor).

| Configuracion | Timbre ronda 1 (24 frases) | Error de kana | Timbre ronda 2 (16 frases) | Error de kana |
|---|---:|---:|---:|---:|
| GPT-SoVITS V5turbo zero-shot | 0,8079 / 0,9278 | 4,01 % | 0,8107 / 0,9205 | 8,72 % |
| Irodori v4.1 Small zero-shot | 0,7542 / 0,9139 | 3,43 % | 0,7354 / 0,9154 | 8,17 % |
| Irodori LoRA paso 692 | 0,7659 / 0,9253 | 4,01 % | 0,7403 / 0,9094 | 9,81 % |

El audio original del juego medido con el mismo ASR en la segunda ronda arroja un 7,63 % de error de kana. El LoRA supera al modelo base en similitud de timbre en ambas rondas, pero queda por debajo de V5turbo en la media de las dos rondas y presenta una tasa de error de kana ligeramente superior en la segunda ronda.

## Requisitos de hardware

- VRAM pico en inferencia de una sola petición: aproximadamente 6,4 GiB con modelo en BF16 y códec en FP32, ambos en GPU.
- Alternativa de menor consumo: moviendo el códec a CPU (`--codec-device cpu`) el pico baja a unos 3,7 GiB, con mayor latencia.
- Cabe en GPUs de consumo con 8 GB o más de VRAM; con 6 GB conviene usar la configuración de códec en CPU.
- Entornos probados en la documentación: Windows y Linux con NVIDIA (`uv sync --extra cu128`).
- Despliegue: Gradio oficial, CLI `infer.py`, Irodori-TTS-Server y Neiroha-Irodori (paquete portable con modelo base y LoRA incluidos).
- Throughput y latencia: no disponibles de forma numérica; la model card solo indica que la evaluación se realizó con 40 pasos de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Enfoque de clonación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AzurLane-Irodori-TTS-v4.1-Small-LoRA (este) | LoRA sobre Irodori-TTS v4.1 Small | ja | Referencia por audio, adaptador compartido | no disponible | Hugging Face, 0 descargas, 3 likes |
| Irodori-TTS v4.1 Small (base) | TTS completo | no disponible | Zero-shot con referencia | ver licencia del modelo base | Hugging Face (Aratako) |
| GPT-SoVITS V5turbo (AzurLane) | TTS completo ajustado | ja | Referencia por audio | no disponible | Hugging Face (Moear) |

Frente al modelo base, el LoRA mejora la similitud de timbre (0,7659/0,9253 frente a 0,7542/0,9139 en la primera ronda) a costa de un ligero aumento del error de kana en la segunda ronda. Frente a GPT-SoVITS V5turbo, este último mantiene mejor timbre medio en las dos rondas, mientras que el LoRA ofrece un adaptador mucho más ligero (106 MB) que no requiere reentrenar el modelo completo.

## Limitaciones y advertencias

- Solo soporta japonés; no hay evidencia de funcionamiento en otros idiomas.
- La tasa de error de kana empeora respecto al modelo base en la segunda ronda de evaluación (9,81 % frente a 8,17 %), lo que sugiere mayor riesgo de errores de pronunciación en algunos textos.
- El adaptador depende del modelo base Irodori-TTS v4.1 Small y de una versión concreta del código upstream (commit `f01c08cd40c0`); cambios en el base pueden romper la compatibilidad.
- La licencia del adaptador no está declarada; el uso comercial queda sujeto a la licencia y restricciones éticas del modelo base, que deben consultarse antes de cualquier despliegue.
- Las voces, diálogos y personajes de Azur Lane pertenecen a sus titulares; el uso del adaptador para generar audio con esas voces puede infringir derechos si se emplea fuera de contextos de contenido derivado permitidos.
- Riesgo de uso indebido en suplantación de voz: al ser un sistema de clonación por referencia, puede replicar timbres a partir de un clip corto.
- No se han publicado datos sobre sesgos, robustez ante entradas ruidosas ni comportamiento con textos largos.
- El repositorio tiene 0 descargas y 3 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Moear/AzurLane-Irodori-TTS-v4.1-Small-LoRA
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v4.1-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/Moear/AzurLane-Voice-20261118
- Demo en Spaces: https://huggingface.co/spaces/Moear/AzurLane-Irodori-Demo
- Paquete Neiroha-Irodori V0.1.0: https://github.com/Neiroha/Neiroha-Irodori/releases/tag/V0.1.0
- Repositorio Neiroha: https://github.com/Neiroha/Neiroha/releases
- API de Neiroha-Irodori: https://github.com/Neiroha/Neiroha-Irodori/blob/V0.1.0/docs/api_zh.md
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- Commit de referencia: https://github.com/Aratako/Irodori-TTS/commit/f01c08cd40c0afa62a862439a5de12f6dcf62054
- Servidor oficial Irodori-TTS-Server: https://github.com/Aratako/Irodori-TTS-Server
- Modelo GPT-SoVITS V5turbo de referencia: https://huggingface.co/Moear/AzurLane-GPT-SoVITS-V5turbo
- Referencias de voz (ZIP): https://huggingface.co/Moear/AzurLane-GPT-SoVITS-v2ProPlus/resolve/40750a1e7c185d7b1f1a0ffb1d74bd7491a15de7/neiroha-all-characters.zip
