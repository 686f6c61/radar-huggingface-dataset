# hai15665/qwen3-omni-talker-voice-gguf

## Resumen

Este repositorio no contiene un modelo completo, sino dos componentes GGUF extraídos del modelo multimodal Qwen3-Omni-30B-A3B-Instruct de Alibaba Qwen: el módulo Talker (el "modelo de lenguaje que habla") y el módulo Voice (proyección de texto, cabecera MTP, códec Code2Wav y embeddings especiales de códec). El objetivo es permitir que llama.cpp ejecute la cadena nativa de síntesis de voz de Omni (Thinker → Talker → MTP → Code2Wav) sin Python, sin PyTorch y sin transformers en tiempo de ejecución.

El Talker es un transformer con atención estilo Qwen3 (head_dim explícito de 128, normalización q/k, GQA 16:2, RoPE NEOX con theta 1e6) y FFN estilo Qwen2-MoE (128 expertos enrutados con top-6, `norm_topk_prob` y un experto compartido con puerta sigmoide). No consume tokens de texto directamente: cada fotograma combina la suma de una proyección del estado oculto del Thinker (2048→2048→1024) y el embedding del código códec del fotograma anterior. La síntesis se realiza a 24 kHz mono en ventanas de 72 fotogramas de 80 ms.

Es relevante porque demuestra que la mitad "de habla" de un modelo omni de 30B puede ejecutarse en local sobre una GPU de consumo (16 GB) con cuantización Q8_0, abriendo la puerta a pipelines de TTS integrados en llama.cpp sin dependencias pesadas. El Thinker no está incluido: debe aportarse cualquier GGUF de Qwen3-Omni-30B-A3B-Instruct.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker: transformer con atención Qwen3 (GQA 16:2, q/k norm, RoPE NEOX theta 1e6) y FFN Qwen2-MoE (128 expertos, top-6, experto compartido con puerta sigmoide); Voice: proyección lineal + cabecera MTP + vocoder Code2Wav |
| Parametros totales | 367.036.353 (según safetensors del repo); Talker Q8_0 ~3,14 GB y Voice ~0,76 GB |
| Parametros activos | 6 de 128 expertos enrutados por token en el FFN del Talker (top-6) más experto compartido |
| Longitud de contexto | No disponible (síntesis por ventanas de 72 fotogramas de 80 ms; `--max-frames 600` ≈ 48 s por generación) |
| Tipos de cuantizacion | Talker en Q8_0; vocoder/MTP en F16; el Thinker externo puede ser Q2_K, Q4, Q5, etc. |
| Idiomas soportados | zh, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (arch `qwen3omnitalker` para Talker; mmproj para Voice) |

## Arquitectura y entrenamiento

El Talker es un modelo autorregresivo que genera códigos de códec RVQ en lugar de tokens de texto. En cada fotograma, la entrada es la suma de dos embeddings: el estado oculto del Thinker proyectado a 1024 dimensiones mediante `text_projection` (2048→2048→1024 con activación SiLU) y el embedding del código cb0 del fotograma anterior. La atención sigue el esquema Qwen3 (head_dim 128, q/k normalization, GQA con ratio 16:2, RoPE NEOX con theta 1e6) y el FFN es un MoE estilo Qwen2 con 128 expertos enrutados, top-6 y `norm_topk_prob`, más un experto compartido con puerta sigmoide.

El módulo Voice empaqueta tres piezas: la matriz de proyección del estado del Thinker al espacio del Talker, la cabecera MTP que expande cada código cb0 en 16 códigos RVQ por fotograma, y el vocoder Code2Wav que convierte ventanas de 72 fotogramas en audio de 24 kHz mono. El códec utiliza una tabla plana `[n_embd, 16*2048]` con reducción por media en las 16 filas, distinta del esquema RVQ de Qwen3-TTS. Los pesos se obtuvieron extrayéndolos de un GGUF unificado ya cuantizado mediante los scripts `extract_talker_from_unified.py` y `extract_voice_from_unified.py` de `tc-mb/llama.cpp-omni`; no hubo reentrenamiento ni ajuste fino, solo recuantización a Q8_0 y reempaquetado. La validación se hizo comparando la secuencia cb0 del primer fotograma (`1049, 196, 1914`) con la traza de OmniLlama en una RTX 3090 y reconociendo el audio sintetizado con faster-whisper.

