# d9beuD/Qwen4-35B-A3B-oQ2-mtp

## Resumen

Qwen4-35B-A3B-oQ2-mtp es una cuantizacion de precision mixta en formato MLX del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma el usuario d9beuD mediante la herramienta oQ (oMLX v0.8.5), que aplica niveles de bits distintos segun la sensibilidad de cada capa. El objetivo es claro: comprimir un modelo MoE de 56.823.261.843 parametros totales hasta unos 27 GB de pesos para que pueda ejecutarse en un Mac con memoria unificada de 48 GB o superior, algo imposible con el checkpoint bf16 original.

El modelo conserva la arquitectura MoE del original, con 35B de parametros totales y aproximadamente 3B activos por token segun la nomenclatura A3B, ademas de la cabeza de prediccion multi-token (MTP) para decodificacion especulativa y el codificador de vision. Esto lo convierte en un modelo multimodal image-text-to-text capaz de procesar imagenes y texto, con soporte de tool calling heredado del modelo base.

Su relevancia es practica: permite desplegar un MoE multimodal de gran tamano en hardware Apple Silicon de gama alta, con una penalizacion de precision controlada mediante cuantizacion mixta. No obstante, depende de un runtime especifico (oMLX v0.8.5 o superior) y no funciona con mlx-lm ni mlx-vlm estandar, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con MTP y vision encoder |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ nivel 2, precision mixta: 2 bits (57,2%), 4 bits (37,9%), 8 bits (5,0%); tamano efectivo ~3,84 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (bfloat16 en pesos no cuantizados, escalas y sesgos) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 56.823.261.843 parametros totales y unos 3B activos por token, disenado para equilibrar capacidad y coste de inferencia. Incluye una cabeza de prediccion multi-token (MTP) con `mtp_num_hidden_layers: 1`, que permite decodificacion especulativa y acelera la generacion, y un codificador de vision que habilita la entrada de imagenes. Tambien incorpora una tabla de embeddings N-gram.

Esta version concreta no reentrena el modelo, sino que cuantiza el checkpoint original con oQ en nivel 2. La herramienta asigna anchos de bits por capa segun un mapa de sensibilidad medido sobre d9beuD/Qwen4-35B-A3B-oQ4e-mtp (128 muestras de 256 tokens, conjunto de calibracion `code_multilingual`), porque el checkpoint bf16 completo no cabe en memoria en un Mac de 128 GB. El grupo de cuantizacion es 64 por defecto, con algunos modulos en 32 o 128. Se conservan la cabeza MTP, el codificador de vision y la tabla de embeddings N-gram. El tokenizer es el encoding oficial de chat de Qwen4 (codigo Python propio, requiere `trust_remote_code=True`).

## Capacidades

- Generacion de texto y razonamiento en conversaciones multi-turno.
- Procesamiento de imagenes junto a texto (pipeline image-text-to-text), gracias al vision encoder incluido.
- Generacion de codigo y matematicas, con calibracion de cuantizacion orientada a codigo multilingue.
- Decodificacion especulativa mediante la cabeza MTP conservada, que acelera la inferencia.
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades de agente y razonamiento multi-paso, segun las caracteristicas del modelo base.
- Capacidades multilingues: no se detallan en la informacion disponible.

## Casos de uso

- Desarrollo asistido por IA en local sobre Mac: un desarrollador puede ejecutar el modelo en un Mac de 48 GB o mas y usarlo para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube, aprovechando la calibracion orientada a codigo.
- Prototipado de asistentes multimodales: el modelo acepta imagenes y texto, por lo que sirve para construir demos de descripcion de capturas, extraccion de datos de documentos escaneados o soporte visual en entornos de desarrollo.
- Agentes con tool calling en escritorio: al conservar el soporte de function calling del modelo base, puede integrarse en flujos de automatizacion local que consulten APIs, ejecuten comandos o gestionen archivos.
- Evaluacion de modelos MoE en Apple Silicon: util para investigadores que quieran medir el impacto de la cuantizacion mixta a ~3,84 bits por peso frente al checkpoint bf16 en tareas de razonamiento y codigo.
- Generacion de texto con latencia reducida: la cabeza MTP permite decodificacion especulativa, adecuada para aplicaciones interactivas donde importa el tiempo por token.
- Procesamiento por lotes en local: al caber en memoria unificada de un Mac de gama alta, permite ejecutar tareas de generacion y clasificacion de texto e imagen sin infraestructura de GPU dedicada.
- Investigacion en cuantizacion: el reparto por capas (2, 4 y 8 bits) y el mapa de sensibilidad publicado lo convierten en material de referencia para estudiar estrategias de compresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 27 GB de pesos; se recomienda un Mac con memoria unificada claramente superior, por ejemplo 48 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o mas (serie M con configuracion alta). No se especifican modelos de GPU NVIDIA.
- Cabe en consumer GPU: no se indica; el formato MLX esta orientado a Apple Silicon, no a CUDA.
- Opciones de despliegue: oMLX v0.8.5 o superior, que sirve `qwen4_moe` mediante su motor Qwen4 (texto, imagen y decodificacion especulativa MTP). mlx-lm y mlx-vlm estandar no soportan esta arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2-mtp | 56,8B totales, ~3B activos | no disponible | MLX safetensors, ~3,84 bits/peso | Apache 2.0 | Cuantizacion mixta con MTP y vision; requiere oMLX |
| Qwen4-35B-A3B-oQ2h-mtp (d9beuD) | 56,8B totales, ~3B activos | no disponible | MLX safetensors | Apache 2.0 | Variante con rotacion Hadamard, mismo tamano |
| Qwen4-35B-A3B-oQ4e-mtp (d9beuD) | 56,8B totales, ~3B activos | no disponible | MLX safetensors | Apache 2.0 | Cuantizacion de mayor precision usada para el mapa de sensibilidad |
| Qwen/Qwen4-35B-A3B | 56,8B totales, ~3B activos | no disponible | safetensors bf16 | Apache 2.0 | Modelo base sin cuantizar |

## Limitaciones y advertencias

- La cuantizacion a ~3,84 bits por peso puede degradar la calidad frente al modelo bf16, especialmente en tareas sensibles a la precision numerica; no se han publicado evaluaciones comparativas.
- El mapa de sensibilidad se midio sobre un checkpoint cuantizado de 4 bits, no sobre el modelo completo, lo que puede introducir desviaciones en la asignacion de bits.
- Requiere oMLX v0.8.5 o superior; no funciona con mlx-lm ni mlx-vlm estandar, lo que reduce la portabilidad y ata el despliegue a un runtime concreto.
- El tokenizer usa codigo Python propio y exige `trust_remote_code=True`; conviene revisar el codigo antes de ejecutarlo en produccion.
- El modelo esta pensado para Apple Silicon con memoria unificada alta; no es desplegable en GPUs NVIDIA con los runtimes habituales.
- Riesgo de alucinacion y sesgos heredados del modelo base, no documentados en esta ficha.
- Idiomas soportados y longitud de contexto no disponibles; verificar antes de usarlo en produccion multilingue o con contextos largos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y cumplir las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante con rotacion Hadamard: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ2h-mtp
- Checkpoint usado para el mapa de sensibilidad: https://huggingface.co/d9beuD/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx
- Documentacion del tokenizer: README-tokenizer.md (en el repositorio del modelo)
- Plantilla de chat y tokenizer compatible: tokenizer-compat/ (en el repositorio del modelo)
