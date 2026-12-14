# cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit

## Resumen

Nemotron 3.5 ASR streaming 0.6B MLX 8-bit es una cuantización del modelo de reconocimiento automático del habla (ASR) desarrollado por NVIDIA, adaptada por el usuario cagataydev para ejecutarse sobre el framework MLX de Apple. El modelo original está pensado para transcripción de voz en tiempo real (streaming), con detección automática del idioma y puntuación, y este derivado lo empaqueta en 8 bits para que funcione de forma eficiente en hardware Apple Silicon, incluidos dispositivos iOS.

La relevancia de esta ficha radica en que permite desplegar un motor ASR multilingüe de aproximadamente 0,6 mil millones de parámetros en un Mac o un iPhone sin depender de servicios en la nube. El repositorio ocupa 0,8 GB y el archivo cuantizado pesa 756 MB, lo que lo hace manejable en memoria unificada de equipos de consumo. La licencia original OpenMDW-1.1 se mantiene en esta versión.

Cabe señalar que se trata de una conversión comunitaria: la precisión de esta cuantización concreta no ha sido medida por el autor, y las cifras de referencia disponibles corresponden al modelo base de NVIDIA. La información técnica sobre arquitectura interna y datos de entrenamiento no está detallada en la model card proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo ASR de tipo nemotron_asr; detalles internos no especificados) |
| Parámetros totales | no disponible (el nombre indica 0.6B; el recuento no está verificado) |
| Parámetros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8 bits (grupo de 64) en capas lineales y de embedding; 6-bit, 5-bit y 4-bit disponibles en otros repositorios del mismo autor |
| Idiomas soportados | 35 idiomas: en, es, de, fr, it, ar, ja, ko, pt, ru, hi, zh, vi, he, nl, cs, da, pl, no, sv, th, tr, bg, el, et, fi, hr, hu, lt, lv, ro, sk, uk, mt, sl |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base más allá de la etiqueta `nemotron_asr` y de indicar que se trata de un sistema de reconocimiento de voz con capacidad de streaming. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o ajuste supervisado. Tampoco se detalla si emplea atención lineal, decodificación especulativa u otras innovaciones.

Sobre el proceso de cuantización sí hay información concreta: las capas lineales y de embedding se cuantizan a 8 bits con tamaño de grupo 64, afectando a 223 capas, mientras que las capas convolucionales y de normalización permanecen en bf16. La fuente de la conversión es la versión bf16 publicada por mlx-community. El autor advierte que algunos de los idiomas listados en el modelo original de NVIDIA requieren ajuste fino (fine-tuning) antes de ser utilizables en la práctica.

## Capacidades

- Transcripción de voz a texto en tiempo real (streaming), procesando audio de 16 kHz mono a medida que llega.
- Detección automática del idioma de entrada, con posibilidad de forzarlo mediante un código como `tr-TR`.
- Añadido automático de puntuación al texto transcrito.
- Soporte multilingüe declarado para 35 idiomas.
- Integración con mlx-audio en Python y con mlx-audio-swift en Swift.
- Ejecución en GPU de Apple Silicon, incluidos dispositivos iOS (con la limitación de que iOS no permite trabajo en GPU en segundo plano).
- No se documentan capacidades de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en local: el modelo puede convertir audio de una reunión en texto con puntuación y detección de idioma, ejecutándose íntegramente en un Mac sin enviar datos a la nube.
- Subtitulado en directo de vídeo o streaming: gracias a su modo streaming y a su tamaño reducido (756 MB), puede alimentarse con fragmentos de audio según llegan y generar subtítulos con baja latencia en hardware Apple.
- Aplicaciones iOS de dictado: mediante mlx-audio-swift, un desarrollador puede integrar dictado multilingüe en una app iPhone, asumiendo la restricción de que la GPU no opera en segundo plano.
- Asistentes de voz para atención al cliente en dispositivos: el modelo transcribe la consulta del usuario y detecta su idioma automáticamente, lo que permite enrutar la conversación a un sistema de respuesta adecuado.
- Archivado y búsqueda de audio: transcripción por lotes de grabaciones históricas en 35 idiomas para indexar y buscar contenido textual, ejecutable en un equipo de sobremesa con memoria unificada.
- Prototipado e investigación en ASR: al ser una cuantización ligera y de código abierto bajo OpenMDW-1.1, sirve para experimentar con pipelines de reconocimiento de voz en entornos Apple sin infraestructura GPU dedicada.
- Accesibilidad: generación de transcripciones en vivo para personas con discapacidad auditiva en dispositivos personales, con soporte de varios idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que la precisión de estos archivos cuantizados aún no se ha medido y que las cifras de referencia del modelo original de NVIDIA figuran en su propia model card.

## Requisitos de hardware

- VRAM/memoria estimada: el archivo cuantizado pesa 756 MB; el repositorio completo ocupa 0,8 GB. La memoria necesaria para inferencia será algo superior al tamaño de los pesos, aunque no se proporciona una cifra exacta.
- Hardware objetivo: Apple Silicon (MLX). El modelo está diseñado para ejecutarse en la GPU de chips Apple, incluidos dispositivos iOS.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y no está pensado para CUDA.
- Cabe en hardware de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; el tamaño reducido lo hace apto para Mac y iPhone.
- Opciones de despliegue: mlx-audio (Python) y mlx-audio-swift (Swift). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR streaming 0.6B MLX 8-bit (este) | 0.6B (no verificado) | no disponible | 35 | OpenMDW-1.1 | safetensors MLX 8-bit |
| Nemotron 3.5 ASR streaming 0.6B MLX 6-bit | 0.6B (no verificado) | no disponible | 35 | OpenMDW-1.1 | safetensors MLX 6-bit (617 MB) |
| Nemotron 3.5 ASR streaming 0.6B MLX 4-bit | 0.6B (no verificado) | no disponible | 35 | OpenMDW-1.1 | safetensors MLX 4-bit (478 MB) |
| nvidia/nemotron-3.5-asr-streaming-0.6b (original) | 0.6B (no verificado) | no disponible | 35 | OpenMDW-1.1 | no disponible |

Las alternativas mostradas son variantes del mismo modelo base con distinta cuantización; no se dispone de información sobre otros modelos ASR comparables en la documentación proporcionada.

## Limitaciones y advertencias

- La precisión de esta cuantización de 8 bits no ha sido medida; el rendimiento puede diferir del modelo original en bf16.
- Algunos de los 35 idiomas declarados requieren ajuste fino antes de ser utilizables, según advierte el propio autor.
- No se documentan sesgos conocidos ni tasas de alucinación para este modelo.
- La licencia OpenMDW-1.1 debe revisarse antes de un uso comercial; se trata de una licencia "other" con términos propios.
- En iOS, MLX no puede ejecutar trabajo en GPU mientras la app está en segundo plano, lo que limita el streaming continuo en ese escenario.
- El formato MLX limita el despliegue a hardware Apple; no es portable a GPUs NVIDIA o AMD sin conversión.
- La información sobre arquitectura, contexto y datos de entrenamiento es escasa, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-8bit
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Variante 6-bit: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-6bit
- Variante 5-bit: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-5bit
- Variante 4-bit: https://huggingface.co/cagataydev/nemotron-3.5-asr-streaming-0.6b-mlx-4bit
- Conversión bf16 de referencia: https://huggingface.co/mlx-community/nemotron-3.5-asr-streaming-0.6b
- mlx-audio (Python): https://github.com/Blaizzy/mlx-audio
- mlx-audio-swift (Swift): https://github.com/Blaizzy/mlx-audio-swift
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
