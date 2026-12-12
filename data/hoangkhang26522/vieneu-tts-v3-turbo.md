# hoangkhang26522/VieNeu-TTS-v3-Turbo

## Resumen

VieNeu-TTS v3 Turbo es un modelo de síntesis de voz (text-to-speech) diseñado específicamente para vietnamita e inglés, con soporte nativo de code-switching entre ambos idiomas. Lo desarrolla Phạm Nguyễn Ngọc Bảo (usuario hoangkhang26522 en Hugging Face) y se distribuye bajo licencia Apache 2.0. El modelo genera audio a 48 kHz de alta fidelidad e incorpora clonación de voz instantánea, 23 voces predefinidas que cubren las tres regiones dialectales de Vietnam (norte, centro y sur) y control de emociones mediante indicaciones en línea.

La arquitectura es un diseño original del autor, entrenado desde cero sobre aproximadamente 10.000 horas de habla inglés-vietnamita, y no es un fine-tuning ni una destilación de ningún modelo TTS existente. El checkpoint publicado contiene 130.907.520 parámetros (unos 131 millones) y el repositorio ocupa 2,1 GB, con pesos en safetensors, ONNX y GGUF. Emplea el códec neural MOSS-Audio-Tokenizer-Nano de OpenMOSS-Team para la representación de audio a 48 kHz y un fonemizador propio (sea-g2p) para la conversión grafema-fonema en vietnamita e inglés.

