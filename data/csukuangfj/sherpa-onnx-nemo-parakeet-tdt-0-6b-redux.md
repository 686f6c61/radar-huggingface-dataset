# csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux

## Resumen
`sherpa-onnx-nemo-parakeet-tdt-0.6b-redux` es el paquete de exportación a ONNX Runtime, preparado para sherpa-onnx, del modelo de reconocimiento automático del habla Parakeet Redux de Moondream. Redux es a su vez una versión ternaria de 1,58 bits de `nvidia/parakeet-tdt-0.6b-v3`: conserva la misma arquitectura TDT (transducer) y el mismo vocabulario de 8193 tokens, pero sustituye los pesos lineales del encoder por valores en {-1, 0, +1} con una escala por grupo de 128 columnas.

El problema que resuelve es el despliegue de ASR multilingüe de alta calidad en entornos con recursos limitados: al decodificar el empaquetado ternario y cuantizar el grafo a FP32, INT8, INT2 (experimental) o INT4/INT2 en el encoder, se obtienen paquetes ONNX estándar que caben en dispositivos modestos y se ejecutan con sherpa-onnx sin necesidad de kernels ternarios específicos, que ONNX Runtime no ofrece.

El repositorio se actualizó el 26 de diciembre de 2026 y ocupa 7,6 GB en total, aunque cada paquete individual es mucho menor (el original de Redux empaquetado pesa 178 MB). El modelo cubre 25 idiomas, entre ellos español, y funciona con audio mono a 16 kHz.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transducer TDT (encoder, decoder y joiner) basada en Parakeet v3; encoder con pesos ternarios Redux en la fuente |
| Parámetros totales | 0,6 B (600 millones, heredado de parakeet-tdt-0.6b-v3) |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible (modelo offline; se recomienda trocear en segmentos de 15-20 s cortando en silencios) |
| Tipos de cuantización | FP32, INT8, INT2 (experimental, encoder INT2 + decoder/joiner INT8) y INT4 (encoder INT4 + decoder/joiner FP32) |
| Idiomas soportados | 25: búlgaro, croata, checo, danés, neerlandés, inglés, estonio, finés, francés, alemán, griego, húngaro, italiano, letón, lituano, maltés, polaco, portugués, rumano, eslovaco, esloveno, español, sueco, ruso y ucraniano |
| Licencia | CC-BY-4.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner) con pesos externos `.weights`, `tokens.txt` y `bpe.vocab` |

## Arquitectura y entrenamiento
El modelo es un transducer offline de tipo TDT (Token-and-Duration Transducer) con tres grafos: encoder, decoder y joiner. La innovación técnica clave de Redux reside en los pesos: todos los pesos de matmul lineal y conv pointwise del encoder son ternarios (-1, 0, +1) con una escala por grupo de 128 columnas, lo que permite empaquetar el checkpoint en 178 MB. Como ONNX Runtime no dispone de kernel ternario, el exportador deshace el empaquetado a un grafo denso y después cuantiza.

En los paquetes INT4 e INT2, antes de cuantizar se reescriben las convoluciones pointwise 1D no agrupadas, con stride 1 y sin padding como operaciones MatMul equivalentes. Los bloques ternarios de Redux se empaquetan exactamente; el resto de matmuls del encoder usan cuantización asimétrica de 4 bits (INT4) o bloques de 2 bits (INT2). Las convoluciones depthwise y de subsampling permanecen en FP32. Los grafos se exportaron cargando el checkpoint propio de Redux, no cuantizando el modelo v3 en FP32.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. El vocabulario tiene 8193 tokens BPE (se incluye `bpe.vocab`), y la metadata del encoder incluye `tdt` en el campo `url`, lo que indica a sherpa-onnx que debe cargar el joiner como TDT y no como transducer plano.

## Capacidades
- Reconocimiento automático del habla offline en 25 idiomas europeos, incluido español, sobre audio mono a 16 kHz.
- Transcripción de audio sin necesidad de conexión, con un único transducer que integra encoder, decoder y joiner.
- Empaquetado listo para sherpa-onnx en cuatro perfiles de precisión: FP32, INT8, INT4 en encoder e INT2 experimental.
- No se describe soporte de tool calling, function calling, modo de razonamiento ni capacidades de visión o audio más allá de la transcripción.
- El modelo transcribe; no informa de qué idioma ha detectado en cada fragmento.
- No se documentan capacidades de puntuación o mayúsculas; la evaluación se realizó retirando puntuación y mayúsculas para comparar modelos.

## Casos de uso
- Transcripción de reuniones y notas de voz en español: con audio a 16 kHz y paquetes INT8, se puede integrar en un flujo local de sherpa-onnx sin GPU y sin salida a la nube; el audio se trocea en segmentos de 15-20 s cortando en silencios.
- Subtitulado offline de vídeos: el modelo se ejecuta en el mismo dispositivo que graba o edita vídeo y no requiere servicio externo; los 25 idiomas permiten cubrir material en varios idiomas con un único paquete.
- Atención al cliente con transcripción en servidor ligero: el paquete INT8 reduce el coste de CPU y memoria, lo que permite desplegar ASR por instancia junto a un motor de diálogo; el modelo solo transcribe y la lógica de idioma debe ir en otra capa.
- Procesado por lotes de grabaciones de campo: el encoder INT4 o INT2 ofrece menores requisitos de memoria para lotes grandes, aunque requieren evaluación de precisión y latencia antes de producción.
- ASR en dispositivos embebidos o Raspberry Pi: los paquetes de menor tamaño (Redux INT8, INT4 o INT2) permiten ejecutar inferencia en CPU ARM con sherpa-onnx, sin kernels ternarios ni GPU.
- Normalización de audio a texto para pipelines de búsqueda o indexación: la salida `stream.result.text` se puede volcar a un índice; el modelo no aporta timestamps ni detección de idioma, que deberían obtenerse por otros medios.
- Evaluación comparativa de cuantizaciones: el repositorio incluye `test_wavs/` y tres perfiles de precisión, lo que facilita medir el impacto de la cuantización en WER sobre el propio tráfico.

