# goodmai/Nemotron-3.5-Transcribe-30B-A4B-MLX

## Resumen

Nemotron-3.5-Transcribe-30B-A4B-MLX es una adaptación a Apple Silicon (formato MLX) del modelo de reconocimiento automático del habla NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, desarrollado originalmente por NVIDIA. La conversión y cuantización la firma el usuario goodmai, que la publica como experimento de investigación orientado a ejecutar un modelo ASR de gran tamano en hardware de Apple. El modelo base emplea una arquitectura híbrida con componentes SSM (state space model) y una configuración de mezcla de expertos, con 32.311.569.792 parámetros totales y aproximadamente 4B parámetros activos por token, según indica el sufijo A4B del nombre.

El problema que resuelve es la transcripción de voz a texto de alta calidad en un entorno local sin GPU dedicada, aprovechando el motor MLX de Apple. El autor reporta una velocidad de decodificación de 154 tokens por segundo en un MacBook con chip M5 Pro y un WER de 1,17 % en LibriSpeech test-clean y 2,80 % en test-other, con un RTFx de 23,6 sobre 40 clips de test-clean. La relevancia actual reside en que demuestra que un modelo ASR de escala 30B puede caber en memoria unificada de un portátil Apple Silicon mediante cuantización agresiva.

El autor advierte explícitamente de que se trata de un experimento de investigación y que probablemente sea preferible usar un modelo más pequeno para producción. La cuantización aplicada combina 3 bits en los expertos, 4 bits en el LLM y 8 bits en los encoders, lo que reduce el uso de memoria a unos 17 GB con una penalización de aproximadamente 0,1 puntos de WER en los conjuntos evaluados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM con mezcla de expertos (MoE), según nomenclatura A4B del modelo base; kernel Metal Fused SSM personalizado para MLX |
| Parametros totales | 32.311.569.792 |
| Parametros activos | aproximadamente 4B (deducido del sufijo A4B; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (etiqueta del repo); mezcla interna de 3-bit en expertos, 4-bit en LLM y 8-bit en encoders |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiqueta `license: other` en el repo) |
| Formato de pesos | safetensors en formato MLX (librería mlx), cuantizados |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla de NVIDIA que combina capas de espacio de estados (SSM) con una estructura de mezcla de expertos, tal como refleja el sufijo A4B y el uso de un kernel Fused SSM en la implementación MLX. La adaptación de goodmai no reentrena el modelo: convierte los pesos al formato MLX y aplica una cuantización mixta por componentes (3 bits para los expertos, 4 bits para el LLM y 8 bits para los encoders), seleccionada por el autor como el mejor compromiso entre WER y tamano. El resultado ocupa unos 17 GB de memoria.

La innovación técnica destacable es el kernel Metal Fused SSM desarrollado por el autor para acelerar la inferencia en Apple Silicon, que permite alcanzar 154 tokens por segundo en un MacBook con M5 Pro. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original, por lo que esos datos deben considerarse no disponibles en esta ficha.

## Capacidades

- Transcripción de voz a texto (ASR) en formato automático, con pipeline `automatic-speech-recognition`.
- Ejecución local en Apple Silicon mediante la librería MLX, sin dependencia de CUDA.
- Decodificación acelerada con kernel Metal Fused SSM personalizado.
- Integración con la herramienta Basalt (app macOS y CLI) del mismo autor para servir el modelo vía REST.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible; el modelo está orientado a ASR.
- Modo thinking, visión o audio adicional: no disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en local: el modelo puede procesar audio en un MacBook con Apple Silicon sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado de vídeo y podcasts: con un RTFx de 23,6 en test-clean, permite transcribir material de forma más rápida que tiempo real en hardware de consumo Apple.
- Investigación en ASR: sirve como banco de pruebas para estudiar el impacto de la cuantización mixta (3/4/8 bits) en la calidad de transcripción.
- Evaluación de kernels Metal para SSM: útil para desarrolladores que quieran medir el rendimiento de implementaciones Fused SSM en MLX.
- Prototipado de asistentes de voz locales: se puede servir mediante Basalt con una API REST y combinarlo con un LLM para pipelines de voz a respuesta.
- Archivado y búsqueda de audio histórico: la transcripción local permite indexar grandes volúmenes de grabaciones sin costes de API, siempre que el hardware disponible soporte los ~17 GB de memoria.
- Docencia y demostraciones: adecuado para mostrar en un portátil Apple cómo se ejecuta un modelo ASR de 30B cuantizado sin GPU dedicada.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos en un MacBook con chip M5 Pro:

