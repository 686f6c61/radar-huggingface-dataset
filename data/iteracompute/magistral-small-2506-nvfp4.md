# IteraCompute/Magistral-Small-2506-NVFP4

## Resumen

Magistral-Small-2506-NVFP4 es una cuantizacion de precision mixta en formato NVFP4 (W4A16) del modelo mistralai/Magistral-Small-2506, un transformer denso de 24B parametros y 40 capas entrenado con RL para razonamiento matemático, codigo y logica multilingue. La build corre a cargo de IteraCompute y reduce el checkpoint original en BF16 de 43,91 GiB a 14,15 GiB (-67,8%), lo que permite desplegarlo en una unica GPU de 16-24 GB como RTX 5090, RTX 4090 o L4.

La cuantizacion aplica NVFP4 E2M1 con group_size=16 y escalas FP8-E4M3 por bloque sobre 280 proyecciones lineales, manteniendo en BF16 nativo los embeddings (131K, untied), el lm_head y las 81 RMSNorms de capa. La fidelidad media de reconstruccion de pesos es de 20,453 dB SQNR (minimo 20,42 dB), con un RMSE aproximado del 9,49%. El modelo conserva el tokenizador Tekken v7 nativo y se distribuye bajo licencia Apache-2.0 con artefactos de verificacion reproducibles (SHA256SUMS, quantization-run.json).

Es relevante porque habilita inferencia de un modelo de razonamiento de 24B en hardware consumer de gama alta, algo imposible con el checkpoint BF16 original, y lo hace con un formato pensado para las unidades tensor de cuarta generacion de NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (MistralForCausalLM), 40 capas |
| Parametros totales | 24B (modelo base Magistral-Small-2506) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, group_size=16, escalas FP8-E4M3 por bloque); BF16 nativo en embeddings, lm_head y RMSNorms |
| Idiomas soportados | en, zh, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 923 tensores), libreria vllm |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 40 capas y 24B parametros, con tokenizador Tekken v7 nativo (tekken.json, params.json, SYSTEM_PROMPT.txt). Fue entrenado con aprendizaje por refuerzo orientado a matematicas, codigo y logica multilingue, y utiliza etiquetas think para el modo de razonamiento en cadena. La cuantizacion de IteraCompute parte del commit fijado ad2fce5b4113139e1877dcadfd826c9262ad8e8c y se genera mediante cuantizacion en streaming reproducible.

La build NVFP4 cuantiza 280 proyecciones elegibles (11,65 GiB) y preserva 2,50 GiB de modulos en BF16/FP32 nativo: los embeddings de 131K untied, el lm_head y las 81 RMSNorms. El formato usa FP8-E4M3 para las escalas por bloque y una weight_global_scale en FP32 co-fusionada, lo que maximiza la fidelidad de reconstruccion de pesos. Existe una build hermana en MXFP4 (group_size=32, escalas E8M0) con menor fidelidad (18,958 dB SQNR) pero mayor versatilidad de hardware (Blackwell, Marlin en Hopper/Ampere y ROCm).

## Capacidades

- Generacion de texto con modo de razonamiento explicito mediante etiquetas think (chain-of-thought).
- Razonamiento matematico y resolucion de problemas de varios pasos.
- Generacion y analisis de codigo.
- Razonamiento logico multilingue (ingles, chino y otros idiomas).
- Capacidad de seguir un system prompt nativo (SYSTEM_PROMPT.txt incluido).
- Inferencia servida mediante vLLM con soporte de compressed-tensors.
- No se documenta soporte de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Razonamiento matematico en produccion: el modelo genera cadenas de pensamiento con etiquetas think para resolver problemas de varios pasos; su tamano de 14,15 GiB permite servirlo en una sola RTX 4090 o L4 con latencia aceptable para lotes moderados.
- Asistente de programacion autoalojado: al ser un modelo de codigo con razonamiento, puede integrarse en un IDE o pipeline de revision de codigo desplegado en una GPU consumer de 24 GB, evitando costes de API.
- Despliegue en edge o estaciones de trabajo: la compresion del 67,8% frente a BF16 hace viable ejecutar un modelo de 24B en equipos con una unica GPU de 16-24 GB, algo imposible con el checkpoint original.
- Servicio multilingue ingles-chino: el modelo soporta en y zh de forma nativa, adecuado para atencion al cliente o generacion de contenido bilingue con un unico checkpoint.
- Evaluacion de fidelidad de cuantizacion: la build incluye SQNR medido (20,453 dB) y artefactos verificables (SHA256SUMS, quantization-run.json), util para equipos que comparan formatos FP4 en Blackwell.
- Inferencia en Blackwell con vLLM: el formato NVFP4 aprovecha las unidades tensor de cuarta generacion de NVIDIA (RTX 5090, PRO 6000, B200), siendo la opcion recomendada por el autor cuando se prioriza fidelidad en hardware Blackwell.
- Prototipado de agentes de razonamiento: el modo think y el contexto de system prompt permiten construir pipelines de razonamiento multi-paso en entornos de investigacion con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento publicado es la fidelidad de cuantizacion de pesos:

