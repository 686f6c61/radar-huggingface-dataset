# master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit

## Resumen

Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit es una cuantizacion en formato MLX de 6 bits del modelo Jumping-Omni-Gemma-4-26B-A4B-Uncensored, un ajuste fino de tipo "abliterated" (sin censura) sobre una arquitectura Gemma 4 de tipo Mixture of Experts. Lo publica el usuario master-is-six y esta pensado especificamente para ejecutarse en Apple Silicon mediante la libreria MLX, con integracion directa en LM Studio y en el servidor de mlx-lm. El modelo resuelve el problema de desplegar un MoE de gran tamano (26B parametros totales) en equipos de consumo con memoria unificada, activando solo unos 4B parametros por token.

La relevancia de esta ficha radica en que combina varias caracteristicas poco habituales en un mismo artefacto: es multimodal (pipeline image-text-to-text), soporta tool calling y generacion de codigo, tiene una licencia permisiva Apache-2.0 y ofrece una variante "uncensored" orientada a evitar rechazos. El repositorio ocupa 21,7 GB y el modelo declara 25.805.936.206 parametros reales segun los safetensors. La cuantizacion a 6 bits busca un equilibrio casi sin perdida frente al BF16 original de 48,07 GiB, reduciendo el peso en disco a unos 20,16 GiB.

La informacion publicada es escasa: no hay resultados de benchmarks independientes en esta ficha mas alla de las cifras que el autor cita de su modelo base, y no se detalla la composicion del dataset de entrenamiento. Esta ficha refleja exclusivamente los datos disponibles en la model card y en los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (Gemma 4 26B-A4B) |
| Parametros totales | 25.805.936.206 (25,8B) |
| Parametros activos | Aproximadamente 4B por token (segun denominacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 6-bit (esta variante); existe variante MLX 4-bit y BF16 sin cuantizar |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Gemma 4 de tipo Mixture of Experts con 26B parametros totales y aproximadamente 4B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La variante aqui descrita es una cuantizacion a 6 bits realizada con MLX, la libreria de Apple para ejecutar modelos en silicio de Apple; el autor indica que la cuantizacion es "near-lossless" (casi sin perdida) respecto al BF16 original. El modelo es multimodal, ya que el pipeline declarado es image-text-to-text y se menciona soporte de entrada de imagen en LM Studio.

Sobre el entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO. El autor describe el modelo base como "abliterated" y "post-trained", con 164 trazas JSONL de evaluacion disponibles en el repositorio del modelo base. Las cifras de rendimiento que se citan (HumanEval 96,3%, +1,2 pp, Tool-Call +10%) corresponden al modelo base segun el autor y no se han verificado de forma independiente en esta ficha. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Generacion de codigo, con la cifra HumanEval del modelo base citada por el autor (96,3%).
- Soporte de tool calling / function calling, con una mejora declarada del 10% en el modelo base.
- Capacidades multimodales de entrada de imagen (pipeline image-text-to-text).
- Comportamiento "uncensored": el autor reporta 0/12 rechazos en su evaluacion del modelo base.
- Orientado a agentes y razonamiento multi-paso segun las etiquetas del repositorio (coding, tool-calling).
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte en LM Studio y en el servidor de mlx-lm.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar y completar codigo desde LM Studio o desde un servidor mlx-lm, aprovechando los aproximadamente 4B parametros activos para mantener velocidad en equipos con 32-64 GB de memoria unificada.
- Automatizacion de agentes con tool calling: al soportar function calling, puede integrarse en flujos que consulten APIs o ejecuten herramientas, con la ventaja de correr en local sin depender de la nube.
- Procesamiento de imagenes y texto combinados: al ser image-text-to-text, sirve para tareas de descripcion de imagenes, extraccion de informacion de capturas o documentos escaneados y respuesta sobre el contenido visual.
- Desarrollo y prototipado sin restricciones de contenido: la variante uncensored resulta util para investigacion sobre seguridad, red teaming y evaluacion de sesgos, donde se necesita un modelo que no rechace peticiones de forma sistematica.
- Analisis de conversaciones en chino e ingles: el soporte bilingue permite atender usuarios en ambos idiomas en un mismo despliegue local.
- Entornos con requisitos de privacidad: al ejecutarse integramente en el Mac del usuario, los datos no salen del equipo, lo que encaja en escenarios con informacion sensible.
- Inferencia de bajo coste en produccion ligera: la cuantizacion a 6 bits y los 4B activos permiten desplegar el modelo en un unico equipo Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks independientes en la informacion disponible. El autor cita las siguientes cifras para el modelo base, no verificadas de forma independiente:

| Benchmark | Resultado citado | Notas |
|---|---|---|
| HumanEval | 96,3% (+1,2 pp) | Cifra del modelo base segun el autor |
| Tool-Call | +10% | Mejora relativa declarada en el modelo base |
| Tasa de rechazo | 0/12 | Evaluacion del autor sobre el modelo base |

## Requisitos de hardware

- VRAM / memoria unificada: el autor recomienda Mac con 32 GB a 64 GB o mas de memoria unificada para esta variante de 6 bits (20,16 GiB en disco).
- Existe una variante MLX 4-bit de 14,29 GiB pensada para Mac de 24 GB.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; no esta pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo Apple Silicon de gama alta; no es compatible de forma nativa con GPUs de consumo tipo RTX 4090.
- Opciones de despliegue: LM Studio (busqueda nativa del repositorio), servidor mlx-lm (`python -m mlx_lm.server`), y librerias mlx-lm / mlx-vlm.
- Latencia y throughput: el autor menciona "100+ tok/s" en Mac como objetivo de la linea de modelos, aunque no se aportan mediciones detalladas para esta variante concreta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | MLX safetensors 6-bit | Esta ficha; orientado a Apple Silicon |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | MLX 4-bit | Misma linea, 14,29 GiB, para 24 GB de RAM |
| Jumping-Omni-Gemma-4-26B-A4B-Uncensored (BF16) | 25,8B totales / ~4B activos | no disponible | Apache-2.0 | safetensors BF16 | 48,07 GiB, para ajuste fino y auditoria |

No se dispone de datos de benchmarks independientes ni de comparaciones con otras familias de modelos en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos; al ser una variante uncensored, es probable que reproduzca sesgos del corpus de entrenamiento sin los filtros habituales de alineamiento.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones de veracidad publicadas.
- La longitud de contexto no esta especificada, lo que dificulta planificar despliegues con ventanas largas.
- Solo se declaran los idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- Aunque la licencia es Apache-2.0, el caracter uncensored puede implicar riesgos legales o de reputacion en usos comerciales sensibles; conviene revisar las politicas de contenido aplicables.
- Las cifras de rendimiento citadas (HumanEval, tool-call, rechazos) provienen del autor y no han sido verificadas de forma independiente.
- Esta variante esta atada al ecosistema MLX y Apple Silicon; no es portable directamente a CUDA ni a otros runtimes sin conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit
- Modelo base (BF16): https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored
- Variante MLX 4-bit: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-4bit
- Checksums SHA256: https://huggingface.co/master-is-six/Jumping-Omni-Gemma-4-26B-A4B-Uncensored-MLX-6bit/blob/main/SHA256SUMS.txt
