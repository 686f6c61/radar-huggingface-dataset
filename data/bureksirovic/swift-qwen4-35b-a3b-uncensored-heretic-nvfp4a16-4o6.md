# bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6

## Resumen

Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6 es una cuantizacion weight-only de tipo Four-Over-Six (4o6) del checkpoint BF16 OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic, que a su vez desciende de Qwen4-35B-A3B pasando por UkisAI Swift. Lo publica el usuario independiente bureksirovic y su proposito es reducir el peso en disco y en memoria de un modelo MoE multimodal (pipeline image-text-to-text) manteniendo intactos los tensores modificados por la edicion Heretic del modelo fuente. El resultado son 47 shards safetensors que suman 46,87 GB (43,66 GiB).

El modelo conserva la arquitectura Qwen4 MoE con 56.823.261.843 parametros totales segun los safetensors, aunque la nomenclatura comercial lo denomine "35B-A3B". La cuantizacion afecta solo a los pesos de los expertos enrutados (NVFP4 E2M1 con escalas E4M3 en bloques de 16, W4A16), mientras que las activaciones de experto se mantienen en BF16 y la tabla de embeddings PLE se pasa a FP8 E4M3. El resto de pesos se preserva del origen.

Es relevante ahora porque demuestra un flujo de cuantizacion NVFP4 sobre arquitectura Qwen4 MoE empaquetada con compressed-tensors y ejecutable en SGLang sobre GPUs Blackwell, lo que permite servir un modelo de este tamano en dos aceleradores con tensor parallelism 2, KV cache FP8 y decodificacion especulativa NEXTN.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos, multimodal image-text-to-text) |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1 con escalas E4M3 en bloques de 16 (expertos enrutados, W4A16); FP8 E4M3 (tabla PLE); BF16 (activaciones de experto y resto de pesos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, formato nvfp4-pack-quantized W4A16) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE de la familia Qwen4 con 40 capas que contienen expertos enrutados, ademas de expertos compartidos y proyecciones de atencion. La publicacion no aporta datos sobre el entrenamiento original (numero de tokens, composicion del dataset, fases de RLHF o DPO); esa informacion corresponderia al modelo base Qwen4-35B-A3B y no se incluye en la model card de esta cuantizacion.

La innovacion tecnica de esta release es exclusivamente el proceso de cuantizacion: se aplico una receta Four-Over-Six (4o6) sin datos de calibracion ni entrenamiento adicional. Los pesos de los expertos enrutados de las 40 capas se representan en NVFP4 E2M1 con escalas E4M3 por bloques de 16, las activaciones de experto quedan en BF16 (esquema W4A16) y la tabla de embeddings PLE n-gram se convierte a FP8 E4M3 con escala. Los 44 tensores modificados por la edicion Heretic se preservan byte a byte, incluidos expertos compartidos y proyecciones de atencion; tambien se conservan los 31 tensores de prediccion multi-token y los 333 tensores de vision. El pipeline de conversion uso los scripts quantize_46.py (capas 0-39), ple_fp8.py (tabla PLE) y build_checkpoint.py, con manifiesto de procedencia en quantize_manifest.json y verificacion mediante SHA256SUMS.

## Capacidades

- Generacion de texto y respuestas en streaming.
- Razonamiento multi-paso y decodificacion especulativa NEXTN (soporte de prediccion multi-token en los pesos).
- Tool calling / function calling en streaming, validado en las pruebas locales del autor.
- Salida en JSON estructurado.
- Vision: pipeline image-text-to-text con 333 tensores de vision preservados; se valido OCR de pagina unica en GPU.
- Capacidades multilingues: no disponibles en la informacion.
- Modo "uncensored / heretic": hereda los cambios de comportamiento de rechazo introducidos upstream, que reducen las negativas del modelo.
- Compatible con cuantizacion deteccion automatica en SGLang (metodo CompressedTensorsW4A16Nvfp4MoE).

## Casos de uso

