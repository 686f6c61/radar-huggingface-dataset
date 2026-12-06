# nchapman/d3-W4A16-HGPTQ

## Resumen

d3-W4A16-HGPTQ es una version cuantizada a 4 bits del modelo vllm-sr/d3, el modelo multimodal "Decision 3.0" de 27B parametros desarrollado por el equipo de vLLM Semantic Router. No es un modelo generativo al uso: esta disenado para clasificacion zero-shot, enrutamiento (routing) y toma de decisiones estructuradas en un unico paso forward, sin decodificacion autoregresiva. La cuantizacion la ha realizado el usuario nchapman y reduce el peso en VRAM de 48,59 GiB en BF16 a 14,69 GiB en disco, un factor de 3,31x, lo que permite ejecutarlo en GPUs de consumo de 24 GB como la RTX 3090 o la RTX 4090.

La relevancia de esta version radica en que preserva la cabeza de decision (readout) en BF16 exacto mientras cuantiza el backbone y el codificador de vision a 4 bits calibrados. Segun la model card, mantiene un 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9999 frente al modelo base de 16 bits, lo que la hace practica para produccion sin degradar la calidad de clasificacion.

El modelo esta pensado para integrarse con warp34, un servidor de inferencia especifico que expone los endpoints `/v1/decisions` y `/v1/systemone`. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors con compresion de tensores (compressed-tensors).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone + codificador de vision + cabeza de decision readout), etiquetada como qwen3_5 en transformers |
| Parametros totales | 26.085.330.160 (aproximadamente 26,1B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con GPTQ y transformada de Hadamard (HGPTQ); readout en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors; requiere `custom_code` en transformers |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base como un transformer multimodal de 27B (26,1B reales en safetensors) que combina un backbone de lenguaje, un codificador de vision y una cabeza de decision separada denominada `readout.safetensors`. La innovacion central es el paradigma de "zero-decode": en lugar de generar tokens de forma autoregresiva, el modelo produce directamente una decision o clasificacion en un unico paso forward, lo que elimina la latencia de decodificacion y lo hace adecuado para enrutamiento de peticiones y clasificacion estructurada multi-opcion.

El proceso de cuantizacion aplicado por nchapman usa GPTQ con transformada de Hadamard (HGPTQ) en precision W4A16, calibrado sobre el backbone y el codificador de vision, mientras que la cabeza de decision se mantiene en BF16 para conservar probabilidades calibradas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion zero-shot de texto y contenido multimodal (el pipeline declarado es zero-shot-classification).
- Toma de decisiones estructuradas entre multiples opciones en un unico forward pass.
- Enrutamiento semantico de peticiones (semantic routing), pensado para seleccionar modelos o rutas de inferencia.
- Procesamiento de vision: el codificador visual se cuantiza junto al backbone, por lo que acepta entradas de imagen.
- Inferencia sin decodificacion (zero-decode), con endpoints dedicados `/v1/decisions` y `/v1/systemone` en warp34.
- Probabilidades calibradas gracias a la preservacion del readout en BF16.
- No se documentan capacidades de generacion de texto libre, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de peticiones en un gateway LLM: el modelo clasifica la consulta entrante y decide a que modelo o backend derivarla en un solo paso forward, reduciendo la latencia frente a un clasificador generativo.
- Clasificacion zero-shot de tickets de soporte: asigna categoria y prioridad a cada mensaje sin entrenamiento especifico, aprovechando la cabeza de decision calibrada.
- Moderacion de contenido multimodal: evalua texto e imagen conjuntamente y emite una decision binaria o multiclase con probabilidad calibrada.
- Enrutamiento semantico en sistemas RAG: determina si una consulta requiere recuperacion, busqueda web o respuesta directa antes de invocar el modelo generativo.
- Despliegue en estaciones de trabajo con GPU de 24 GB: al ocupar 14,69 GiB, cabe en una RTX 3090 o RTX 4090 junto con margen para el resto del pipeline, lo que permite prototipar y servir en hardware de consumo.
- Clasificacion por lotes de alta throughput: al no requerir decodificacion autoregresiva, el coste por peticion es un unico forward, adecuado para procesar grandes volumenes de documentos o imagenes.
- Control de calidad y enrutamiento en pipelines de CI/CD: clasifica artefactos, logs o diff de codigo para decidir la siguiente accion del pipeline.

## Benchmarks y rendimiento

La model card reporta las siguientes metricas de fidelidad frente al modelo base en BF16:

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 en decisiones vs. BF16 | 100,00% |
| Similitud coseno de logits del readout vs. BF16 | 0,9999 |
| Reduccion de VRAM | 3,31x (14,69 GiB vs. 48,59 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 14,69 GiB en disco para los pesos cuantizados; en inferencia se anade el overhead de activaciones y KV cache, por lo que se recomienda al menos 18-20 GB libres.
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) segun la model card; tambien cabe en A100, H100 y L40S con holgura.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB. No se garantiza en GPUs de 16 GB o menos.
- Opciones de despliegue: warp34 (soporte nativo y optimizado, con endpoints `/v1/decisions` y `/v1/systemone`); al ser un modelo con `custom_code` y formato compressed-tensors, requiere transformers con codigo personalizado. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser zero-decode, la latencia por peticion equivale a un unico forward pass, sin coste de generacion token a token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| d3-W4A16-HGPTQ | 26,1B | no disponible | W4A16 (GPTQ + Hadamard) | Apache 2.0 | Decision/clasificacion zero-decode |
| vllm-sr/d3 (base) | 27B | no disponible | BF16 | Apache 2.0 | Decision/clasificacion zero-decode |
| Modelos de clasificacion dedicados (p. ej. BERT-large) | 0,3B | 512 tokens | FP16/INT8 | variable | Clasificacion de texto |

No se dispone de informacion sobre otros modelos de decision comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni soporta conversacion multi-turno; su uso esta restringido a clasificacion y decision.
- El rendimiento depende de warp34 y del codigo personalizado (`custom_code`); la portabilidad a otros motores de inferencia no esta documentada.
- La cuantizacion W4A16 puede degradar casos limite no cubiertos por el conjunto de calibracion, aunque la model card reporta acuerdo total en su evaluacion.
- No se documentan sesgos conocidos ni evaluaciones de robustez; al derivar de un modelo base sin informacion publica de entrenamiento, el riesgo de sesgos heredados no puede descartarse.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de calibracion erronea en decisiones fuera de distribucion.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base vllm-sr/d3 y del codigo de warp34 por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3
- Repositorio warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Coleccion de modelos de decision: https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
