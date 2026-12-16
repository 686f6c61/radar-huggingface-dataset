# julianyi1/lilac

## Resumen

LILAC es un códec neuronal de voz idempotente para audio a 24 kHz, desarrollado por June Young Yi, Dongwook Lee, Jiheum Yeom y Sungroh Yoon, aceptado en AAAI-27. Su objetivo es comprimir voz a una tasa muy baja —0,75 kb/s en carga útil empaquetada, equivalente a 9,375 tramas por segundo con 20 coordenadas FSQ de 4 bits por trama— manteniendo la propiedad de idempotencia: en aritmética exacta, `encode(decode(codes)) == codes`, es decir, recodificar el audio decodificado devuelve exactamente los mismos códigos enteros.

La arquitectura es puramente convolucional: una carta de análisis invertible (mezclas ortogonales 1×1 y acoplamientos aditivos), cuantización escalar finita (FSQ) sobre un subconjunto seleccionado de coordenadas, una red de relleno determinista para las coordenadas descartadas y un tallo anti-aliasing invertible que actúa sobre las cinco fases de la forma de onda. El checkpoint publicado tiene 58,5 M de parámetros y se ha entrenado sobre el subconjunto de 44,1 kHz de HiFiTTS-2 (unas 31.700 horas y 4.629 hablantes), remuestreado a 24 kHz.

