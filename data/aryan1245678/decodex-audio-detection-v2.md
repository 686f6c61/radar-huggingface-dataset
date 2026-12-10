# Aryan1245678/decodeX-audio-detection-V2

## Resumen

DecodeX Audio Detection V2 es un modelo de clasificación de audio basado en la arquitectura Wav2Vec2, desarrollado por el usuario Aryan1245678 como motor neuronal del sistema DecodeX, una plataforma de verificación de voz orientada a la detección de voces sintéticas y deepfakes en tiempo real. El modelo parte del checkpoint motheecreator/Deepfake-audio-detection y se ha reentrenado para funcionar como un cortafuegos neural en el borde (edge), pensado para integrarse en centralitas PBX y troncales SIP empresariales.

Con 94.569.090 parámetros y un tamaño de repositorio de 0,4 GB, el modelo procesa audio PCM a 16 kHz normalizado mediante optimización Z-Score y produce vectores de amenaza de alta confianza. Su propuesta de valor es la inferencia rápida en hardware local, lo que permite verificar llamadas en curso sin depender de servicios en la nube.

La relevancia actual radica en el auge de los ataques de ingeniería social con voz clonada; un clasificador ligero y desplegable en el borde cubre un nicho que los detectores basados en API externa no resuelven por latencia y privacidad. La licencia Apache 2.0 facilita su adopción comercial, aunque el autor no publica información detallada sobre la composición del dataset ni sobre los idiomas cubiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2 (transformer convolucional, clasificacion de audio) |
| Parametros totales | 94.569.090 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio definida por la configuracion de preprocesado; muestreo a 16 kHz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tarea | audio-classification |
| Modelo base | motheecreator/Deepfake-audio-detection |
| Tamano del repositorio | 0,4 GB |
| Framework de entrenamiento | Transformers 4.41.2, PyTorch 2.1.2, Datasets 2.19.2, Tokenizers 0.19.1 |

## Arquitectura y entrenamiento

El modelo se construye sobre Wav2Vec2, una arquitectura que combina un extractor de características convolucional con un codificador transformer que opera directamente sobre la forma de onda de audio. En este caso, la cabeza de clasificación se ha ajustado para la tarea binaria de distinguir voz auténtica de voz sintética o suplantada. El preprocesado descrito por el autor incluye remuestreo a 16 kHz y normalización Z-Score sobre flujo PCM en bruto, lo que sugiere un pipeline de inferencia orientado a señales de telefonía.

El entrenamiento partió del checkpoint motheecreator/Deepfake-audio-detection y se ejecutó durante 5 épocas con un batch total de 128 (batch de 32 por dispositivo y 4 pasos de acumulación), tasa de aprendizaje 3e-5, optimizador Adam con betas (0,9, 0,999), scheduler coseno con 10 % de warmup y semilla 42. El autor indica un dataset agregado de muestras de voz auténticas y sintéticas de alta fidelidad, pero no especifica número de tokens, horas de audio, proporción de clases ni procedencia de las muestras. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, algo esperable en un clasificador. La pérdida de validación final fue 0,0141 con una precisión de 0,9973.

## Capacidades

- Clasificación binaria de audio: distingue voz auténtica de voz sintética, clonada o suplantada.
- Detección de deepfakes de voz en tiempo real sobre flujos PCM a 16 kHz.
- Integración en arquitectura de doble modelo con verificación cruzada, según describe el autor.
- Salida de vectores de amenaza de alta confianza para sistemas de decisión posteriores.
- Funcionamiento en hardware de borde local, sin dependencia obligatoria de la nube.
- Compatibilidad con el ecosistema Transformers (pipeline de audio-classification).
- No soporta generación de texto, tool calling, agentes, visión ni audio generativo.
- Capacidades multilingües: no documentadas.

## Casos de uso

- Cortafuegos telefónico en centralitas PBX: el modelo se intercala en el flujo de audio de la centralita y clasifica cada segmento de llamada entrante para bloquear o marcar como sospechosa una voz sintética antes de transferirla a un operador humano.
- Protección de troncales SIP empresariales: integrado en el gateway SIP, analiza el audio RTP en tiempo real y genera alertas cuando detecta patrones de voz generada por IA, útil frente a ataques de vishing dirigidos a departamentos financieros.
- Verificación de identidad en banca telefónica: como capa adicional antes de la autenticación por voz, el modelo comprueba que el audio recibido no procede de un sistema de síntesis, reduciendo el riesgo de suplantación en operaciones sensibles.
- Monitorización de centros de contacto: análisis de grabaciones y llamadas en curso para detectar intentos de fraude en los que un atacante simula ser un cliente legítimo mediante voz clonada.
- Despliegue en hardware de borde para entornos con requisitos de privacidad: al ejecutarse localmente con 94,5 millones de parámetros, el audio no sale de la infraestructura del cliente, lo que encaja en sectores regulados como salud o administración pública.
- Filtrado previo en plataformas de reuniones o mensajería de voz: clasificación de clips de audio subidos por usuarios para marcar contenido potencialmente sintético antes de su publicación o reenvío.
- Investigación en detección de deepfakes: punto de partida reentrenable sobre Wav2Vec2 para equipos que necesiten una base ligera y con licencia permisiva.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en la model-index de la model card (no verificados de forma independiente):

