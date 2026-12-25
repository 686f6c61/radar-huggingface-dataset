# mlx-community/NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit es una cuantizacion MLX de 3 bits en precision mixta del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano), un modelo de mezcla de expertos (MoE) de 95 000 millones de parametros totales y unos 7 000 millones activos por token. La publica mlx-community, la comunidad de cuantizaciones para Apple Silicon, usando la herramienta mlx-optiq, que registra la arquitectura de Mistral 5 en mlx-lm y permite servir el modelo en macOS con streaming de expertos desde el SSD.

La relevancia de este artefacto es practica: demuestra que un MoE de 95B puede ejecutarse en un portatil Apple Silicon con solo 2,9 GB de memoria residente (pico de 4,7 GB), manteniendo atencion, router y capas compartidas en RAM mientras los expertos enrutados se leen del SSD bajo demanda. En disco ocupa 42 GB y genera a unos 5 tokens por segundo en un M3 Max, limitado por la velocidad del SSD.

El modelo base tiene 40 capas, 512 expertos y 10 activos por token, y combineria atencion dispersa con atencion lineal. Esta version es solo texto: no incluye el codificador de vision ni la cabeza de prediccion multi-token. La licencia es la mistral-5-ecosystem-open-weight-license, con condiciones propias de Mistral que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa y atencion lineal, 40 capas, 512 expertos y 10 activos por token |
| Parametros totales | 95 000 millones (segun la model card) |
| Parametros activos | 7 000 millones por token (aproximadamente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3-bit y 4-bit en precision mixta estatica OptiQ; 8-bit en las consultas del indexador de atencion dispersa; router, decaimiento y convolucion de atencion lineal e indexer keys en precision completa |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (formato MLX); repositorio de 44,8 GB, 42 GB en disco tras la cuantizacion |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas, 512 expertos y 10 activos por token, que combina atencion dispersa con atencion lineal; los detalles concretos de entrenamiento (tokens, composicion del dataset, post-entrenamiento con RLHF o DPO) no se detallan en la informacion disponible. Lo que si se conoce es el esquema de cuantizacion: el metodo OptiQ `static` asigna bits por capa a partir de la arquitectura, sin calibracion, porque una calibracion de sensibilidad exacta resultaria impracticable en un modelo de este tamano. Los expertos enrutados de los bloques intermedios quedan en 3 bits; los expertos del primer y ultimo bloque de expertos, junto con atencion, embeddings y cabeza de salida, se mantienen en 4 bits; las consultas del indexador de atencion dispersa se guardan a 8 bits. Router, decaimiento y convolucion de atencion lineal e indexer keys permanecen a precision completa.

La innovacion operativa es el streaming de expertos desde SSD: atencion, router y capas compartidas permanecen en memoria y solo los expertos que selecciona el router se cargan en cada paso, lo que reduce la huella residente a 2,9 GB con un pico de 4,7 GB. Respecto a la fidelidad, la model card compara probabilidades del siguiente token con los pesos originales y reporta valores muy cercanos: "The capital of France is" Paris 0,74 frente a 0,76; "12 + 30 = " 42 0,82 frente a 0,78; "The Berlin Wall fell in the year 1" 989 0,98 frente a 0,97.

## Capacidades

- Generacion de texto conversacional y codigo: la model card documenta la generacion en una sola pasada de un juego completo tipo Flappy Bird en HTML, con gravedad, tuberias con desplazamiento, colisiones, puntuacion y reinicio.
- Razonamiento previo a la respuesta: el modelo piensa antes de contestar, por lo que conviene asignar un presupuesto generoso de tokens.
- Tool calling y function calling: el servidor `optiq serve` expone un endpoint compatible con OpenAI y Anthropic con "tool-call healing".
- Agentes y razonamiento multi-paso: facilitado por el endpoint compatible y la cache de prompts.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision: no incluida en esta compilacion (el codificador de vision no forma parte del build).
- Prediccion multi-token: la cabeza correspondiente no forma parte de esta compilacion.

## Casos de uso

- Generacion de codigo en local sin conexion: el modelo escribe aplicaciones web completas en un unico fichero, con un ejemplo real en el repositorio (`flappy_bird.html`), lo que permite prototipado rapido en un Mac sin depender de la nube.
- Asistente conversacional en portatil Apple Silicon: el endpoint compatible con OpenAI y Anthropic que ofrece `optiq serve` permite conectar clientes existentes hablando con un MoE de 95B con solo 2,9-4,7 GB de memoria residente.
- Agentes con llamadas a herramientas: el endpoint soporta tool calling con "tool-call healing" y cache de prompts, util para flujos multi-paso que invocan APIs externas desde una maquina personal.
- Evaluacion de cuantizaciones agresivas en investigacion: el repositorio permite comparar probabilidades del siguiente token frente a los pesos originales en prompts factuales, util para estudiar el impacto de 3 bits en MoE.
- Procesamiento de codigo en pipelines locales de CI: la generacion de codigo en una pasada y la infraestructura de servidor MLX permiten lanzar tareas de generacion y revision en estaciones de trabajo Apple.
- Exploracion de tecnicas de streaming desde SSD: el mecanismo de expertos enrutados leidos del disco, con router y atencion en RAM, sirve como referencia para quien investigue despliegue de modelos que exceden la memoria disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible: la propia model card indica que no hay Capability Score para esta cuantizacion y que una ejecucion completa con expertos en streaming desde SSD llevaria dias. Unico dato de rendimiento: unos 5 tokens por segundo en decodificacion sobre un M3 Max, limitado por el SSD.

## Requisitos de hardware

- VRAM/RAM: 2,9 GB residentes y pico de 4,7 GB durante la ejecucion, gracias al streaming de expertos desde SSD; el repositorio ocupa 44,8 GB y 42 GB en disco.
- GPU recomendadas: Apple Silicon; el rendimiento citado es de un M3 Max.
- ¿Cabe en GPU de consumo? No es un artefacto para GPU Nvidia: usa MLX y streaming desde SSD en Apple Silicon.
- Opciones de despliegue: mlx-optiq (requiere `mlx-optiq>=0.9.2`); `optiq serve` activa el streaming automaticamente cuando una cuantizacion MoE no cabe en RAM y expone un endpoint compatible con OpenAI y Anthropic con KV cache de precision mixta, tool-call healing y cache de prompts.
- Latencia y throughput: aproximadamente 5 tokens por segundo en M3 Max (limitado por SSD); no hay mas cifras publicadas.
- Parametros de muestreo recomendados por Mistral: `temperature=1.0`, `top_p=1.0` y `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit (esta) | 95B totales, 7B activos | no disponible | ~5 tok/s en M3 Max; 2,9 GB residentes con streaming | mistral-5-ecosystem-open-weight-license | Hugging Face (mlx-community) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (pesos originales) | 95B totales, 7B activos | no disponible | no disponible en el repositorio | mistral-5-ecosystem-open-weight-license | Hugging Face (Mistral) |
| Otras cuantizaciones OptiQ del mismo modelo | 95B totales | no disponible | no disponible | segun el modelo base | mlx-optiq.com/models |

Los detalles de longitud de contexto, rendimiento y comparativas de otras cuantizaciones no estan en la informacion proporcionada. La referencia comercial mas cercana es la variante de pesos originales del mismo modelo base, con salida de mayor calidad y sin streaming.

## Limitaciones y advertencias

- Es una cuantizacion agresiva: la model card recomienda usar los pesos originales para salida de calidad de referencia.
- No incluye el codificador de vision ni la cabeza de prediccion multi-token, por lo que no admite entrada de imagenes.
- El modelo piensa antes de responder: con presupuestos de tokens bajos puede cortar la respuesta.
- Rendimiento limitado por el SSD: unos 5 tok/s, no apto para cargas de alta concurrencia.
- Riesgo de alucinacion: no hay evaluaciones de capacidad ni benchmarks publicados para esta cuantizacion; la fidelidad comprobada se limita a unos pocos prompts factuales.
- Idiomas y sesgos no documentados en la informacion disponible.
- Licencia: mistral-5-ecosystem-open-weight-license, con condiciones propias; revisar restricciones comerciales y de redistribucion antes de produccion.
- Dependencia de mlx-optiq: la arquitectura Mistral 5 no existe en mlx-lm estandar, asi que hace falta esta libreria (>= 0.9.2) para cargar el modelo.
- Requiere Apple Silicon: no hay soporte documentado para CUDA ni otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mlx-community/NemoChonk-Nano-95B-A7B-Preview-OptiQ-3bit
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Web del proyecto: https://mlx-optiq.com/
- Catalogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Documentacion: https://mlx-optiq.com/docs/
- Comparativa de metodos de sensibilidad: https://mlx-optiq.com/docs/sensitivity
- PyPI: https://pypi.org/project/mlx-optiq/
