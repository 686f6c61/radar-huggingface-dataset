# Edge0/Audio8-TTS-Preview-0.1b

## Resumen

Audio8 TTS Preview 0.1B es un modelo de síntesis de voz (text-to-speech) con clonación de voz zero-shot desarrollado por Edge0. Su característica definitoria es el tamaño reducido: el modelo generativo principal tiene aproximadamente 170 millones de parámetros (169.779.904 según los metadatos del Hub), a los que se suma un decodificador de códec neuronal de unos 120 millones de parámetros empaquetado en `codec.pth`. El repositorio completo ocupa 1,7 GB.

El modelo emplea la arquitectura Audio8 Falcon H1, con dos ramas autorregresivas (una lenta que predice tokens semánticos y una rápida que predice los codebooks del códec condicionada por el estado oculto de la rama lenta), y un códec de audio a 44,1 kHz. Soporta chino e inglés como idiomas principales y alemán, español, francés, italiano, japonés y coreano en evaluación multilingüe experimental.

Su relevancia radica en que hace viable la clonación de voz zero-shot con una huella de modelo muy inferior a la de alternativas como CosyVoice3 (~1,5B), Fish S2 Pro (~4,6B) o MOSS-TTS (~8,5B), y con una variante ONNX INT8 que funciona en CPU con unos 0,4 GiB de memoria tras la carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio8 Falcon H1 con ramas autorregresivas lenta y rápida (slow AR / fast AR) |
| Parametros totales | ~170M en el modelo principal (169.779.904 según metadatos del Hub), excluyendo el decodificador del códec |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 posiciones empaquetadas de texto/audio |
| Tipos de cuantizacion | ONNX INT8 (ramas slow y fast AR en INT8 por token, códec en FP16); bfloat16 y float32 en PyTorch |
| Idiomas soportados | Chino y inglés (principales); alemán, español, francés, italiano, japonés y coreano (evaluación experimental) |
| Licencia | audio8-community-license-v1.0 (etiqueta `license: other`) |
| Formato de pesos | safetensors (modelo principal) y `codec.pth` (decodificador del códec); variante ONNX INT8 en repositorio separado |

Detalles adicionales de configuración:

| Componente | Configuracion |
|---|---|
| Rama slow AR | 24 capas, anchura 512, 8 cabezas de atención, 2 cabezas KV |
| Rama fast AR | 4 capas, anchura 512, 8 cabezas de atención, 2 cabezas KV |
| Tokens acústicos | 10 codebooks, 4.096 entradas por codebook |
| Códec | 44,1 kHz, 2.048 muestras por frame (~21,5 frames/s) |
| Decodificador del códec | ~120M parámetros, incluido en `codec.pth` |
| Tamaño del repositorio | 1,7 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Audio8 Falcon H1, un esquema autorregresivo de dos ramas. La rama lenta (24 capas, anchura 512, 8 cabezas de atención con 2 cabezas KV) predice tokens semánticos; la rama rápida (4 capas, anchura 512, 8 cabezas de atención con 2 cabezas KV) predice los codebooks acústicos condicionada por el estado oculto de la rama lenta. La representación acústica usa 10 codebooks de 4.096 entradas cada uno, y el códec opera a 44,1 kHz con 2.048 muestras por frame (aproximadamente 21,5 frames por segundo). El decodificador del códec es un componente separado de unos 120M de parámetros incluido en el repositorio, por lo que no se necesita ningún checkpoint de códec adicional.

El repositorio contiene el checkpoint mixto v4 completo, junto con el códec neuronal de audio, el tokenizador, el procesador y código remoto de Hugging Face (requiere `trust_remote_code=True`). La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de voz a partir de texto (text-to-speech) con salida de audio a 44,1 kHz.
- Clonación de voz zero-shot: a partir de un audio de referencia y su transcripción se sintetiza voz en el timbre del hablante de referencia.
- Multilingüe: chino e inglés como idiomas principales; alemán, español, francés, italiano, japonés y coreano en evaluación experimental.
- Control de muestreo en la generación (temperatura, top-p, top-k, número máximo de tokens nuevos).
- Empaquetado de texto y audio en una ventana de hasta 2.048 posiciones, lo que permite referencias de audio y texto en la misma secuencia.
- Despliegue en CPU mediante la variante ONNX INT8, con CLI, servicio web, servicio HTTP, PCM en streaming y registro de voces.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la referencia para clonación.

## Casos de uso

