# bluekds/cohere-transcribe-2.0-nano-onnx

## Resumen

`bluekds/cohere-transcribe-2.0-nano-onnx` es una conversión a ONNX con cuantización int8 del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0-nano`, publicada por el desarrollador independiente bluekds. El repositorio no contiene pesos nuevos ni ajuste fino: los pesos son los originales de Cohere, transformados a grafos ONNX y cuantizados para su uso en CPU y GPU NVIDIA. Su función es servir como motor de dictado en coreano para soritype, una aplicación push-to-talk para Windows que descarga estos ficheros durante la instalación.

La relevancia de esta ficha es acotada: no es un modelo nuevo, sino un artefacto de despliegue derivado. Resulta útil para quien necesite ejecutar el modelo base de Cohere en entornos sin PyTorch, con requisitos de memoria reducidos (dos paquetes de aproximadamente 560 MB y 495 MB) y con cuantización int8 verificable mediante hash SHA-256. El modelo trabaja únicamente en coreano y no ha recibido entrenamiento adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo transformer (según el modelo base CohereLabs/cohere-transcribe-2.0-nano); grafos ONNX separados: encoder+projector y decoder+LM head con KV cache |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (CPU); int8 con MatMulNBits block 32 + operaciones fp16 (GPU CUDA); 48 matrices `down_proj` de la FFN del encoder mantenidas en fp32 |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX dentro de archivos zip (`onnx/int8.zip` y `onnx/gpu_int8.zip`), con `encoder.onnx`, `decoder.onnx`, `mel_filters.npy`, `vocab.json`, `LICENSE.txt` y `NOTICE.txt` |

## Arquitectura y entrenamiento

El modelo base es un sistema de reconocimiento automático del habla con arquitectura encoder-decoder. La conversión reorganiza los grafos en dos unidades: una que agrupa encoder y projector, y otra que agrupa decoder y LM head con entradas y salidas de KV cache. No se ha realizado entrenamiento adicional; el autor indica explícitamente que únicamente se ha convertido a ONNX y cuantizado.

Las modificaciones técnicas documentadas son tres. Primero, cuantización dinámica int8 de los pesos, con la excepción de 48 matrices `down_proj` de la FFN del encoder (las 24 capas), que se dejan en fp32 porque cuantizarlas todas provoca errores al transcribir números en hangul; el `NOTICE.txt` dentro del zip menciona "layers 16-23", pero el autor aclara que en realidad son las 24 capas. Segundo, en la variante GPU se sustituyen las convoluciones 1×1 del encoder por multiplicaciones matriciales equivalentes, lo que evita el tiempo de preparación de cuDNN cuando la longitud del audio varía entre locuciones. Tercero, `mel_filters.npy` y `vocab.json` se extraen del processor y tokenizer originales. El token de fin de secuencia es EOS = 3 y el prompt del decoder tiene 6 tokens.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano, con salida de texto.
- Transcripción de audio de duración variable, con KV cache en el decoder.
- Ejecución en CPU mediante ONNX Runtime con cuantización int8 dinámica.
- Ejecución en GPU NVIDIA (CUDA) con pesos int8 MatMulNBits y operaciones fp16.
- Dictado push-to-talk integrado en la aplicación soritype para Windows.
- No se documentan capacidades de traducción, diarización, timestamps, tool calling ni agentes.

## Casos de uso

- Dictado de escritorio en Windows: soritype descarga estos modelos al instalarse y los usa como motor de transcripción push-to-talk; la variante `gpu_int8` reduce la latencia en equipos con GPU NVIDIA y la variante `int8` cubre equipos solo con CPU.
- Transcripción de notas de voz en coreano en entornos sin PyTorch: al estar en ONNX, puede integrarse en servicios o aplicaciones nativas que solo dispongan de ONNX Runtime.
- Despliegue en equipos con memoria limitada: los paquetes de 560 MB (CPU) y 495 MB (GPU) permiten ejecutar el modelo en máquinas modestas sin cargar el checkpoint completo en fp32.
- Verificación de integridad en pipelines de distribución: los SHA-256 publicados permiten comprobar que los ficheros descargados coinciden con los de la release `models-v2` de GitHub.
- Evaluación comparativa de cuantización: el autor reporta un WER de caracteres del 4,46 % en FLEURS coreano para la variante GPU, lo que sirve como referencia para medir el impacto de la cuantización en otras configuraciones.
- Integración en aplicaciones de accesibilidad o productividad que requieran entrada por voz en coreano con un modelo de licencia Apache 2.0 y sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FLEURS coreano (WER de caracteres) | 4,46 % | Variante `gpu_int8`; el autor indica que es igual antes y después de sustituir las convoluciones 1×1 por matmuls; 3 de 368 frases difieren en una palabra |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible de forma explícita; los paquetes ocupan 559.952.572 bytes (CPU int8) y 495.289.830 bytes (GPU int8), por lo que la huella en memoria es del orden de cientos de MB más el overhead de ONNX Runtime.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para la variante `gpu_int8`; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible; al ser un modelo de tamaño nano es plausible que quepa en GPU de consumo, pero no hay datos publicados que lo confirmen.
- Opciones de despliegue: ONNX Runtime (CPU o CUDA); la aplicación soritype gestiona la descarga y ejecución. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| bluekds/cohere-transcribe-2.0-nano-onnx | no disponible | no disponible | coreano | Apache 2.0 | ONNX int8 |
| CohereLabs/cohere-transcribe-2.0-nano (base) | no disponible | no disponible | no disponible en esta ficha | Apache 2.0 (según el derivado) | pesos originales (no especificado) |
| Otras alternativas ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos ASR de referencia como Whisper u otros.

## Limitaciones y advertencias

- Solo soporta coreano; no hay evidencia de funcionamiento en otros idiomas.
- No se ha realizado ajuste fino: los errores del modelo base se heredan íntegramente.
- La cuantización int8 introduce degradación; el autor documenta que cuantizar las 48 matrices `down_proj` del encoder provoca errores al transcribir números en hangul, motivo por el que se mantienen en fp32.
- El `NOTICE.txt` incluido en los zips contiene una descripción inexacta ("layers 16-23" en lugar de las 24 capas); los hashes están fijados y el texto no se corrigió.
- El repositorio no está afiliado ni respaldado por Cohere, según indica el propio autor.
- No se documentan detalles de contexto máximo, latencia ni requisitos mínimos de hardware; deben verificarse en el código de soritype antes de usarlo en producción.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse los avisos de licencia y atribución incluidos en los zips.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bluekds/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Proyecto soritype: https://github.com/bluekds/soritype
- Release de modelos `models-v2`: https://github.com/bluekds/soritype/releases/tag/models-v2
