# goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX

## Resumen

`goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX` es un checkpoint cuantizado a 3 bits en formato MLX del modelo Gemma 4 26B-A4B instruct de Google, refinado por el usuario goodmai mediante una tecnica propia denominada Basalt PV-Tuning (descenso por coordenadas discreto sobre codigos de cuantizacion y calibracion continua de escalas y RMSNorm con rollback monotono por KL en un conjunto reservado). El objetivo no es crear un modelo nuevo, sino recuperar la calidad perdida por la cuantizacion agresiva a 3 bits, de modo que un modelo MoE de 26.000 millones de parametros totales y 4.000 millones activos pueda ejecutarse en Apple Silicon con menos de 13 GB de pesos.

El resultado medido por el autor en un Apple M4 Pro de 24 GB es una perplejidad de 119,62 en WikiText-2 (ventana de 16k, 4x4096) frente a 130,97 del mismo checkpoint cuantizado con redondeo al vecino mas cercano (RTN), es decir, una mejora del 8,7 %, aunque todavia por encima de los 108,54 del profesor QAT de 4 bits. El repositorio ocupa 12,2 GB y el autor declara un peso de 12,62 GB.

Su relevancia practica reside en que permite servir un modelo de la familia Gemma 4 en portatiles Mac con memoria unificada moderada, con soporte de API compatible con OpenAI, Anthropic y MCP a traves de la herramienta Basalt del mismo autor. La licencia heredada es la de Gemma, con las restricciones que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (heredada de Gemma 4 26B-A4B; detalles internos no disponibles) |
| Parametros totales | 26B (segun el nombre del modelo base; no verificado en el repo) |
| Parametros activos | 4B (segun el sufijo A4B del nombre del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits, MLX Affine con grupo de 64 (`affine:3:64`) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Google) |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 12,2 GB (peso declarado: 12,62 GB) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Metodo de refinado | Basalt PV-Tuning (descenso por coordenadas discreto + calibracion continua de escala/RMSNorm con rollback KL) |
| Descargas / likes | 46 / 0 |

## Arquitectura y entrenamiento

El checkpoint parte de `google/gemma-4-26B-A4B-it`, un modelo de arquitectura Mixture-of-Experts con 26.000 millones de parametros totales y 4.000 millones activos por token, en su variante instruct. La model card del repositorio no describe la arquitectura interna (numero de capas, dimension del modelo, numero de expertos, mecanismo de atencion ni datos de preentrenamiento), por lo que esos datos deben consultarse en la ficha del modelo base de Google.

El proceso de cuantizacion es el elemento diferencial. Se obtiene un checkpoint MLX de 3 bits con cuantizacion afin y tamano de grupo 64, y a continuacion se aplica PV-Tuning: una fase de optimizacion discreta sobre los codigos de cuantizacion mediante descenso por coordenadas, seguida de una calibracion continua de escalas y parametros de RMSNorm. El procedimiento incluye un mecanismo de rollback monotono basado en la divergencia KL medida sobre un conjunto reservado, de modo que solo se aceptan actualizaciones que no empeoran la distribucion de salida respecto al modelo de referencia. El comando de reproduccion publicado es `basalt models convert mlx-community/gemma-4-26B-A4B-it-qat-4bit --quantize affine:3:64 --experimental-pv-tune --out ./out`, lo que indica que el profesor utilizado para la calibracion es el checkpoint QAT de 4 bits de `mlx-community`.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredada del modelo base `-it`.
- Razonamiento y matematicas: el autor reporta una precision de 290/300 (96,7 %) en una prueba interna denominada "System One Accuracy" con N=300; no se detalla la composicion de dicha prueba.
- Generacion de codigo: capacidad esperable por su origen en Gemma 4 instruct, aunque no se aportan metricas especificas en la informacion disponible.
- Soporte de tool calling y function calling: no documentado en la model card; el servidor Basalt expone endpoints compatibles con OpenAI y Anthropic, pero no se detalla si el modelo emite llamadas a herramientas de forma nativa.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente; la integracion con MCP (`basalt serve --mcp`) sugiere uso en flujos de agente, sin garantias declaradas sobre la calidad.
- Capacidades multilingues: no disponibles; el modelo base Gemma es multilingue, pero no se enumeran idiomas en esta ficha.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Asistente conversacional local en macOS: el checkpoint se sirve con `basalt serve --model ... --rest` y expone una API compatible con OpenAI, lo que permite sustituir llamadas a la nube por inferencia local en equipos Apple Silicon con 24 GB de memoria unificada.
- Prototipado de agentes con MCP: el servidor Basalt incluye soporte MCP (`basalt serve --mcp`), de modo que el modelo puede conectarse a herramientas locales en flujos de agente sin salir del equipo.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para comparar PV-Tuning a 3 bits frente a RTN y frente al profesor QAT de 4 bits, con el comando de conversion publicado y la perplejidad medida.
- Desarrollo sin conexion en entornos con requisitos de privacidad: al ejecutarse integramente en local, es adecuado para prototipos sobre datos que no deben salir de la maquina, siempre que se respete la licencia Gemma.
- Integracion en pipelines de generacion de texto por lotes en estaciones de trabajo Mac: la huella de 12,62 GB permite cargar el modelo junto a otras herramientas en un M4 Pro de 24 GB, aunque el throughput no esta documentado.
- Docencia e investigacion sobre Mixture-of-Experts: el checkpoint permite estudiar el comportamiento de un MoE de 26B/4B activos en hardware de consumo, con una perdida de calidad cuantificada respecto al profesor de 4 bits.

