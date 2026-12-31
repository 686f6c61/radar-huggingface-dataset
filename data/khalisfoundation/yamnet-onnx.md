# khalisfoundation/yamnet-onnx

## Resumen

YAMNet en formato ONNX es una réplica pública del modelo de clasificación de sonido YAMNet original de Google, convertida a ONNX mediante `tf2onnx` por Audio Magic y redistribuida por la fundación khalisfoundation. El propósito de este repositorio no es innovar sobre el modelo, sino servir como copia estable y pública que la aplicación SikhiToTheMax Desktop descarga sin autenticación para distinguir voz de canto en audio.

El modelo clasifica clips de audio en 521 clases de eventos sonoros del conjunto AudioSet. La arquitectura subyacente es la red neuronal convolucional profunda de YAMNet (MobileNet-v1, aproximadamente 3,7 millones de parámetros), con una entrada de audio mono a 16 kHz y una salida de puntuaciones por clase. El repositorio contiene únicamente el archivo `yamnet.onnx` (16.093.355 bytes) sin pesos alterados respecto al original.

Es relevante porque ofrece un punto de descarga fiable y versionado con licencia Apache 2.0 para aplicaciones de escritorio y móviles que necesitan clasificación de audio sin dependencias de TensorFlow ni de cuentas de terceros.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional (YAMNet, basada en MobileNet-v1) |
| Parámetros totales | Aproximadamente 3,7 millones (modelo original YAMNet) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada de audio a 16 kHz en ventanas de 0,975 s (15.600 muestras) |
| Tipos de cuantización | No disponible (los pesos del archivo no indican cuantización documentada) |
| Idiomas soportados | No disponible (modelo de audio, no de texto; las etiquetas están en inglés) |
| Licencia | Apache 2.0 (Copyright 2022 Google LLC); ontología y etiquetas de AudioSet bajo CC BY 4.0 |
| Formato de pesos | ONNX (`yamnet.onnx`) |

## Arquitectura y entrenamiento

YAMNet es una red convolucional profunda original de Google entrenada sobre AudioSet, un corpus de audio etiquetado con 521 clases de eventos sonoros. La arquitectura se basa en MobileNet-v1, con separación de convoluciones 3x3 y 1x1 y una capa de clasificación final que produce puntuaciones para cada una de las 521 clases. El modelo consume audio mono re-muestreado a 16 kHz y produce predicciones por ventanas temporales solapadas de aproximadamente un segundo.

La conversión a ONNX la realizó Audio Magic con la herramienta `tf2onnx`, sin modificar los valores de los pesos, según su propia documentación. No se dispone en la información proporcionada de detalles adicionales sobre el entrenamiento original (número de tokens de audio, composición exacta del dataset, procesos de ajuste fino o RLHF). El archivo `yamnet.onnx` tiene un tamaño de 16.093.355 bytes y un SHA-256 documentado por el autor.

## Capacidades