| Metrica | Valor |
|---|---|
| Mean Linear SQNR | 20,453 dB |
| Min SQNR | 20,42 dB |
| RMSE aproximado | 9,49% |
| Tamano safetensors | 14,15 GiB (15,19 GB) |
| Ahorro vs BF16 | -67,8% (frente a 43,91 GiB) |
| Shards / tensores | 4 shards, 923 tensores |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,15 GiB de pesos; con overhead de KV cache y activaciones, encaja en GPUs de 16-24 GB segun longitud de contexto y tamano de lote.
- GPU recomendadas: RTX 5090, RTX 4090, L4 (una unica unidad). Para el checkpoint BF16 original se requeria una L40S de 48 GB o una A100 de 80 GB.
- Cabe en GPU consumer: si, en RTX 5090 y RTX 4090 de 24 GB; el autor indica el rango 16-24 GB.
- Opciones de despliegue: vLLM (libreria declarada, con compressed-tensors). No se documentan otras opciones como llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota de compatibilidad: NVFP4 esta orientado a NVIDIA Blackwell; para Hopper/Ampere con Marlin o AMD ROCm el autor recomienda la build hermana MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Magistral-Small-2506-NVFP4 | 24B denso | no disponible | NVFP4 W4A16, 14,15 GiB | Apache-2.0 | Hugging Face (vLLM) |
| IteraCompute/Magistral-Small-2506-MXFP4 | 24B denso | no disponible | MXFP4, 13,50 GiB | Apache-2.0 | Hugging Face |
| mistralai/Magistral-Small-2506 (BF16) | 24B denso | no disponible | BF16, 43,91 GiB | Apache-2.0 | Hugging Face |

La build NVFP4 ofrece la mayor fidelidad de cuantizacion (20,453 dB SQNR frente a 18,958 dB de MXFP4) a cambio de 0,65 GiB adicionales y menor versatilidad de hardware. Frente al BF16 original, reduce el requisito de VRAM de 48-80 GB a 16-24 GB.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al ser un modelo base entrenado con RL, puede heredar sesgos del dataset de entrenamiento de Mistral.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual para esta build cuantizada; la cuantizacion introduce un RMSE de pesos del 9,49% que puede degradar ligeramente la calidad frente al BF16.
- Limitaciones de contexto o idioma: la longitud de contexto no se especifica en la informacion disponible; los idiomas declarados son en, zh y multilingue, sin garantia de calidad en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base mistralai/Magistral-Small-2506.
- Compatibilidad de hardware: el formato NVFP4 requiere NVIDIA Blackwell para aprovechar las unidades tensor FP4; en Hopper/Ampere o AMD el rendimiento puede degradarse o no ser compatible.
- Estado del repositorio: el modelo registra 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-18), por lo que carece de validacion comunitaria.
- El recuento de parametros no esta verificado por la plataforma; el tamano de 24B procede de la model card y del modelo base.
- No se documenta soporte de tool calling ni de vision, lo que limita su uso en pipelines de agentes que requieran esas capacidades.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/Magistral-Small-2506-NVFP4
- Modelo base: https://huggingface.co/mistralai/Magistral-Small-2506
- Build hermana MXFP4: https://huggingface.co/IteraCompute/Magistral-Small-2506-MXFP4
- Coleccion FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