Su relevancia radica en que la idempotencia permite ciclos repetidos de decodificación y recodificación sin deriva de tokens, algo poco común en códecs neuronales de tasa ultrabaja y útil para pipelines de transmisión, almacenamiento y generación de voz condicionada por tokens discretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Códec neuronal convolucional invertible (mezclas ortogonales 1×1, acoplamientos aditivos, FSQ y tallo anti-imaging sobre cinco fases) |
| Parametros totales | 58,5 M (generador, checkpoint `lilac_swa10.pt`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | FSQ (finite scalar quantization) de 20 coordenadas × 4 bits por trama; checkpoint publicado en fp32 |
| Idiomas soportados | No disponible (entrenado con voz en inglés de LibriVox/HiFiTTS-2) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (`.pt`), checkpoint fp32 |

## Arquitectura y entrenamiento

LILAC es un códec convolucional sin componentes autorregresivos ni transformers. La cadena de codificación aplica una carta de análisis invertible construida con mezclas ortogonales 1×1 y acoplamientos aditivos, seguida de cuantización escalar finita sobre un subconjunto de coordenadas; las coordenadas descartadas se reconstruyen con una red de relleno determinista. La síntesis emplea un tallo anti-imaging invertible que opera sobre las cinco fases de la forma de onda a 24 kHz. La tasa resultante es de 9,375 tramas/s con 20 coordenadas FSQ de 4 bits, lo que da una carga útil empaquetada de 0,75 kb/s.

El entrenamiento se realizó sobre el subconjunto de 44,1 kHz de HiFiTTS-2 (derivado de LibriVox, aproximadamente 31.700 horas y 4.629 hablantes), remuestreado a 24 kHz. El checkpoint publicado (`lilac_swa10.pt`) aplica stochastic weight averaging sobre los diez últimos checkpoints espaciados cada 1.000 pasos. Los lectores de evaluación de LibriSpeech y LibriTTS-R se excluyeron por ID, aunque comparten dominio de grabación LibriVox con el entrenamiento y sus métricas de test se usaron para selección de modelo, por lo que no son holdouts intactos. La propiedad de idempotencia se verificó en el panel fijo de 1.620 streams del paper con el checkpoint fp32, si bien un test de estrés separado encontró contraejemplos.

## Capacidades

- Compresión y reconstrucción de voz a 24 kHz con tasa de 0,75 kb/s en carga útil empaquetada.
- Idempotencia de códigos: `encode(decode(codes)) == codes` en aritmética exacta; en el checkpoint fp32 se preservaron todos los códigos del panel de 1.620 streams y se mantuvo acuerdo de tokens de 1,000 durante 100 ciclos en 100 clips balanceados por lector de LibriSpeech test-clean.
- Pipeline `audio-to-audio`: entrada WAV remuestreada a 24 kHz mono, salida WAV PCM16 a 24 kHz.
- Modo de evaluación de ciclos múltiples (`--cycles`) que compara códigos en memoria antes de exportar.
- No dispone de generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales más allá del audio.
- No hay soporte multilingüe declarado ni modo de pensamiento.

## Casos de uso

- Transmisión de voz en redes de muy bajo ancho de banda: con 0,75 kb/s de carga útil, LILAC permite enviar voz inteligible por enlaces con restricciones severas (radio, satélite, IoT) manteniendo calidad perceptual razonable (UTMOS 4,14 en LibriSpeech test-clean).
- Almacenamiento de archivos de voz a largo plazo: la tasa de compresión permite archivar horas de audio con una huella mínima y reconstruir la señal bajo demanda.
- Pipelines de voz condicionada por tokens discretos: al ser un códec con tokens enteros bien definidos, sirve como representación intermedia para modelos de generación de voz o TTS que operan sobre códigos discretos.
- Evaluación de robustez de códecs: la propiedad de idempotencia y el modo `--cycles` permiten medir deriva de tokens en recodificaciones repetidas, útil en investigación de códecs neuronales.
- Procesamiento en dispositivos con recursos limitados: con 58,5 M de parámetros y arquitectura convolucional, el modelo es candidato a despliegue en CPU o GPU de gama media sin necesidad de infraestructura de gran escala.
- Reproducción de experimentos académicos: el repositorio companion y el checkpoint fp32 permiten replicar las métricas del paper (UTMOS, dWER, PESQ, STOI) sobre LibriSpeech y LibriTTS-R.
- Integración en cadenas de comunicación voz-a-voz: como etapa de compresión entre un front-end de captura y un back-end de síntesis o reconocimiento.

## Benchmarks y rendimiento

Resultados de una pasada sobre splits de test completos, según la model card:

| Corpus | UTMOS ↑ | dWER ↓ | PESQ ↑ | STOI ↑ |
|---|---|---|---|---|
| LibriSpeech test-clean | 4,14 | 0,101 | 2,60 | 0,935 |
| LibriTTS-R test | 4,24 | 0,086 | 2,60 | 0,944 |

Además, en la Figura 1 del paper el acuerdo de tokens se mantuvo en 1,000 durante 100 ciclos sobre 100 clips balanceados por lector de LibriSpeech test-clean con el checkpoint final.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 58,5 M de parámetros en fp32, el peso del modelo ocupa aproximadamente 234 MB, por lo que la huella de memoria es reducida.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, aunque no hay datos oficiales de latencia.
- Cabe en GPU consumer: sí, previsiblemente, dado el tamaño del checkpoint (repo de 0,2 GB), aunque no se han publicado mediciones.
- Opciones de despliegue: el repositorio companion (`lilac-codec`) con `uv run python infer.py`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con otros códecs neuronales en la información disponible. Como referencia estructural, LILAC se sitúa en la categoría de códecs neuronales de voz de tasa ultrabaja (0,75 kb/s), pero no se dispone de datos de parámetros, contexto ni rendimiento de alternativas en la documentación proporcionada para elaborar una tabla comparativa rigurosa.

## Limitaciones y advertencias

- La idempotencia se verificó en el panel fijo de 1.620 streams del paper, pero un test de estrés separado encontró contraejemplos; no debe asumirse idempotencia universal.
- La salida PCM16 WAV para escucha no garantiza preservar los mismos códigos al recargarla; la comparación de códigos debe hacerse en memoria con `--cycles`.
- Los conjuntos de evaluación LibriSpeech y LibriTTS-R comparten dominio LibriVox con el entrenamiento y se usaron para selección de modelo, por lo que las métricas no provienen de holdouts intactos.
- El modelo está entrenado solo con voz en inglés de LibriVox/HiFiTTS-2; no hay información sobre rendimiento en otros idiomas ni en audio no vocal.
- Riesgo de alucinación no aplica en el sentido de texto, pero sí existen artefactos de reconstrucción propios de un códec de tasa ultrabaja (PESQ 2,60).
- Licencia Apache-2.0: permite uso comercial con atribución y avisos correspondientes.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el checkpoint es fp32; no se ofrecen versiones cuantizadas.
- No se declaran sesgos específicos en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/julianyi1/lilac
- Paper extendido (arXiv): https://arxiv.org/abs/2608.05727v3
- Repositorio de código companion: https://github.com/Rick-McCoy/lilac-codec
