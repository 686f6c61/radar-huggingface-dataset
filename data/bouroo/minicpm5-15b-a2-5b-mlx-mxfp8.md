# bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp8

## Resumen

MiniCPM5-15B-A2.5B-mlx-mxfp8 es una cuantizacion en formato MLX MXFP8 del modelo base openbmb/MiniCPM5-15B-A2.5B, desarrollado por OpenBMB / ModelBest. Se trata de un transformer de tipo MoE (mixture of experts) con 15.002.556.640 parametros totales y 2.500 millones de parametros activos por token, disenado para ejecutarse en Apple Silicon mediante la libreria mlx-vlm. La cuantizacion la firma el usuario bouroo y emplea precision de coma flotante de 8 bits con group_size 32 en todos los tensores, lo que da 8,255 bits por peso y un peso en disco de aproximadamente 15 GB.

El modelo resuelve el problema de desplegar un MoE de 15B en hardware de consumo Apple (M-series) manteniendo una calidad cercana al original: segun las mediciones del autor, la version MXFP8 acierta 8 de 10 preguntas deterministicas de codigo frente a 6 de 10 de la variante MXFP4, a costa de la mitad de velocidad (55,8 tok/s servidos frente a 86,7 tok/s). Es relevante ahora porque los MoE de grano fino con pocos parametros activos permiten inferencia local con throughput aceptable, y porque el soporte de la arquitectura minicpm5_moe en mlx-vlm solo llego en la version 0.8.3.

La ficha describe exclusivamente esta build cuantizada; los datos de arquitectura, contexto y licencia provienen de la model card del autor y del repositorio de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo minicpm5_moe), 28 capas, 160 expertos con top-16 |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2,5B) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | MXFP8 (8-bit float, group_size 32, todos los tensores); existe variante MXFP4 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards: model-0000{1,2,3}-of-00003.safetensors), index JSON, tokenizer y chat_template.jinja |
| Tamano del repositorio | 15,5 GB |
| Bits por peso | 8,255 |
| Vocabulario | 130.560 tokens |
| Libreria de inferencia | mlx-vlm >= 0.8.3 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 28 capas, 160 expertos y enrutamiento top-16, lo que resulta en 2,5B parametros activos sobre un total de 15B. Esta configuracion de grano fino (muchos expertos pequenos, pocos activos) busca maximizar la capacidad del modelo manteniendo el coste computacional por token bajo, lo que explica que la build MXFP8 alcance 55,8 tok/s servidos en un M4 Pro de 48 GB. El vocabulario de 130.560 tokens y la ventana de contexto de 524.288 tokens estan documentados en la model card de la cuantizacion.

Sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO, innovaciones como decodificacion especulativa o attention lineal) no se proporciona informacion en los materiales disponibles. La model card de esta build solo documenta el proceso de cuantizacion: conversion con `mlx_vlm.convert` a MXFP8 con group_size 32, y la implementacion de la arquitectura minicpm5_moe en mlx-vlm (PR #2866, commit 7150870c, incluido en la version 0.8.3). El modelo soporta un modo de razonamiento controlado por el parametro `enable_thinking`, que por defecto esta activado y que el autor recomienda desactivar para tareas de generacion de codigo en modo greedy.

## Capacidades

- Generacion de texto y codigo: el autor verifica la generacion correcta de codigo Python en modo greedy con tres prompts de programacion.
- Razonamiento aritmetico y evaluacion de expresiones: en la prueba de 10 preguntas deterministicas de tipo "que imprime este codigo", la build MXFP8 obtiene 8/10 aciertos por coincidencia exacta de cadena.
- Modo de razonamiento (thinking): soportado mediante `enable_thinking` en la plantilla de chat; activado por defecto, con razonamiento escrito en linea.
- Inferencia multimodal potencial: la libreria mlx-vlm y el uso de `num_images=0` en la plantilla de chat sugieren soporte de imagenes en el modelo base, aunque esta build no documenta explicitamente capacidades de vision.
- Servido via API compatible con OpenAI: `python -m mlx_vlm.server` expone `/v1/chat/completions`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; el contexto de 524.288 tokens lo hace tecnicamente viable, pero no hay validacion publicada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Asistente de codigo local en Apple Silicon: el modelo genera funciones Python correctas en modo greedy y se integra en scripts con `mlx_vlm.generate`, lo que permite autocompletado y generacion de funciones sin enviar codigo a la nube. Es adecuado porque el throughput de 55,8 tok/s servidos es suficiente para completaciones interactivas.
- Servidor de inferencia para agentes en macOS: mediante `mlx_vlm.server` se expone una API compatible con OpenAI en el puerto elegido, de modo que frameworks de agentes pueden apuntar a `localhost` y consumir el modelo con contexto largo de hasta 524.288 tokens.
- Procesamiento de documentos extensos: la ventana de 524.288 tokens permite cargar bases de codigo, transcripciones o documentacion tecnica completa en una sola peticion para resumen, extraccion o preguntas sobre el contenido.
- Evaluacion y prototipado de MoE en hardware de consumo: investigadores pueden comparar el comportamiento de un MoE de 15B con 2,5B activos frente a modelos densos del mismo tamano en un M4 Pro de 48 GB, usando las dos builds MXFP8 y MXFP4 del mismo autor.
- Tareas de razonamiento con verificacion aritmetica: con `enable_thinking=True` el modelo expone su cadena de razonamiento, util para depurar respuestas en problemas de matematicas o evaluacion de expresiones, aunque el autor advierte que en greedy el modo thinking divaga en tareas de codigo.
- Despliegue offline en portatiles Apple: el peso de 15 GB cabe en un M4 Pro de 48 GB y permite trabajar sin conexion en entornos con requisitos de privacidad, a cambio de renunciar a la velocidad de la variante MXFP4.

## Benchmarks y rendimiento

Los unicos datos disponibles son las mediciones del autor en un M4 Pro de 48 GB, con temperatura 0, `enable_thinking=False`, tres prompts de codigo por tres ejecuciones y mediana.

| Build | Tamano | tok/s servidos | tok/s en proceso | Aciertos exactos (10 preguntas) |
|---|---:|---:|---:|---:|
| MXFP8 (este repo) | 15 GB | 55,8 | 58,2 | 8/10 |
| MXFP4 (mismo autor) | 7,8 GB | 86,7 | 98,9 | 6/10 |

El coste del servido frente a la inferencia en proceso es de aproximadamente un 4 % para MXFP8 y un 12 % para MXFP4. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: unos 15 GB para los pesos MXFP8, mas overhead de contexto y activaciones; el autor lo ejecuta en un M4 Pro con 48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon de la familia M con al menos 24-32 GB de memoria unificada para margen comodo; validado en M4 Pro de 48 GB. No hay datos de rendimiento en GPUs NVIDIA o AMD, ya que el formato MLX es especifico de Apple.
- GPU de consumo: cabe en Macs con 32 GB o mas de memoria unificada; la variante MXFP4 del mismo autor (7,8 GB) reduce el requisito a la mitad.
- Opciones de despliegue: mlx-vlm >= 0.8.3 (obligatorio; 0.8.2 falla con "Model type minicpm5_moe not supported"), servidor `mlx_vlm.server` compatible con la API de OpenAI. LM Studio no carga el modelo todavia porque su motor MLX `omlx@0.8.0` incluye mlx_vlm 0.8.1.
- Latencia y throughput: 55,8 tok/s servidos y 58,2 tok/s en proceso en M4 Pro de 48 GB con MXFP8; 86,7 y 98,9 tok/s respectivamente con MXFP4.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---:|---:|---|---|---|
| MiniCPM5-15B-A2.5B MXFP8 (este) | 15B | 2,5B | 524.288 | MLX MXFP8 | Apache-2.0 | 55,8 tok/s servidos en M4 Pro 48 GB; 8/10 en prueba aritmetica |
| MiniCPM5-15B-A2.5B MXFP4 (bouroo) | 15B | 2,5B | 524.288 | MLX MXFP4 | Apache-2.0 | 86,7 tok/s servidos; 6/10 en la misma prueba |
| openbmb/MiniCPM5-15B-A2.5B (base) | 15B | 2,5B | 524.288 | safetensors | Apache-2.0 | Pesos originales sin cuantizar; requiere mas memoria |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de mlx-vlm >= 0.8.3: con la version 0.8.2 la carga falla; LM Studio no funciona todavia por incluir 0.8.1.
- Exclusivo de Apple Silicon: el formato MLX no se ejecuta en GPUs NVIDIA, AMD ni en CPU x86 convencional.
- El modo thinking esta activado por defecto y en generacion greedy produce divagaciones en lugar de codigo; es necesario pasar `enable_thinking=False` para tareas de programacion.
- La evaluacion de calidad del autor se basa en solo 10 preguntas deterministicas, una muestra pequena que no permite conclusiones robustas sobre la degradacion de la cuantizacion.
- La cuantizacion MXFP8 introduce errores aritmeticos observados (la variante MXFP4 respondio 0 a `sum(range(5))`); en MXFP8 la tasa de fallo es menor pero no nula.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para esta build ni para el modelo base.
- Idiomas soportados no declarados; no se puede garantizar calidad fuera del ingles.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base openbmb/MiniCPM5-15B-A2.5B antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Variante MXFP4 del mismo autor: https://huggingface.co/bouroo/MiniCPM5-15B-A2.5B-mlx-mxfp4
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- PR de soporte minicpm5_moe: https://github.com/Blaizzy/mlx-vlm/pull/2866
