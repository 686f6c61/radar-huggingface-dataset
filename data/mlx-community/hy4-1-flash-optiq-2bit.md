# mlx-community/Hy4.1-flash-OptiQ-2bit

## Resumen

Hy4.1-flash-OptiQ-2bit es una cuantizacion de 2 bits en precision mixta del modelo tencent/Hy4.1-flash, realizada por la comunidad mlx-community con el toolkit mlx-optiq para su ejecucion local en Apple Silicon. El modelo base es un MoE de 220.000 millones de parametros con unos 12.000 millones activos por token en texto, y esta cuantizacion reduce el peso en disco a 93,5 GB manteniendo solo 4,1 GB residentes en RAM (pico de 5,8 GB) mediante streaming de expertos desde el SSD.

La relevancia practica es que permite ejecutar un modelo de 220B en un Mac con menos de 6 GB de RAM ocupada, a costa de una velocidad de decodificacion muy baja (unos 2,5 tokens/s en un M3 Max) y de una calidad degradada respecto a los pesos originales. La cuantizacion aplica 2 bits a los expertos enrutados en casi todas las capas y 4 bits a los expertos de las primeras y ultimas capas, atencion, expertos compartidos, tablas de memoria n-gram, embeddings y cabeza de salida. El modelo conserva el modo de razonamiento (thinking) del base y expone las etiquetas think en la respuesta, separadas del resultado final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas, 512 expertos con 16 activos por token y cuatro capas de memoria n-gram (segun la model card del cuantizado) |
| Parametros totales | 220B (modelo base tencent/Hy4.1-flash) |
| Parametros activos | Aproximadamente 12B por token en texto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2 bits en expertos enrutados de casi todas las capas; 4 bits en expertos de primeras y ultimas capas, atencion, expertos compartidos, tablas n-gram, embeddings y cabeza de salida; metodo OptiQ static con asignacion por capa sin calibracion |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (categorizada como "other") |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un MoE de 42 capas con 512 expertos y 16 activos por token, al que se anaden cuatro capas de memoria n-gram. La cuantizacion OptiQ static asigna el numero de bits por capa a partir de la arquitectura, sin calibracion ni datos de sensibilidad, lo que segun el autor es impracticable en un modelo de este tamano. Durante la inferencia, la atencion, los routers y las capas compartidas permanecen en memoria, mientras que los expertos enrutados y las tablas de memoria n-gram se leen del SSD a medida que cada token los necesita (streaming SSD).

No se dispone de informacion detallada sobre el entrenamiento del base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Tampoco se incluyen en esta build el codificador visual ni el borrador de decodificacion especulativa. El modelo base tiene un modo de razonamiento activado por defecto; el servidor devuelve el razonamiento por separado de la respuesta final.

## Capacidades

- Generacion de texto conversacional (texto a texto; sin vision).
- Razonamiento extendido con modo thinking activado por defecto, con etiquetas think separadas en la respuesta.
- Generacion de codigo: la model card documenta la generacion completa de un juego tipo Flappy Bird en un unico HTML (gravedad, tuberias con scroll, colisiones, puntuacion, mejor puntuacion y reinicio) en un solo paso.
- Tareas de razonamiento largo: el ejemplo del juego requirio unos 21.000 tokens de razonamiento.
- Capacidad de desactivar el razonamiento mediante `reasoning_effort: no_think` para preguntas cortas.
- Endpoint compatible con OpenAI y Anthropic a traves de `optiq serve`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision y audio: no incluidas en esta build.

## Casos de uso

- Prototipado local de agentes de codigo en Apple Silicon: con 4,1 GB residentes y streaming desde SSD, se puede ejecutar en un Mac sin GPU dedicada para tareas de generacion de codigo de un solo paso, como el juego HTML documentado en el repositorio.
- Evaluacion de modelos de 220B en hardware de consumo: util para investigadores que quieran probar el comportamiento del base Hy4.1-flash en un portatil antes de desplegarlo en infraestructura mayor.
- Generacion de scripts y utilidades auto-contenidas: la generacion en una sola pasada de archivos HTML con logica completa (juego) sugiere utilidad para artefactos de codigo pequenos y verificables.
- Razonamiento por lotes de larga duracion: tareas que toleren latencias altas (2,5 tok/s en M3 Max, horas de ejecucion) y se beneficien de una ventana de razonamiento amplia.
- Demostraciones y material didactico: mostrar en una charla o tutorial como un MoE de 220B puede ejecutarse leyendo expertos desde el disco.
- Respuestas rapidas sin razonamiento: con `reasoning_effort: no_think`, preguntas cortas y directas (por ejemplo, capitales o datos factuales) que en la model card se resuelven sin bucles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay Capability Score publicado para esta cuantizacion, porque una ejecucion completa de benchmarks en un modelo de este tamano con expertos en streaming desde SSD lleva dias.

