# amd/Qwen4-35B-A3B-int4-gs32-GGUF

## Resumen

Qwen4-35B-A3B-int4-gs32-GGUF es un repositorio publicado por AMD que contiene el export ONNX de Qwen4-35B-A3B (checkpoint de Alibaba Cloud, 35 000 millones de parámetros totales y 3 000 millones activos en arquitectura MoE) reempaquetado sin pérdida en un único archivo GGUF de 40,9 GB. El archivo está pensado para el runtime `ryzenai-corelib` de AMD sobre NPU Ryzen AI y para builds de FastFlowLM que lo utilicen, no para el ecosistema GGUF convencional.

La relevancia de este artefacto es de infraestructura más que de modelado: demuestra un camino de despliegue de un MoE de 35B en cuantización int4 (bloque 32, escala FP16, sin punto cero) sobre hardware AMD Ryzen AI, incluyendo tipos de tensor propietarios como `FP8_E4M3` para la tabla n-gram (PLE). No es un modelo nuevo ni afinado: los pesos no se reentrenaron ni se ajustaron, solo se cuantizaron a int4 y se repackearon.

El vision encoder no está incluido en este archivo, y el GGUF no carga en llama.cpp, Ollama ni LM Studio, lo que restringe su uso al runtime de AMD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con routers, expertos compartidos y enrutados, y tabla n-gram PLE; export ONNX reempaquetado a GGUF |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 (bloque 32, escala FP16, sin punto cero) repackeado como Q4_0; embeddings en F16; tabla n-gram en FP8_E4M3 (tipo propietario "AMD8") |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (un único archivo, 40 946 126 656 bytes) + tokenizer.json (19 989 333 bytes) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B parámetros totales y 3B activos, desarrollado por Alibaba Cloud. La arquitectura incluye routers, expertos compartidos y expertos enrutados, `lm_head`, parámetros alpha y beta (propios de mecanismos de atención con decaimiento o lineal), y una tabla n-gram PLE (probablemente positional/pattern language embedding) almacenada en FP8 E4M3.

El proceso de este repositorio no implica entrenamiento: AMD cuantizó el checkpoint original a int4 con bloque de 32 y escala FP16 sin punto cero en un export ONNX (`amd/Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32`), y después `ryzenai-corelib` (script `models/tools/OnnxToGguf.py`, commit `17f72ae6d`) reempaquetó ese export en un único GGUF, repackeando las matrices int4 como Q4_0 sin modificar escalas ni códigos. Las ganancias de normalización, los taps de convolución y las constantes de hash de n-gram se almacenan con la nomenclatura Q4_0 de corelib. En host, corelib produce logits idénticos bit a bit a los del export ONNX. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generación de texto autoregresiva en el runtime `ryzenai-corelib` (API 0.231 o posterior, necesario para el tipo `FP8_E4M3`).
- Razonamiento y generación de código: capacidades heredadas del checkpoint Qwen4-35B-A3B, aunque la model card de este repo no las detalla.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: no incluidas en este archivo (el vision encoder no está presente).
- Ejecución en NPU Ryzen AI mediante `ryzenai-corelib`; integración con FastFlowLM bajo el tag `qwen4-core:35b-a3b`.

## Casos de uso

