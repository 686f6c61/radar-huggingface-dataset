# IteraCompute/Qwen3.6-35B-A3B-NVFP4

## Resumen

IteraCompute/Qwen3.6-35B-A3B-NVFP4 es una cuantizacion en precision mixta NVFP4 del modelo Qwen/Qwen3.6-35B-A3B, un MoE multimodal de 35.000 millones de parametros totales con 3.000 millones activos por token. La ficha la publica IteraCompute, un tercero que no es el autor original del modelo base, y su objetivo es reducir el peso del checkpoint de 66,97 GiB en BF16 a 23,84 GiB (-64,4 %) para que quepa en una unica GPU de 32 GB (RTX 5090) o 48 GB (L40S).

La cuantizacion aplica NVFP4 E2M1 con `group_size=16`, escalas FP8-E4M3 por bloque y `weight_global_scale` en FP32 solo a las 20.480 proyecciones FusedMoE, mientras que el resto de subsistemas (capas hibridas Gated DeltaNet y atencion completa, routers, expertos compartidos, encoder de vision, cabezas `mtp.*`, embeddings y `lm_head`) se conservan en BF16 nativo. El resultado declarado es un SQNR medio de 20,459 dB (minimo 20,40 dB, RMSE aproximado del 9,48 %).

Es relevante porque permite desplegar un modelo multimodal con atencion hibrida y modo de razonamiento en hardware de consumo de gama alta, algo inviable con el checkpoint BF16 original, que requiere una A100/H100 de 80 GB o dos GPU de 48 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (Qwen3_5MoeForConditionalGeneration): 40 capas hibridas, 30 Gated DeltaNet + 10 atencion completa, 256 expertos enrutados en FusedMoE 3D |
| Parametros totales | 35B (etiqueta del modelo base, 35B-A3B) |
| Parametros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 E2M1, `group_size=16`, escalas FP8-E4M3 por bloque, `weight_global_scale` FP32; esquema W4A16 sobre FusedMoE; resto de modulos en BF16 nativo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria vllm, `compressed-tensors`), 6 shards, 1.205 tensores |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas hibridas: 30 capas Gated DeltaNet (atencion lineal recurrente) y 10 capas de atencion completa, con 256 expertos enrutados en proyecciones FusedMoE 3D y 3B de parametros activos por token. Incluye 164 tensores de expertos compartidos y puertas (routers), un encoder de vision con 333 tensores (`model.visual.*`) y 19 tensores `mtp.*` de decodificacion especulativa multi-token. El checkpoint cuantizado conserva integramente en BF16 las capas de atencion lineal y completa, los routers, los expertos compartidos, el encoder de vision, las cabezas MTP, `embed_tokens` y `lm_head`, y solo cuantiza las 20.480 proyecciones FusedMoE (16,88 GiB de los 23,84 GiB totales).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF, DPO u otras tecnicas de alineacion. La cuantizacion se genero mediante cuantizacion en streaming desde el commit fijado `345d467b117d1fd5eda9b879a5988de9ae5f47a7`, con preflight estructural mediante `scripts/validate_artifact.py`, `SHA256SUMS` exactos y un fichero `quantization-run.json` de trazabilidad. Existe una variante hermana MXFP4 (grupo de 32, escalas E8M0) orientada a mayor portabilidad entre Blackwell, Hopper/Ampere con Marlin y AMD ROCm.

## Capacidades

- Generacion de texto y razonamiento multimodal (pipeline `image-text-to-text`).
- Modo de razonamiento y generacion de codigo, segun los tags del modelo base (`reasoning`, `coding`).
- Procesamiento de imagenes y texto combinados gracias al encoder de vision conservado en BF16.
- Decodificacion especulativa multi-token mediante las 19 cabezas `mtp.*` preservadas.
- Atencion hibrida con estado recurrente (DeltaNet) para contextos largos, aunque la longitud exacta de contexto no esta publicada en la informacion disponible.
- Capacidades multilingues: ingles, chino y otros idiomas (`multilingual`).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente en la informacion proporcionada.

## Casos de uso

- Despliegue en una unica RTX 5090 de 32 GB: el checkpoint de 23,84 GiB deja margen para cache KV y memoria de activacion, permitiendo servir el modelo en estaciones de trabajo con hardware de consumo de gama alta.
- Asistente multimodal de escritorio: integrable en aplicaciones locales tipo IteraBot que combinen entrada de imagen y texto con razonamiento multi-turno, gracias al encoder de vision en BF16 y al pipeline `image-text-to-text`.
- Analisis de documentos e imagenes tecnicas: extraccion de informacion de capturas, diagramas o tablas en ingles y chino con un modelo que conserva integridad en el encoder visual.
- Generacion de codigo asistida en local: el modelo base esta etiquetado para `coding` y `reasoning`, y la cuantizacion solo afecta a los expertos MoE, manteniendo intactas las capas de atencion que sostienen el contexto de codigo.
- Servicio multiusuario con vLLM en L40S de 48 GB: el formato `compressed-tensors` esta soportado por vLLM, lo que permite batching continuo y aprovechar los 3B de parametros activos para mayor throughput.
- Prototipado de agentes con decodificacion especulativa: las cabezas `mtp.*` preservadas permiten acelerar la generacion en escenarios de razonamiento largo donde la latencia por token es critica.
- Evaluacion comparativa de fidelidad de cuantizacion: el repo publica SQNR medio y minimo, lo que lo hace util como referencia reproducible para estudiar el impacto de NVFP4 frente a MXFP4 en un MoE multimodal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de rendimiento reportada es la fidelidad de cuantizacion: SQNR medio de 20,459 dB, minimo de 20,40 dB y RMSE aproximado del 9,48 % sobre las proyecciones lineales cuantizadas.

## Requisitos de hardware

- VRAM para pesos: 23,84 GiB (25,60 GB) en NVFP4, frente a 66,97 GiB (71,90 GB) del checkpoint BF16.
- GPU recomendadas: 1x RTX 5090 de 32 GB o 1x L40S de 48 GB; el modelo base BF16 requiere 1x A100/H100 de 80 GB o 2x 48 GB.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, con la salvedad de que NVFP4 requiere soporte Blackwell para el kernel nativo.
- Opciones de despliegue: vLLM con `compressed-tensors` (libreria declarada en el repo). No se documentan soportes para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. La decodificacion especulativa via cabezas `mtp.*` esta preservada, pero no se publican cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCompute/Qwen3.6-35B-A3B-NVFP4 | 35B totales, 3B activos | no disponible | NVFP4 + BF16, 23,84 GiB | apache-2.0 | SQNR 20,459 dB; orientado a Blackwell |
| IteraCompute/Qwen3.6-35B-A3B-MXFP4 | 35B totales, 3B activos | no disponible | MXFP4, ~22,9 GiB | apache-2.0 | Grupo 32, escalas E8M0; compatible con Marlin y ROCm |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B totales, 3B activos | no disponible | BF16, 66,97 GiB | apache-2.0 | Referencia sin cuantizar; requiere 80 GB o 2x 48 GB |

No se dispone de datos de benchmarks que permitan comparar el rendimiento efectivo frente a otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion NVFP4 solo es eficiente con kernels nativos en GPU Blackwell; en Ampere u Hopper puede requerir fallback o no estar soportada, en cuyo caso conviene la variante MXFP4.
- El SQNR de 20,459 dB implica un RMSE aproximado del 9,48 % en las proyecciones de los expertos; puede haber degradacion en tareas sensibles a precision numerica, aunque las capas criticas se mantienen en BF16.
- Riesgo de alucinacion inherente al modelo base; no se publican evaluaciones de fidelidad factual ni de tasas de alucinacion.
- La longitud de contexto no esta documentada en la informacion disponible, lo que impide planificar el uso en escenarios de contexto largo.
- Los idiomas oficialmente declarados son en, zh y multilingual; el soporte de castellano no esta garantizado explicitamente.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y el autor de la cuantizacion es un tercero distinto de Qwen: conviene verificar `SHA256SUMS` y `quantization-run.json` antes de usarlo en produccion.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base deben consultarse en su repositorio original.
- No se documenta soporte de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/IteraCompute/Qwen3.6-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante MXFP4: https://huggingface.co/IteraCompute/Qwen3.6-35B-A3B-MXFP4
- Coleccion de cuantizaciones FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Catalogo de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