| Metrica | Valor |
|---|---|
| LibriSpeech test-clean WER | 1,17 % |
| LibriSpeech test-other WER | 2,80 % |
| Velocidad de decodificación | 154 tok/s |
| RTFx (40 clips de test-clean) | 23,6 |
| Penalización de WER por cuantización | ~0,1 puntos |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar más allá de los anteriores.

## Requisitos de hardware

- VRAM/memoria unificada estimada: unos 17 GB según el autor, gracias a la cuantización mixta 3/4/8 bits.
- Hardware objetivo: Apple Silicon (probado en M5 Pro). No se mencionan GPUs NVIDIA ni AMD para esta conversión MLX.
- Cabe en MacBook con memoria unificada de 24 GB o superior; con 16 GB no hay margen suficiente para los ~17 GB de pesos más overhead.
- Opciones de despliegue: librería MLX (`pip install -r requirements.txt` y `python transcribe.py audio.wav`) y Basalt v0.11.0 (app macOS y CLI con servidor REST).
- Latencia y throughput: 154 tok/s y RTFx de 23,6 en M5 Pro según el autor; no hay datos para otros chips.
- No se proporcionan datos de despliegue en vLLM, llama.cpp, Ollama o TGI para esta variante MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/Nemotron-3.5-Transcribe-30B-A4B-MLX | 32,3B (≈4B activos) | no disponible | ASR híbrido SSM/MoE en MLX | openmdw-1.1 | Hugging Face, 157 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 32,3B (≈4B activos) | no disponible | ASR híbrido SSM/MoE original | no disponible | Hugging Face (modelo base) |
| divergentlabs/Nemotron-3.5-Transcribe-30B-A4B-MLX | 32,3B (≈4B activos) | no disponible | Conversión MLX previa | no disponible | Hugging Face (fuente upstream citada) |

No se dispone de datos de benchmarks comparativos entre estas variantes ni con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que es un experimento de investigación y que probablemente sea mejor usar un modelo más pequeno en producción.
- La cuantización mixta introduce una penalización de aproximadamente 0,1 puntos de WER en los conjuntos evaluados por el autor; no se detalla el impacto en dominios distintos de LibriSpeech.
- Solo se han publicado resultados en LibriSpeech; el rendimiento en audio con ruido, acentos o dominios especializados (médico, legal, técnico) no está documentado.
- Idiomas soportados no disponibles: no se puede asumir multilingüismo sin verificación.
- Licencia openmdw-1.1: es necesario revisar sus términos antes de uso comercial, ya que la etiqueta del repo es `license: other`.
- Dependencia de hardware Apple Silicon y de la librería MLX; no es portable a CUDA sin reconversión.
- Riesgo de alucinación en transcripciones: como todo modelo generativo de ASR, puede inventar texto en pasajes con silencio, ruido o solapamiento de hablantes.
- Sesgos demográficos y lingüísticos no documentados en la información disponible.
- El repo tiene 157 descargas y 0 likes en el momento de la consulta, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/goodmai/Nemotron-3.5-Transcribe-30B-A4B-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Fuente upstream MLX citada: https://huggingface.co/divergentlabs/Nemotron-3.5-Transcribe-30B-A4B-MLX
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Basalt (repositorio): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt (sitio web): https://bas-alt.vercel.app
- Demo de ejecución: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2FNemotron-3.5-Transcribe-30B-A4B-MLX&role=asr
