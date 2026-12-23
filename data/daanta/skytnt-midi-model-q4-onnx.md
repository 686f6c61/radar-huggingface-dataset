# Daanta/skytnt-midi-model-q4-onnx

## Resumen

`Daanta/skytnt-midi-model-q4-onnx` es una derivada cuantizada a 4 bits en formato ONNX del modelo `skytnt/midi-model`, un transformer de eventos MIDI para generacion de musica simbolica creado originalmente por SkyTNT. No es un modelo de lenguaje: su dominio es la generacion de archivos MIDI multi-pista, y esta version redistribuye unicamente los pesos cuantizados con el operador `com.microsoft::MatMulNBits` para reducir el peso del repositorio un 84 % (de 892,9 MiB en FP32 a 142,9 MiB) y acelerar la inferencia en CPU.

La relevancia practica de esta ficha radica en que permite ejecutar generacion de MIDI 100 % en cliente, tanto en Python con `onnxruntime` como en navegador con `onnxruntime-web` (WebGPU/WASM), sin subir datos a un servidor. El autor original disena la arquitectura, el tokenizador y el entrenamiento; Daanta solo aplica cuantizacion post-entrenamiento sin reentrenamiento ni cambios estructurales.

El modelo base se entrena sobre el dataset `projectlosangeles/Los-Angeles-MIDI-Dataset` y se distribuye bajo licencia Apache-2.0. El repositorio tiene 54 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de eventos MIDI en dos grafos ONNX (`model_base.onnx` y `model_token.onnx`); 12 capas en el grafo base y 3 en el grafo de token |
| Parametros totales | No disponible de forma explicita; el repo pesa 142,9 MiB en Q4 frente a 892,9 MiB en FP32 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el grafo base usa `past_key_values` con 12 capas y `past_seq` variable, y el grafo de token con 3 capas |
| Tipos de cuantizacion | 4 bits weight-only block-wise (`com.microsoft::MatMulNBits`), `block_size=128`, `is_symmetric=True`, `accuracy_level=4`; embeddings, LayerNorms, activaciones y KV-cache permanecen en FP32 |
| Idiomas soportados | No disponible (modelo de musica simbolica, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos autocontenidos, `use_external_data_format=False`) |

## Arquitectura y entrenamiento

El modelo es un transformer de eventos MIDI que opera sobre una secuencia de eventos simbolicos con un vocabulario de `vocab_size=3239` (tokenizador v1). La inferencia se divide en dos grafos ONNX: `model_base.onnx`, que procesa la secuencia de eventos MIDI con 12 capas de atencion (KV-cache de forma `[batch, 16, past_seq, 64]` y salida `hidden` de dimension 1024), y `model_token.onnx`, que procesa la secuencia de tokens con 3 capas (KV-cache `[batch, 4, past_seq, 256]`) y produce logits de dimension 3239. El grafo base consume `x: int64 [batch, mid_seq, token_seq]` y el grafo de token consume `hidden: float32 [batch, states, 1024]` junto con `x: int64 [batch, token_seq]`.

El entrenamiento original se realizo sobre el `Los-Angeles-MIDI-Dataset` de Project Los Angeles. No se dispone de informacion sobre el numero de tokens, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO; el autor de esta derivada no realizo reentrenamiento ni fine-tuning, solo cuantizacion post-entrenamiento con `MatMulNBitsQuantizer` de `onnxruntime 1.32.0`. La innovacion tecnica de esta version es precisamente la cuantizacion 4-bit weight-only con `block_size=128` y `accuracy_level=4`, que reduce el peso de `model_base.onnx` de 783,0 MiB a 116,8 MiB (-85,1 %) y el de `model_token.onnx` de 110,0 MiB a 26,1 MiB (-76,3 %), manteniendo identicos los nombres y formas de tensores, el layout de KV-cache y el `config.json`.

## Capacidades