- Clasificación de audio en 521 clases de eventos sonoros (AudioSet): voz, música, instrumentos, sonidos ambientales, efectos, etc.
- Distinción relevante para la aplicación cliente entre voz hablada y canto.
- Entrada de audio mono a 16 kHz en ventanas de ~0,975 s con solapamiento.
- Salida de puntuaciones de activación por clase para cada ventana.
- No incluye capacidades de generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No soporta agente ni razonamiento multi-paso.
- No soporta etiquetado multilingüe de textos; las etiquetas son en inglés.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Detección de voz frente a canto en aplicaciones de karaoke, transcripción o moderación de contenido: el modelo distingue ventanas de audio con voz de ventanas con música cantada, lo que permite segmentar una pista grabada.
- Moderación de audio en plataformas UGC: filtrar clips con eventos potencialmente sensibles (gritos, disparos, explosiones) a partir de las 521 clases de AudioSet.
- Etiquetado automático de bibliotecas de sonido: enriquecer archivos de efectos y muestras con etiquetas de AudioSet para búsqueda posterior.
- Detección de eventos en entornos IoT o domótica: identificar sonidos como cristales rotos, alarmas o ladridos en flujos de audio continuos.
- Análisis de llamadas o reuniones: clasificar segmentos como voz, música de espera o silencio para segmentar transcriptions y calcular métricas.
- Monitorización medioambiental: clasificación de sonidos de fauna, tráfico o actividades humanas en grabaciones pasivas de campo.
- Aplicaciones de escritorio sin conexión: SikhiToTheMax Desktop descarga este archivo para clasificación de audio en local, sin depender de servicios en la nube ni de TensorFlow.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~3,7 millones de parámetros y un archivo ONNX de ~16 MB, la huella en memoria es muy reducida y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para inferencia en CPU en aplicaciones de escritorio. Cualquier GPU con soporte ONNX Runtime (CUDA o DirectML) puede ejecutarlo, pero no hay datos publicados de rendimiento.
- Cabe en GPU de consumo: sí, por tamaño (16 MB de pesos), en cualquier GPU de consumo; también cabe en CPU y en dispositivos móviles.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, Java, JavaScript, Windows/Android/iOS), así como conversores a otros formatos (por ejemplo, Core ML o TFLite) aunque no están documentados en este repo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Contexto / ventana | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YAMNet ONNX (este repo) | ~3,7 M | Audio 16 kHz mono | ventanas ~0,975 s | 521 | Apache 2.0 | Hugging Face y copia en khalisfoundation |
| YAMNet original (TensorFlow) | ~3,7 M | Audio 16 kHz mono | ventanas ~0,975 s | 521 | Apache 2.0 | Repositorio TensorFlow Models (GitHub) |
| audiomagic/yamnet-onnx | ~3,7 M | Audio 16 kHz mono | ventanas ~0,975 s | 521 | Apache 2.0 | Hugging Face (`audiomagic/yamnet-onnx`) |
| Otros clasificadores de audio ONNX | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

Los tres modelos listados son funcionalmente equivalentes; la diferencia es la ubicación del artefacto y la cadena de custodia (copia bit a bit con hash documentado).

## Limitaciones y advertencias

- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay falsos positivos y falsos negativos inherentes a la clasificación de audio; las puntuaciones deben interpretarse con umbral.
- Sesgos conocidos: el modelo se entrenó sobre AudioSet, con sesgos de dominio (grabaciones de YouTube, idiomas y culturas sobrerrepresentadas) que afectan a la detección de eventos en contextos no occidentales.
- Limitación de idioma: las etiquetas están en inglés; no hay etiquetas en castellano ni documentación de soporte multilingüe.
- Limitación de contexto: solo clasifica ventanas de ~0,975 s con solapamiento; eventos de mayor duración requieren agregación posterior.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de licencia; la ontología y etiquetas de AudioSet son CC BY 4.0 y requieren atribución a Google.
- El repositorio se mantiene público de forma explícita porque la aplicación cliente lo descarga sin autenticación; si se hace privado, la aplicación rompe.
- Este repositorio no introduces cambios ni afinado sobre el original; cualquier mejora o cuantización debe hacerse fuera.
- El tamaño del repo se declara como 0.0 GB en la metadata de Hugging Face pese a que el archivo pesa ~16 MB; es un artefacto de la metadata, no una ausencia del archivo.
- No hay datos publicados de precisión, latencia ni throughput específicos de esta copia.

## Enlaces

- Hugging Face: https://huggingface.co/khalisfoundation/yamnet-onnx
- Repositorio origen de la conversión: https://huggingface.co/audiomagic/yamnet-onnx
- YAMNet original (TensorFlow Models): https://github.com/tensorflow/models/tree/master/research/audioset/yamnet
- AudioSet (Google): https://research.google.com/audioset/
- Aplicación cliente (SikhiToTheMax Desktop): https://github.com/KhalisFoundation/sttm-desktop
