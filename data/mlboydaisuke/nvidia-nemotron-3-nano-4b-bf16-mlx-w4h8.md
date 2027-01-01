# mlboydaisuke/NVIDIA-Nemotron-3-Nano-4B-BF16-MLX-w4h8

## Resumen

NVIDIA-Nemotron-3-Nano-4B-BF16-MLX-w4h8 es una conversión cuantizada del modelo nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 realizada por el usuario mlboydaisuke, empaquetada en formato MLX para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base, del que no se ofrecen detalles de arquitectura en la model card más allá del tag nemotron_h, se distribuye en una cuantización mixta: capas lineales del cuerpo a 4 bits, embeddings y cabeza de salida a 8 bits, y tensores pequeños (normas) en bfloat16.

El objetivo de esta publicación no es tanto ofrecer un modelo nuevo como servir de referencia reproducible para edge-llm-bench, un banco de pruebas que compara runtimes de inferencia solo cuando los ficheros comparados almacenan el cuerpo, el token embedding y la cabeza de salida con las mismas anchuras de cuantización. Sus anchuras coinciden con las de Nemotron-3-Nano-4B_int4_gpu_composite_v0200.litertlm de litert-community, lo que habilita comparaciones controladas entre MLX y LiteRT.

La ficha resulta relevante para desarrolladores que evalúan el despliegue local de modelos medianos en portátiles y equipos con chip de Apple, y para quienes necesitan una cuantización de referencia documentada paso a paso. La licencia es la NVIDIA Nemotron Open Model License, publicada por NVIDIA y modificada el 15 de diciembre de 2025, por lo que su uso comercial exige leer sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | tipo nemotron_h (según tag de Hugging Face); detalles no disponibles |
| Parametros totales | no disponibles (el identificador indica 4B, dato no verificado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine: 4 bits en todas las capas lineales del cuerpo (group_size 32), 8 bits en token embedding y output head (group_size 32), bfloat16 en tensores pequeños como normas (169 tensores) |
| Idiomas soportados | no disponibles |
| Licencia | nvidia-nemotron-open-model-license (versión modificada el 15 de diciembre de 2025) |
| Formato de pesos | safetensors (MLX), tamaño del repositorio 2.9 GB |

## Arquitectura y entrenamiento

No se proporciona información en la model card sobre la arquitectura interna del modelo base (capas, tipo de atención, mecanismo de mezcla de expertos o SSM) ni sobre los datos o procedimientos de entrenamiento (tokens, composición del dataset, RLHF, DPO). El único indicio arquitectónico es el tag nemotron_h. El autor de la model card del modelo base menciona "Improved using Qwen", sin más detalle.

El proceso de conversión sí está documentado. Se parte de nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 en la revisión dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f y se ejecuta la herramienta `convert` de mlx-lm 0.32.2 con cuantización afín y un predicado (`quant_predicate`) personalizado: `backbone.embeddings` y `lm_head` se cuantizan a 8 bits con group_size 32, mientras que el resto de módulos con método `to_quantized` pasa a 4 bits con group_size 32. Los tensores que no admiten cuantización (normas, entre otros) permanecen en bfloat16. El repositorio omite los ficheros Python del repositorio original porque mlx-lm no los necesita.

## Capacidades

- Generación de texto y conversación, según los tags text-generation y conversational.
- Plantilla de chat y tokenizador compatibles con Qwen3-Coder y Mistral NeMo respectivamente, lo que sugiere soporte de diálogo multi-turno con formato estándar.
- Modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat (el autor realizó la comprobación funcional con esa opción).
- Ejecución en Apple Silicon mediante mlx-lm y ejecución en CPU Linux x86_64 (comprobación básica del autor con mlx-lm 0.32.2, cuatro preguntas cortas respondidas correctamente).
- Tool calling, function calling, capacidades de agentes, visión, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Evaluación comparativa de runtimes en Apple Silicon: el modelo está pensado para edge-llm-bench, que solo compara runtime cuando los ficheros tienen las mismas anchuras de cuantización. Uso ideal para medir throughput y latencia de MLX frente a LiteRT con el int4_gpu_composite_v0200.litertlm como referencia pareada.
- Inferencia local en MacBook con chip de Apple: con 2.9 GB de pesos, el modelo cabe cómodamente en memoria unificada de equipos con 8 GB o más y permite ejecutar `mlx_lm.generate` sin GPU dedicada.
- Prototipado de asistentes de conversación: la plantilla de chat y el modo de razonamiento desactivable permiten alternar respuestas directas y razonamiento intermedio según el caso de uso.
- Pipeline de cuantización reproducible: la receta del repositorio (predicado sobre `backbone.embeddings` y `lm_head`) sirve como plantilla para cuantizar otros modelos Nemotron con mlx-lm y mantener anchuras consistentes entre formatos.
- Pruebas de regresión en CPU: el autor ejecutó el modelo en Linux x86_64 con mlx-lm, por lo que puede usarse en CI como test de humo de la instalación de MLX y de la plantilla de chat.
- Evaluación de calidad tras cuantización: al ser una variante w4h8 del BF16 original, permite comparar la degradación introducida por 4 bits en el cuerpo y 8 bits en embeddings y cabeza frente al modelo sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta una comprobación funcional: cuatro preguntas cortas respondidas correctamente con mlx-lm 0.32.2 en CPU Linux x86_64 y razonamiento desactivado.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 2.9 GB en disco en formato safetensors MLX; en ejecución, la memoria unificada necesaria es del orden de esa cifra más la caché KV, dependiente de la longitud de contexto (no indicada).
- Plataformas: Apple Silicon (requisito de MLX); el autor también lo probó en CPU Linux x86_64 con mlx-lm 0.32.2.
- GPU recomendadas: cualquier chip Apple Silicon (M1 en adelante); no se documentan requisitos específicos de memoria.
- Cabida en GPU de consumo: para Mac con 8 GB de memoria unificada o superior es viable; no hay datos para GPUs NVIDIA, ya que el formato MLX no es el soporte nativo de esas plataformas.
- Despliegue: mlx-lm 0.32.2 (Python 3.11 o superior) mediante `mlx_lm.generate`; no se documentan vLLM, Ollama, llama.cpp ni TGI para este formato.
- Latencia y throughput: no disponibles; el propósito del repositorio es precisamente ser medido con edge-llm-bench.

## Comparativa con modelos similares

| Modelo | Formato | Cuantizacion | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|
| mlboydaisuke/NVIDIA-Nemotron-3-Nano-4B-BF16-MLX-w4h8 | MLX safetensors | w4h8 (cuerpo 4 bits, embeddings y head 8 bits) | 2.9 GB | NVIDIA Nemotron Open Model License | Este modelo |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | safetensors (PyTorch) | bfloat16 | no disponible | NVIDIA Nemotron Open Model License | Modelo base sin cuantizar |
| litert-community/Nemotron-3-Nano-4B (int4_gpu_composite_v0200.litertlm) | LiteRT-LM | int4 con anchuras equivalentes | no disponible | no disponible | Referencia pareada para edge-llm-bench |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la model card; al derivar de un modelo entrenado por NVIDIA con datos no documentados, los sesgos del modelo base se heredan sin cambios.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o veracidad; la cuantización a 4 bits en el cuerpo puede introducir degradación adicional frente al BF16, no medida.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados; el tokenizador procede de Mistral NeMo, cuyas capacidades multilingües concretas no se detallan aquí.
- Restricciones de licencia: la NVIDIA Nemotron Open Model License exige leer el texto antes de usar el modelo y obliga a los redistribuidores a entregar una copia de la licencia a los destinatarios. Las condiciones concretas de uso comercial no se reproducen en la model card.
- Requisitos de formato: el repositorio solo es utilizable con MLX; no se ofrecen pesos GGUF ni safetensors en formato PyTorch, por lo que no es directamente desplegable en vLLM, TGI u Ollama.
- Ficheros omitidos: el repositorio no incluye los ficheros Python del modelo base; los consumidores deben confiar en el soporte de mlx-lm para la arquitectura nemotron_h.
- Estado de la publicación: 0 descargas y 0 likes en el momento de la consulta; es un artefacto de evaluación, no un modelo ampliamente validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3-Nano-4B-BF16-MLX-w4h8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Benchmark de referencia: https://github.com/john-rocky/edge-llm-bench
- Repositorio LiteRT-LM pareado: https://huggingface.co/litert-community/Nemotron-3-Nano-4B
- Licencia: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3-Nano-4B-BF16-MLX-w4h8/blob/main/LICENSE
- Licencia Apache 2.0 de componentes heredados: https://huggingface.co/mlboydaisuke/NVIDIA-Nemotron-3-Nano-4B-BF16-MLX-w4h8/blob/main/LICENSE-APACHE
- Source card del modelo base (revisión dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/blob/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f/README.md
- Plantilla de chat de referencia (Qwen3-Coder): https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Tokenizador de referencia (Mistral NeMo): https://huggingface.co/mistralai/Mistral-Nemo-Base-2407