| Metrica | Dataset | Split | Valor |
|---|---|---|---|
| Accuracy | audiofolder | train | 0,9973 |
| Loss (validacion, epoca 5) | no disponible | validacion | 0,0141 |

Evolución del entrenamiento reportada por el autor:

| Epoca | Training loss | Validation loss | Accuracy |
|---|---|---|---|
| 1.0 | 0,0503 | 0,0514 | 0,9858 |
| 2.0 | 0,0327 | 0,0174 | 0,9956 |
| 3.0 | 0,0064 | 0,0221 | 0,9950 |
| 4.0 | 0,0003 | 0,0174 | 0,9965 |
| 5.0 | 0,0115 | 0,0141 | 0,9973 |

No se han publicado resultados comparativos con otros modelos de detección de deepfake de audio en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,38 GB solo para pesos (94,5 M de parámetros × 4 bytes), más activaciones y buffers de audio; en la práctica cabe en cualquier GPU con 2 GB o más.
- En FP16: alrededor de 0,19 GB de pesos, con margen amplio para el resto del pipeline.
- GPU recomendadas: cualquier GPU moderna sirve; para despliegues de alta concurrencia se recomiendan A100, H100 o L4. Para edge, una NVIDIA Jetson Orin, una RTX 3060 o incluso CPU moderna son suficientes.
- Cabe en GPU de consumo: sí, en RTX 3050, RTX 4060, RTX 4090 y prácticamente cualquier GPU con más de 2 GB de VRAM.
- Opciones de despliegue: pipeline de Transformers, TorchScript/ONNX para edge, Triton Inference Server para producción, y servidores de inferencia compatibles con modelos de audio de Hugging Face. No se documenta soporte específico de vLLM, llama.cpp u Ollama, que no están orientados a clasificación de audio.
- Latencia y throughput: no disponibles. El autor afirma optimización para inferencia de alta velocidad en el borde, pero no publica cifras de latencia ni de muestras por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto / muestreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DecodeX Audio Detection V2 | 94,5 M | Clasificacion de audio (deepfake) | 16 kHz | Apache 2.0 | Hugging Face |
| motheecreator/Deepfake-audio-detection (modelo base) | no disponible | Clasificacion de audio (deepfake) | no disponible | no disponible | Hugging Face |
| Wav2Vec2 base (facebook/wav2vec2-base) | 95 M | Representaciones de voz / clasificacion con fine-tuning | 16 kHz | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- El único resultado de accuracy (0,9973) procede del split de entrenamiento según la model-index, no de un conjunto de test independiente; existe riesgo de sobreajuste o fuga de datos y el dato no está verificado.
- No se documenta la composición del dataset: número de muestras, proporción de clases, diversidad de generadores de voz ni procedencia. Un detector entrenado contra un conjunto limitado de sintetizadores puede generalizar mal frente a modelos de voz nuevos.
- Idiomas soportados no disponibles; el rendimiento en castellano u otras lenguas distintas del inglés no está garantizado.
- No se publican métricas de robustez frente a ruido, compresión de códec telefónico (G.711, Opus), reverberación ni recorte de banda, condiciones habituales en telefonía real.
- Riesgo de falsos positivos con voces atípicas, acentos no representados en el entrenamiento o audio procesado, lo que puede bloquear llamadas legítimas.
- Riesgo de falsos negativos ante técnicas de evasión como adición de ruido adversario o re-síntesis parcial.
- El modelo es un clasificador: no genera texto ni razona, por lo que no debe presentarse como un sistema completo de verificación sin capas adicionales de decisión.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías ni documentación de validación en producción; conviene realizar una evaluación propia antes de desplegarlo en entornos críticos.
- El modelo base motheecreator/Deepfake-audio-detection no tiene condiciones de licencia documentadas en la información disponible, lo que conviene verificar antes de un uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Aryan1245678/decodeX-audio-detection-V2
- Modelo base: https://huggingface.co/motheecreator/Deepfake-audio-detection
- Wav2Vec2 base (referencia de arquitectura): https://huggingface.co/facebook/wav2vec2-base