## Capacidades

- Síntesis de voz (text-to-speech) en chino e inglés a partir de texto procesado por un Thinker externo.
- Tres voces predefinidas: `chelsie`, `ethan` y `aiden` (IDs 2301, 2302 y 2303 en `codec_special_embd`).
- Generación de audio a 24 kHz mono en ventanas de 72 fotogramas de 80 ms.
- Control de parada por EOS de códec (id 2150) en lugar de por longitud fija.
- Códigos especiales de códec: `nothink` (2155), `think_bos` (2156), `think_eos` (2157), `pad` (2148), `bos` (2149), `eos` (2150).
- Cadena completa Thinker → Talker → MTP → Code2Wav ejecutable en llama.cpp sin Python, PyTorch ni transformers.
- No soporta tool calling, function calling ni razonamiento multi-paso por sí mismo: esas capacidades dependen del Thinker que se le acople.
- No acepta entrada de visión ni audio: solo la ruta de texto está conectada al Talker.

## Casos de uso

- Síntesis de voz local en aplicaciones de escritorio: integrar el binario `llama-omni-tts` en una app nativa para leer texto en chino o inglés sin depender de servicios en la nube, aprovechando que el Talker Q8_0 (~3,1 GB) cabe en 16 GB de VRAM junto con el vocoder.
- Asistentes conversacionales embebidos: acoplar el Talker a un Thinker GGUF de Qwen3-Omni-30B-A3B-Instruct para construir un asistente de voz completamente offline, con la latencia medida de 0,24 s al primer token y 1,59 s al primer audio en una RTX 5060 Ti.
- Lectura de documentos y accesibilidad: convertir artículos o texto largo a audio por lotes usando `--max-frames 600` (~48 s por generación) y concatenando segmentos por puntuación.
- Prototipado de voces en investigación: las tres voces predefinidas permiten comparar estilos sin entrenar modelos; útil para evaluar calidad de códecs neuronales en entornos de laboratorio.
- Integración en pipelines de CI para pruebas de regresión de audio: la verificación con faster-whisper descrita en la model card sirve como base para tests automáticos de inteligibilidad.
- Educación y demostraciones de TTS en llama.cpp: mostrar la cadena Thinker → Talker → MTP → Code2Wav en charlas o talleres sin instalar el stack de PyTorch.
- Generación de audiolibros o narraciones en chino: el soporte nativo de zh y la velocidad de ~4,4 caracteres por segundo son adecuados para narración continua con segmentación por frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta métricas de rendimiento en inferencia:

| Metrica | Valor (RTX 5060 Ti 16 GB + Ryzen 9 5900X) |
|---|---|
| Arranque en frio del Talker (carga + precalentamiento) | 3,8 s |
| Tiempo hasta el primer token | 0,24 s |
| Tiempo hasta el primer audio | 1,59 s |
| Velocidad de sintesis | ~4,4 caracteres/s |
| Duracion por generacion con `--max-frames 600` | ~48 s |
| Variabilidad de longitud entre ejecuciones | 0,3–0,4 s |

## Requisitos de hardware

