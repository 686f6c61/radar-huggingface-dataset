# mlx-community/NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit es una cuantizacion de 3 bits en precision mixta del modelo Mistral 5 Nano (identificador de base mistralai/NemoChonk-Nano-95B-A7B-Preview), publicada por la comunidad mlx-community con la herramienta mlx-optiq. El modelo original es un Mixture-of-Experts de 95.000 millones de parametros totales y unos 7.000 millones activos por token, con 40 capas, 512 expertos y 10 expertos activos por token. El problema que resuelve esta variante es de despliegue: permite ejecutar un MoE de ese tamano en un Mac con Apple Silicon manteniendo en RAM solo 2,9 GB (pico de 4,7 GB) y transmitiendo los expertos enrutados desde el SSD.

El repositorio ocupa 44,8 GB en disco. La cuantizacion es agresiva pero conserva el router, la decodificacion de atencion lineal y la convolucion, y las claves del indexador en precision completa, mientras aplica 3 bits a los expertos de los bloques intermedios, 4 bits al resto de expertos y a atencion, embeddings y cabeza de salida, y 8 bits a las consultas del indexador de atencion dispersa. Es relevante ahora porque demuestra que un modelo de 95B puede ejecutarse en un portatil con alrededor de 5 tok/s y aun asi generar codigo funcional, algo impracticable con cuantizaciones convencionales cargadas integramente en memoria.

La model card advierte de que se trata de una cuantizacion agresiva y de que para maxima fidelidad conviene usar los pesos originales. El modelo no incluye el encoder de vision ni la cabeza de prediccion multi-token.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts con atencion lineal y atencion dispersa (Mistral 5 Nano); 40 capas, 512 expertos, 10 activos por token |
| Parametros totales | 95.000 millones (segun la model card; recuento no verificado) |
| Parametros activos | ~7.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits en expertos de bloques intermedios, 4 bits en resto de expertos y demas componentes, 8 bits en consultas del indexador; router, decaimiento y convolucion de atencion lineal e indexer keys en precision completa |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors |
| Tamano en disco | 44,8 GB |
| Memoria residente | 2,9 GB (pico 4,7 GB) con streaming de expertos por SSD |
| Modalidades | texto a texto (sin encoder de vision) |
| Libreria | mlx (requiere mlx-optiq >= 0.9.2) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Mistral 5 Nano: 40 capas con un bloque Mixture-of-Experts de 512 expertos y 10 activos por token, combinada con atencion lineal y atencion dispersa con indexador, siguiendo el patron de decodificacion hibrida de Mistral. El modelo base fue desarrollado por Mistral AI; esta variante la cuantizo mlx-community con mlx-optiq usando el metodo `static`, que asigna bits por capa a partir de la arquitectura sin calibracion, dado que una calibracion sensible para un modelo de este tamano resulta poco practica.

La cuantizacion deja en precision completa el router, el decaimiento y la convolucion de atencion lineal y las claves del indexador; aplica 8 bits a las consultas del indexador, 3 bits a los expertos enrutados de los bloques intermedios y 4 bits al resto de expertos y a atencion, embeddings y cabeza de salida. El resultado ocupa 44,8 GB y funciona mediante streaming de expertos por SSD. No se documenta en la informacion disponible el total de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional y razonamiento previo a la respuesta (la model card indica que el modelo razona antes de responder y recomienda asignar un presupuesto generoso de tokens).
- Generacion de codigo en una pasada; la model card muestra como prueba un juego completo de Flappy Bird en un unico archivo HTML con gravedad, tuberias con desplazamiento, colisiones, puntuacion y reinicio.
- Tool calling y function calling: el servidor `optiq serve` expone una API compatible con OpenAI y Anthropic con «tool-call healing» y cache de prompt.
- Soporte de agentes y razonamiento multi-paso, habilitado por el servidor con KV cache en precision mixta.
- Capacidad de caida limpia ante cuantizacion agresiva: la model card compara probabilidades de siguiente token con los pesos originales (Paris 0,74/0,76; 42 0,82/0,78; 1989 0,98/0,97).
- Sin soporte de vision ni de prediccion multi-token en esta build.
- Capacidades multilingues: no se documentan por parte del autor.

## Casos de uso

