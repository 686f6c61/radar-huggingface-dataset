# allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp es un checkpoint cuantizado en formato MLX del modelo base mistral_large5 (identificado en los tags como `mistral_large5`), publicado por el usuario allenfp20. Se trata de una cuantización mixta de precisión realizada con oQ (oMLX v0.8.6rc2), una herramienta de cuantización para Apple Silicon, que produce un checkpoint de aproximadamente 100.162B pesos lógicos con un promedio efectivo de 3.992 bits por peso.

El modelo está orientado a inferencia en hardware Apple mediante MLX y combina bloques de 3 bits afines (90,048% de los pesos), MXFP4 (3,216%), 8 bits afines (4,989%) y capas en BF16 (1,747%) para preservar la precisión en componentes sensibles. Incluye además una cabeza MTP (multi-token prediction) de 3.300B pesos y un módulo de visión de 1.670B pesos, lo que indica que el modelo base es multimodal y soporta decodificación especulativa mediante predicción de múltiples tokens.

Su relevancia radica en que permite ejecutar un modelo de escala ~95B en Apple Silicon con un tamaño en disco de 49,980 GB (46,548 GiB), algo inviable en BF16. El alcance de parámetros indicado en el repositorio no está verificado, por lo que las cifras de tamaño deben tratarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia mistral_large5), con cabeza MTP y modulo de vision |
| Parametros totales | 100.162B logicos (95.192B en el modelo de lenguaje, 1.670B en vision, 3.300B en la cabeza MTP) |
| Parametros activos | 7B segun la nomenclatura A7B (no verificado en la informacion proporcionada) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit grupo 64 (90,048%), MXFP4 grupo 32 (3,216%), affine 8-bit grupo 64 (4,989%), BF16 (1,747%); promedio efectivo 3.992 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Los tags y la model card indican que pertenece a la familia `mistral_large5`, que es un modelo multimodal (incluye modulo de vision de 1.670B pesos) y que incorpora una cabeza MTP (multi-token prediction) de 3.300B pesos, tecnica habitual para acelerar la generacion mediante decodificacion especulativa. La nomenclatura "95B-A7B" sugiere una arquitectura de mezcla de expertos con aproximadamente 95B parametros totales y 7B activos, aunque este dato no aparece confirmado en la informacion proporcionada.

No se dispone de datos sobre el entrenamiento del modelo base: numero de tokens, composicion del dataset, uso de RLHF o DPO, ni innovaciones tecnicas adicionales. El unico proceso documentado es la cuantizacion posterior mediante oQ (oMLX v0.8.6rc2), que asigna precision variable por bloques: 3 bits para la mayoria de los pesos, MXFP4 para un 3,2%, 8 bits para un 5% y BF16 para un 1,7%, buscando un equilibrio entre compresion y calidad.

## Capacidades

- Generacion de texto y razonamiento, inferidos de la arquitectura tipo transformer de la familia mistral_large5.
- Procesamiento de imagenes: el checkpoint incluye un modulo de vision de 1.670B pesos, lo que indica capacidad multimodal.
- Decodificacion especulativa mediante la cabeza MTP de 3.300B pesos, orientada a reducir la latencia de generacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint en formato MLX con 46,548 GiB de almacenamiento esta pensado para ejecutarse con el framework MLX en equipos Mac con memoria unificada amplia (por ejemplo, Mac Studio de 64 GB o superiores), permitiendo usar un modelo de escala ~95B sin GPU dedicada.
- Asistentes multimodales en escritorio: gracias al modulo de vision de 1.670B pesos, el modelo puede describir imagenes, responder preguntas sobre capturas de pantalla o documentos escaneados en aplicaciones locales de escritorio.
- Generacion de texto acelerada por MTP: la cabeza de multi-token prediction permite generar varios tokens por paso de decodificacion, reduciendo la latencia en tareas interactivas como chat o autocompletado.
- Prototipado de aplicaciones de IA en macOS: el formato MLX se integra con el ecosistema de Apple (mlx-lm, mlx-vlm), facilitando el desarrollo y las pruebas de aplicaciones de IA generativa sin infraestructura en la nube.
- Evaluacion de cuantizacion extrema: con 3.992 bits/peso de promedio, el checkpoint es util para investigar el impacto de la cuantizacion de 3 bits en tareas de razonamiento, vision y generacion, comparandolo con el modelo base en BF16.
- Servicio de inferencia con memoria unificada: en un Mac Studio o Mac Pro con 64-128 GB de memoria unificada, el modelo puede servirse localmente para uso personal o de pequeno equipo, evitando costes de GPU en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 49,980 GB (46,548 GiB) en disco; en inferencia se necesita al menos esa cantidad de memoria unificada, mas el overhead de KV cache y buffers de ejecucion, por lo que se recomienda un minimo de 64 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (Mac Studio, Mac Pro, MacBook Pro de gama alta); no es compatible con GPUs NVIDIA/AMD sin conversion previa del formato MLX a otro formato.
- Cabe en GPU de consumo: si, en Apple Silicon de gama alta con 64 GB o mas de memoria unificada; no cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: MLX (mlx-lm, mlx-vlm) y oMLX (oMLX v0.8.6rc2, herramienta con la que se cuantizo); el formato safetensors de MLX no es directamente compatible con vLLM, llama.cpp, Ollama o TGI sin conversion.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas de modelos comparables en la informacion proporcionada. La unica referencia disponible es el modelo base mistral_large5 en BF16, respecto al cual este checkpoint reduce el almacenamiento a 46,548 GiB con 3.992 bits/peso de promedio, a costa de una posible perdida de precision en los pesos cuantizados a 3 bits.

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100.162B logicos (95B LM + 1.67B vision + 3.3B MTP) | no disponible | Mixta, 3.992 bits/peso promedio | no disponible | Hugging Face (MLX) |
| mistral_large5 (base) | no disponible | no disponible | BF16 | no disponible | no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantizacion a 3 bits en el 90% de los pesos puede degradar la calidad en tareas sensibles a la precision, como matematicas, razonamiento complejo o generacion de codigo.
- El alcance de parametros no esta verificado por la plataforma; las cifras de tamano y los 7B activos son inferidos de la nomenclatura y deben confirmarse.
- No se especifica la licencia, lo que impide determinar si el uso comercial esta permitido; es imprescindible consultar la licencia del modelo base mistral_large5 antes de cualquier despliegue en produccion.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni riesgo de alucinacion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPUs NVIDIA, AMD ni en servidores Linux sin conversion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (2026-12-20), por lo que no cuenta con validacion de la comunidad.
- No hay datos de benchmarks que permitan evaluar el impacto real de la cuantizacion frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx
