# debdut/kanaria-fp16

## Resumen

Kanaria v1.0 MLX (fp16) es una conversión a formato MLX en precisión fp16 del modelo base `Parakeet-Inc/kanaria`, publicada por el usuario `debdut`. Se trata de un modelo de reconocimiento automático del habla (ASR) orientado exclusivamente al idioma japonés (`ja`), con una arquitectura RNN-T sin estado (stateless) y decodificación voraz (greedy). El repositorio pesa 0,5 GB y está etiquetado con `safetensors`, `kanaria` y `region:us`.

El modelo conserva las características del original: extracción de características Kaldi 80-bin fbank y un decodificador RNN-T con contexto de 2 tokens. Su relevancia radica en que permite ejecutar inferencia ASR en hardware Apple mediante MLX, con un rendimiento medido de 46,3 RTFx y un consumo de memoria pico de 889,8 MB. No obstante, los resultados publicados muestran un WER global muy elevado (86,36 %) junto a un CER bajo (7,63 %), lo que sugiere un comportamiento atípico que conviene evaluar antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) sin estado, decodificador con contexto de 2 tokens, decodificación greedy |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; contexto de 2 tokens en el decodificador) |
| Tipos de cuantizacion | fp16 (16,02 bits promedio medidos) |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | no disponible |
| Formato de pesos | Safetensors MLX (fp16) |

## Arquitectura y entrenamiento

Kanaria emplea una arquitectura RNN-T (Recurrent Neural Network Transducer) sin estado, con un decodificador que mantiene un contexto de 2 tokens y decodificación greedy. La entrada de audio se procesa mediante características Kaldi 80-bin fbank, un esquema clásico en pipelines ASR. El modelo está especializado únicamente en japonés.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se detallan innovaciones técnicas adicionales más allá de la preservación de las características del modelo base `Parakeet-Inc/kanaria` durante la conversión a MLX.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés (`ja`).
- Extracción de características de audio mediante Kaldi 80-bin fbank.
- Decodificación RNN-T greedy con contexto de 2 tokens.
- Ejecución en hardware Apple mediante el framework MLX.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo más allá del japonés.

## Casos de uso

- Transcripción de audio en japonés en dispositivos Apple: el modelo puede ejecutarse localmente con MLX, aprovechando su bajo consumo de memoria pico (889,8 MB) para transcribir grabaciones en un Mac sin depender de la nube.
- Prototipado de pipelines ASR en investigación: su formato safetensors MLX y su script de inferencia (`scripts/kanaria_mlx_infer.py`) facilitan la integración en experimentos reproducibles con audio de ejemplo (`sample_ja.wav`).
- Evaluación comparativa de modelos ASR en japonés: sirve como referencia para medir RTFx (46,3) y uso de memoria frente a otras alternativas en el mismo hardware.
- Procesamiento por lotes de audio japonés en local: la velocidad de 46,3 RTFx permite transcribir varias horas de audio en tiempo reducido en un equipo Apple.
- Integración en aplicaciones de escritorio para Mac: al ser un modelo pequeño (527,3 MB en disco), puede empaquetarse dentro de una app local de transcripción.
- Base para cuantización o ajuste posterior: al estar en fp16 y en safetensors, es un punto de partida para experimentar con cuantizaciones más agresivas o fine-tuning en japonés.

## Benchmarks y rendimiento

| Avg Bits | Disk (MB) | Peak Mem (MB) | Load (s) | RTFx | Overall WER % | Overall CER % | `ja` (WER/CER) |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 16.02 | 527.3 | 889.8 | 0.01 | 46.3 | 86.36 | 7.63 | 86.4% / 7.6% |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Los valores de WER (86,36 %) y CER (7,63 %) proceden de la model card del autor; la discrepancia entre ambas métricas es notable y no se explica en la documentación.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 889,8 MB de memoria pico según la model card (formato fp16).
- Tamaño en disco: 527,3 MB.
- GPU recomendadas: hardware Apple con soporte MLX (chips de la serie M). No se documentan requisitos para GPU NVIDIA.
- Cabe en hardware de consumo: sí, en equipos Apple con memoria unificada suficiente (menos de 1 GB de pico).
- Opciones de despliegue: MLX (script `scripts/kanaria_mlx_infer.py`); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx de 46,3 y tiempo de carga de 0,01 s según la model card.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (ASR en japonés en formato MLX), podrían considerarse alternativas como Whisper (multilingüe) o modelos ASR específicos para japonés, pero no se aportan datos de comparación en la información disponible.

## Limitaciones y advertencias

- El WER global publicado (86,36 %) es muy elevado, lo que indica un rendimiento deficiente en reconocimiento de palabras pese al CER bajo (7,63 %); debe validarse antes de uso en producción.
- El modelo solo soporta japonés (`ja`); no hay soporte multilingüe documentado.
- La licencia no está disponible, por lo que no se puede confirmar si permite uso comercial.
- El pipeline no está especificado en los metadatos de Hugging Face.
- El modelo está orientado a MLX, lo que limita su despliegue a hardware Apple; no se documentan formatos alternativos (GGUF, etc.).
- No se dispone de información sobre sesgos, datos de entrenamiento ni riesgos de alucinación específicos.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/debdut/kanaria-fp16
- Modelo base: `Parakeet-Inc/kanaria` (referenciado en la model card; no se proporciona URL directa)
- Script de inferencia: `scripts/kanaria_mlx_infer.py` (referenciado en la model card; no se proporciona URL directa)
