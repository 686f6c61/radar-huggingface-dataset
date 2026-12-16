# Kakarot2812/deepspeech-asr-librispeech

## Resumen

Deep Speech ASR (10,51M) + 4-gram KenLM es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por el usuario Kakarot2812. Se trata de una implementación en PyTorch de una arquitectura Deep Speech de 10,51 millones de parámetros, entrenada con Distributed Data Parallel (DDP) sobre 2 GPUs T4 con el conjunto de datos LibriSpeech, y acoplada a un decodificador beam-search con un modelo de lenguaje KenLM de 4-gramas.

El modelo resuelve la transcripción de audio a texto en inglés mediante decodificación CTC. Su relevancia radica en que demuestra que un modelo acústico muy compacto (10,51M de parámetros) puede alcanzar un WER del 17,56% en LibriSpeech test-clean cuando se combina con un decodificador de lenguaje externo y promediado con jitter de ±5 ms, frente al 37,94% del decodificado CTC voraz. Es un caso de estudio útil para despliegues con recursos muy limitados.

El repositorio tiene un tamaño de 0,0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Deep Speech híbrida: 1 capa CNN, 2 capas feed-forward, 1 RNN bidireccional con clipped-ReLU y capas de proyección CTC |
| Parámetros totales | 10,51M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`best_deepspeech.pt`) y estadísticas de normalización (`feature_stats.pt`) |

## Arquitectura y entrenamiento

La arquitectura consta de 5 capas: una capa convolucional (CNN), dos capas feed-forward, una RNN bidireccional con activación clipped-ReLU y capas finales de proyección CTC. El entrenamiento se realizó con Distributed Data Parallel (DDP) sobre 2 GPUs T4 usando el dataset LibriSpeech (`librispeech_asr`). Se incluye una ablación de entrenamiento con ruido: la aumentación de datos con ruido redujo el WER en habla ruidosa en 22,35% absoluto.

El sistema de decodificación combina el modelo acústico con un modelo de lenguaje KenLM de 4-gramas (parámetros `alpha=0.75`, `beta=2.5`) mediante beam search, junto con promediado de jitter de ±5 ms sobre las entradas. El repositorio incluye el state dict de inferencia (`best_deepspeech.pt`) y las estadísticas de normalización del espectrograma de entrada (`feature_stats.pt`).

## Capacidades

- Reconocimiento automático del habla en inglés (transcripción audio a texto).
- Decodificación CTC voraz y decodificación beam-search con KenLM de 4-gramas.
- Robustez mejorada frente a ruido gracias al entrenamiento con aumentación de ruido.
- Promediado con jitter temporal de ±5 ms para mejorar la precisión.
- No soporta tool calling, agentes, visión, audio de salida ni razonamiento multi-paso.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Transcripción de voz en dispositivos con recursos muy limitados: con solo 10,51M de parámetros, el modelo puede ejecutarse en CPU o en GPUs de gama baja para dictado y comandos de voz en inglés.
- Subtitulado offline de grabaciones en inglés: el pipeline de decodificación con KenLM permite generar transcripciones de calidad razonable sin conexión a servicios en la nube.
- Investigación y docencia en ASR: el modelo sirve como referencia compacta para estudiar el impacto del decodificador de lenguaje (37,94% frente a 17,56% de WER) y del promediado con jitter.
- Sistemas de atención telefónica básica en inglés: integrable en pipelines de transcripción de llamadas donde el coste computacional es crítico.
- Análisis de audio en entornos ruidosos: la ablación de entrenamiento con ruido (reducción de 22,35% absoluto de WER) lo hace adecuado para grabaciones con ruido de fondo.
- Prototipado de aplicaciones de voz en inglés: al ser un checkpoint PyTorch autocontenido con estadísticas de normalización incluidas, facilita la integración rápida en scripts de inferencia.

## Benchmarks y rendimiento

Evaluación en LibriSpeech `test-clean` (2.620 clips):

| Método de decodificación | WER en `test-clean` |
|---|---|
| Decodificación CTC voraz | 37,94% |
| KenLM 4-gramas (`alpha=0.75, beta=2.5`) + jitter ±5 ms | 17,56% |

Ablación de entrenamiento con ruido: la aumentación con ruido redujo el WER en habla ruidosa en 22,35% absoluto.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas de MB para los pesos (10,51M de parámetros en precisión completa ocupan aproximadamente 42 MB); no se proporciona una cifra oficial.
- GPU recomendadas: el entrenamiento se realizó en 2x T4; para inferencia es suficiente cualquier GPU consumer o incluso CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en CPU.
- Opciones de despliegue: inferencia directa con PyTorch (`torch.load` del state dict); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, los modelos ASR compactos tipo Deep Speech suelen compararse con wav2vec 2.0 y Whisper, pero no hay cifras de estos modelos en la información suministrada para establecer una comparativa rigurosa.

| Modelo | Parámetros | Contexto | WER test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Deep Speech ASR (este modelo) | 10,51M | no disponible | 17,56% (con KenLM) | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no hay capacidades multilingües.
- El WER del 17,56% en test-clean es alto en términos absolutos para producción de alta calidad; el decodificado voraz (37,94%) es claramente insuficiente para uso real.
- El rendimiento depende críticamente del decodificador KenLM de 4-gramas y del promediado con jitter; sin ellos la precisión cae drásticamente.
- No se han publicado datos de sesgos, alucinaciones ni comportamiento en dominios fuera de LibriSpeech.
- No se documentan formatos de cuantización ni soporte para motores de inferencia optimizados.
- El repositorio no registra descargas ni validación comunitaria; el modelo debe considerarse experimental.
- La licencia MIT permite uso comercial, pero no hay garantías de calidad para aplicaciones críticas.

## Enlaces

- Hugging Face: https://huggingface.co/Kakarot2812/deepspeech-asr-librispeech
- Repositorio de código: https://github.com/Kakarot2812/deepspeech-asr-librispeech
