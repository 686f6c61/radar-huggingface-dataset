# IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4

## Resumen

Mistral-Small-3.2-24B-Instruct-2506-MXFP4 es una cuantizacion de precision mixta en formato OCP MXFP4 del modelo multimodal Mistral-Small-3.2-24B-Instruct-2506, publicada por IteraCompute. El modelo base combina un backbone de lenguaje de 40 capas y 24.000 millones de parametros (arquitectura Mistral3/Mistral3ForConditionalGeneration) con una torre de vision Pixtral de 24 capas y 218 tensores, mas un proyector multimodal y el tokenizador nativo Tekken v7.

El checkpoint reduce el peso de 44,73 GiB en BF16 a 14,32 GiB (-68,0%), lo que permite desplegar el modelo completo en una unica GPU de 16-24 GB. La cuantizacion aplica OCP MXFP4 (group_size=32, escalas E8M0 seleccionadas por busqueda MSE de 3 candidatos por bloque) a 280 proyecciones lineales, manteniendo en BF16 nativo todos los modulos sensibles: la torre de vision, el proyector multimodal, los embeddings, el lm_head y las RMSNorm.

Es relevante porque habilita inferencia multimodal (imagen-texto) de un modelo de 24B en hardware de consumo o de gama profesional con 16-24 GB de VRAM, con soporte para Marlin, AMD ROCm y NVIDIA Blackwell mediante vLLM y compressed-tensors, bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal: backbone de lenguaje de 40 capas + torre de vision Pixtral de 24 capas) |
| Parametros totales | 24B (segun nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | OCP MXFP4 (group_size=32, escalas E8M0, MSE de 3 candidatos por bloque) en 280 proyecciones; BF16 nativo en modulos sensibles; tambien existe build hermana NVFP4 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 865 tensores, 14,32 GiB); libreria vllm; compressed-tensors |
| Tamano del repositorio | 15,4 GB |
| Pipeline | image-text-to-text |
| Tokenizador | Tekken v7 nativo (tekken.json) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint mistralai/Mistral-Small-3.2-24B-Instruct-2506 (commit fijado 95a6d26c4bfb886c58daf9d3f7332c857cb27b43). El backbone de lenguaje tiene 40 capas y 24B de parametros; la parte multimodal anade una torre de vision Pixtral de 24 capas con 218 tensores, un multi_modal_projector y un patch_merger. Los embeddings (131K, untied) y el lm_head se mantienen en BF16 nativo.

La cuantizacion aplica OCP MXFP4 a 280 proyecciones lineales (11,00 GiB) y preserva 3,32 GiB de modulos en BF16/FP32 nativo. La fidelidad de pesos reportada es de 18,963 dB de SQNR medio (minimo 18,02 dB, RMSE aproximado 11,27%). La cuantizacion se realizo mediante streaming reproducible, con scripts/validate_artifact.py de preflight estructural, SHA256SUMS y quantization-run.json.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) ni innovaciones de entrenamiento especificas.

## Capacidades

- Generacion de texto y razonamiento en un modelo de 24B con backbone de 40 capas.
- Capacidades multimodales imagen-texto: comprension de documentos, graficos e imagenes mediante la torre de vision Pixtral.
- Soporte de function calling / tool calling (tag function-calling).
- Capacidades multilingues, con enfasis en ingles y chino.
- Modo instruct (Instruct-2506) para seguir instrucciones.
- Integracion con vLLM y compressed-tensors para despliegue en produccion.
- Compatibilidad con kernels Marlin, AMD ROCm y NVIDIA Blackwell.
- No se indica soporte de audio ni de modo thinking en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones con imagenes adjuntas (capturas, facturas, fotos de producto) gracias a la torre de vision Pixtral preservada en BF16, desplegado en una unica GPU de 16-24 GB.
- Extraccion de datos de documentos: procesamiento de facturas, formularios o informes escaneados convirtiendo imagen a texto estructurado, con la fidelidad de vision intacta al no cuantizarse la torre Pixtral.
- Analisis de graficos y dashboards: interpretacion de graficos e imagenes tecnicas para generar resumenes o responder preguntas sobre los datos representados.
- Asistentes con tool calling: integracion en agentes que llaman a APIs externas (busqueda, calculo, bases de datos) aprovechando el soporte de function calling del modelo base.
- Generacion de codigo asistida por contexto visual: interpretar diagramas de arquitectura o capturas de errores y generar codigo o explicaciones tecnicas.
- Despliegue en edge o estaciones de trabajo: inferencia local en GPUs de consumo (RTX 4090, RTX 5090, L4) para aplicaciones con requisitos de privacidad, al reducir el peso a 14,32 GiB.
- Servicio multilingue en ingles y chino: atencion y generacion de contenido en entornos bilingues, con soporte adicional multilingue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Unica metrica de fidelidad de cuantizacion reportada:

| Metrica | Valor |
|---|---|
| SQNR medio de pesos lineales | 18,963 dB |
| SQNR minimo | 18,02 dB |
| RMSE aproximado | 11,27% |
| Reduccion de tamano vs BF16 | -68,0% (44,73 GiB a 14,32 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 14,32 GiB de pesos mas overhead de activaciones y KV cache; el autor indica una GPU de 16-24 GB.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200) con soporte nativo MXFP4; GPUs Hopper/Ampere mediante kernels Marlin; AMD con ROCm.
- Cabe en GPU de consumo: si, en RTX 5090 (32 GB) y en RTX 4090 (24 GB) segun la tabla del autor (tier 16-24 GB).
- Opciones de despliegue: vLLM con compressed-tensors (libreria declarada); no se detallan otras opciones como llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponible.
- Comparacion de VRAM del autor: BF16 requiere 48 GB (L40S) u 80 GB (A100); la build NVFP4 hermana ocupa 14,96 GiB; esta build MXFP4 ocupa 14,32 GiB.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano de pesos | SQNR medio | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Mistral-Small-3.2-24B-Instruct-2506 (BF16) | 24B | 44,73 GiB | Referencia | Apache-2.0 | 1x 48 GB L40S / 80 GB A100 |
| IteraCompute Mistral-Small-3.2-24B-Instruct-2506-NVFP4 | 24B | 14,96 GiB (-66,5%) | 20,453 dB | Apache-2.0 | 1x 16-24 GB RTX 5090 / 4090 / L4 |
| IteraCompute Mistral-Small-3.2-24B-Instruct-2506-MXFP4 (este) | 24B | 14,32 GiB (-68,0%) | 18,963 dB | Apache-2.0 | 1x 16-24 GB (Blackwell, Marlin, AMD ROCm) |

La build NVFP4 ofrece mayor fidelidad (20,453 dB frente a 18,963 dB) pero esta orientada a NVIDIA Blackwell y ocupa ligeramente mas (14,96 GiB frente a 14,32 GiB). La build MXFP4 prioriza portabilidad entre proveedores (NVIDIA Blackwell, Marlin, AMD ROCm) y menor tamano. No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce perdida de precision en pesos (SQNR medio 18,963 dB, minimo 18,02 dB); puede degradar tareas sensibles a precision numerica frente al checkpoint BF16.
- El recuento de parametros de 24B no ha sido verificado por el autor de la ficha y no debe usarse para inferir tamano de pesos o VRAM.
- No se han publicado benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.) para esta cuantizacion; el impacto real en calidad no esta medido en la informacion disponible.
- La longitud de contexto no esta documentada en la informacion proporcionada; conviene consultar la model card del modelo base.
- Sesgos conocidos: no documentados en la informacion disponible; el modelo base hereda los sesgos de sus datos de entrenamiento.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- Idiomas: soporte declarado para ingles, chino y multilingue; el rendimiento en otros idiomas no esta documentado.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar los terminos del modelo base y del tokenizador Tekken v7.
- El despliegue requiere vLLM con soporte de compressed-tensors y kernels MXFP4/Marlin/ROCm; entornos sin estas librerias pueden no cargar el checkpoint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria extensa.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-MXFP4
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.2-24B-Instruct-2506
- Build hermana NVFP4: https://huggingface.co/IteraCompute/Mistral-Small-3.2-24B-Instruct-2506-NVFP4
- Coleccion de modelos FP4 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-and-mxfp4-open-weight-quantizations-6b17b7402d966c3919ccd775
- Pagina de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
