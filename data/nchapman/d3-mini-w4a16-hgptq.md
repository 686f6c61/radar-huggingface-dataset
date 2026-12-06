# nchapman/d3-mini-W4A16-HGPTQ

## Resumen

d3-mini-W4A16-HGPTQ es una cuantizacion a 4 bits del modelo vllm-sr/d3-mini, el modelo multimodal de 4B parametros "Decision 3.0" desarrollado por el equipo de vLLM Semantic Router. No es un modelo generativo de proposito general: esta disenado especificamente para clasificacion y enrutamiento semantico en una sola pasada (single-pass), es decir, para decidir a que modelo, herramienta o ruta debe dirigirse una peticion dentro de un sistema de inferencia compuesto. La cuantizacion la firma nchapman y emplea GPTQ con rotacion Hadamard (HGPTQ) en formato W4A16, empaquetada con compressed-tensors.

El interes practico de esta version reside en su huella de memoria: pasa de 8,46 GiB en BF16 a 3,13 GiB en disco, lo que permite ejecutarla en GPUs de consumo de 6 a 8 GB. Segun la model card, conserva el 100,00 % de concordancia top-1 en decisiones y una similitud coseno de 0,9998 en los logits del cabezal de lectura (readout) respecto al modelo base de 16 bits, gracias a mantener ese cabezal en BF16 exacto mientras el backbone y el codificador visual se cuantizan.

El modelo esta pensado para desplegarse con warp34, un servidor de inferencia que expone los endpoints `/v1/decisions` y `/v1/systemone` con decodificacion cero. La licencia es Apache 2.0 y los pesos se distribuyen en safetensors con codigo personalizado (custom_code) para transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone + codificador visual + cabezal de decision readout), tag qwen3_5 |
| Parametros totales | 4.539.265.536 (4,54B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ con rotacion Hadamard (HGPTQ); backbone y vision encoder en 4 bits calibrados, cabezal readout en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), libreria transformers con custom_code |

## Arquitectura y entrenamiento

La informacion disponible describe el modelo base vllm-sr/d3-mini como un modelo multimodal de 4B parametros orientado a clasificacion y enrutamiento de una sola pasada, con un cabezal de decision calibrado (`readout.safetensors`) que produce probabilidades. La arquitectura combina un backbone de lenguaje (etiquetado como qwen3_5) con un codificador visual, lo que permite clasificar entradas que incluyen imagen y texto. El pipeline declarado en Hugging Face es zero-shot-classification y la tarea registrada es feature-extraction.

Sobre el proceso de cuantizacion: se aplica GPTQ en configuracion W4A16 (pesos a 4 bits, activaciones a 16 bits) con transformacion Hadamard previa, una tecnica que reduce outliers en los pesos y mejora la fidelidad de la cuantizacion. El cabezal de lectura se mantiene en BF16 sin cuantizar para preservar la calibracion de las probabilidades de salida. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificacion zero-shot de entradas de texto e imagen, con salida de probabilidades calibradas por el cabezal readout.
- Enrutamiento semantico de peticiones: decision single-pass sobre a que modelo, herramienta o ruta derivar cada consulta.
- Procesamiento multimodal: incluye codificador visual, por lo que acepta entradas con imagen ademas de texto.
- Inferencia sin decodificacion (zero-decode) mediante los endpoints `/v1/decisions` y `/v1/systemone` de warp34.
- Integracion con transformers mediante codigo personalizado y con el formato compressed-tensors.
- No consta soporte de tool calling, generacion de texto libre, agentes multi-paso ni modo de razonamiento extendido (thinking); el modelo esta especializado en clasificacion, no en generacion.

## Casos de uso

- Enrutamiento de peticiones en un gateway LLM: el modelo clasifica cada consulta entrante y decide si debe ir a un modelo grande, uno pequeno o una herramienta especifica, reduciendo coste al evitar invocar modelos mayores para consultas simples.
- Filtrado y triaje previo en pipelines RAG: clasificar la intencion de la consulta antes de recuperar documentos, de modo que solo se active la rama de recuperacion adecuada.
- Moderacion y clasificacion de contenido: asignar etiquetas de categoria a texto e imagenes con probabilidades calibradas, aprovechando el cabezal en BF16 para umbrales fiables.
- Despliegue en hardware de gama media: al ocupar 3,13 GiB, cabe en GPUs de 6-8 GB y permite montar un clasificador dedicado en paralelo al modelo generativo principal en la misma maquina.
- Clasificacion de imagenes por categoria en entornos con recursos limitados: el codificador visual cuantizado permite etiquetar entradas visuales sin cargar un modelo de vision completo.
- Enrutamiento en sistemas multiagente: decidir que agente o cadena de herramientas debe atender una peticion en funcion de su contenido, con latencia baja al no requerir decodificacion.
- Experimentacion e investigacion en cuantizacion: servir como referencia reproducible para estudiar el impacto de HGPTQ W4A16 en tareas de clasificacion, dado que la model card documenta la fidelidad frente al modelo base.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Reduccion de VRAM | 2,70x (3,13 GiB en disco frente a 8,46 GiB en BF16) |
| Concordancia top-1 de decision frente a BF16 | 100,00 % |
| Similitud coseno de logits del readout frente a BF16 | 0,9998 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Las cifras anteriores son metricas de fidelidad de la cuantizacion, no de calidad en tareas genericas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,13 GiB de pesos; con overhead de runtime, encaja en GPUs de 6-8 GB.
- GPUs objetivo segun el autor: tarjetas consumer de 6-8 GB (gama RTX xx60/xx70 y similares). En A100 o H100 funcionaria sin problema, pero el modelo no esta optimizado para ellas.
- Cabe en GPU consumer: si, el caso de uso declarado es precisamente ese rango de memoria.
- Opciones de despliegue: warp34 (recomendado por el autor, con endpoints `/v1/decisions` y `/v1/systemone`), transformers con custom_code y compressed-tensors. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica inferencia "zero-decode", que elimina el coste de generacion autoregresiva.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| d3-mini-W4A16-HGPTQ | 4,54B | no disponible | W4A16 GPTQ + Hadamard | Apache 2.0 | Clasificacion y enrutamiento multimodal |
| vllm-sr/d3-mini (base) | 4B | no disponible | BF16 | Apache 2.0 (segun este derivado) | Clasificacion y enrutamiento multimodal |
| Otras variantes de la coleccion Decision Models (GLiDE, d3) | no disponible | no disponible | W4A16-HGPTQ | no disponible | Clasificacion y enrutamiento |

No se dispone de datos sobre modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en clasificacion y enrutamiento: no es adecuado para generacion de texto libre, codigo o razonamiento abierto.
- No se documentan los idiomas soportados; el rendimiento multilingue es desconocido.
- La longitud de contexto no esta publicada, lo que impide planificar el tamano maximo de entrada con seguridad.
- La cuantizacion, aunque conserva el 100 % de concordancia top-1 en la evaluacion del autor, puede degradar casos limite no cubiertos por el conjunto de calibracion; conviene validar con datos propios.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de clasificaciones erroneas con alta confianza en dominios alejados de la distribucion de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de vllm-sr/d3-mini antes de un despliegue en produccion.
- Depende de codigo personalizado (custom_code) y del ecosistema compressed-tensors; la portabilidad a otros runtimes no esta garantizada.
- El modelo tiene un volumen de descargas muy bajo (88) y ningun like, por lo que la validacion comunitaria es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/d3-mini-W4A16-HGPTQ
- Modelo base: https://huggingface.co/vllm-sr/d3-mini
- Servidor warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Coleccion Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md dentro del repositorio del modelo