- Clonación de voz para audiolibros y narración: se registra una voz de referencia con su transcripción y se sintetiza texto largo en esa voz; el modelo es adecuado por su tamaño reducido (170M) y su códec a 44,1 kHz, que permite generar audio de calidad musical sin un clúster de GPU.
- Asistentes de voz en aplicaciones móviles o embebidas: la variante ONNX INT8 ocupa unos 0,4 GiB tras la carga y funciona con ONNX Runtime `CPUExecutionProvider` sin CUDA, lo que la hace apta para dispositivos de bajos recursos.
- Doblaje y localización de contenido: con soporte de chino, inglés y cinco idiomas europeos y asiáticos adicionales en evaluación experimental, se puede generar voz en varios idiomas manteniendo un timbre de referencia.
- Atención al cliente con voz personalizada: el modelo puede sintetizar respuestas habladas con una voz corporativa registrada previamente, integrándose en un servicio HTTP con PCM en streaming para baja latencia percibida.
- Prototipado de interfaces conversacionales y agentes de voz: al ser un modelo de 0,17B, se puede ejecutar junto a otros componentes en la misma GPU consumer para pruebas de integración de pipelines de voz.
- Accesibilidad y lectura de contenidos: conversión de texto a voz en aplicaciones de lectura para personas con discapacidad visual, con la opción de clonar la voz del propio usuario a partir de una muestra de referencia.
- Generación de voces para videojuegos y contenido multimedia: registro de varias voces de personaje y síntesis bajo demanda, con control de temperatura y top-p para ajustar la expresividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente incluye una comparación de escala de parámetros del modelo principal:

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

El autor advierte que estas cifras son escalas aproximadas recogidas de los informes de cada modelo y no una auditoría estricta de recuento de parámetros, y que el checkpoint 0.1B no pretende igualar la calidad en todos los idiomas o benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia en PyTorch: el modelo principal tiene ~170M parámetros; en bfloat16 ocupa aproximadamente 0,34 GB de pesos, a los que se suma el decodificador del códec (~120M parámetros, ~0,24 GB en bfloat16). El repositorio completo pesa 1,7 GB, por lo que la huella en memoria con activaciones y buffers de audio es del orden de 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 2-4 GB de VRAM; el autor recomienda Python 3.11 o superior y una GPU compatible con CUDA. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU consumer: sí, por su tamaño reducido es apto para GPUs consumer con pocos GB de VRAM (no se detallan modelos concretos).
- Opciones de despliegue: PyTorch con `transformers>=4.57.0,<5` y `trust_remote_code=True`; ONNX Runtime en CPU con la variante INT8 (`Audio8/audio8-TTS-0.1B-ONNX-INT8`), que incluye CLI, servicio web, servicio HTTP, PCM en streaming y registro de voces. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Memoria en CPU: aproximadamente 0,4 GiB tras la carga en la configuración Linux x86_64 probada, sin necesidad de CUDA ni de PyTorch/Transformers tras la descarga del modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros principales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Audio8 TTS Preview 0.1B | ~0,17B (+ ~120M códec) | 2.048 posiciones | audio8-community-license-v1.0 | Hugging Face, variante ONNX INT8 |
| Audio8 TTS Preview 0.6B | ~0,6B | no disponible | no disponible | Hugging Face (mencionado en la model card) |
| IndexTTS2.5 | ~0,8B | no disponible | no disponible | no disponible |
| CosyVoice3 | ~1,5B | no disponible | no disponible | no disponible |
| Fish S2 Pro | ~4,6B | no disponible | no disponible | no disponible |
| MOSS-TTS | ~8,5B | no disponible | no disponible | no disponible |

Los datos de rendimiento comparativo entre estos modelos no están disponibles en la información proporcionada; la única comparación publicada es la escala de parámetros del modelo principal.

## Limitaciones y advertencias

- El modelo está etiquetado como "Preview" y en versión 0.1B; no se garantiza paridad de calidad con modelos de mayor tamaño en todos los idiomas o benchmarks, según advierte el propio autor.
- Chino e inglés son los idiomas principales; alemán, español, francés, italiano, japonés y coreano están en evaluación multilingüe experimental, por lo que su calidad puede ser inferior.
- La clonación de voz zero-shot exige que la transcripción de referencia coincida con el contenido hablado del audio de referencia; una transcripción incorrecta degrada el resultado.
- Riesgo de uso indebido de la clonación de voz (suplantación, deepfakes); la licencia comunitaria debe revisarse antes de cualquier uso comercial.
- La licencia es `audio8-community-license-v1.0` (etiqueta `license: other`), con restricciones que no se detallan en la información disponible; es obligatorio consultar el texto completo de la licencia antes de desplegar en producción.
- El modelo requiere `trust_remote_code=True`, lo que implica ejecutar código remoto del repositorio; conviene auditar dicho código antes de usarlo en entornos de producción.
- No se dispone de datos sobre sesgos, tasas de alucinación (en TTS, artefactos o pronunciación incorrecta) ni límites de longitud de texto más allá de la ventana de 2.048 posiciones empaquetadas.
- La variante ONNX INT8 cuantiza las ramas autorregresivas a INT8 y mantiene el códec en FP16, lo que puede introducir diferencias de calidad frente a la inferencia en bfloat16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Edge0/Audio8-TTS-Preview-0.1b
- Variante ONNX INT8: https://huggingface.co/Audio8/audio8-TTS-0.1B-ONNX-INT8
- Licencia: https://huggingface.co/Audio8/Audio8-TTS-Preview-0.1b/blob/main/LICENSE
- Web de Edge0: https://edge0.ai/
- Repositorio GitHub: https://github.com/Audio8-AI/Audio8_TTS
- Guía de CPU ONNX Runtime: https://github.com/Audio8-AI/Audio8_TTS/tree/master/onnx_runtime
- Demo de muestras de audio (0.1B): https://edge0-ai.github.io/Audio8_TTS/0.1B/