- Agentes de codigo locales en portatil con Apple Silicon: usar `optiq serve` con la API compatible con OpenAI o Anthropic para integrar el modelo en flujos de desarrollo locales, sin depender de la nube y con la generacion de una pasada demostrada en la model card.
- Generacion de prototipos HTML/CSS/JS en un unico archivo: la capacidad demostrada de producir un juego jugable completo en una pasada lo hace apto para hackatones o demos rapidas donde no se requiere maxima precision.
- Automatizacion con tool calling en un equipo de escritorio: el model card menciona «tool-call healing» y cache de prompt en el servidor, lo que permite encadenar llamadas a herramientas y mantener contexto de sesion en flujos repetitivos.
- Evaluacion de plataformas de agentes sin GPU dedicada: sirve como backend local de pruebas para pipelines de agentes en Mac, dado que solo necesita 2,9 GB residentes y 4,7 GB de pico.
- Anonimizacion o procesamiento de texto sensible en local: al ejecutarse sin salida a la nube y con un solo equipo, permite procesar conversaciones o documentos privados en aplicaciones internas.
- Investigacion en cuantizacion y streaming de MoE: el repositorio es una referencia practica de cuantizacion estatica mixta y de streaming de expertos por SSD, util para reproducir experimentos de precision frente a calidad con los datos de probabilidades de la model card.
- Chat conversacional de presupuesto moderado: adecuado para asistentes personales con respuestas razonadas, teniendo en cuenta que el rendimiento es de aproximadamente 5 tok/s y que el razonamiento previo consume tokens.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta comparaciones de probabilidades de siguiente token con los pesos originales:

| Prompt | Respuesta | P(release) | P(this quant) |
|---|---|---|---|
| "The capital of France is" | Paris | 0,74 | 0,76 |
| "12 + 30 = " | 42 | 0,82 | 0,78 |
| "The Berlin Wall fell in the year 1" | 989 | 0,98 | 0,97 |

Velocidad: aproximadamente 5 tok/s en un M3 Max, limitado por el SSD.

## Requisitos de hardware

- VRAM estimada: no aplica directamente; requiere Apple Silicon. Memoria residente de 2,9 GB y pico de 4,7 GB con streaming de expertos, sobre 44,8 GB de almacenamiento SSD.
- El estado de expertos enrutados se lee desde SSD; el rendimiento depende de la velocidad de almacenamiento.
- GPU recomendadas: Apple Silicon (M3 Max es la referencia utilizada en la model card). No hay datos para GPU NVIDIA u otras.
- No cabe en consumer GPU de NVIDIA ni en otros aceleradores segun la informacion disponible; solo se documenta su ejecucion en Apple Silicon via MLX.
- Despliegue: `pip install "mlx-optiq>=0.9.2"` y `optiq serve --model mlx-community/NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit` (servidor compatible con OpenAI y Anthropic con streaming de expertos automático). Requiere mlx-optiq porque mlx-lm no registra aun la arquitectura Mistral 5.
- Latencia y throughput: ~5 tok/s en M3 Max, condicionado por el SSD.
- Configuracion de muestreo recomendada por Mistral: temperature=1.0, top_p=1.0, min_p=0.005; presupuesto de tokens amplio porque el modelo razona antes de responder.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mlx-community/NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit | 95B totales, ~7B activos (cuantizado 3 bit mixto) | no disponible | ~5 tok/s en M3 Max | mistral-5-ecosystem-open-weight-license | Hugging Face, MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales, ~7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card define esta variante como una cuantizacion agresiva; para maxima fidelidad recomienda los pesos originales de mistralai/NemoChonk-Nano-95B-A7B-Preview.
- No incluye el encoder de vision ni la cabeza de prediccion multi-token; no soporta entrada de imagen.
- No se publica Capability Score ni una bateria de benchmarks completa; la unica validacion cuantitativa son tres comparaciones de probabilidades de siguiente token.
- La asignacion de bits es estatica y sin calibracion, por lo que la sensibilidad por capa no se ha optimizado y la perdida de calidad en tareas complejas puede ser mayor que en tareas factuales.
- El rendimiento esta limitado por el SSD (~5 tok/s en M3 Max); no es apto para cargas de alta concurrencia ni produccion con latencias estrictas.
- Requiere mlx-optiq >= 0.9.2; no funciona con mlx-lm estandar por falta de soporte de la arquitectura Mistral 5.
- El recuento de parametros procede de la model card y no ha sido verificado.
- Licencia mistral-5-ecosystem-open-weight-license: deben revisarse sus condiciones, ya que no es una licencia permisiva estandar.
- Riesgo de alucinacion inherente no medido; el modelo razona antes de responder y consume presupuesto de tokens, por lo que el muestreo recomendado y el limite de tokens deben ajustarse.
- Idiomas soportados no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Proyecto mlx-optiq: https://mlx-optiq.com/
- Todos los quants OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
- Comparacion de metodos: https://mlx-optiq.com/docs/sensitivity
- PyPI: https://pypi.org/project/mlx-optiq
- Juego de ejemplo en el repo: flappy_bird.html