## Benchmarks y rendimiento

| Metrica | Valor medido | Referencia |
|---|---|---|
| WikiText-2 16k PPL (4x4096) | 119,62 | RTN 3 bits: 130,97 (-8,7 %); profesor QAT 4 bits: 108,54 |
| System One Accuracy (N=300) | 290/300 (96,7 %) | no disponible |
| Huella de pesos | 12,62 GB | no disponible |

Los datos proceden exclusivamente de la model card del autor y se midieron en un Apple M4 Pro de 24 GB. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 12,62 GB de pesos en 3 bits; con overhead de contexto y KV cache, se recomienda al menos 16 GB de memoria unificada y 24 GB para margen comodo, como el M4 Pro empleado por el autor.
- GPU recomendadas: Apple Silicon con memoria unificada (M4 Pro 24 GB es la configuracion de referencia declarada). No hay soporte documentado para GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de gama alta; no en GPUs de consumo con menos de 16 GB de VRAM en formato MLX.
- Opciones de despliegue: Basalt v0.11.0 o v0.23.0 (`basalt serve --model ... --rest`), con endpoints compatibles con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX | 26B totales / 4B activos (segun nombre) | no disponible | WikiText-2 PPL 119,62 | Gemma | MLX safetensors, 12,2 GB |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 26B totales / 4B activos (segun nombre) | no disponible | WikiText-2 PPL 108,54 (profesor) | Gemma | MLX, 4 bits (tamano no disponible) |
| google/gemma-4-26B-A4B-it | 26B totales / 4B activos (segun nombre) | no disponible | no disponible | Gemma | pesos originales en HF |

La comparativa se limita al ecosistema Gemma 4 porque no se dispone de datos de modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la calidad: la perplejidad de 119,62 sigue siendo un 10,2 % superior a la del profesor QAT de 4 bits (108,54), por lo que para tareas sensibles a la precision conviene usar el checkpoint de 4 bits.
- Las metricas publicadas son escasas y de origen interno: no hay MMLU, HumanEval ni GSM8K, y la "System One Accuracy" no describe el conjunto de evaluacion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; es esperable un aumento respecto al modelo base sin cuantizar.
- Sesgos: no documentados; hereda los sesgos del modelo base Gemma, que no se detallan en esta ficha.
- Idiomas soportados: no disponibles; no se garantiza el rendimiento en castellano.
- Licencia Gemma: impone restricciones y obligaciones de uso (incluida la politica de uso prohibido de Google); debe revisarse antes de cualquier despliegue comercial.
- Dependencia de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es portable a CUDA sin reconversion.
- Herramienta de inferencia: Basalt es un proyecto del mismo autor, con versiones en evolucion rapida (se citan v0.11.0 y v0.23.0); conviene fijar version en produccion.
- Contexto maximo: no disponible, lo que impide planificar cargas de contexto largo.
- El autor advierte de que cada repositorio de modelo lleva su propia licencia de pesos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-3bit-PVTuned-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Checkpoint QAT de 4 bits usado como profesor: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Lanzador web de Basalt: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-3bit-PVTuned-MLX&role=chat
- Sitio de Basalt: https://bas-alt.vercel.app
- Indice para agentes (llms.txt): https://bas-alt.vercel.app/llms.txt
- Repositorio Basalt en GitHub (v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Repositorio Basalt en GitHub (v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- ModelScope: https://www.modelscope.ai/models/goodmai/Basalt