## Benchmarks y rendimiento
Se reproducen los datos publicados en la model card. Son mediciones propias del proyecto de exportación, no del autor del modelo original, por lo que no son directamente comparables con benchmarks publicados. Dataset: FLEURS test, 300 clips deterministas por idioma, sin puntuación ni mayúsculas, un único harness para los tres modelos. WER en porcentaje (menor es mejor).

| Idioma | Redux INT8 (este paquete) | Redux FP32 | v3 INT8 | Ultra INT8 |
|---|---|---|---|---|
| Inglés | 13,86 | 7,62 | 11,16 | 8,51 |
| Alemán | 11,00 | — | 6,84 | 5,20 |
| Francés | 10,97 | — | 8,69 | 7,48 |
| Español | 5,04 | — | 4,55 | 3,81 |
| Maltés | 39,74 | — | 56,41 | 44,74 |
| Griego | 49,46 | — | 46,64 | 45,19 |
| **Media de los seis** | **21,68** | — | **22,38** | **19,16** |

Redux supera a v3 en maltés (16,7 puntos mejor) pero queda por detrás en inglés, alemán, francés y griego. En la media de los seis idiomas, Redux INT8 (21,68 %) está ligeramente por delante de v3 INT8 (22,38 %) y por detrás de Ultra INT8 (19,16 %) en todos los idiomas excepto maltés. No se han publicado resultados de benchmarks para el paquete INT4 ni para el INT2 experimental.

## Requisitos de hardware
- Tamaño de referencia: el checkpoint empaquetado de Redux ocupa 178 MB; los paquetes ONNX descomprimidos son mayores, y el repositorio completo suma 7,6 GB con todas las variantes.
- VRAM estimada para inferencia: no disponible de forma explícita. Con un modelo de 0,6 B en INT8, la huella de pesos ronda los cientos de megabytes, pero la activación depende de la duración del audio y del encoder.
- GPU recomendadas: no disponible en la documentación. Al ejecutarse mediante sherpa-onnx sobre ONNX Runtime, funciona en CPU, en GPUs consumer (RTX 4090 y similares) y en GPUs de datacenter (A100, H100) mediante los proveedores de ejecución correspondientes.
- Cabe en GPU consumer: sí, dado el tamaño reducido del modelo en cualquiera de las cuantizaciones.
- Opciones de despliegue: sherpa-onnx (con `OfflineRecognizer.from_transducer` y `model_type="nemo_transducer"`) sobre ONNX Runtime; los paquetes son estándar ONNX y pueden consumirse con cualquier runtime ONNX compatible; no se documenta despliegue con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. El rendimiento del paquete INT4 debe evaluarse por separado, y el INT2 está marcado como experimental.
- Es obligatorio usar `ort.config` (desactiva el prepacking de pesos de ONNX Runtime) y audio mono a 16 kHz.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | WER medio (6 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Redux INT8 (este paquete) | 0,6 B | No aplica (offline) | 25 | 21,68 | CC-BY-4.0 | ONNX para sherpa-onnx; checkpoint empaquetado 178 MB |
| Parakeet TDT 0.6B v3 INT8 | 0,6 B | No aplica (offline) | 25 | 22,38 | CC-BY-4.0 (según fuente) | ONNX en el mismo proyecto |
| Parakeet Ultra INT8 | No disponible | No aplica (offline) | No disponible | 19,16 | No disponible | ONNX en el mismo proyecto |
| Redux FP32 (este proyecto) | 0,6 B | No aplica (offline) | 25 | Solo inglés: 7,62 | CC-BY-4.0 | Paquete ONNX FP32 |

No se dispone de más datos de otros modelos comparables en la información proporcionada. Redux está pensado para despliegues donde el tamaño de descarga importa o donde el idioma favorece (maltés), no como sustituto general de Ultra.

## Limitaciones y advertencias
- El paquete INT4 necesita una evaluación separada de precisión y latencia; mantiene decoder y joiner en FP32. Para el perfil de precisión validado hay que usar FP32 o INT8.
- El paquete INT2 es experimental y sus resultados de precisión y runtime no están validados.
- El audio largo debe trocearse en silencios: decodificar una grabación completa como un único clip degrada la precisión y aumenta el consumo de memoria; usar segmentos de 15-20 s cortando en silencios, nunca ventanas fijas.
- El modelo transcribe, pero no informa del idioma detectado; la detección de idioma debe añadirse aparte.
- El exportador deshace el empaquetado ternario a un grafo denso: el paquete ONNX resultante no pesa 178 MB y el paquete INT8 de Redux suele ser mayor que el original, aunque bzip2 puede comprimirlo mejor.
- La licencia CC-BY-4.0 obliga a atribuir la autoría al usarlo o redistribuirlo.
- Los WER del proyecto miden sobre FLEURS sin puntuación ni mayúsculas y son mediciones propias; no son comparables con benchmarks publicados.
- El rendimiento en griego y maltés es notablemente peor que en español o inglés (WER de 49,46 % y 39,74 % en INT8, respectivamente).
- No se dispone de información sobre sesgos del modelo, ni sobre el dataset de entrenamiento original.

## Enlaces
- [Hugging Face: csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux](https://huggingface.co/csukuangfj/sherpa-onnx-nemo-parakeet-tdt-0.6b-redux)
- [Moondream Parakeet Redux](https://huggingface.co/moondream/parakeet-redux)
- [NVIDIA parakeet-tdt-0.6b-v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3)
