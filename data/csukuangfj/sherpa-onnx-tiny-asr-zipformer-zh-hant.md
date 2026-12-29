# csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant

## Resumen

csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant es un paquete de modelos ONNX para reconocimiento automatico del habla (ASR) en chino, derivado del checkpoint chino de TelegramMessenger/TinyASR. Lo publica csukuangfj, mantenedor del proyecto sherpa-onnx (k2-fsa), que exporta los grafos FP32 del encoder, decoder y joiner a ONNX y genera variantes cuantizadas en INT8 mediante cuantizacion dinamica de ONNX Runtime.

El modelo resuelve la necesidad de inferencia ASR local y ligera en produccion: al distribuirse como ficheros ONNX con el decoder recurrente en FP32 y el encoder y el joiner en INT8, puede ejecutarse en CPU y en dispositivos con recursos limitados sin depender de frameworks de entrenamiento. Es relevante porque permite integrar reconocimiento de voz en chino en aplicaciones de escritorio, moviles o servidores sin GPU mediante las bindings nativas de sherpa-onnx.

El paquete ocupa 0,3 GB, esta etiquetado para el idioma chino (`zh`) con variante hant (chino tradicional segun el nombre del repositorio), se publica bajo licencia GPL-3.0 y toma como base el modelo TelegramMessenger/TinyASR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (encoder-decoder con joiner tipo transducer) exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio no especificada) |
| Tipos de cuantizacion | FP32 (`decoder.onnx`) e INT8 dinamica de ONNX Runtime (`encoder.int8.onnx`, `joiner.int8.onnx`) |
| Idiomas soportados | chino (`zh`); el nombre del repo indica variante hant |
| Licencia | GPL-3.0 |
| Formato de pesos | ONNX (`encoder.int8.onnx`, `decoder.onnx`, `joiner.int8.onnx`) y `tokens.txt` |

## Arquitectura y entrenamiento

La arquitectura es Zipformer, un encoder basado en atencion con estructura de transducer (encoder, decoder y joiner), caracteristica de los modelos ASR de la familia k2-fsa/sherpa-onnx. El repositorio no incluye el encoder y el joiner en FP32: el exportador `scripts/tiny_asr/export_onnx.py` genera los grafos ONNX y aplica cuantizacion dinamica de ONNX Runtime para producir los ficheros `*.int8.onnx`, mientras que el decoder recurrente se mantiene en FP32 (`decoder.onnx`). El paquete tambien convierte el `tokens.json` original en `tokens.txt`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El checkpoint de origen es el `model.dequantized.safetensors` en FP32 de TelegramMessenger/TinyASR, con SHA-256 `f875fb6aae8cde09a5df1f503e88560db878f52d5c324ba59590c3938f0bdb15`. La model card indica que el audio de prueba se convirtio a PCM de 16 bits a partir de Google FLEURS (CC BY 4.0).

## Capacidades

- Reconocimiento automatico del habla en chino (`zh`) a partir de audio codificado en PCM de 16 bits.
- Inferencia nativa mediante sherpa-onnx, con soporte de TinyASR Zipformer incorporado en el PR 4641 del repositorio k2-fsa/sherpa-onnx.
- Ejecucion en CPU con modelos ONNX cuantizados en INT8, lo que reduce el consumo de memoria y el coste de computo.
- Salida de transcripciones como texto a partir de la secuencia de tokens definida en `tokens.txt`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio bidireccional ni modo de pensamiento.
- No se documentan capacidades multilingues: el modelo esta etiquetado unicamente para chino.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: el paquete ONNX con encoder y joiner INT8 permite transcribir audio en chino en equipos sin GPU usando las bindings de sherpa-onnx, reduciendo la huella de memoria frente a los pesos FP32.
- Subtitulado offline de contenido en chino: al ser un modelo ligero y ejecutable en CPU, puede integrarse en pipelines de procesamiento de video para generar subtitulos sin depender de servicios en la nube.
- Asistentes de voz embebidos: el formato ONNX y la cuantizacion INT8 facilitan el despliegue en dispositivos con recursos limitados, como placas embebidas o moviles, siempre que el entorno disponga de una build de sherpa-onnx con soporte TinyASR Zipformer.
- Dictado y notas por voz: la inferencia local evita enviar audio a servidores externos, lo que resulta adecuado para aplicaciones que priorizan la privacidad del usuario.
- Procesamiento por lotes de grabaciones: el modelo puede ejecutarse en CPU para transcribir archivos de audio de forma asincrona en servidores sin GPU, con la cuantizacion INT8 reduciendo el coste por hora de procesamiento.
- Investigacion en ASR y experimentos de reconocimiento en chino: al estar los grafos exportados a ONNX y documentarse el SHA-256 del checkpoint de origen, el paquete sirve como referencia reproducible para comparar variantes cuantizadas frente a FP32.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete esta orientado a inferencia en CPU con ONNX Runtime.
- GPU recomendadas: no disponibles; no se documenta ejecucion en GPU para este paquete.
- Compatibilidad con GPU de consumo: no documentada. El uso previsto es sherpa-onnx en CPU.
- Tamanos de memoria: el repositorio ocupa 0,3 GB; los ficheros INT8 de encoder y joiner reducen el peso frente a los grafos FP32, mientras que el decoder se mantiene en FP32.
- Opciones de despliegue: sherpa-onnx (nativo, con soporte TinyASR Zipformer a partir del PR 4641); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant | ASR Zipformer ONNX (INT8/FP32) | no disponible | no disponible | no disponible | GPL-3.0 | Hugging Face, paquete de 0,3 GB |
| TelegramMessenger/TinyASR | ASR Zipformer (checkpoint base) | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (checkpoints FP32 y dequantized) |
| Otros modelos ASR de sherpa-onnx | ASR (varias arquitecturas) | no disponible | no disponible | no disponible | no disponible en la informacion | GitHub k2-fsa/sherpa-onnx |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se documenta; en ASR, la calidad depende de las condiciones acusticas del audio de entrada.
- Limitaciones de idioma: el modelo esta etiquetado solo para chino (`zh`), con variante hant segun el nombre del repositorio, aunque el audio de prueba citado proviene del conjunto `cmn_hans_cn` de FLEURS.
- Licencia: GPL-3.0, con implicaciones copyleft para su distribucion e integracion en productos; conviene revisar el fichero LICENSE del repositorio y la licencia del modelo base.
- Requisito de runtime: la inferencia nativa exige una build de sherpa-onnx con soporte TinyASR Zipformer (PR 4641), por lo que versiones anteriores no cargaran estos ficheros.
- Configuracion de ficheros: el paquete INT8 mantiene el decoder en FP32; debe usarse `decoder.onnx` junto con `encoder.int8.onnx` y `joiner.int8.onnx`.
- Despliegue en GPU: no se documenta soporte de ejecucion en GPU para este paquete ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-tiny-asr-zipformer-zh-hant
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint FP32 de origen: https://huggingface.co/TelegramMessenger/TinyASR/blob/7a22af6ecb5b28aab96afb92be6b528b079a4d7d/checkpoints/float32/zh/model.dequantized.safetensors
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- PR de soporte TinyASR Zipformer: https://github.com/k2-fsa/sherpa-onnx/pull/4641
- Dataset Google FLEURS: https://huggingface.co/datasets/google/fleurs