Su relevancia práctica reside en el rendimiento en tiempo real: con el SDK de referencia `vieneu` (v3.7.1) puede servir hasta 16 flujos concurrentes por debajo de 200 ms en una única RTX 3060, y en CPU funciona sin PyTorch mediante ONNX Runtime con una latencia de primer audio de aproximadamente 140 ms en int8. Incluye una API compatible con OpenAI (`POST /v1/audio/speech`) y despliegue mediante Docker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diseño original del autor para TTS; backbone tipo Qwen3 con códec neural MOSS-Audio-Tokenizer-Nano a 48 kHz |
| Parametros totales | 130.907.520 (~131 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (por defecto), int8 (solo CPU, requiere VNNI); pesos en ONNX, safetensors y GGUF |
| Idiomas soportados | vietnamita (vi) e inglés (en), con code-switching entre ambos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX, GGUF |

## Arquitectura y entrenamiento

El modelo es un sistema TTS completo entrenado desde cero, no un adaptador sobre un modelo preexistente. La model card indica que la arquitectura es un diseño original de Phạm Nguyễn Ngọc Bảo y que el entrenamiento se realizó sobre aproximadamente 10.000 horas de habla inglés-vietnamita, usando el dataset pnnbao-ump/VieNeu-TTS-10k-ENVI. La generación de audio se apoya en el códec neural MOSS-Audio-Tokenizer-Nano de OpenMOSS-Team, que opera a 48 kHz, y en el fonemizador sea-g2p del mismo autor para la transcripción grafema-fonema de vietnamita e inglés.

El SDK de referencia (`vieneu` 3.7.1) implementa dos motores de inferencia con la misma API: en CPU ejecuta el modelo mediante ONNX Runtime sin importar PyTorch (con opción int8, aproximadamente el doble de rápido, y fp32 por defecto), y en GPU con CUDA ≥ 12.8 cambia automáticamente a un motor PyTorch con batching automático y un planificador de streaming con batching continuo sobre un único grafo CUDA compartido. La model card menciona una penalización de repetición por ventana deslizante y la posibilidad de hacer fine-tuning LoRA de v3 Turbo en una sola GPU de consumo.

## Capacidades

- Síntesis de voz de alta fidelidad a 48 kHz en vietnamita e inglés, con code-switching bilingüe dentro de una misma frase.
- Clonación de voz instantánea, incluyendo clonación en CPU sin PyTorch desde la versión 3.3 del SDK.
- 23 voces predefinidas que cubren las regiones norte, centro y sur de Vietnam, ambos géneros y varios registros de lectura (voz por defecto: Minh Quân).
- Control de emociones mediante indicaciones en línea dentro del texto (por ejemplo, etiquetas de risa u otras marcas de expresión).
- Streaming en tiempo real con batching continuo en GPU: primer audio en aproximadamente 115 ms y 16 flujos concurrentes por debajo de 200 ms en una RTX 3060 (máximo 32).
- Generación por lotes para síntesis de formato largo y para podcasts multi-locutor.
- API compatible con OpenAI (`POST /v1/audio/speech`, formatos pcm y wav, envío por chunks o SSE), integrable con el SDK de OpenAI, Pipecat y LiveKit.
- Interfaz web (Gradio) con pestañas de voz por defecto, clonación de voz y conversación.

## Casos de uso

- Atención al cliente en vietnamita: el modelo puede generar respuestas de voz naturales con las 23 voces predefinidas y cambiar a inglés cuando el usuario lo haga, manteniendo el code-switching dentro de la conversación.
- Podcasts y audiolibros multi-locutor: la pestaña de conversación y la generación por lotes permiten sintetizar diálogos con varias voces y emociones en una sola pasada, aprovechando el audio a 48 kHz para publicación directa.
- Clonación de voz para locución de marca: a partir de una muestra de referencia se puede generar contenido con una voz corporativa consistente, con la opción de ejecutar la clonación en CPU sin dependencias de PyTorch.
- Asistentes de voz en tiempo real: la API compatible con OpenAI y la latencia de primer audio de aproximadamente 115 ms en GPU permiten integrar el modelo en pipelines de voz conversacional (Pipecat, LiveKit) con varios oyentes simultáneos.
- Doblaje y localización de contenido entre vietnamita e inglés: el code-switching integrado facilita doblar material que mezcla ambos idiomas sin segmentar manualmente por idioma.
- Accesibilidad y lectura de textos: síntesis de documentos largos por lotes en CPU con ONNX Runtime, sin necesidad de GPU, para convertir texto a voz en entornos de servidor modestos.
- Pruebas de concepto y demos: el despliegue con Docker (`docker compose --profile api-gpu` o `api-cpu`) y la instalación mínima con `uv sync` permiten levantar un servicio TTS completo en pocos minutos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas operativas de latencia y concurrencia del SDK:

| Metrica | Valor declarado |
|---|---|
| Primer audio en GPU (streaming) | ~115 ms |
| Flujos concurrentes en RTX 3060 | 16 por debajo de 200 ms (máximo 32) |
| Primer audio en CPU int8 | ~140 ms |
| Primer audio en CPU fp32 | ~300 ms |
| Aceleración de int8 en CPU | ~2x frente a fp32 (requiere VNNI) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 131 M de parámetros el checkpoint es pequeño (repositorio de 2,1 GB con todos los formatos), por lo que la inferencia en GPU cabe holgadamente en tarjetas de consumo.
- GPU recomendadas: RTX 3060 como referencia declarada para 16 flujos concurrentes; cualquier GPU NVIDIA con CUDA ≥ 12.8 para el motor PyTorch.
- Cabe en GPU de consumo: sí, la model card cita explícitamente una RTX 3060 para el servicio multi-stream.
- Opciones de despliegue: SDK `vieneu` (CPU con ONNX Runtime o GPU con PyTorch), interfaz web Gradio (`vieneu-web`), API compatible con OpenAI y Docker (`docker compose --profile api-gpu` / `api-cpu`); pesos en ONNX, safetensors y GGUF.
- Latencia y throughput: primer audio de ~115 ms en GPU y ~140 ms en CPU int8; 16 flujos concurrentes por debajo de 200 ms en una RTX 3060. Para una llamada corta e interactiva, la ruta CPU/ONNX se considera suficiente según el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparaciones con otros modelos TTS, por lo que no es posible establecer una comparativa rigurosa de parámetros, contexto o rendimiento frente a alternativas.

## Limitaciones y advertencias

- Cobertura lingüística limitada a vietnamita e inglés; no se declaran otros idiomas.
- El modelo está entrenado desde cero y es de publicación muy reciente (creado el 12 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de la comunidad.
- No se han publicado benchmarks objetivos (MOS, WER, similitud de hablante) en la informacion disponible, por lo que la calidad percibida no está cuantificada.
- Riesgo de alucinación o artefactos en la prosodia y pronunciación en textos con nombres propios, siglas o mezclas de idioma no vistas en el entrenamiento; conviene validar con muestras propias.
- La clonación de voz conlleva riesgos de suplantación y uso indebido; aunque la licencia es Apache 2.0 (permisiva para uso comercial), es responsabilidad del integrador aplicar consentimiento y marcas de agua o controles de abuso.
- El rendimiento óptimo en CPU con int8 requiere un procesador con VNNI; sin esa instrucción, la aceleración de aproximadamente 2x no está garantizada.
- El SDK fija versiones concretas de dependencias (`transformers==4.57.6`, `torch==2.8.0`), lo que puede complicar la integración en entornos con restricciones de versiones.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan garantías ni soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hoangkhang26522/VieNeu-TTS-v3-Turbo
- Modelo de referencia del autor: https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo
- Repositorio GitHub: https://github.com/pnnbao97/VieNeu-TTS
- Paquete PyPI: https://pypi.org/project/vieneu/
- Documentación de streaming: https://github.com/pnnbao97/VieNeu-TTS/blob/main/docs/streaming.md
- Códec de audio MOSS-Audio-Tokenizer-Nano: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- Fonemizador sea-g2p: https://github.com/pnnbao97/sea-g2p
- Dataset de entrenamiento: https://huggingface.co/datasets/pnnbao-ump/VieNeu-TTS-10k-ENVI
- Discord del proyecto: https://discord.gg/yJt8kzjzWZ
