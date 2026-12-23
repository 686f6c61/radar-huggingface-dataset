# goodmai/Nemotron-3.5-Transcribe-30B-A4B-MLX

## Resumen

Nemotron-3.5-Transcribe-30B-A4B-MLX es una conversión a MLX del modelo de reconocimiento automático de voz (ASR) NVIDIA-Nemotron-3.5-Transcribe-30B-A4B, publicada por el usuario goodmai para su ejecución en Apple Silicon. El modelo original lo desarrolla NVIDIA y emplea una arquitectura híbrida con componentes SSM (state space model) y atención, con un total de 30B parámetros nominales y 4B activos, lo que lo sitúa en la categoría de modelos dispersos (MoE) orientados a transcripción de audio.

La relevancia de esta variante radica en que el autor ha implementado un kernel Metal fusionado para SSM que permite alcanzar 154 tokens por segundo en un portátil Mac, y ha aplicado una cuantización mixta (expertos en 3 bits, LLM en 4 bits, codificadores en 8 bits) para reducir el uso de memoria a unos 17 GB con una penalización de aproximadamente 0,1 puntos en WER. El propio autor advierte de que se trata de un experimento de investigación y que probablemente sea mejor opción usar un modelo más pequeño para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + atención (Nemotron Transcribe), con capa de expertos MoE en el LLM |
| Parametros totales | 30B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | 4B (según nombre del modelo; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: 3 bits en expertos, 4 bits en LLM, 8 bits en codificadores |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base NVIDIA-Nemotron-3.5-Transcribe-30B-A4B es un modelo de transcripción de voz con arquitectura híbrida que combina capas SSM (state space model) con atención, y una estructura MoE en su componente LLM con 30B parámetros totales y 4B activos. La variante MLX mantiene esta arquitectura pero sustituye las operaciones de SSM por un kernel Metal fusionado específico para GPU de Apple Silicon.

No se dispone de información sobre los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) en la información proporcionada. La cuantización aplicada por el autor es mixta y busca el mejor equilibrio entre WER y tamaño: expertos en 3 bits, LLM en 4 bits y codificadores en 8 bits, con una penalización aproximada de 0,1 puntos en WER según sus propios conjuntos de evaluación.

## Capacidades

- Reconocimiento automático de voz (speech-to-text) sobre audio en formato WAV.
- Transcripción con cuantización mixta que reduce el uso de memoria a unos 17 GB.
- Ejecución nativa en Apple Silicon mediante MLX y un kernel Metal fusionado para SSM.
- Integración con el runtime Basalt (macOS, Swift) que expone APIs compatibles con OpenAI, Anthropic y MCP.
- No se han documentado capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes en la información disponible.

## Casos de uso

- Transcripción local en portátiles Mac: el modelo permite transcribir audio sin conexión en Apple Silicon con un consumo de memoria de unos 17 GB, adecuado para entornos donde no se puede enviar audio a la nube.
- Evaluación de kernels Metal para SSM: el kernel fusionado publicado por el autor sirve como referencia para desarrolladores que quieran acelerar modelos híbridos SSM en GPU de Apple.
- Experimentación con cuantización mixta: la receta 3/4/8 bits documentada (expertos/LLM/codificadores) es un caso práctico para estudiar el compromiso entre WER y tamaño en modelos MoE de ASR.
- Integración en pipelines de audio con la API REST de Basalt: el servidor `basalt serve --rest` expone endpoints compatibles con OpenAI para encadenar transcripción y otros modelos en local.
- Prototipado de asistentes de voz en macOS: combinando el pipeline de audio de Basalt con un LLM local se pueden construir flujos de dictado o resumen de reuniones sin salir del equipo.
- Investigación académica sobre ASR en Apple Silicon: el modelo y sus scripts (`transcribe.py`) permiten reproducir las métricas publicadas (WER en LibriSpeech test-clean/test-other) en hardware de consumo.

## Benchmarks y rendimiento

| Metrica | Valor | Hardware |
|---|---|---|
| LibriSpeech test-clean WER | 1,17 % | M5 Pro |
| LibriSpeech test-other WER | 2,80 % | M5 Pro |
| Velocidad de decodificacion | 154 tok/s | M5 Pro |
| RTFx (40 clips test-clean) | 23,6 | M5 Pro |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- Memoria estimada en inferencia: unos 17 GB según el autor (cuantización mixta 3/4/8 bits).
- Hardware objetivo: Apple Silicon (M5 Pro medido por el autor); no se documentan requisitos para GPU NVIDIA.
- No cabe en GPU de consumo con menos de 17 GB de memoria unificada; en Mac requiere equipos con al menos 24 GB de RAM unificada recomendable.
- Despliegue: MLX nativo con el script `transcribe.py`, o mediante el runtime Basalt (`basalt serve --model goodmai/Nemotron-3.5-Transcribe-30B-A4B-MLX --rest`).
- Rendimiento medido: 154 tok/s y RTFx de 23,6 en M5 Pro con 40 clips de test-clean.
- No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El propio autor recomienda usar un modelo más pequeño para producción, pero no identifica alternativas concretas.

## Limitaciones y advertencias

- El autor califica explícitamente el modelo como "un experimento de investigación" y recomienda usar un modelo más pequeño en producción.
- La cuantización mixta introduce una penalización de aproximadamente 0,1 puntos en WER según los datos del autor.
- El recuento de parámetros (30B totales / 4B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia openmdw-1.1 está etiquetada como "other" en Hugging Face; conviene revisar los términos antes de uso comercial.
- No se documentan idiomas soportados ni longitud de contexto.
- El modelo está orientado exclusivamente a ASR; no se han documentado capacidades de generación de texto, razonamiento ni tool calling.
- La ejecución está limitada a Apple Silicon con MLX; no hay soporte documentado para CUDA ni otros backends.
- El repositorio tiene 89 descargas y 0 likes, lo que indica una adopción muy limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/goodmai/Nemotron-3.5-Transcribe-30B-A4B-MLX
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B
- Upstream MLX: https://huggingface.co/divergentlabs/Nemotron-3.5-Transcribe-30B-A4B-MLX
- Licencia: https://openmdw.ai/license/1-1/
- Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Basalt v0.23.0: https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index: https://bas-alt.vercel.app/llms.txt
- Lanzador: https://goodmai-run-with-basalt.static.hf.space/
- ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
