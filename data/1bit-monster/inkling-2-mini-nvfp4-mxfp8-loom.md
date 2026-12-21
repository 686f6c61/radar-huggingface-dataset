# 1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom

## Resumen

Inkling-2-Mini-NVFP4-MXFP8-loom es una "Loom card" (paquete de configuracion y kernels, no de pesos) publicada por 1bit-MONSTER para ejecutar el modelo thinkingmachines/Inkling-2-Mini sobre GPUs AMD mediante el motor hrx-loom. El modelo base es un MoE con bucles (looped MoE) de 26.000 millones de parametros bajo licencia Apache-2.0, orientado a razonamiento y generacion de texto. La card no contiene pesos: descarga y fija por sha256 el GGUF UD-Q4_K_XL de unsloth (17,6 GB), el drafter DSpark para decodificacion especulativa y los expertos MXFP8 de las capas 20-23.

Su relevancia reside en que lee los expertos enrutados en los formatos originales de Thinking Machines (NVFP4 en capas 0-19 y MXFP8 en capas 20-23) sin reconvertirlos a cuantizaciones ggml, ejecutandolos con kernels nativos NVFP4/MXFP8 sobre Strix Halo. Segun el autor, esto ofrece 41,7-61,3 tok/s de decodificacion con drafter y 2.085-2.094 tok/s de prefill a 16k tokens, con un KLD medio de 0,004583 frente a la referencia bf16 de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con bucles (looped MoE) del modelo base; kernels nativos NVFP4 y MXFP8 en Loom |
| Parametros totales | 26.000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 256k (preset `chat`: 4 filas x 256k, profundidad de draft 3) |
| Tipos de cuantizacion | NVFP4 (expertos capas 0-19), MXFP8 (expertos capas 20-23), GGUF UD-Q4_K_XL como base, drafter Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (sujeta a la Model Acceptable Use Policy de Thinking Machines) |
| Formato de pesos | GGUF (UD-Q4_K_XL, 17,6 GB) + expertos MXFP8 (4,2 GB) + drafter DSpark Q8_0; los pesos no estan en el repo |

## Arquitectura y entrenamiento

El modelo base es un MoE con bucles de 26.000 millones de parametros, segun la model card. Esta card no redistribuye pesos: define como cargar y ejecutar el checkpoint cuantizado. Los expertos enrutados de las capas 0-19 se leen en NVFP4 tal como los publico Thinking Machines (coinciden byte a byte con unsloth/Inkling-2-Mini-GGUF), y los de las capas 20-23 en MXFP8 desde 1bit-MONSTER/Inkling-2-Mini-MXFP8-experts, identico al checkpoint original y no una recuantizacion Q8_0. La decodificacion, el prefill y las puertas MoE (gate/up/down) se ejecutan con kernels nativos NVFP4/MXFP8 de Loom; el resto de la card son los programas r8 de loom-fun recardados para el layout GGUF de unsloth.