- Generacion de musica simbolica en formato MIDI multi-pista.
- Control de instrumentos y BPM mediante presets o parametros de entrada.
- Generacion de eventos MIDI con estructura multi-track (verificado en smoke test con 512 eventos por generacion).
- Ejecucion en navegador 100 % en cliente con `onnxruntime-web` (WebGPU y WASM).
- Ejecucion en Python con `onnxruntime` en `CPUExecutionProvider`.
- Compatibilidad drop-in con el runner ONNX upstream (`app_onnx.py` de `SkyTNT/midi-model`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues de texto, al no ser un modelo de lenguaje.

## Casos de uso

- Generador de MIDI en navegador: integrar los dos grafos ONNX en una web con `onnxruntime-web` para que el usuario genere archivos `.mid` sin enviar datos al servidor; el modelo pesa 142,9 MiB y se cachea en el almacenamiento del navegador.
- Herramienta de composicion asistida offline: cargar los grafos en una aplicacion de escritorio con Python y `onnxruntime` para generar bocetos musicales multi-pista a partir de presets de instrumentos y BPM.
- Prototipado musical en entornos sin GPU: la cuantizacion 4-bit reduce el coste de CPU y permite generar 512 eventos en torno a 9,1 s en un equipo Windows x64, adecuado para iteracion rapida en portatiles.
- Educacion musical y demos interactivas: desplegar el modelo en una pagina estatica para mostrar generacion simbolica en tiempo real sin infraestructura backend.
- Pipeline de aumento de datos musicales: generar variaciones MIDI sinteticas para entrenar o evaluar otros modelos de musica, aprovechando la licencia Apache-2.0 y el bajo peso del repo.
- Integracion en plugins o DAWs ligeros: sustituir los ONNX FP32 upstream por estos Q4 como drop-in en el runner `app_onnx.py` para reducir el tamano de distribucion un 84 % sin cambiar el codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks formales en la informacion disponible. El autor reporta un smoke test local en CPU (Windows x64, `onnxruntime 1.32.0`, `CPUExecutionProvider`, 512 eventos por generacion, 3 prompts):

| Metrica | FP32 upstream | Q4 ONNX | Mejora |
|---|---|---|---|
| Tiempo de carga | ~0,93 s | ~0,30 s | ~3,1x |
| Tiempo de generacion (512 eventos) | ~25,4 s | ~9,1 s | ~2,8x |
| Tamano total de pesos | 892,9 MiB | 142,9 MiB | -84,0 % |

El autor indica explicitamente que se trata de una comprobacion informal de cordura y no de un benchmark de calidad musical ni de escucha humana. La estructura multi-track y la generacion de notas se mantuvieron intactas en las 3 ejecuciones.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al ejecutarse en `CPUExecutionProvider` y en navegador, no requiere GPU dedicada. Los pesos Q4 ocupan 142,9 MiB y las activaciones y KV-cache permanecen en FP32.
- GPU recomendadas: no se especifican; el autor verifico ejecucion en CPU y en navegador con WebGPU/WASM (`onnxruntime-web@1.29.0`).
- Cabe en cualquier GPU consumer y en CPU sin GPU dedicada, dado el tamano reducido del modelo.
- Opciones de despliegue: `onnxruntime` en Python (`CPUExecutionProvider`), `onnxruntime-web` en navegador (WebGPU/WASM), y el runner upstream `app_onnx.py` de `SkyTNT/midi-model`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: ~9,1 s para 512 eventos en CPU Windows x64 con `onnxruntime 1.32.0`; ~0,30 s de carga. No se reportan cifras para WebGPU ni para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `Daanta/skytnt-midi-model-q4-onnx` | 142,9 MiB (Q4) | No disponible (`past_seq` variable) | ONNX Q4 | Apache-2.0 | Derivada cuantizada, drop-in del upstream |
| `skytnt/midi-model` (FP32) | 892,9 MiB | No disponible | ONNX FP32 | Apache-2.0 | Modelo original, misma arquitectura y tokenizador |
| Otros modelos de generacion MIDI | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparativa con datos solidos es frente al modelo base upstream: misma arquitectura, mismo tokenizador (`vocab_size=3239`), mismos nombres de tensor, pero 84 % menos peso y ~2,8x mas rapido en CPU.

## Limitaciones y advertencias

- La evaluacion de calidad musical es informal; no hay benchmark perceptual ni de escucha humana que valide la fidelidad tras la cuantizacion 4-bit.
- La cuantizacion weight-only 4-bit puede introducir degradacion en la calidad de generacion respecto al FP32; el autor solo verifica que no hay colapso estructural en 3 prompts.
- No es un modelo de lenguaje: no soporta texto, tool calling, agentes, vision ni audio.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre sesgos musicales concretos.
- El contexto maximo no esta documentado; la longitud de `past_seq` y `mid_seq` depende del runner y de la memoria disponible.
- Riesgo de alucinacion en el sentido de generacion de eventos MIDI incoherentes o no musicales; no hay metrica publicada al respecto.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda citar el trabajo original de SkyTNT y conservar el aviso de licencia.
- El repositorio tiene muy poca traccion (54 descargas, 0 likes) y fue creado en diciembre de 2026; no hay garantia de mantenimiento.
- El modelo depende de `onnxruntime >= 1.32.0` para el operador `MatMulNBits`; versiones anteriores pueden no cargar los grafos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daanta/skytnt-midi-model-q4-onnx
- Modelo base: https://huggingface.co/skytnt/midi-model
- Repositorio GitHub original: https://github.com/SkyTNT/midi-model
- Demo oficial (Space): https://huggingface.co/spaces/skytnt/midi-composer
- Dataset de entrenamiento: https://huggingface.co/datasets/projectlosangeles/Los-Angeles-MIDI-Dataset
- Demo en navegador (MiniTools): https://minitools.co.kr/tools/AiMidiGen
- Perfil del autor original en GitHub: https://github.com/SkyTNT
