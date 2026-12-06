# bambocher/Qwen3.5-0.8B-heretic-oQ8-mtp

## Resumen

Qwen3.5-0.8B-heretic-oQ8-mtp es una cuantizacion de precision mixta del modelo Qwen3.5-0.8B, publicado por el usuario bambocher en Hugging Face. El modelo base es un transformer multimodal de Qwen (Alibaba) de aproximadamente 873 millones de parametros, que incluye un componente de vision y una cabeza de prediccion multi-token (MTP). Sobre esa base se aplico una "ablacion de rango arbitrario" (ARA) mediante la herramienta Heretic v2.0.0, que elimina los comportamientos de rechazo del modelo original: segun la model card, pasa de 97/100 rechazos en el original a 0/100.

La relevancia de esta publicacion es doble. Por un lado, demuestra el flujo de "descensura" de modelos mediante tecnicas de ablacion de direcciones en el espacio de activaciones, con bajo coste computacional y manteniendo la cabeza MTP intacta. Por otro, emplea oQ (oMLX v0.7.3), un esquema de cuantizacion de precision mixta orientado a Apple Silicon (MLX), con un promedio efectivo de 9,386 bits por peso y un almacenamiento total de aproximadamente 0,954 GiB.

El checkpoint esta pensado para inferencia local en equipos con chip de Apple, no para despliegue en GPU de servidor. Se trata de un modelo pequeno, con contexto no especificado en la informacion disponible, y con licencia no declarada en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; pesos cuantizados en MLX |
| Parametros totales | 873.438.784 (0,873B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta oQ: affine 8-bit con grupo de 64 (88,185% de los pesos) y BF16 (11,815%); promedio efectivo 9,386 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |

Desglose de almacenamiento por componente:

| Componente | Pesos logicos | Almacenamiento |
|---|---|---|
| Modelo de lenguaje | 0,752B | 0,800 GB / 0,745 GiB |
| Vision | 0,101B | 0,201 GB / 0,187 GiB |
| Cabeza MTP | 0,020B | 0,024 GB / 0,022 GiB |
| Total | 0,873B | 1,025 GB / 0,954 GiB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B, un transformer de Qwen con un codificador de vision integrado (0,101B de parametros) y una cabeza de prediccion multi-token (0,020B). La cabeza MTP permite generar varios tokens por paso de decodificacion, lo que habitualmente se emplea para decodificacion especulativa o para acelerar la inferencia en modelos pequenos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF/DPO) del modelo original en la informacion proporcionada.

La modificacion principal es la ablacion de rango arbitrario (ARA) aplicada con Heretic v2.0.0 sobre las capas 1 a 19, con los parametros: preserve_good_behavior_weight 0,8199, steer_bad_behavior_weight 0,0001, overcorrect_relative_weight 1,0547 y neighbor_count 14. Esta tecnica proyecta las activaciones fuera de la direccion asociada al comportamiento de rechazo, preservando el resto de capacidades. La cuantizacion posterior con oQ (oMLX v0.7.3) mantiene en BF16 el 11,815% de los pesos (probablemente capas sensibles y componentes de vision/MTP) y aplica affine 8-bit con grupo de 64 al resto.

## Capacidades

- Generacion de texto y razonamiento general, heredadas del modelo base Qwen3.5-0.8B.
- Procesamiento de imagenes: el checkpoint conserva el modulo de vision (0,101B de parametros), por lo que mantiene capacidad multimodal.
- Prediccion multi-token mediante la cabeza MTP, util para decodificacion especulativa.
- Comportamiento sin rechazos: la ablacion reduce los rechazos de 97/100 a 0/100 segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta empaquetado para MLX y ocupa menos de 1 GiB, por lo que se puede ejecutar en un Mac con memoria unificada de 8 GB o mas, ideal para prototipado sin GPU dedicada.
- Procesamiento de imagenes en local: al conservar el modulo de vision, sirve para tareas de descripcion de imagenes, extraccion de texto de capturas o clasificacion visual en flujos offline donde no se quiere enviar datos a la nube.
- Generacion de texto sin filtros en entornos de investigacion: util para estudiar el efecto de la ablacion ARA sobre la distribucion de salida (la model card reporta una divergencia KL de 0,1412 frente al original).
- Decodificacion especulativa en pipelines de baja latencia: la cabeza MTP permite proponer varios tokens candidatos por paso, lo que reduce el numero de evaluaciones del modelo principal en tareas de autocompletado.
- Educacion y experimentacion: modelo pequeno y ligero para ensenar tecnicas de cuantizacion de precision mixta y de edicion de comportamiento en modelos.
- Evaluacion comparativa de tecnicas de "descensura": sirve como referencia reproducible para medir rechazos y divergencia KL frente a otras herramientas de ablacion.
- Chatbot de proposito general en dispositivos con recursos limitados: para asistentes personales o demos donde el tamano del modelo y la velocidad priman sobre la calidad.

## Benchmarks y rendimiento

La model card solo reporta metricas del efecto de la ablacion, no benchmarks estandar de capacidades:

| Metrica | Este modelo | Modelo original (Qwen/Qwen3.5-0.8B) |
|---|---|---|
| Rechazos | 0/100 | 97/100 |
| Divergencia KL | 0,1412 | 0 (por definicion) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de capacidades en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,954 GiB de pesos; con overhead de runtime MLX, entre 1,5 y 2,5 GB de memoria unificada en la practica.
- GPU recomendadas: chips de Apple (series M1, M2, M3, M4) por el formato MLX; no es un checkpoint directamente compatible con CUDA sin conversion.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada. En GPU NVIDIA consumer requeriria conversion a otro formato (por ejemplo, GGUF), no incluida en el repo.
- Opciones de despliegue: MLX (libreria nativa del repo) y oMLX; vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa para este checkpoint tal como se publica.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-heretic-oQ8-mtp | 0,873B | no disponible | no disponible | safetensors MLX | Version descensurada y cuantizada |
| Qwen/Qwen3.5-0.8B | 0,8B (aprox.) | no disponible | no disponible | safetensors | Modelo base original, con rechazos en el 97% de las pruebas |
| Otras variantes Heretic de modelos pequenos | variable | no disponible | no disponible | variable | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de datos de rendimiento comparado con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablacion ARA elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o inseguro sin filtros; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- La divergencia KL de 0,1412 respecto al original indica un cambio medible en la distribucion de salida; pueden aparecer degradaciones en tareas que dependan de los comportamientos ablacionados.
- Riesgo de alucinacion: inherente a un modelo de 0,8B; la capacidad de razonamiento y de hechos verificables es limitada.
- Licencia no declarada: no se puede confirmar si el uso comercial esta permitido; conviene consultar la licencia del modelo base Qwen3.5-0.8B antes de usarlo en produccion.
- Idiomas y contexto no documentados: no hay garantias sobre el soporte multilingue ni sobre la ventana de contexto maxima.
- Dependencia de MLX: el checkpoint no es portable a ecosistemas CUDA sin conversion, lo que limita su uso en servidores NVIDIA.
- Modelo de autor individual con 73 descargas y 0 likes: sin validacion comunitaria ni mantenimiento garantizado.
- La model card indica que se re-cuantizo el 2026-11-12; versiones anteriores pueden diferir y deberian descargarse de nuevo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bambocher/Qwen3.5-0.8B-heretic-oQ8-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Heretic (proyecto de ablacion): https://heretic-project.org
- oQ / oMLX (cuantizacion): https://github.com/jundot/omlx
