# AXERA-TECH/Qwen3.6-35B-A3B-AX8860-SGLang

## Resumen

Qwen3.6-35B-A3B-AX8860-SGLang es un paquete de despliegue publicado por AXERA-TECH que adapta el modelo Qwen3.6-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parametros totales y 3.000 millones activos, segun la nomenclatura del nombre) para su ejecucion sobre la NPU Axera AX8860 usando el motor de inferencia SGLang. El repositorio no contiene pesos completos: su tamano es de 0,2 GB y su funcion es distribuir caches precompilados del compilador axnn 9.0, scripts de importacion y un lanzador de servidor compatible con la API de OpenAI.

La relevancia de esta publicacion es que demuestra la viabilidad de servir un modelo MoE de gran tamano en hardware de borde (edge) dedicado, con cuantizacion NVFP4 (W4A16, group size 16) en las proyecciones de atencion, los expertos y el `lm_head`, manteniendo el codificador de vision y la cache KV en BF16. Se reportan 80,09 tokens/s en decodificacion y un TTFT de 364,62 ms con la pila optimizada sobre una placa AX8860.

La ficha se centra en lo que la informacion disponible permite afirmar: el empaquetado, el rendimiento medido y los requisitos de despliegue. Los detalles de entrenamiento, composicion del dataset y evaluaciones del modelo base Qwen3.6-35B-A3B no se incluyen en la model card de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con codificador de vision; inferencia sobre NPU AX8860 con SGLang |
| Parametros totales | 35B (segun denominacion del modelo) |
| Parametros activos | 3B (segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 W4A16 con group size 16 (atencion, expertos y `lm_head`); BF16 para vision y cache KV |
| Idiomas soportados | no disponible |
| Licencia | BSD-3-Clause |
| Formato de pesos | AXModel (compilado para axnn 9.0) y pesos NVFP4 alojados en LLM-cp-depot; no se distribuyen safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El repositorio no documenta el proceso de entrenamiento del modelo base. Lo que si describe es la ruta de compilacion y despliegue: el modelo se ejecuta sobre la NPU AX8860 mediante el stack axnn 9.0 (con AXCL 1.2.0), y las proyecciones de atencion, las capas de expertos y el `lm_head` se cuantizan a NVFP4 en formato W4A16 con group size 16, mientras que el codificador de vision y la cache KV de servicio permanecen en BF16. El codificador de vision opera con una rejilla fija de 512x512 que produce 256 tokens de imagen.

Se distribuyen dos pilas de caches precompilados: `c1af9455` (release de axnn 9.0, con entradas de otros modelos) y `e575653c` (conjunto de kernels auditado para la pila mas rapida). El repositorio incluye un manifiesto de artefactos (`artifact-manifest.json`) con revision del checkpoint, sumas de verificacion y recuento de entradas de cache, lo que permite reproducir el entorno exacto. Los pesos NVFP4, el tokenizer y el AXModel de vision en BF16 se descargan desde el repositorio separado LLM-cp-depot, en la revision `b4e9feaa9bf6cb179f7e432b11d0818b720e6a66`.

## Capacidades

- Generacion de texto: inferencia de texto verificada segun la model card.
- Vision: inferencia multimodal verificada, con entrada de imagen a 512x512 y 256 tokens por imagen.
- Razonamiento y codigo: no documentado en este repositorio; depende de las capacidades del modelo base Qwen3.6-35B-A3B.
- Tool calling y function calling: no documentado en este repositorio.
- Soporte de agentes y razonamiento multi-paso: no documentado en este repositorio.
- Capacidades multilingues: no documentadas.
- Modo thinking: no documentado en este repositorio.
- Servicio compatible con la API de OpenAI mediante `run_qwen3_6_35b_a3b_server.sh` (puerto 30001 por defecto).

## Casos de uso

- Inferencia de texto en el borde: desplegar un MoE de 35B en una placa AX8860 para generacion de texto local sin depender de GPUs de centro de datos, usando el lanzador incluido y el cache `e575653c` para maximizar el throughput.
- Procesamiento de imagenes en dispositivo: el codificador de vision en BF16 con rejilla fija de 512x512 y 256 tokens permite tareas de descripcion de imagenes o VQA en hardware de borde, con latencia predecible.
- Servicio compatible con OpenAI en infraestructura propia: el script arranca un servidor en el puerto 30001 que puede integrarse con clientes existentes que hablen la API de OpenAI, facilitando migraciones sin cambiar el codigo de aplicacion.
- Despliegue en entornos con restricciones de energia o espacio: al ejecutarse sobre una NPU dedicada en lugar de una GPU, encaja en escenarios de inference en fabrica, vehiculo o dispositivo de campo donde el consumo y el formato son limitantes.
- Reproducibilidad de pipelines de compilacion: el manifiesto de artefactos con checksums y recuento de entradas de cache permite auditar y replicar exactamente el entorno de inferencia en produccion.
- Evaluacion comparativa de stacks: las dos pilas publicadas (`c1af9455` y `e575653c`) permiten medir el impacto de distintos conjuntos de kernels sobre el mismo checkpoint y la misma placa, util para seleccionar configuracion antes de un despliegue.

## Benchmarks y rendimiento

Rendimiento medido en la misma placa AX8860, mismo checkpoint y ajustes de lanzamiento, una peticion a la vez, decodificacion greedy, dos calentamientos y cinco peticiones medidas (texto corto en streaming):

| Pila | TTFT (ms) | TPOT (ms) | Decodificacion (tok/s) |
|---|---:|---:|---:|
| `c1af9455` | 355,82 | 17,18 | 58,22 |
| `e575653c` | 364,62 | 12,49 | 80,09 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- NPU Axera AX8860 con AXCL 1.2.0 y stack axnn 9.0 (probado en AX8860 V0.10.0).
- VRAM: no aplica en el sentido convencional; el modelo se ejecuta sobre memoria de la NPU. No se especifica la capacidad de memoria necesaria en la model card.
- GPU: no se requieren GPU dedicadas; el despliegue esta orientado a la NPU AX8860.
- Compatibilidad con GPU de consumo: no disponible; este paquete no esta pensado para GPUs.
- Opciones de despliegue: SGLang sobre axnn 9.0 mediante `run_qwen3_6_35b_a3b_server.sh`; no se documentan vLLM, llama.cpp ni Ollama para este paquete.
- Latencia y throughput: TTFT de 355,82-364,62 ms, TPOT de 12,49-17,18 ms y 58,22-80,09 tok/s en decodificacion, segun la pila.
- Espacio en disco: el repositorio ocupa 0,2 GB, pero los pesos NVFP4, tokenizer y AXModel de vision se descargan aparte desde LLM-cp-depot.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de modelos comparables en la misma categoria (MoE de ~35B desplegado en NPU de borde), ni resultados de calidad que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio no contiene los pesos del modelo; es necesario descargar los artefactos desde LLM-cp-depot en la revision indicada. Sin esa descarga, el paquete no es funcional.
- Dependencia estricta de hardware y software: AX8860, axnn 9.0 y AXCL 1.2.0. No es portable a GPU ni a otras NPUs sin recompilacion.
- La cuantizacion NVFP4 W4A16 puede degradar la calidad respecto a los pesos originales en BF16; la model card no reporta evaluaciones de calidad que lo cuantifiquen.
- La vision usa una rejilla fija de 512x512 con 256 tokens, lo que limita resoluciones y relaciones de aspecto distintas.
- No se documentan sesgos, riesgos de alucinacion ni comportamiento multilingue para este empaquetado concreto.
- Licencia BSD-3-Clause para el repositorio de despliegue; conviene verificar la licencia del modelo base Qwen3.6-35B-A3B y de los pesos en LLM-cp-depot antes de uso comercial.
- Los numeros de rendimiento corresponden a una unica placa, una peticion concurrente y decodificacion greedy; no reflejan escenarios de alta concurrencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AXERA-TECH/Qwen3.6-35B-A3B-AX8860-SGLang
- Pesos y artefactos (LLM-cp-depot): https://huggingface.co/AXERA-TECH/LLM-cp-depot/tree/main/Qwen3.6-35B-A3B
- Stack axnn 9.0 (Pulsar2): https://huggingface.co/AXERA-TECH/Pulsar2/tree/main/9.0
- README en chino: README_zh.md (referenciado en la model card)
