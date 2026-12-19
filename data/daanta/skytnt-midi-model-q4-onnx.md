# Daanta/skytnt-midi-model-q4-onnx

## Resumen

`Daanta/skytnt-midi-model-q4-onnx` es una derivada cuantizada a 4 bits del modelo `skytnt/midi-model` de SkyTNT, un transformer de eventos MIDI disenado para generacion de musica simbolica. El repositorio no entrena ni modifica la arquitectura original: redistribuye los grafos ONNX en FP32 del modelo base convertidos a pesos de 4 bits mediante `com.microsoft::MatMulNBits`, reduciendo el peso total de 892,9 MiB a 142,9 MiB (un 84,0 % menos) y acelerando la inferencia en CPU.

El modelo original fue entrenado por SkyTNT sobre el `projectlosangeles/Los-Angeles-MIDI-Dataset` y utiliza un tokenizador v1 con `vocab_size=3239`. La derivada mantiene identicos los nombres y formas de los tensores de entrada/salida, el layout de la KV-cache y el `config.json`, por lo que funciona como sustituto directo en el runner ONNX oficial (`app_onnx.py`) y en pipelines de `onnxruntime` / `onnxruntime-web`.

Su relevancia actual radica en que permite ejecutar generacion de MIDI en CPU y, potencialmente, en navegador (WASM/WebGPU) con un consumo de disco y memoria muy reducido, algo relevante para demos interactivas y aplicaciones de musica generativa en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de eventos MIDI (dos grafos ONNX: `model_base` y `model_token`) |
| Parametros totales | no disponible (no se indica el recuento; el repo pesa 0,1 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit weight-only, block-wise (`MatMulNBits`, `block_size=128`, `is_symmetric=True`, `accuracy_level=4`) |
| Idiomas soportados | no disponible (modelo de musica simbolica, sin texto natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (un unico fichero por grafo, `use_external_data_format=False`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de eventos MIDI para generacion de musica simbolica, con un tokenizador v1 de `vocab_size=3239`. La derivada ONNX expone dos grafos: `onnx/model_base.onnx`, que procesa la secuencia de eventos MIDI (`x: int64 [batch, mid_seq, token_seq]`) con 12 capas de atencion (KV-cache `past_key_values.{0..11}` de forma `[batch, 16, past_seq, 64]`) y produce `hidden: float32 [batch, mid_seq, 1024]`; y `onnx/model_token.onnx`, que procesa la secuencia de tokens con 3 capas (KV-cache `[batch, 4, past_seq, 256]`) y devuelve logits `y: float32 [batch, token_seq1, 3239]`.

El entrenamiento original lo realizo SkyTNT sobre el `projectlosangeles/Los-Angeles-MIDI-Dataset`. Esta derivada no incluye reentrenamiento, fine-tuning ni cambios de arquitectura o tokenizador: solo aplica cuantizacion de pesos a 4 bits con `onnxruntime.quantization.matmul_nbits_quantizer.MatMulNBitsQuantizer` (onnxruntime 1.32.0). Embeddings, LayerNorms, activaciones y KV-cache permanecen en FP32. No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de musica simbolica en formato MIDI a partir de eventos de contexto.
- Generacion multi-pista (multi-track MIDI), segun la comprobacion informal del autor.
- Inferencia en CPU con `onnxruntime` (`CPUExecutionProvider`).
- Compatibilidad con `onnxruntime-web >= 1.18` por el uso de `com.microsoft::MatMulNBits` (no verificado en navegador por el autor).
- Sustituto directo de los ficheros ONNX FP32 del modelo base en el runner oficial `app_onnx.py`.
- No dispone de capacidades de texto natural, vision, audio, tool calling ni agentes.

## Casos de uso

- Composicion asistida en el navegador: el modelo puede cargarse con `onnxruntime-web` (WASM/WebGPU) para generar MIDI en el cliente sin servidor, gracias a los 142,9 MiB totales de pesos cuantizados.
- Demo interactiva de generacion musical: integrable en una web de tipo `skytnt/midi-composer` para producir secuencias MIDI a partir de un prompt simbolico con latencia aceptable en CPU.
- Prototipado de herramientas musicales en Python: carga directa con `onnxruntime.InferenceSession` sobre `model_base.onnx` y `model_token.onnx` para experimentar con generacion de eventos MIDI.
- Integracion en pipelines de datos musicales: generacion por lotes de MIDI en entornos sin GPU, aprovechando la reduccion de huella de disco y el uso de `CPUExecutionProvider`.
- Educacion y demostraciones offline: el tamano reducido permite distribuir el modelo en entornos con poco ancho de banda o almacenamiento limitado.
- Sustitucion directa en despliegues existentes: al mantener rutas, firmas de E/S y `config.json` identicos al modelo base, se puede reemplazar el FP32 por el Q4 en el runner `app_onnx.py` sin cambios de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. El autor reporta una comprobacion informal en CPU (Windows x64, Python `onnxruntime 1.32.0`, `CPUExecutionProvider`, 512 eventos por generacion, 3 prompts):

| Metrica | FP32 | Q4 ONNX | Mejora |
|---|---|---|---|
| Tiempo de carga | ~0,93 s | ~0,30 s | ~3,1x |
| Tiempo de generacion (512 eventos) | ~25,4 s | ~9,1 s | ~2,8x |
| Tamano total de pesos | 892,9 MiB | 142,9 MiB | -84,0 % |

La comprobacion de cordura indica que la estructura multi-pista y la generacion de notas se mantuvieron intactas en las 3 ejecuciones. No es una evaluacion musical formal ni un benchmark de calidad percibida.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma oficial; el repo ocupa 0,1 GB y los pesos cuantizados suman 142,9 MiB, por lo que la huella en memoria es reducida.
- GPU recomendadas: no se especifican; el autor solo ha verificado ejecucion en CPU (`CPUExecutionProvider`).
- Cabe en GPU consumer: no verificado; el modelo esta pensado para CPU y, potencialmente, navegador.
- Opciones de despliegue: `onnxruntime` (Python), `onnxruntime-web >= 1.18` (WASM/WebGPU, no verificado), runner oficial `SkyTNT/midi-model` (`app_onnx.py`).
- Latencia y throughput: ~9,1 s para 512 eventos en CPU (Windows x64, onnxruntime 1.32.0); no se reportan datos de GPU ni de navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Daanta/skytnt-midi-model-q4-onnx` | no disponible | no disponible | ONNX Q4 (`MatMulNBits`) | Apache-2.0 | Derivada cuantizada, 142,9 MiB totales |
| `skytnt/midi-model` (FP32) | no disponible | no disponible | ONNX FP32 | Apache-2.0 | Modelo base original, 892,9 MiB totales |
| Otros modelos de generacion MIDI | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad musical respecto al FP32; el autor solo ha realizado una comprobacion informal de cordura, no una evaluacion musical formal.
- La ejecucion en navegador (WASM/WebGPU con `onnxruntime-web >= 1.18`) no ha sido verificada en este repositorio.
- No se dispone de datos sobre sesgos, alucinaciones o limitaciones de contexto del modelo base.
- El modelo es de musica simbolica (MIDI); no procesa texto natural ni otros dominios.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda citar el trabajo original de SkyTNT y conservar el aviso de licencia.
- El autor no ofrece garantias sobre el rendimiento en produccion ni sobre la fidelidad de la generacion tras la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daanta/skytnt-midi-model-q4-onnx
- Modelo base: https://huggingface.co/skytnt/midi-model
- Repositorio GitHub original: https://github.com/SkyTNT/midi-model
- Demo oficial: https://huggingface.co/spaces/skytnt/midi-composer
- Dataset de entrenamiento: https://huggingface.co/datasets/projectlosangeles/Los-Angeles-MIDI-Dataset
