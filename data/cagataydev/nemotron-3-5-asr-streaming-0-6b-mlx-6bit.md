# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B en MLX 6 bits es una cuantizacion del modelo de reconocimiento automatico del habla (ASR) de NVIDIA, adaptada por cagataydev para ejecutarse sobre el framework MLX de Apple. Convierte voz en texto en tiempo real (streaming), detecta el idioma de forma automatica y anade puntuacion, todo con un peso de repositorio de 0,6 GB y un tamano de fichero de 617 MB. Es relevante porque permite llevar ASR multilingue de calidad a dispositivos Apple, incluidos iPhone y Mac, sin depender de la nube.

El modelo base es `nvidia/nemotron-3.5-asr-streaming-0.6b`, de aproximadamente 0,6 mil millones de parametros (segun el nombre; el recuento exacto no esta verificado en la informacion disponible). Esta version concreta es una cuantizacion a 6 bits con grupo de 64 sobre 223 capas lineales y de embedding, manteniendo convoluciones y normalizaciones en bf16. El resultado es un artefacto optimizado para inferencia local en hardware Apple.

La ficha cubre las especificaciones, la arquitectura, las capacidades, los casos de uso practicos y las limitaciones de esta variante cuantizada. Conviene tener en cuenta que la model card del autor indica explicitamente que la precision de esta version aun no se ha medido, por lo que los datos de rendimiento del modelo original deben tratarse como referencia del modelo base, no de esta cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron ASR (modelo de reconocimiento del habla, arquitectura exacta no disponible) |
| Parametros totales | 0,6 mil millones (segun nombre; recuento sin verificar) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits, group size 64 (223 capas lineales y de embedding); convoluciones y normalizaciones en bf16 |
| Idiomas soportados | en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl (35 idiomas) |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza ASR y su modo streaming. Se sabe que procesa audio muestreado a 16 kHz mono y que genera texto de forma incremental, con deteccion automatica de idioma y anadido de puntuacion. El modelo base es de NVIDIA y esta disenado especificamente para transcripcion en tiempo real.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento realizada por cagataydev a partir de la conversion bf16 de `mlx-community/nemotron-3.5-asr-streaming-0.6b`. El proceso aplica cuantizacion de 6 bits con grupo de 64 a 223 capas lineales y de embedding, dejando convoluciones y normalizaciones en bf16 para preservar estabilidad numerica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla en modo streaming: procesa audio a medida que llega, sin necesidad de esperar a que termine la locucion.
- Deteccion automatica del idioma de la entrada, con posibilidad de forzar un idioma concreto (por ejemplo, `tr-TR`).
- Puntuacion automatica del texto transcrito.
- Soporte multilingue amplio: 35 idiomas, incluidos espanol, ingles, aleman, frances, italiano, arabe, japones, coreano, portugues, ruso, hindi, chino, vietnamita, hebreo, neerlandes, checo, danes, polaco, noruego, sueco, tailandes, turco, bulgaro, griego, estonio, finlandes, croata, hungaro, lituano, letone, rumano, eslovaco, ucraniano, maltes y esloveno.
- Ejecucion local en dispositivos Apple mediante MLX, tanto desde Python (mlx-audio) como desde Swift (mlx-audio-swift).
- Soporte de sesiones de streaming con API dedicada (`makeStreamSession`, `step`, `finish`).
- No se mencionan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion en directo en apps de iPhone: el modelo se ejecuta sobre la GPU del dispositivo via MLX y permite dictado o subtitulado en tiempo real sin enviar audio a la nube, lo que reduce latencia y mejora la privacidad.
- Notas de reunion en Mac: una aplicacion de escritorio puede consumir el flujo de audio del microfono y generar transcripciones puntuadas con deteccion automatica de idioma, util en entornos multilingues.
- Subtitulado de video en local: al procesar audio a 16 kHz en streaming, se puede generar subtitulado incremental para grabaciones o retransmisiones sin infraestructura de servidor.
- Asistentes de voz offline: integrado en una app Swift, el modelo transcribe la orden del usuario y alimenta un pipeline de comandos o busqueda local, funcionando sin conexion.
- Accesibilidad: transcripcion en vivo para personas con dificultades auditivas en dispositivos Apple, con la ventaja de que el procesamiento no sale del dispositivo.
- Prototipado rapido de pipelines ASR: con `mlx-audio` en Python se puede evaluar el modelo en un Mac antes de decidir si se despliega la version original de NVIDIA en servidor.
- Investigacion en ASR multilingue: la disponibilidad de variantes de 4, 5, 6 y 8 bits permite estudiar el compromiso entre tamano y calidad en hardware de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para esta version cuantizada. La model card del autor indica explicitamente que la precision de estos ficheros aun no se ha medido y que los resultados de NVIDIA para el modelo original estan en su propia model card. No se reproducen cifras del modelo base porque no se han proporcionado en la informacion disponible.

