# litert-community/NVIDIA-NemotronLabs-RE-USE-laughter-LiteRT

## Resumen

NVIDIA NemotronLabs RE-USE-laughter es una red neuronal de mejora universal del habla desarrollada por NVIDIA, especializada en restaurar audio degradado (ruido, reverberación, clipping, limitación de banda, artefactos de códec, pérdida de paquetes) preservando de forma específica las risas del habla original. El modelo original cuenta con aproximadamente 9,6 millones de parámetros y es la variante con pesos específicos de la red RE-USE de NemotronLabs.

Esta ficha describe la conversión a LiteRT publicada por la comunidad litert-community, que exporta los grafos del modelo original a formato TFLite para su ejecución en dispositivos Android y macOS con aceleración GPU. La conversión mantiene la misma topología que la conversión de RE-USE, pero con los pesos de la variante laughter. El modelo trabaja exclusivamente a 16 kHz y procesa audio en fragmentos de 2 segundos.

Su relevancia radica en que permite ejecutar restauración de voz de calidad en dispositivos móviles sin conexión a la nube, un caso de uso cada vez más demandado para aplicaciones de grabación, accesibilidad y postproducción de audio en movilidad. No obstante, la velocidad medida en un Galaxy S26 indica que no alcanza tiempo real en ese dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder + 30 bloques de Mamba bidireccional (sobre tiempo y frecuencia) + decoders de magnitud y fase |
| Parametros totales | 9,6 M (red original) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de 2 s a 16 kHz (401 frames, 321 bins) |
| Tipos de cuantizacion | float32 (los dos ficheros TFLite publicados) |
| Idiomas soportados | no disponible (procesamiento de audio independiente del idioma) |
| Licencia | OpenMDW-1.1 (con componente mamba_ssm bajo Apache 2.0) |
| Formato de pesos | TFLite (`.tflite`), float32 |

## Arquitectura y entrenamiento

El modelo original emplea una arquitectura basada en Mamba (modelo de espacio de estados) con 30 bloques bidireccionales que operan tanto sobre el eje temporal como sobre el eje frecuencial del espectrograma. La entrada al grafo es una representación STFT con n_fft 640, hop 80 (5 ms) y ventana Hann periódica de 640 muestras, apilando log1p(|X|) y la fase angle(X) en un tensor `[1, 2, frames, 321]`. La salida es `[1, 3, frames, 321]`, con una magnitud comprimida y las dos componentes de la fase.

La conversión a LiteRT reimplementa el encoder, los 30 bloques Mamba y los decoders para GPU en float32, manteniendo la equivalencia funcional con el original. Los dos ficheros publicados difieren únicamente en el orden del escaneo temporal dentro de los bloques Mamba: el principal procesa un frame cada vez, mientras que el fastload procesa bloques de 8 frames. El STFT, la STFT inversa y el ensamblado de fragmentos se ejecutan en el host. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Restauración universal de voz: elimina ruido aditivo, reverberación, clipping, limitación de banda, artefactos de códec, pérdida de paquetes y degradación por micrófonos de baja calidad con una única red.
- Preservación específica de risas: a diferencia de la variante RE-USE base, esta versión mantiene las risas del habla original durante la restauración.
- Supresión de hablantes secundarios: entrenada para preservar al hablante principal y suprimir a otros hablantes en audio con solapamiento.
- Procesamiento por fragmentos: trabaja en bloques de 2 s con solapamiento de 0,25 s (un bloque nuevo cada 1,75 s) para grabaciones largas.
- Ejecución on-device: soporta aceleración GPU en Android y Metal en macOS mediante LiteRT.
- Entrada limitada a 16 kHz mono: otras frecuencias deben remuestrearse en el host antes de la inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo audio-audio, no un LLM).

## Casos de uso

- Restauración de grabaciones periodísticas: limpiar entrevistas capturadas con micrófonos móviles en entornos ruidosos, procesando el audio en fragmentos de 2 s con solapamiento para evitar cortes audibles.
- Postproducción de podcasts en movilidad: aplicar la restauración directamente en un dispositivo Android antes de subir el audio a la nube, reduciendo el ancho de banda necesario y preservando las risas de los participantes.
- Accesibilidad en aplicaciones de notas de voz: mejorar la inteligibilidad de grabaciones de reuniones o clases capturadas con el micrófono del teléfono, ejecutando el modelo localmente sin enviar audio a servidores externos.
- Limpieza de archivos de audio históricos: restaurar grabaciones digitalizadas con artefactos de códec o limitación de banda, remuestreando previamente a 16 kHz en el host.
- Preprocesado para pipelines de ASR: mejorar la calidad del audio antes de alimentar un sistema de reconocimiento automático del habla, reduciendo la tasa de error en entornos ruidosos.
- Aplicaciones de mensajería con audio: integrar la restauración en el flujo de envío de mensajes de voz para mejorar la calidad percibida por el receptor, con la advertencia de que en un Galaxy S26 el procesamiento es más lento que tiempo real.
- Investigación en mejora de voz: usar la conversión como referencia reproducible en TFLite para comparar implementaciones de Mamba en dispositivos móviles frente a la versión PyTorch original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks objetivos (PESQ, STOI, SI-SDR) en la información disponible. Los únicos datos de rendimiento proporcionados son mediciones de latencia de la conversión:

| Plataforma | Fichero | Tiempo por fragmento de 2 s | Tiempo por segundo de audio | Notas |
|---|---|---|---|---|
| Galaxy S26 (GPU) | principal | 4.172,4–4.391,5 ms | 2,384–2,509 s | 5 fragmentos, solo grafo, medido el 2026-11-03 |
| Galaxy S26 (carga) | principal | 95,5–99,2 s | no aplica | tiempo de carga del modelo |
| Galaxy S26 (carga) | fastload | 15,4 s | no aplica | carga más rápida |
| Mac Apple M4 Max (GPU) | principal | 775,0 ms + 1,92 ms en host | 0,444 s | modo Speed |

En el Galaxy S26 el modelo es más lento que tiempo real, por lo que solo es apto para procesar grabaciones, no para llamadas en vivo. El fichero fastload, contando la carga, resulta más rápido en ese dispositivo para grabaciones de hasta unos 75 s.

## Requisitos de hardware

- VRAM estimada: el fichero principal ocupa 54,2 MB y el fastload 44,3 MB en float32; el consumo de memoria en GPU es moderado y apto para dispositivos móviles de gama alta.
- GPU recomendadas: GPU integrada de Android de gama alta (probado en Galaxy S26), GPU de Apple Silicon (probado en M4 Max con Metal). No se especifican modelos de GPU de escritorio NVIDIA.
- Cabe en GPU consumer: sí, dado el reducido tamaño del modelo, aunque las pruebas publicadas se centran en móvil y Apple Silicon.
- Opciones de despliegue: LiteRT con `ai-edge-litert` 2.3.0 (API `CompiledModel`), acelerador GPU en Android y Metal en macOS; XNNPACK con 4 hilos en CPU.
- Latencia y throughput: ver tabla de benchmarks; en Galaxy S26 no alcanza tiempo real, en M4 Max procesa a 0,444 s por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / fragmento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| NVIDIA NemotronLabs RE-USE-laughter (LiteRT) | 9,6 M | 2 s a 16 kHz | OpenMDW-1.1 | Hugging Face (litert-community) | Preserva risas; on-device |
| NVIDIA NemotronLabs RE-USE (LiteRT) | 9,6 M | 2 s a 16 kHz | OpenMDW-1.1 | Hugging Face (litert-community) | Misma red, pesos base sin énfasis en risas |
| NVIDIA NemotronLabs RE-USE-laughter (original) | 9,6 M | clips < 10 s en entrenamiento; inferencia por chunks | OpenMDW-1.1 | Hugging Face (nvidia) | PyTorch; admite 8–48 kHz de entrada |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Solo procesa audio a 16 kHz mono: cualquier otra frecuencia debe remuestrearse en el host antes de la inferencia.
- No alcanza tiempo real en el Galaxy S26 (2,384–2,509 s por segundo de audio), por lo que no es adecuado para llamadas en vivo en ese dispositivo.
- El tiempo de carga del fichero principal en el Galaxy S26 es de 95,5–99,2 s, lo que puede ser problemático en aplicaciones con arranque frecuente; el fastload reduce la carga a 15,4 s a costa de mayor tiempo por fragmento.
- Entrenado con clips de menos de 10 s; para grabaciones largas se requiere inferencia por fragmentos con solapamiento, lo que puede introducir artefactos en las uniones.
- Riesgo de alucinación o artefactos de audio en segmentos con habla solapada, ruido extremo o silencios; no se han publicado métricas objetivas de calidad.
- La licencia OpenMDW-1.1 debe revisarse para uso comercial; el componente mamba_ssm está bajo Apache 2.0 y se incluye en el repositorio.
- No se dispone de información sobre sesgos demográficos o lingüísticos del modelo.
- Los idiomas soportados no están documentados; el procesamiento es independiente del idioma, pero no se han publicado evaluaciones por lengua.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/litert-community/NVIDIA-NemotronLabs-RE-USE-laughter-LiteRT
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE-laughter
- Red RE-USE de NemotronLabs: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Conversión RE-USE a LiteRT: https://huggingface.co/litert-community/NVIDIA-NemotronLabs-RE-USE-LiteRT
- Paper de referencia 1: arxiv:2603.02641
- Paper de referencia 2: arxiv:2606.25621
- Librería LiteRT: https://ai-edge-litert.readthedocs.io/ (referencia de instalación `ai-edge-litert==2.3.0`)
