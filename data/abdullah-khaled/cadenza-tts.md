# abdullah-khaled/cadenza-tts

## Resumen

Cadenza TTS es un modelo de síntesis de voz neuronal en inglés, de altavoz único, desarrollado por abdullah-khaled y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un sistema no autorregresivo que genera audio a 24 kHz a partir de texto mediante Conditional Flow Matching (CFM) y el vocoder preentrenado `charactr/vocos-mel-24khz`. El respositorio ocupa 2,2 GB y la inferencia se realiza con PyTorch.

La arquitectura, denominada `ResonantFlowTTS`, combina un encoder de texto basado en osciladores armónicos complejos bidireccionales (`ResonantString1D`, calculados con un prefix scan paralelo Hillis-Steele) intercalados con atención global 1D con RoPE, junto con un predictor de duraciones y un decoder de espectrogramas Mel de 100 bins. El modelo se entrenó exclusivamente con el dataset LJSpeech-1.1 (unas 24 horas de audio en inglés estadounidense, voz femenina única, dominio público).

Su relevancia práctica radica en que incorpora troceado inteligente de textos largos, streaming en tiempo real con baja latencia del primer chunk (TTFA) y presets de calidad y velocidad, lo que permite integrarlo en pipelines de voz de bajo coste. No obstante, el modelo solo está entrenado para un único hablante y un único idioma, y su licencia está marcada con un comentario de "TODO: update license if needed" en la model card, un caveat a tener en cuenta antes de un uso profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid Resonant Flow TTS: osciladores armonicos complejos bidireccionales (`ResonantString1D`, prefix scan Hillis-Steele paralelo) + atencion global 1D con RoPE + Conditional Flow Matching con solver Heun/Euler |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (sintesis por chunking de texto arbitrario: parrafos, frases y clausulas) |
| Tipos de cuantizacion | no disponible (inferencia en PyTorch con autocast AMP en CUDA o CPU) |
| Idiomas soportados | Ingles (ingles estadounidense, altavoz unico femenino) |
| Licencia | Apache 2.0 (model card incluye comentario "TODO: update license if needed") |
| Formato de pesos | Checkpoints `.pt` en PyTorch (descarga via `huggingface_hub`) |
| Sample rate de salida | 24 kHz, mono |
| Vocoder | `charactr/vocos-mel-24khz` (100-bin Mel) |
| Dataset de entrenamiento | LJSpeech-1.1 (~13.100 clips, ~24 h, dominio publico) |
| Presets de inferencia | Calidad: Heun, 24 pasos, CFG 2.0 (duracion 10 pasos); Rapido: Euler, 8 pasos, CFG 1.0 off (duracion 4 pasos) |
| Tamano del repositorio | 2,2 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema no autorregresivo en tres etapas: tokenizador de caracteres, `ResonantTextEncoder` con osciladores armónicos complejos bidireccionales intercalados con atención global 1D con RoPE, y un `FlowDurationPredictor` que estima log-duraciones. El `ResonantFlowDecoder` genera espectrogramas Mel de 100 bins mediante Conditional Flow Matching con solvers ODE Heun o Euler y Classifier-Free Guidance (CFG). Finalmente, el vocoder `charactr/vocos-mel-24khz` convierte el Mel a audio de 24 kHz, y un módulo de edge fade y stitching une los chunks.

El entrenamiento se realizó sobre LJSpeech-1.1: 13.100 clips (entre 1 y 10 segundos) procedentes de siete libros de no ficción de dominio público, en inglés estadounidense y con una única voz femenina (Linda Johnson, LibriVox). El audio original a 22,05 kHz se remuestreó a 24 kHz para alimentar al vocoder. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se usó RLHF o DPO. Como innovación destacable, el modelo incorpora un prefix scan paralelo (Hillis-Steele) para los osciladores bidireccionales, chunking con fundidos coseno en los bordes y streaming por chunks con reducción de la latencia del primer chunk.

## Capacidades

- Síntesis de voz en inglés a 24 kHz, mono, para un altavoz único femenino.
- Generación no autorregresiva con Conditional Flow Matching y CFG, con dos presets: calidad (Heun 24 pasos) y rápido (Euler 8 pasos).
- Predicción de duraciones para control del ritmo y pausas naturales.
- Chunking inteligente de textos largos: división en párrafos, frases y cláusulas con fundidos coseno y pausas naturales.
- Streaming en tiempo real: generador de chunks en Python, escritura incremental de WAV y tubería de PCM 16 bits a stdout con baja latencia del primer chunk.
- Interfaz Python (`ResonantFlowTTSInference`) y CLI (`inference.py`) con soporte de `--fast`, `--stream`, `--stream-stdout` y selección de checkpoint (`latest`, número de época o `.pt` local).
- No se reporta soporte de tool calling, function calling, razonamiento multi-paso, capacidades agenticas, visión ni audio de entrada.
- Capacidades multilingües: no disponibles; solo inglés.
- No se describe modo de pensamiento (thinking) ni etiquetas think.

## Casos de uso

