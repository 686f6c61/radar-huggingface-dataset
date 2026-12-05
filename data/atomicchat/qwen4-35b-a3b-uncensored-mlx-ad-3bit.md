# AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit

## Resumen

Qwen4-35B-A3B-Uncensored-MLX-AD-3bit es una cuantizacion en formato MLX del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por AtomicChat. Se trata de una variante "uncensored" obtenida mediante una edicion de rechazos (abliteration) de escala 1.8, aplicada sobre los pesos del modelo base y posteriormente cuantizada para su ejecucion en hardware Apple Silicon a traves de la libreria MLX y mlx-vlm. El pipeline declarado es image-text-to-text, por lo que el modelo conserva capacidad multimodal de entrada de imagen y texto.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE de gran tamano (55.964.637.075 parametros totales segun los safetensors, con 3B activos segun la nomenclatura A3B), una cuantizacion mixta de 3 y 8 bits disenada especificamente para MLX, y una modificacion de alineacion que elimina parte de los rechazos del modelo original. El resultado es un artefacto de 27 GB orientado a inferencia local en Mac con memoria unificada.

El modelo base Qwen4-35B-A3B pertenece a la familia Qwen4 de Alibaba, con licencia Apache 2.0. Esta version cuantizada hereda esa licencia. No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni los resultados de benchmarks de esta variante concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision, formato MLX |
| Parametros totales | 55.964.637.075 |
| Parametros activos | 3B (segun nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit affine en grupos de 64 (expertos enrutados y tablas n-gram), 8-bit en otros modulos de lenguaje, BF16 en la torre de vision |
| Idiomas soportados | no disponible (la model card menciona edicion de rechazos EN/RU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 55.964.637.075 parametros totales y aproximadamente 3B parametros activos por token, segun la denominacion A3B. Incluye una torre de vision que permite entrada de imagen ademas de texto, lo que justifica el pipeline image-text-to-text. La cuantizacion de AtomicChat aplica pesos afines de 3 bits en grupos de 64 a los expertos enrutados y a las tablas n-gram, mantiene otros modulos elegibles del lenguaje en 8 bits y deja la torre de vision en BF16. La publicacion se valida con carga estricta, comprobacion aritmetica y una prueba de humo con imagen en color.

Sobre el entrenamiento del modelo base no se dispone de datos en la informacion proporcionada: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. La modificacion "uncensored" consiste en una edicion de rechazos (abliteration) de escala 1.8 aplicada sobre los pesos, orientada a los idiomas ingles y ruso, segun la model card. Esta edicion altera el comportamiento de alineacion del modelo original y no constituye un reentrenamiento.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato conversacional.
- Entrada multimodal imagen-texto: acepta imagenes junto con texto gracias a la torre de vision en BF16.
- Razonamiento y generacion de codigo, heredados del modelo base Qwen4-35B-A3B.
- Comportamiento sin rechazos (uncensored) en ingles y ruso tras la edicion de abliteration de escala 1.8.
- Capacidad MoE con 3B parametros activos, lo que reduce el coste computacional por token frente a un modelo denso del mismo tamano total.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Cobertura multilingue: no disponible; la model card solo menciona edicion de rechazos en EN/RU.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y la cuantizacion mixta de 3 y 8 bits permiten ejecutar un MoE de 56B parametros totales en Macs con memoria unificada suficiente, usando mlx-vlm como runtime.
- Asistente conversacional sin filtros de rechazo: util para investigacion sobre alineacion, evaluacion de sesgos y estudios de comportamiento de modelos abliterated en ingles y ruso.
- Procesamiento de documentos con imagenes: al aceptar entrada image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o formularios combinados con instrucciones textuales.
- Prototipado de agentes multimodales en local: la ventana de contexto no esta documentada, pero el modelo sirve para experimentar con pipelines de vision-lenguaje sin depender de API externa.
- Generacion de codigo en entornos de desarrollo sobre Mac: con 3B parametros activos por token, el coste de decodificacion es contenido y permite iteracion interactiva en local.
- Evaluacion comparativa de cuantizaciones: este checkpoint sirve como referencia del escalon AD-3bit frente a otras cuantizaciones del mismo modelo base (GGUF y otras variantes MLX) para medir degradacion de calidad.
- Investigacion en seguridad de modelos: permite estudiar como la abliteration de escala 1.8 afecta a la tasa de rechazos y a la calidad general en tareas sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 27 GB, por lo que se necesita al menos esa cantidad de memoria unificada mas overhead del runtime; se recomienda un minimo de 32 GB y, para contexto largo, 48-64 GB.
- Hardware objetivo: Apple Silicon (serie M) con memoria unificada; el formato MLX no esta pensado para GPUs NVIDIA.
- Cabe en GPU consumer: no aplica en el sentido habitual; en Mac, modelos con 32 GB o mas de memoria unificada pueden cargarlo, con margen ajustado en configuraciones de 32 GB.
- Opciones de despliegue: mlx-vlm (runtime declarado), con las versiones mlx 0.32.5 y transformers 5.17.0 indicadas en la model card. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit | 55.964.637.075 totales, 3B activos | no disponible | MLX safetensors, 3/8 bits mixto | Apache 2.0 | Variante uncensored para Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B nominales (A3B), totales no disponibles | no disponible | safetensors | Apache 2.0 | Modelo original alineado, multimodal |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | mismo modelo base | no disponible | GGUF | Apache 2.0 | Misma edicion de rechazos, orientada a llama.cpp y hardware variado |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina rechazos de forma deliberada: el modelo puede generar contenido danino, sesgado o inapropiado sin las salvaguardas del modelo original. No es adecuado para aplicaciones de cara al publico sin capas de moderacion externas.
- La edicion de rechazos esta validada para ingles y ruso; el comportamiento en otros idiomas, incluido el espanol, no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion a 3 bits en expertos puede incrementar la degradacion de calidad respecto al modelo en BF16.
- No hay informacion sobre la longitud de contexto soportada ni sobre el impacto de la cuantizacion en tareas de contexto largo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; la responsabilidad legal del uso recae en el desplegador.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a ecosistemas CUDA sin reconversion.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en diciembre de 2026; no cuenta con validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-MLX-AD-3bit
- Variante GGUF del mismo autor: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio mlx-vlm: https://github.com/Blaizzy/mlx-vlm