- Inferencia local en PC con NPU Ryzen AI: usar `ryzenai-corelib run qwen4 --weights Qwen4-35B-A3B-int4-gs32.gguf "..." -n 64` para ejecutar un MoE de 35B (3B activos) en hardware AMD con aceleración NPU, aprovechando la cuantización int4 para reducir huella de memoria.
- Integración en FastFlowLM: desplegar el modelo con el tag `qwen4-core:35b-a3b` en aplicaciones de escritorio que ya usan el runtime de AMD, sin necesidad de convertir pesos ni gestionar múltiples archivos ONNX.
- Sustitución de pipelines ONNX multi-archivo: para callers que cargan un único archivo, este GGUF reemplaza los tres ONNX del export (`text.onnx`, `embedding.onnx`, `engram.onnx`) manteniendo logits idénticos bit a bit en host.
- Prototipado de asistentes de texto en entornos AMD: al ser un MoE con 3B activos, el coste por token es menor que el de un denso de 35B, adecuado para chat interactivo en local con latencia moderada.
- Evaluación de cuantización int4 gs32: como referencia reproducible para medir el impacto de la cuantización int4 (bloque 32, escala FP16) frente al checkpoint fp16 en tareas de generación.
- Base para builds personalizados de ryzenai-corelib: el repo documenta el comando exacto de conversión (`OnnxToGguf.py`) y los tipos de tensor implicados, útil para ingenieros que necesiten reproducir o adaptar el pipeline a otros checkpoints Qwen4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo GGUF pesa 40,9 GB, por lo que se necesita al menos ~41 GB de memoria accesible (RAM del sistema o memoria unificada en plataformas Ryzen AI con NPU); no se dispone de cifras de overhead del runtime.
- GPU recomendadas: no aplica directamente; el runtime objetivo es NPU Ryzen AI (AMD). No se especifican modelos de GPU compatibles.
- Cabe en GPU consumer: no disponible; el formato no carga en llama.cpp, Ollama ni LM Studio, por lo que no es desplegable en el stack GGUF habitual sobre RTX 4090 u otras consumer.
- Opciones de despliegue: `ryzenai-corelib` (API 0.231+) y builds de FastFlowLM que lo integren. No compatible con vLLM, llama.cpp, Ollama, LM Studio ni TGI en el estado descrito.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Runtime | Licencia |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-int4-gs32-GGUF (este) | 35B totales / 3B activos | no disponible | GGUF con tipos AMD (Q4_0, FP8_E4M3) | ryzenai-corelib, FastFlowLM | Apache-2.0 |
| Qwen4-35B-A3B (checkpoint original) | 35B / 3B activos | no disponible | safetensors (formato estándar) | Transformers, vLLM, etc. | Apache-2.0 |
| amd/Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32 (export ONNX) | 35B / 3B activos | no disponible | ONNX multi-archivo (text, embedding, engram) | ONNX Runtime / ryzenai-corelib | Apache-2.0 |

La diferencia clave frente a los otros dos artefactos es el empaquetado en un único archivo GGUF para callers de corelib; frente al checkpoint original, añade la cuantización int4 y elimina el vision encoder.

## Limitaciones y advertencias

- Incompatibilidad de runtime: el archivo no carga en llama.cpp, Ollama ni LM Studio porque contiene el tipo de tensor propietario `FP8_E4M3` ("AMD8") que esos lectores GGUF no reconocen.
- Requiere `ryzenai-corelib` con soporte de `FP8_E4M3` (API 0.231 o posterior); versiones anteriores fallarán al cargar.
- Sin vision encoder: las capacidades multimodales del checkpoint original no están disponibles en este archivo.
- Pesos cuantizados a int4 (bloque 32, sin punto cero): puede haber degradación de calidad frente al checkpoint fp16, aunque no se han publicado benchmarks que la cuantifiquen.
- Idiomas soportados no documentados en este repositorio; consultar la model card de Qwen/Qwen4-35B-A3B.
- Riesgo de alucinación y sesgos: no documentados específicamente para este artefacto; heredados del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero el copyright de Qwen4 es de Alibaba Cloud (2026) y el archivo incluye el `LICENSE` original.
- Huella de memoria alta (~41 GB de archivo) para un MoE de 3B activos: el ahorro computacional no se traduce en ahorro de memoria en disco ni de carga.
- Fecha de creación del repositorio: 2026-12-10; descargas y likes muy bajos (2 descargas, 0 likes), lo que indica un artefacto poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/amd/Qwen4-35B-A3B-int4-gs32-GGUF
- Export ONNX base: https://huggingface.co/amd/Qwen4-35B-A3B-fp16-ve-fp16-int4-rtn-gs32
- Checkpoint original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