- **Lectura de artículos y documentos largos**: el chunking automático por párrafos, frases y cláusulas permite sintetizar textos de longitud arbitraria con pausas naturales, útil para leer noticias, manuales o posts en voz alta sin segmentar manualmente la entrada.
- **Atención al cliente automatizada (voz)**: al generar audio a 24 kHz con streaming y baja TTFA, el modelo puede integrarse en un pipeline de IVR o chatbot para responder por voz en tiempo real; su limitación a altavoz único y solo inglés restringe su uso a mercados angloparlantes.
- **Locución de prototipos y demos**: la calidad del preset Heun (24 pasos, CFG 2,0) es adecuada para locuciones de vídeos de producto y prototipos internos; el preset rápido sirve para iteración temprana antes de una producción definitiva.
- **Asistente accesible en escritorio**: mediante la CLI con `--stream-stdout` y tubería a `ffplay` o `aplay`, el modelo se puede usar como lector de pantalla ligero para personas con discapacidad visual en entornos Linux o macOS.
- **Generación de audiolibros y narración de dominio público**: dado que el dataset de entrenamiento (LJSpeech) es de dominio público y el modelo es Apache 2.0, encaja en proyectos de narración de contenido propio o libre de derechos, siempre que la voz de Linda Johnson resulte adecuada.
- **Integración en pipelines de CI o evaluación de voz**: el soporte de `--list-checkpoints` y selección de época permite comprobar regresiones entre checkpoints, así como auditar muestras fijas dentro de un pipeline automático de pruebas.
- **Generación de prompts por lotes para datasets de voz**: el generador de chunks en Python facilita generar grandes colecciones de muestras de forma programática, útil para construir datasets sintéticos de entrenamiento de ASR o de evaluación de sistemas de voz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio pesa 2,2 GB, lo que sugiere una huella de inferencia moderada, pero no se detalla por cuantización.
- GPUs recomendadas: no disponible; la inferencia selecciona automáticamente CUDA con AMP o CPU.
- Cabe en GPUs de consumo: no disponible de forma explícita; el soporte de CPU y AMP sugiere que es viable en hardware consumer, pero no se indica un modelo concreto.
- Opciones de despliegue: inferencia propia en PyTorch con `inference.py` y la clase `ResonantFlowTTSInference`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Streaming: soporte nativo por chunks en Python, escritura WAV incremental y tubería de PCM 16 bits mono a 24 kHz a stdout; se menciona reducción de TTFA, pero sin cifras concretas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/texto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cadenza TTS | no disponible | chunking de texto arbitrario | sin benchmarks publicados | Apache 2.0 (con comentario TODO en la model card) | Hugging Face (pytorch, 2,2 GB) |
| Otros modelos TTS comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables sobre modelos directamente comparables en la información proporcionada; se recomienda consultar referencias de la literatura para contrastar con alternativas de la categoría TTS.

## Limitaciones y advertencias

- **Un solo altavoz y un solo idioma**: entrenado únicamente sobre LJSpeech-1.1 (inglés estadounidense, voz femenina única); no soporta clonación de voz, multilingüismo ni cambio de hablante.
- **Riesgo de alucinación/artefactos**: como todo modelo TTS generativo, puede producir errores de pronunciación, saltos, pausas indebidas o artefactos en texto fuera de distribución (cifras, acrónimos, nombres propios).
- **Dominio limitado**: el dataset de entrenamiento son pasajes de no ficción leídos; la prosodia en diálogo, emociones o registro coloquial puede ser menos fiable.
- **Sesgos**: al provenir de una única voz de LibriVox, no hay diversidad de acentos, géneros o edades.
- **Licencia con caveat**: la model card incluye el comentario "TODO: update license if needed" en la cabecera de licencia; conviene confirmar con el autor la licencia definitiva antes de un uso comercial.
- **Estado del repositorio**: 0 descargas y 0 likes en el momento de la consulta, y fechas de creación y actualización el mismo día; se trata de un modelo recién publicado y sin validación externa.
- **Sin benchmarks**: no hay métricas objetivas (MOS, WER, RTF) publicadas, por lo que la calidad debe evaluarse mediante muestras de audio propias.
- **Sin cuantizaciones documentadas**: no se describen versiones GGUF ni ONNX, lo que limita el despliegue fuera de PyTorch.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/abdullah-khaled/cadenza-tts
- Dataset LJSpeech-1.1 (Hugging Face): https://huggingface.co/datasets/keithito/lj_speech
- Dataset LJSpeech (sitio oficial): https://keithito.com/LJ-Speech-Dataset/
- Vocoder: https://huggingface.co/charactr/vocos-mel-24khz
- Muestra de audio 1: https://huggingface.co/abdullah-khaled/cadenza-tts/resolve/main/samples/latest_sample_1.wav
- Muestra de audio 2: https://huggingface.co/abdullah-khaled/cadenza-tts/resolve/main/samples/latest_sample_2.wav
- Script de inferencia: https://huggingface.co/abdullah-khaled/cadenza-tts/blob/main/inference.py
