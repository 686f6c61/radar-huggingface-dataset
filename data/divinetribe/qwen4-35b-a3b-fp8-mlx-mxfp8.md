# divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8

## Resumen

Qwen4-35B-A3B-FP8-MLX-mxfp8 es una conversión a MLX en formato mxfp8 (8 bits con microscaling) del modelo Qwen4-35B-A3B, investigación y desarrollo de Qwen, realizada por el usuario divinetribe (Matt Macosko, Nice Dreamz) para su ejecución local en Apple Silicon. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones de parámetros activos, según la nomenclatura "35B-A3B", con capacidades de visión al estar publicado bajo el pipeline image-text-to-text y la librería mlx-vlm.

El problema que resuelve es doble: por un lado, ofrecer una compresión en 8 bits que se aleje menos de los pesos oficiales que las cuantizaciones bf16 convertidas por la comunidad (parte de la versión FP8 publicada por Qwen y conserva el esquema mxfp8); por otro, permitir inferencia local en equipos Mac con memoria unificada. El autor reporta una puntuación del 94,3 % en su propio conjunto de 16 tareas empresariales (36 jobs en total en la competición) frente a otras variantes cuantizadas de Qwen4 y a modelos alternativos, con un pico de memoria de 61 GB.

Es relevante ahora porque la cuantización mxfp8 en MLX y el soporte qwen4_moe en mlx-vlm (a partir de la versión 0.8.2) permiten ejecutar un MoE de 35B en Macs de 96 GB o más sin depender de GPUs dedicadas, lo que amplía el conjunto de equipos capaces de correr un modelo de ese tamaño con visión y tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), segun la nomenclatura Qwen4-35B-A3B y el tag qwen4_moe; detalles internos de capas no disponibles |
| Parametros totales | 35.000 millones (indicado en el nombre del modelo; el autor no verifica el recuento) |
| Parametros activos | 3.000 millones (indicado en el nombre del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | mxfp8 (8 bits con microscaling); el autor compara con builds de 8 bits en grupos de 32, 8 bits con MTP, 6 bits y 4 bits |
| Idiomas soportados | Ingles (segun la model card y los metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx, formato mxfp8) |
| Tamano del repositorio | 58,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Libreria y pipeline | mlx; image-text-to-text (mlx-vlm) |
| Requisitos de ejecucion | Mac con 96 GB o mas de memoria unificada; mlx-vlm 0.8.2 o superior |
| Descargas y likes | 2.168 descargas, 13 likes (a 2027-01-01) |
| Fecha de creacion y actualizacion | Creado el 2026-12-10; actualizado el 2026-12-31 |

## Arquitectura y entrenamiento

La model card indica que el modelo base Qwen4-35B-A3B es un mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos, y que esta version es una conversion de cuantizacion, no un reentrenamiento. El autor manifiesta expresamente que parte de los pesos oficiales FP8 publicados por Qwen y no de los pesos bf16, y los mantiene en 8 bits con microscaling (mxfp8) para acercarse mas a la distribucion original que las builds comunitarias que convierten desde bf16.

No hay informacion en la model card sobre la arquitectura interna de Qwen4-35B-A3B (tipos de atencion, numero de capas, dimension de expertos ni ventana de contexto), ni sobre el dataset de entrenamiento, numero de tokens, composicion de datos, ni sobre si hubo RLHF o DPO. Tampoco se describe ningun mecanismo de decodificacion especulativa en esta conversion, aunque el autor menciona una variante de 8 bits con MTP (multi-token prediction) en su comparativa como pieza de la que se distingue. La innovacion tecnica del modelo publicado, por tanto, es la propia cuantizacion: mxfp8 en MLX aplicado a una version FP8 oficial, con soporte de vision via mlx-vlm (qwen4_moe).

## Capacidades

- Generacion de texto, razonamiento, codigo y escritura en ingles; en el conjunto de pruebas del autor alcanza un 99,22 % en comprobaciones de codigo y 7,5 sobre 10 en escritura juzgada.
- Vision y texto-imagen: el pipeline es image-text-to-text y la libreria de ejecucion es mlx-vlm, con entrada de imagen y texto.
- Soporte de conversaciones multi-turno mediante la interfaz de chat de mlx-vlm.
- Capacidad de tareas tipo agente: el conjunto de pruebas del autor (agent12, suites/business) plantea tareas empresariales de varios pasos, si bien la model card no detalla tool calling ni function calling de forma explicita.
- Ejecucion en dispositivo: MLX esta disenado para Apple Silicon (mxfp8, memoria unificada), con soporte local en Mac.
- Multilingue: unicamente ingles segun los metadatos; no se declaran otros idiomas.

## Casos de uso

- Atencion al cliente en local: el propio autor muestra como ejemplo una peticion de respuesta amable a un cliente que pregunta por el envio de un pedido; el modelo se ejecutaria con mlx_vlm.generate en un Mac con 96 GB o mas, sin trafico hacia APIs externas.
- Generacion y revision de codigo en un flujo de trabajo de Mac: con un rendimiento reportado del 99,22 % en comprobaciones de codigo en el conjunto del autor y ~43,7 tokens/s de decodificacion, es adecuado para revisar parches en el portatil de un desarrollador antes de subirlos.
- Procesamiento de documentos con imagenes: al ser image-text-to-text con mlx-vlm, puede recibir capturas, facturas o formularios escaneados y producir textos como resumenes o respuestas; encaja en firmas o despachos que hasta ahora no enviaban datos a la nube.
- Escritura y redaccion asistida por lotes: el conjunto de prueba del autor evalua 16 trabajos empresariales con prompts identicos; es un caso reproducible para comparar variantes de cuantizacion en redaccion (mejor media de 7,5 frente a 7,0 de otras builds de 8 bits).
- Agente local de un solo equipo: con 3.000 millones de parametros activos (MoE), la memoria necesaria se concentra en los pesos totales (61 GB pico en la prueba del autor), lo que permite un asistente en Mac que no compita con la GPU de un servidor; las suites abiertas del autor (agent12/suites/business) sirven como punto de partida de evaluacion.
- Investigacion de cuantizacion: para equipos que comparan esquemas mxfp8 frente a group size 32, 6 bits o 4 bits en Apple Silicon, este modelo actua como referencia reproducible (criterios, codigo de prueba y resultados publicados por el autor).
- Evaluacion de modelos en Macbook antes de elegir una API: dado que este es un MoE de 35B con cuantizacion de 8 bits, el modelo se puede usar para validar prototipos de producto en el propio Mac 128 GB del equipo, antes de pasar a produccion en servidor.

## Benchmarks y rendimiento

Los unicos datos numericos disponibles se refieren de la competicion del autor y no son benchmarks academicos. El autor indica que no presenta MMLU, HumanEval ni GSM8K.

| Prueba del autor (ronda 2, 16 trabajos dificiles) | Final | Codigo | Escritura (0-10) | Tiempo | Memoria pico |
|---|---|---|---|---|---|
| Este build (Qwen4 FP8 oficial a MLX mxfp8) | 94,30 % | 99,22 % | 7,5 | 39,0 min | 61,0 GB |
| 2. Qwen4 8-bit (group size 32) | 91,41 % | 97,35 % | 7,0 | 36,8 min | 67,1 GB |
| 3. Qwen4 8-bit con MTP | 91,36 % | 97,20 % | 7,0 | 34,0 min | 64,6 GB |
| 4. Qwen4 6-bit | 89,47 % | 96,72 % | 6,4 | 36,3 min | 48,6 GB |
| 5. DaisyRose-27B bf16 | 86,66 % | 97,16 % | 5,2 | 275,1 min | 59,1 GB |
| 6. Qwen4 uncensored 8-bit | 85,66 % | 92,66 % | 6,8 | 44,8 min | 67,6 GB |
| 7. Inkling 2 Mini | 84,78 % | 95,94 % | 4,9 | 81,8 min | 32,6 GB |
| 8. Qwen4 4-bit | 80,72 % | 88,62 % | 6,1 | 63,0 min | 35,6 GB |

Segun el autor, 15 de 16 trabajos pasaron perfectamente. Velocidad reportada: ~43,7 tokens/s de decodificacion y ~2.050 tokens/s de preprocesamiento de prompt, en un Mac M5 de 128 GB. El autor no describe el protocolo de evaluacion de escritura y no publica la semilla ni el detalle de los 16 trabajos en la model card, aunque enlaza el codigo de prueba.

## Requisitos de hardware

- Memoria unificada: el autor indica que necesita un Mac con 96 GB o mas y que no cabe en un Mac de 64 GB; pico medido de 61 GB en su prueba con un Mac M5 de 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o mas. No hay datos para GPUs dedicadas (A100, H100, RTX 4090) ni para CUDA, ya que los pesos estan en formato MLX.
- Cabida en GPU de consumidor: no en GPUs dedicadas con este formato; en Mac, en equipos de 96 GB o mas.
- Despliegue: libreria mlx y mlx-vlm (0.8.2 o superior, con soporte qwen4_moe); ejemplo incluido en la model card: `python -m mlx_vlm.generate --model divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8 --trust-remote-code --max-tokens 512 --prompt "..."`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este repositorio, y el formato mxfp8 los descarta.
- Latencia y throughput: ~43,7 tokens/s de decodificacion y ~2.050 tokens/s de prompt processing en el Mac M5 de 128 GB del autor; el tiempo total de la tanda de 16 trabajos fue de 39 minutos.

## Comparativa con modelos similares

La comparativa disponible es la del propio autor, emplazada en su prueba, y se refiere a alternativas cuantizadas o de tamano parecido en el mismo Mac.

| Modelo | Parametros | Cuantizacion / formato | Final (prueba del autor) | Memoria pico | Licencia / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-FP8-MLX-mxfp8 (este) | 35B totales, 3B activos (segun nombre) | mxfp8, MLX | 94,30 % | 61,0 GB | Apache-2.0; Hugging Face, 2.168 descargas |
| Qwen4 8-bit (group size 32) | 35B / 3B | 8 bits, MLX | 91,41 % | 67,1 GB | Mismo modelo base; build comunitaria |
| Qwen4 6-bit | 35B / 3B | 6 bits, MLX | 89,47 % | 48,6 GB | Mismo modelo base; build comunitaria |
| Qwen4 4-bit | 35B / 3B | 4 bits, MLX | 80,72 % | 35,6 GB | Mismo modelo base; build comunitaria |
| DaisyRose-27B bf16 | ~27B | bf16, MLX | 86,66 % | 59,1 GB | No disponible |
| Inkling 2 Mini | No disponible | No disponible | 84,78 % | 32,6 GB | No disponible |

No se dispone en la informacion proporcionada de comparativas oficiales de Qwen, ni de resultados de MMLU, HumanEval o GSM8K para este modelo o para el base Qwen4-35B-A3B.

## Limitaciones y advertencias

- Cuantizacion: se trata de un modelo cuantizado en mxfp8; el autor no documenta un analisis oficial de perdida de calidad mas alla de su propia competicion, y una puntuacion alta en 16 trabajos no garantiza generalizacion.
- Validez de los resultados: los benchmarks son propios del autor, sin protocolo academico, sin semilla documentada y con una muestra pequena (16 trabajos). Los nombres de algunos modelos comparados (DaisyRose-27B, Inkling 2 Mini) no son verificables con los datos aportados.
- Sesgos: no se documentan; el modelo solo declara ingles como idioma.
- Idiomas: la model card indica unicamente ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Vision: la modalidad image-text-to-text se declara en metadatos y en el pipeline, pero no se documentan resultados ni limites en tareas de imagen.
- Contexto: la longitud de contexto no se indica, lo que impide valorar tareas de contexto largo.
- Licencia: Apache-2.0, igual que el modelo base; se permite uso comercial, pero la model card recomienda atribuir a Qwen la autoria del modelo.
- Hardware: no cabe en Mac de 64 GB ni, en este formato, en GPUs CUDA; requiere Apple Silicon con 96 GB o mas de memoria unificada y mlx-vlm 0.8.2 o superior.
- Codigo de terceros: el ejemplo usa --trust-remote-code; conviene revisar el codigo cargado en produccion.
- Mantenimiento: repositorio comunitario actualizado el 2026-12-31; puede divergir del modelo base oficial Qwen/Qwen4-35B-A3B en versiones, contexto o correcciones.
- Repo de 58,2 GB: la descarga y el almacenamiento son un coste a tener en cuenta antes de valora despliegues multiplana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/divinetribe/Qwen4-35B-A3B-FP8-MLX-mxfp8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor en Hugging Face: https://huggingface.co/divinetribe
- Perfil de GitHub del autor: https://github.com/nicedreamzapp
- Repositorio claude-code-local: https://github.com/nicedreamzapp/claude-code-local
- Codigo de pruebas de la competicion (suites/business): https://github.com/nicedreamzapp/agent12/tree/main/suites/business
- Video de la competicion: https://youtu.be/1SsXcPZ0HgQ
- Articulo completo: https://nicedreamzwholesale.com/2026/12/10/best-local-llm-128gb-mac-qwen4-vs-inkling-2-mini-vs-daisyrose/