## Requisitos de hardware

- VRAM/unificacion de memoria estimada: el fichero pesa 617 MB, por lo que la inferencia requiere aproximadamente esa cantidad mas el overhead del runtime MLX; no se dispone de una cifra oficial de memoria en uso.
- Hardware objetivo: chips Apple Silicon (serie M) y GPU de iPhone mediante MLX. No esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon y en iPhone compatible con MLX.
- Opciones de despliegue: `mlx-audio` (Python) y `mlx-audio-swift` (Swift/iOS). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles. La model card advierte que en iOS MLX usa la GPU y que el sistema no permite trabajo de GPU mientras la app esta en segundo plano, lo que condiciona el diseno de apps de streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR streaming 0.6B MLX 6-bit (esta ficha) | 0,6 B (sin verificar) | no disponible | 35 | OpenMDW-1.1 | safetensors (MLX) |
| Nemotron 3.5 ASR streaming 0.6B MLX 8-bit | 0,6 B (sin verificar) | no disponible | 35 | OpenMDW-1.1 | safetensors (MLX) |
| Nemotron 3.5 ASR streaming 0.6B MLX 4-bit | 0,6 B (sin verificar) | no disponible | 35 | OpenMDW-1.1 | safetensors (MLX) |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original) | 0,6 B (sin verificar) | no disponible | 35 | OpenMDW-1.1 | no disponible |

Las variantes 4, 5, 6 y 8 bits comparten arquitectura y licencia; difieren en tamano (478 MB, 547 MB, 617 MB y 756 MB respectivamente) y, previsiblemente, en precision, aunque esta no se ha medido para ninguna de ellas en la informacion disponible. No se han identificado en la informacion proporcionada otros modelos ASR comparables de terceros.

## Limitaciones y advertencias

- Precision no medida: el autor indica que no ha evaluado la exactitud de estas cuantizaciones; los resultados del modelo original no son extrapolables sin verificar.
- Idiomas que requieren ajuste fino: la model card advierte que algunos idiomas del modelo original necesitan fine-tuning antes de ser utilizables, aunque no especifica cuales.
- Dependencia de hardware Apple: el formato MLX no es portable a GPU NVIDIA ni a CPU generica sin conversion.
- Restriccion en iOS: MLX usa la GPU y el sistema no permite trabajo de GPU en segundo plano, lo que limita el streaming continuo cuando la app no esta en primer plano.
- Riesgo de alucinacion: como todo modelo ASR, puede generar texto plausible en segmentos de audio ruidoso o silencioso; no se dispone de datos especificos de tasas de error.
- Sesgos: no se documentan en la informacion disponible; el rendimiento puede variar segun acento, dialecto y calidad del audio.
- Licencia: OpenMDW-1.1 es una licencia con terminos propios; conviene revisar el texto completo en el enlace oficial antes de un uso comercial.
- Contexto: no se especifica la longitud maxima de audio procesable en una sesion de streaming.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Conversion bf16 de referencia: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b
- Variante 8 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Variante 5 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Variante 4 bits: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- mlx-audio (Python): https://github.com/Blaizzy/mlx-audio
- mlx-audio-swift (Swift): https://github.com/Blaizzy/mlx-audio-swift
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