- VRAM estimada: Talker Q8_0 (~3,14 GB) más vocoder/MTP F16 (~0,76 GB) suman unos 4 GB; el Thinker GGUF externo añade su propio consumo (la referencia usó Q2_K).
- GPU probada: RTX 5060 Ti de 16 GB; el conjunto cabe holgadamente en GPUs de consumo con 8 GB o más si el Thinker se cuantiza agresivamente.
- GPUs recomendadas: RTX 4090, RTX 3090, RTX 5060 Ti 16 GB, A100 o H100 para despliegues con mayor concurrencia; cualquier GPU con al menos 6–8 GB para la cadena Talker+Voice sola.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 5060 Ti 16 GB y similares, siempre que el Thinker se ajuste al presupuesto restante.
- Opciones de despliegue: exclusivamente llama.cpp con el fork `haiyingxunge/qwen3-omni-voice`, que aporta el arch `qwen3omnitalker` y el driver `llama-omni-tts`; no hay soporte en vLLM, TGI, Ollama ni llama.cpp upstream.
- Latencia y throughput: 0,24 s al primer token, 1,59 s al primer audio y ~4,4 caracteres/s en la configuración de referencia; no se han publicado datos de throughput con concurrencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| hai15665/qwen3-omni-talker-voice-gguf (este repo) | 367 M (Talker+Voice) | No disponible (ventanas de 72 fotogramas) | zh, en | Apache-2.0 | GGUF, llama.cpp con fork específico |
| Qwen/Qwen3-Omni-30B-A3B-Instruct (modelo base completo) | 30B totales, 3B activos (MoE) | No disponible | Multilingüe | Apache-2.0 | Safetensors, transformers/vLLM |
| Qwen3-TTS (referencia de TTS de Qwen) | No disponible | No disponible | zh, en | No disponible | No disponible |
| OmniLlama (implementación de referencia) | Depende del modelo base | No disponible | zh, en | No disponible | Código de referencia en Python |

La comparativa con alternativas de TTS puro (por ejemplo, modelos dedicados de síntesis de voz) no está disponible en la información proporcionada. La diferencia clave frente al modelo base completo es que este repo solo incluye la mitad de síntesis de voz y requiere un Thinker GGUF externo, a cambio de un consumo de VRAM mucho menor y de eliminar la dependencia de PyTorch.

## Limitaciones y advertencias

- El MTP interno muestrea: la misma frase puede variar entre 0,3 y 0,4 s de duración entre ejecuciones; con frases largas puede degradarse (cb0 bloqueado o audio casi silencioso), lo que requiere reintentar o fijar `top_k=1` para decodificación voraz.
- La síntesis es por frases; las frases muy largas se concatenan mediante ventanas de 72 fotogramas y los límites entre frases no están estrictamente alineados.
- Solo está conectada la ruta de texto: no hay entrada de visión ni de audio hacia el Talker, pese a que el modelo base es omni.
- La segmentación depende de la puntuación; los textos largos sin puntuación final se acumulan hasta 90 caracteres antes de cortarse.
- Idiomas limitados a chino e inglés; no hay soporte declarado de castellano ni de otras lenguas.
- Requiere un fork específico de llama.cpp (`haiyingxunge/qwen3-omni-voice`) con el arch `qwen3omnitalker`; no funciona con llama.cpp upstream ni con otras herramientas estándar.
- El Thinker no está incluido: sin un GGUF de Qwen3-Omni-30B-A3B-Instruct el repositorio no produce audio.
- Riesgo de alucinación y artefactos de audio: la model card no documenta sesgos específicos, pero al ser un derivado de Qwen3-Omni hereda los sesgos del modelo base, no evaluados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero al ser pesos derivados conviene revisar la licencia del Thinker que se acople y mantener la atribución a Qwen y a los autores de los scripts de extracción.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hai15665/qwen3-omni-talker-voice-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct
- Paper técnico: https://arxiv.org/abs/2509.17765
- Repositorio de código y paper de Qwen3-Omni: https://github.com/QwenLM/Qwen3-Omni
- Fork de llama.cpp con driver `llama-omni-tts`: https://github.com/haiyingxunge/qwen3-omni-voice
- Scripts de extracción y layout de tensores del Talker: https://github.com/tc-mb/llama.cpp-omni
- Implementación de referencia OmniLlama: https://github.com/dgracey01/OmniLlama
