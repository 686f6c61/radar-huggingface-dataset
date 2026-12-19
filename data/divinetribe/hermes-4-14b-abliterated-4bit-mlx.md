# divinetribe/Hermes-4-14B-abliterated-4bit-mlx

## Resumen

Hermes-4-14B-abliterated-4bit-mlx es una cuantizacion a 4 bits en formato MLX del modelo Babsie/Hermes-4-14B-BF16-abliterated, publicada por el usuario divinetribe. Se trata de un modelo de 14.000 millones de parametros basado en la arquitectura Qwen3 con el post-entrenamiento de instrucciones de la familia Hermes 4 de NousResearch, al que se le ha aplicado una tecnica de "abliteration" (proyeccion de la direccion de rechazo) para eliminar las negativas integradas ante peticiones benignas pero controvertidas. La cuantizacion en 4 bits reduce el peso en disco a unos 8,3 GB, permitiendo ejecutarlo en Macs con 16 GB de memoria unificada.

El modelo hereda la ventana de contexto de 40.960 tokens del Hermes 4 14B original y esta orientado a generacion de texto conversacional, uso de herramientas y salida estructurada. Su relevancia actual radica en que permite inferencia local completamente privada en Apple Silicon sin dependencia de la nube ni de claves de API, integrable mediante mlx-lm en servidores compatibles con la API de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer, post-entrenamiento Hermes 4) |
| Parametros totales | 14B (indicado por el autor; recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | 4-bit afina, group size 64 (MLX) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (dos shards: 5,35 GB + 2,95 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de la familia Qwen3. Sobre la base Qwen3, NousResearch aplico su post-entrenamiento Hermes 4, orientado a seguimiento de instrucciones, uso de herramientas, salida estructurada y menor tendencia a rechazar preguntas benignas pero delicadas. Posteriormente, Babsie aplico "abliteration" en BF16 mediante la proyeccion de la direccion de rechazo descrita en Arditi et al. (2024), lo que suprime la tendencia del modelo a negarse a responder sin eliminar capacidades.

Finalmente, divinetribe convirtio los pesos a 4 bits con mlx-lm 0.31.2, usando cuantizacion afina de 4 bits con group size 64. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO en el post-entrenamiento Hermes 4.

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat Qwen3.
- Seguimiento de instrucciones y salida estructurada, heredados del post-entrenamiento Hermes 4.
- Uso de herramientas y function calling (senalado por el autor como punto fuerte del modelo).
- Razonamiento multi-paso y uso en agentes, segun la orientacion de Hermes 4.
- Capacidades de codigo y matematicas heredadas de la base Qwen3 (no cuantificadas en la informacion disponible).
- Modo "sin rechazos" ante peticiones benignas pero controvertidas gracias a la abliteration.
- Ejecucion local en Apple Silicon mediante mlx-lm y servidor local compatible con la API de OpenAI.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede integrarse en flujos de desarrollo con claude-code-local o con cualquier cliente compatible con la API de OpenAI expuesta por mlx_lm.server, ofreciendo inferencia privada sin telemetria ni coste por token.
- Atencion al cliente automatizada en ingles: con 40.960 tokens de contexto, puede mantener conversaciones multi-turno largas con historial extenso y responder sin salir del entorno local.
- Automatizacion de agentes con tool calling: su post-entrenamiento Hermes 4 lo hace adecuado para pipelines de agentes que invocan funciones y APIs mediante salida estructurada.
- Procesamiento de documentos y resumen: la ventana de ~40 K tokens permite cargar articulos, contratos o informes completos y generar resumenes o extracciones en local.
- Prototipado de aplicaciones conversacionales en portatiles de 16 GB: su huella de ~8 GB permite desarrollar y probar asistentes en equipos modestos de Apple Silicon.
- Entornos con requisitos de confidencialidad (legal, sanidad, NDA): el autor comercializa su uso en flujos "airgap" sin conexion a la nube, lo que encaja con escenarios donde los datos no pueden salir del dispositivo.
- Generacion de contenido editorial en ingles: util cuando se necesita un modelo que no aplique filtros de rechazo por defecto y el usuario actua como moderador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~8,3 GB en disco en cuantizacion 4-bit; el autor indica que funciona comodamente en un Mac de 16 GB y con holgura en equipos de 32 GB o mas.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada; no se documenta soporte para GPU NVIDIA con este formato MLX.
- Cabe en GPU de consumo: si, en Macs de 16 GB o superiores; en un equipo de 64 GB o mas pueden cargarse varios modelos simultaneamente.
- Opciones de despliegue: mlx-lm (Python), mlx_lm.server (endpoint local compatible con OpenAI), integracion con claude-code-local; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: no disponible (el autor solo indica que "vuela" en 32 GB+, sin cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hermes-4-14B-abliterated-4bit-mlx (este) | 14B | 40.960 | MLX 4-bit, ~8 GB | Apache 2.0 | Hugging Face (divinetribe) |
| Babsie/Hermes-4-14B-BF16-abliterated | 14B | 40.960 | BF16, ~28 GB | Apache 2.0 | Hugging Face (Babsie) |
| gemma-4-31b-it-abliterated-4bit-mlx | 31B | no disponible | MLX 4-bit, ~16 GB | no disponible | Hugging Face (divinetribe) |
| Llama-3.3-70B-Instruct-abliterated-8bit-mlx | 71B | no disponible | MLX 8-bit, ~75 GB | no disponible | Hugging Face (divinetribe) |

Segun la tabla del propio autor, este modelo es el mas ligero de su lineup y esta orientado a Macs de 16 GB y a uso de herramientas, mientras que el de 31B se recomienda para programacion diaria en 32 GB+ y el de 70B para razonamiento complejo en 96 GB+. No se dispone de comparativas de rendimiento medido.

## Limitaciones y advertencias

- La abliteration suprime la direccion de rechazo: el modelo puede responder a peticiones que el Hermes 4 original declinaria, por lo que el usuario asume la responsabilidad de moderar el contenido.
- La abliteration no es una mejora general de capacidades; puede degradar ligeramente el comportamiento en tareas sensibles a la seguridad.
- Riesgo de alucinacion inherente a los modelos de 14B; no se han publicado evaluaciones de fidelidad.
- Soporte de idiomas limitado al ingles segun la model card; el rendimiento en castellano no esta documentado.
- El recuento de parametros de 14B no esta verificado por la plataforma y procede del autor.
- Formato MLX exclusivo para Apple Silicon: no es directamente utilizable en GPU NVIDIA ni en despliegues con vLLM/TGI sin reconversion.
- La licencia Apache 2.0 se hereda de la familia Hermes 4/Qwen3; el autor recuerda que el uso sigue sujeto a las licencias upstream.
- No hay benchmarks publicados que permitan validar el impacto de la cuantizacion 4-bit frente al BF16 original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Hermes-4-14B-abliterated-4bit-mlx
- Modelo base: https://huggingface.co/Babsie/Hermes-4-14B-BF16-abliterated
- Paper de abliteration (Arditi et al., 2024): https://arxiv.org/abs/2406.11717
- NousResearch (post-entrenamiento Hermes 4): https://huggingface.co/NousResearch
- Qwen (base Qwen3): https://huggingface.co/Qwen
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Proyecto claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Coleccion de modelos abliterated MLX: https://huggingface.co/collections/divinetribe/text-abliterated-mlx-apple-silicon-6a7ecb045065b03333496ccd
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Portafolio del autor: https://nicedreamzwholesale.com/software/