## Requisitos de hardware

- VRAM/RAM: 4,1 GB residentes en ejecucion y pico de 5,8 GB, con expertos enrutados y tablas n-gram en streaming desde SSD.
- Almacenamiento: 93,5 GB en disco para los pesos del repositorio.
- GPU/plataforma: Apple Silicon; el ejemplo de rendimiento usa un M3 Max.
- Consumer GPU: no aplica directamente, ya que esta build es MLX para Apple Silicon y depende del streaming SSD; no se documenta soporte para GPU NVIDIA.
- Opciones de despliegue: `mlx-optiq>=0.9.3` con `optiq serve --model mlx-community/Hy4.1-flash-OptiQ-2bit`, que expone endpoints compatibles con OpenAI y Anthropic. mlx-lm estandar no soporta aun la arquitectura Hy4.1.
- Latencia y throughput: aproximadamente 2,5 tokens/s en un M3 Max, limitado por el SSD. El ejemplo de Flappy Bird tardo unas dos horas y media.
- Estado del modelo: descargas 0, likes 1, ultima actualizacion 2026-12-26.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Notas |
|---|---|---|---|---|---|
| mlx-community/Hy4.1-flash-OptiQ-2bit | 220B totales, ~12B activos | no disponible | OptiQ static, 2/4 bits mixtos, streaming SSD | tencent-hy-license | Vision y drafter especulativo excluidos |
| tencent/Hy4.1-flash (base) | 220B totales, ~12B activos | no disponible | Pesos originales | tencent-hy-license | Referencia de calidad; requiere mucha mas memoria |
| Otras cuantizaciones OptiQ de Hy4.1-flash | 220B totales | no disponible | OptiQ, precisiones superiores a 2 bits | tencent-hy-license | Disponibles en mlx-optiq.com/models; no se detallan en la informacion proporcionada |

No hay datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: la propia model card recomienda usar los pesos originales para calidad de referencia.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Alucinacion: no hay evaluacion publicada; el razonamiento de 21.000 tokens y el bucle documentado con preguntas cortas anticipan riesgo de derivas.
- El modo thinking puede entrar en bucles en preguntas cortas: en la prueba "capital de Japon en una palabra" seguia razonando a los 800 tokens en 4 de 5 intentos, y bajar la temperatura a 0,6 no lo evito. Desactivarlo devolvio "Tokyo" en 5 de 5 intentos.
- Sin limite de tokens, un bucle puede durar mucho tiempo; con `max_tokens` demasiado bajo se corta el razonamiento antes de la respuesta.
- Modo de razonamiento activado por defecto; el servidor devuelve las etiquetas think separadas, por lo que hay que gestionarlas en el cliente.
- No incluye codificador visual ni borrador de decodificacion especulativa; solo texto.
- Rendimiento muy bajo (2,5 tok/s) y dependencia del SSD: poco adecuado para produccion con requisitos de latencia.
- La licencia tencent-hy-license restringe condiciones de uso; hay que revisar el texto enlazado antes de usar comercialmente.
- Idiomas soportados no documentados en la informacion disponible.
- Tarea de servidor: `optiq >= 0.9.3` requerido por faltar soporte de la arquitectura en mlx-lm estandar.

## Enlaces

- Modelo: https://huggingface.co/mlx-community/Hy4.1-flash-OptiQ-2bit
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: https://huggingface.co/tencent/Hy4.1-flash/blob/main/LICENSE
- Proyecto optiq: https://mlx-optiq.com/
- Todos los quants OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
- Comparativa de metodos: https://mlx-optiq.com/docs/sensitivity
- PyPI: https://pypi.org/project/mlx-optiq/