El paquete emplea decodificacion especulativa con el drafter DSpark `dspark-Inkling-2-Mini-Q8_0_Old.gguf` a profundidad 3. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento (modelo base de la familia Inkling 2).
- Decodificacion especulativa integrada mediante drafter DSpark a profundidad 3.
- Ejecucion de expertos MoE en precision nativa NVFP4 y MXFP8 sobre kernels Loom.
- Preset `chat` con ventana de 256k tokens y 4 filas de concurrencia.
- Servicio HTTP local via `loom-serve` en `127.0.0.1:8080`.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat local en GPU AMD Strix Halo: arrancar `loom-serve` con el preset `chat` permite atender conversaciones multi-turno con 256k de contexto y 4 filas concurrentes, con 41,7-61,3 tok/s de decodificacion.
- Inferencia de baja latencia en hardware de consumo: al evitar la conversion a ggml y ejecutar kernels nativos NVFP4/MXFP8, el modelo cabe en un equipo Strix Halo sin GPU de datacenter.
- Procesamiento de documentos largos: el prefill de 2.085-2.094 tok/s a 16k tokens hace viable analizar documentos extensos en una sola pasada dentro de la ventana de 256k.
- Despliegue reproducido y auditable: `model.json.lock` fija revision, tamano y sha256 de cada peso, lo que permite reconstruir el entorno exacto en CI o en produccion.
- Evaluacion de cuantizacion: el KLD medio de 0,004583 y el top-1 del 97,99 % frente a bf16 permiten comparar variantes (por ejemplo, la variante NVFP4-attention con KLD 0,018259 y top-1 del 95,07 %) antes de adoptarlas.
- Integracion en 1bit OS: la imagen ya incluye la card y basta seleccionar `Inkling-2-Mini-1bit` en Lemonade para servir el modelo.
- Flujos con decodificacion especulativa: el drafter DSpark a profundidad 3 acelera tareas de generacion iterativa como resumen o redaccion asistida.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Decodificacion | 41,7-61,3 tok/s | Strix Halo, hrx-loom 0.3.0, con drafter, segun carga |
| Prefill | 2.085-2.094 tok/s | 16k tokens, fila de gate del 27 de noviembre |
| KLD medio | 0,004583 | Frente a referencia bf16 de Hugging Face |
| Top-1 | 97,99 % | Frente a referencia bf16 de Hugging Face |
| Variante NVFP4-attention | KLD 0,018259 / top-1 95,07 % | Variante opcional de atencion y cabeza de salida |
| Card sin kernels nativos | KLD 0,004571 | Mismo decode y prefill en la fila de gate |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU: AMD Strix Halo (ruta Loom, dispositivo `amdgpu://`); no se mencionan otras GPU compatibles.
- Pesos descargados: GGUF UD-Q4_K_XL de 17,6 GB, expertos MXFP8 de 4,2 GB y drafter Q8_0; el repo de la card ocupa 0,0 GB porque no contiene pesos.
- Memoria: no se indica VRAM exacta; el preset `chat` usa 4 filas x 256k de contexto y `--pool_backing=fixed`.
- Despliegue: `hrx-loom 0.3.0` con `loom-fetch` y `loom-serve`, o `1bit serve -m ... --device hrx`; tambien via 1bit OS y Lemonade.
- Throughput: 41,7-61,3 tok/s de decodificacion y 2.085-2.094 tok/s de prefill a 16k tokens en Strix Halo.
- No compatible con llama.cpp en HRX de forma completa segun el autor (issue engine#3491); los GGUF planos existen en Inkling-2-Mini-GGUF-quants para uso estilo llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-NVFP4-MXFP8-loom | 26.000 M (base) | 256k | NVFP4 + MXFP8 nativos, GGUF UD-Q4_K_XL | Apache-2.0 | Card por defecto del motor; KLD 0,004583 |
| Inkling-2-Mini-loom | 26.000 M (base) | 256k | Capas 20-23 desde Q8_0 del GGUF | Apache-2.0 | Mismo rendimiento en gate; KLD 0,004571 |
| Inkling-2-Mini-GGUF-quants | 26.000 M (base) | no disponible | Q8_0, Q5_K, Q4_K_M y mixta | Apache-2.0 | Para llama.cpp; colocacion incompleta en HRX |
| Inkling-2-Mini-NVFP4-attention | 26.000 M (base) | 256k | Atencion y cabeza en NVFP4 | Apache-2.0 | Variante opt-in de velocidad; KLD 0,018259 |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La card no contiene pesos: requiere descargar tres archivos externos fijados por sha256 en `model.json.lock`.
- Depende de hardware AMD Strix Halo y del motor hrx-loom 0.3.0; no hay ruta de fallback GGUF nativa en el motor por defecto.
- La colocacion de esta arquitectura en llama.cpp sobre HRX no esta completa (issue engine#3491).
- El uso esta sujeto a la Model Acceptable Use Policy de Thinking Machines ademas de la licencia Apache-2.0.
- La variante NVFP4-attention degrada la fidelidad (KLD 0,018259 frente a 0,004583) y no debe usarse sola.
- No hay datos publicados sobre sesgos, alucinacion, idiomas soportados ni benchmarks de tareas.
- El preset `chat` con 4 filas x 256k exige memoria considerable; no se especifica la VRAM minima.

## Enlaces

- Repo Hugging Face: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-MXFP8-loom
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Coleccion Inkling 2: https://huggingface.co/collections/thinkingmachines/inkling-2
- Coleccion de variantes 1bit-MONSTER: https://huggingface.co/collections/1bit-MONSTER/inkling-2-variants-1bit-monster
- Card sin kernels nativos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-loom
- GGUF planos: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-GGUF-quants
- Variante NVFP4-attention: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-NVFP4-attention
- Expertos MXFP8: https://huggingface.co/1bit-MONSTER/Inkling-2-Mini-MXFP8-experts
- GGUF de unsloth: https://huggingface.co/unsloth/Inkling-2-Mini-GGUF
- Motor hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Issue KLD: https://github.com/1bit-MONSTER/engine/issues/3158#issuecomment-7216723223
- Issue colocacion HRX: https://github.com/1bit-MONSTER/engine/issues/3491
- Issue NVFP4-attention: https://github.com/1bit-MONSTER/engine/issues/3333
- Politica de uso aceptable: https://thinkingmachines.ai/model-acceptable-use-policy/