- Servicio de inferencia multimodal en produccion: el checkpoint esta pensado para SGLang con deteccion automatica de cuantizacion, lo que permite desplegar un MoE multimodal con KV cache FP8 y tensor parallelism 2 en dos GPUs Blackwell.
- OCR y extraccion de datos de documentos: la validacion local confirma OCR de pagina unica en GPU, adecuado para digitalizar facturas, formularios o escaneos con salida JSON estructurada.
- Pipelines de agentes con tool calling: el soporte de tool calls en streaming permite integrar el modelo en orquestadores que encadenan llamadas a APIs externas y razonamiento multi-paso.
- Generacion de codigo asistida: al conservar los tensores de atencion y expertos compartidos del modelo fuente, mantiene las capacidades de generacion de codigo del Qwen4 base, con salida JSON para integrarse en CI/CD.
- Investigacion sobre cuantizacion NVFP4: la receta incluida y el manifiesto de conversion permiten reproducir el proceso y estudiar el impacto de W4A16 en un MoE de este tamano.
- Evaluacion de modelos sin censura: util para estudiar el comportamiento de rechazo y seguridad en modelos con edicion heretic, siempre con las advertencias de la seccion de limitaciones.
- Prototipado en entornos con memoria limitada: los 46,87 GB en disco reducen el requisito frente al BF16 original, facilitando pruebas en nodos de dos GPUs.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los benchmarks publicados del modelo fuente se ejecutaron en otras builds y que la precision, el throughput y la compatibilidad de hardware pueden variar. Solo se confirma que las pruebas locales de generacion de texto, tool calls en streaming, respuestas JSON y OCR de pagina unica tuvieron exito.

## Requisitos de hardware

- Peso en disco: 46,87 GB (43,66 GiB) en 47 shards safetensors; hay que sumar KV cache, buffers de runtime y CUDA graphs.
- VRAM estimada: no disponible de forma exacta; el autor valido con dos GPUs Blackwell y tensor parallelism 2, ademas de CPU offload de la tabla PLE y KV cache FP8.
- GPUs recomendadas: Blackwell (serie B200 o similar) segun la validacion del autor; no se confirma compatibilidad con A100, H100 ni RTX 4090.
- Consumer GPU: no disponible; el esquema NVFP4 y el runtime SGLang empleado apuntan a hardware Blackwell, no a GPUs de consumo convencionales.
- Despliegue: SGLang 0.5.24.dev1+gcd1dc28 (imagen lmsysorg/sglang con digest sha256:a574b8c4...), con deteccion automatica de cuantizacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (NVFP4A16-4o6) | 56.823.261.843 | no disponible | NVFP4 W4A16 + FP8 PLE | Apache 2.0 | 46,87 GB, validado en SGLang con 2 GPUs Blackwell |
| OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Modelo fuente, mayor peso en disco |
| AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6 | no disponible | no disponible | NVFP4 W4A16 | no disponible | Build estandar de referencia para los expertos enrutados |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | BF16 | no disponible | Modelo original de la familia, sin edicion heretic |

Los datos de parametros y contexto de las alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que el modelo hereda los cambios de comportamiento de rechazo de la edicion heretic upstream; es necesario evaluar sus respuestas en seguridad y precision antes de desplegarlo.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni benchmarks que lo cuantifiquen.
- La cuantizacion NVFP4 W4A16 puede degradar la precision respecto al BF16 original; el autor no aporta comparativas de calidad.
- Requiere un runtime que soporte la arquitectura Qwen4 MoE y el formato compressed-tensors nvfp4-pack-quantized W4A16; un runtime que espere ModelOpt W4A4 usa una representacion distinta.
- El repositorio incluye ficheros Python personalizados de tokenizer y processor; hay que revisar el codigo antes de habilitar trust_remote_code y fijar la revision utilizada.
- Compatibilidad de hardware limitada a lo validado (Blackwell + SGLang); no hay garantias en otras GPUs ni runtimes.
- Idiomas soportados y longitud de contexto no documentados, lo que dificulta planificar despliegues multilingues o de contexto largo.
- La release se preparo con asistencia de IA segun el propio autor; conviene verificar la integridad con sha256sum --strict -c SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6
- Modelo base: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic
- Revision BF16 de origen: https://huggingface.co/OS-Software/Swift-Qwen4-35B-A3B-Uncensored-Heretic/tree/957ef262b83d3512d6b193741c1046c667105d21
- Build NVFP4 estandar de referencia: https://huggingface.co/AdrienBrault/Swift-Qwen4-35B-A3B-NVFP4A16-4o6/tree/d2c6c8247b3f24f76fe19ed5aec0163b42a4b06b
- Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- UkisAI Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Licencia Apache 2.0: https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6/blob/main/LICENSE
- Aviso upstream: https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6/blob/main/NOTICE.txt
- Manifiesto de cuantizacion: https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6/blob/main/quantize_manifest.json
- Receta de conversion: https://huggingface.co/bureksirovic/Swift-Qwen4-35B-A3B-Uncensored-Heretic-NVFP4A16-4o6/tree/main/recipe
