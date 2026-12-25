# Audio8/Audio8-TTS-Preview-0.1b

## Resumen

Audio8 TTS Preview 0.1B es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot desarrollado por Audio8 (Edge0). Su característica diferencial es el tamaño: el modelo generativo principal ronda los 170 millones de parámetros, a los que se suma un decodificador de códec neuronal de unos 120 millones, lo que sitúa el stack completo muy por debajo de los sistemas TTS multilingües habituales (que van de 0,8B a 8,5B de parámetros). El objetivo declarado es hacer viable la clonación de voz zero-shot con una huella de cómputo reducida.

La arquitectura es Audio8 Falcon H1, con dos ramas autorregresivas (una lenta que predice tokens semánticos y una rápida que predice los codebooks del códec condicionada por el estado oculto de la rama lenta). Soporta chino e inglés como idiomas principales, con evaluación experimental en alemán, español, francés, italiano, japonés y coreano. El repositorio incluye el checkpoint completo, el códec de audio (44,1 kHz), el tokenizador, el procesador y código remoto de Hugging Face.

Su relevancia actual radica en que ofrece clonación de voz zero-shot con un contexto de hasta 2.048 posiciones empaquetadas de texto y audio, y con una variante ONNX INT8 que funciona en CPU con aproximadamente 0,4 GiB de memoria tras la carga, sin dependencias de PyTorch ni Transformers en tiempo de ejecución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio8 Falcon H1 (doble rama autorregresiva: Slow AR semántica + Fast AR de codebooks) |
| Parametros totales | ~170M (modelo principal) + ~120M (decodificador de códec) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | ONNX INT8 (ramas AR) + FP16 (códec); bfloat16/float32 en PyTorch |
| Idiomas soportados | zh, en (principales); de, es, fr, it, ja, ko (evaluación experimental) |
| Licencia | audio8-community-license-v1.0 |
| Formato de pesos | safetensors (Transformers) y ONNX INT8 (variante separada) |

Detalles adicionales de configuración:

| Componente | Configuracion |
|---|---|
| Slow AR | 24 capas, ancho 512, 8 cabezas de atención, 2 cabezas KV |
| Fast AR | 4 capas, ancho 512, 8 cabezas de atención, 2 cabezas KV |
| Tokens acústicos | 10 codebooks, 4.096 entradas por codebook |
| Codec | 44,1 kHz, 2.048 muestras por frame (~21,5 frames/s) |
| Decodificador de codec | ~120M parámetros, incluido en `codec.pth` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Audio8 Falcon H1, un esquema autorregresivo de dos ramas. La rama lenta (Slow AR), de 24 capas y ancho 512 con 8 cabezas de atención y 2 cabezas KV, predice tokens semánticos; la rama rápida (Fast AR), de 4 capas con la misma anchura y configuración de atención, predice los codebooks del códec acústico condicionada por el estado oculto de la rama lenta. El códec neuronal opera a 44,1 kHz con 2.048 muestras por frame (aproximadamente 21,5 frames por segundo) y 10 codebooks de 4.096 entradas cada uno.

El repositorio contiene el checkpoint mixto v4 completo, el códec neuronal, el tokenizador, el procesador y el código remoto de Hugging Face. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detallan innovaciones de decodificación especulativa ni mecanismos de atención lineal.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) con salida de audio a 44,1 kHz.
- Clonación de voz zero-shot: a partir de un audio de referencia y su transcripción, reproduce la voz del hablante sin ajuste fino.
- Multilingüe: chino e inglés como idiomas principales; alemán, español, francés, italiano, japonés y coreano en evaluación experimental.
- Control de generación mediante parámetros de muestreo (temperatura, top-p, top-k, max_new_tokens).
- Despliegue en CPU mediante la variante ONNX INT8, con CLI, servicio web, servicio HTTP, streaming PCM y registro de voces.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso ni agentes; el modelo es específicamente de síntesis de voz.

## Casos de uso

- Clonación de voz para audiolibros y locución: el modelo permite generar narraciones con la voz de un hablante concreto a partir de una muestra de referencia y su transcripción, sin entrenamiento adicional, gracias a la clonación zero-shot.
- Atención al cliente con voz sintética personalizada: se puede registrar una voz corporativa y generar respuestas habladas en tiempo real mediante el servicio HTTP y el streaming PCM de la variante ONNX.
- Doblaje y localización de contenido: con soporte para ocho idiomas (dos principales y seis experimentales), permite generar pistas de voz en distintos idiomas manteniendo una voz de referencia.
- Asistentes de voz embebidos en dispositivos de bajos recursos: la variante ONNX INT8 funciona en CPU con unos 0,4 GiB de memoria tras la carga, sin CUDA ni dependencias de PyTorch/Transformers, lo que la hace adecuada para hardware limitado.
- Accesibilidad y lectura de texto: generación de audio para personas con discapacidad visual o para convertir documentos en audio, con la ventaja de un modelo de 170M parámetros que reduce los requisitos de infraestructura.
- Prototipado rápido de productos de voz: el tamaño reducido del checkpoint (repo de 1,7 GB) y la carga vía `trust_remote_code` permiten iterar rápidamente en entornos de desarrollo con GPU consumer.
- Generación de contenido educativo o de marketing multilingüe: producción de locuciones en varios idiomas con una voz consistente para vídeos, cursos o anuncios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye únicamente una comparativa de escala de parámetros del modelo principal frente a otros sistemas TTS:

| Modelo | Escala reportada del modelo principal |
|---|---:|
| Audio8 TTS Preview 0.1B | ~0,17B |
| Audio8 TTS Preview 0.6B | ~0,6B |
| IndexTTS2.5 | ~0,8B |
| CosyVoice3 | ~1,5B |
| VoxCPM2 | ~2,3B |
| Fish S2 Pro | ~4,6B |
| Higgs Audio v2 | ~4,7B |
| MOSS-TTS | ~8,5B |

El autor advierte que estas cifras son escalas de referencia aproximadas recogidas de los informes de cada modelo y no una auditoría estricta de recuento de parámetros, y que el checkpoint de 0,1B no pretende igualar la calidad en todos los idiomas o benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo principal (~170M parámetros) más el decodificador de códec (~120M) suman unos 290M parámetros; en bfloat16 el peso ronda los 0,6 GB, por lo que la inferencia en GPU requiere aproximadamente 1-2 GB de VRAM según el tamaño de la salida generada.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2 GB de VRAM es suficiente; el autor recomienda una GPU con CUDA y Python 3.11 o superior. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por el tamaño reducido del checkpoint es viable en GPUs consumer de gama media y baja.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (PyTorch >= 2.5.0, torchaudio >= 2.5.0, transformers >= 4.57.0 y < 5); variante ONNX INT8 con ONNX Runtime (`CPUExecutionProvider`) para CPU, con CLI, servicio web, servicio HTTP y streaming PCM. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La variante ONNX INT8 reporta aproximadamente 0,4 GiB de memoria tras la carga en Linux x86_64, pero no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros (modelo principal) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audio8 TTS Preview 0.1B | ~0,17B (+ ~0,12B códec) | 2.048 posiciones | audio8-community-license-v1.0 | Hugging Face (Transformers + ONNX INT8) |
| Audio8 TTS Preview 0.6B | ~0,6B | no disponible | no disponible | no disponible |
| IndexTTS2.5 | ~0,8B | no disponible | no disponible | no disponible |
| CosyVoice3 | ~1,5B | no disponible | no disponible | no disponible |
| VoxCPM2 | ~2,3B | no disponible | no disponible | no disponible |
| Fish S2 Pro | ~4,6B | no disponible | no disponible | no disponible |
| Higgs Audio v2 | ~4,7B | no disponible | no disponible | no disponible |
| MOSS-TTS | ~8,5B | no disponible | no disponible | no disponible |

La comparativa se limita a la escala de parámetros reportada en la model card; no hay datos disponibles de contexto, licencia ni benchmarks comparativos para los modelos alternativos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al ser un modelo TTS con clonación de voz, puede reproducir sesgos presentes en las voces de referencia y en los datos de entrenamiento.
- Riesgo de alucinación: no se documenta; en TTS el riesgo se traduce en artefactos o pronunciaciones incorrectas, especialmente en los idiomas de evaluación experimental (de, es, fr, it, ja, ko).
- Limitaciones de contexto o idioma: el contexto máximo es de 2.048 posiciones empaquetadas de texto y audio, lo que limita la duración de las síntesis y de las referencias de voz. Solo chino e inglés son idiomas principales; los otros seis están en evaluación experimental.
- Restricciones de licencia: la licencia es audio8-community-license-v1.0 (etiquetada como "other" en el Hub), por lo que las condiciones de uso comercial deben consultarse en el enlace de la licencia del repositorio.
- Caveats para producción: la clonación de voz zero-shot exige que la transcripción de referencia coincida con el contenido hablado del audio de referencia. El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio. La variante ONNX INT8 reporta 0,4 GiB de memoria tras la carga en la configuración Linux x86_64 probada, pero no se publican cifras de latencia ni throughput. Es un checkpoint "Preview" (v0.1b), lo que sugiere que puede haber cambios en versiones posteriores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b
- Variante ONNX INT8: https://huggingface.co/Audio8/audio8-TTS-0.1B-ONNX-INT8
- Licencia: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b/blob/main/LICENSE
- Repositorio GitHub: https://github.com/Audio8-AI/Audio8_TTS
- Guía de CPU ONNX Runtime: https://github.com/Audio8-AI/Audio8_TTS/tree/master/onnx_runtime
- Demo de muestras de audio 0.1B: https://edge0-ai.github.io/Audio8_TTS/0.1B/
- Web de Edge0: https://edge0.ai/
