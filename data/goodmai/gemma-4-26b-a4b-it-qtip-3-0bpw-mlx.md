# goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX

## Resumen

Este repositorio contiene una cuantizacion experimental del modelo Gemma 4 26B-A4B-it de Google, publicada por el usuario independiente goodmai bajo la licencia Gemma. No es un modelo nuevo, sino un checkpoint derivado del modelo instructivo oficial, convertido al formato MLX para su ejecucion nativa en Apple Silicon mediante la herramienta Basalt. La cuantizacion emplea la tecnica QTIP (Quantization with Trellis and Incoherent Processing) a 3.0 bits por peso, con retroalimentacion Hessiana BlockLDLQ y transformada de Hadamard aleatorizada de Kronecker (RHT), aplicada sobre 205 proyecciones densas mientras los expertos enrutados se mantienen a 4 bits.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con 24.316.280.061 parametros totales segun los safetensors del repo, y una designacion A4B que indica aproximadamente 4.000 millones de parametros activos por token. El checkpoint cuantizado ocupa 15,04 GB en disco, lo que lo hace viable en equipos Mac con memoria unificada de 24 GB o superior.

La relevancia de esta publicacion es practica: permite ejecutar un modelo MoE de gran tamano en hardware de consumo Apple sin Python, mediante un binario Swift nativo. Ahora bien, se trata de un artefacto marcado como experimental, con calidad medida y no validada de forma exhaustiva, por lo que su uso en produccion debe considerarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), modelo base Gemma 4 26B-A4B-it |
| Parametros totales | 24.316.280.061 |
| Parametros activos | aproximadamente 4.000 millones (designacion A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP 3.0 bpw con trellis (L=16, V=2, HYB Q=9), Kronecker RHT y BlockLDLQ; expertos enrutados a 4 bits; pesos densos a 3.0 bpw |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de licencia de Google) |
| Formato de pesos | safetensors en formato MLX |

## Arquitectura y entrenamiento

El modelo base Gemma 4 26B-A4B-it es un transformer de mezcla de expertos con 24.316 millones de parametros totales y enrutamiento que activa aproximadamente 4.000 millones por token. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni las fases de alineacion (RLHF, DPO u otras) del modelo original de Google.

La innovacion de este checkpoint reside en el proceso de cuantizacion, no en el entrenamiento. Se aplica QTIP 3.0 bpw sobre 205 proyecciones densas mediante trellis con parametros L=16, V=2 y Q=9 en modo hibrido, combinado con una transformada de Hadamard aleatorizada de Kronecker (RHT) para reducir la incoherencia de los pesos y con retroalimentacion Hessiana BlockLDLQ para compensar el error de cuantizacion capa a capa. Los expertos enrutados se dejan a 4 bits. El resultado son 15,04 GB de pesos. El autor documenta el comando de reproduccion a partir de `mlx-community/gemma-4-26B-A4B-it-qat-4bit` con la marca `--experimental-qtip 3.0`.

## Capacidades

- Generacion de texto conversacional en modo instruct, heredadas del modelo base Gemma 4 26B-A4B-it.
- Razonamiento de multiples pasos y respuesta a instrucciones, segun el comportamiento del modelo original.
- Capacidades de codigo y matematicas propias del modelo base; no se documentan metricas especificas en este checkpoint.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante el binario Basalt con interfaz REST y CLI.

## Casos de uso

- Asistente conversacional local en macOS: el checkpoint se ejecuta con `basalt serve --model ... --rest` sobre Apple Silicon, ofreciendo una API REST para integrar un chatbot en aplicaciones de escritorio sin dependencias de Python ni conexion a la nube.
- Prototipado de agentes en equipos de desarrollo con Mac: al caber en 24 GB de memoria unificada, permite iterar sobre flujos de razonamiento multi-turno en local antes de desplegar en infraestructura mayor.
- Evaluacion de tecnicas de cuantizacion: investigadores pueden reproducir el pipeline QTIP 3.0 bpw con el comando documentado y comparar la perplejidad en WikiText-2 frente a otras cuantizaciones del mismo modelo base.
- Generacion de codigo en entornos con requisitos de privacidad: al ejecutarse integramente en local, el modelo procesa el codigo sin enviarlo a servicios externos, lo que encaja en equipos con politicas estrictas de confidencialidad.
- Docencia y experimentacion con modelos MoE: el checkpoint permite observar el comportamiento de un MoE de 24.000 millones de parametros con solo 4.000 millones activos en hardware de consumo, util para explicar el equilibrio entre coste computacional y calidad.
- Benchmarking de hardware Apple: sirve como carga de trabajo reproducible para medir latencia y throughput de inferencia MLX en distintas configuraciones de chips M-series.

## Benchmarks y rendimiento

| Metrica | Valor medido |
|---|---|
| Metodo de cuantizacion | QTIP 3.0 bpw Bitshift Trellis (L=16, V=2, HYB Q=9) + Kronecker RHT + BlockLDLQ (#409) |
| Huella de pesos | 15,04 GB (205 lineales densas a 3.0 bpw; expertos enrutados a 4 bits) |
| Perplejidad WikiText-2 16k (`4x4096`) | 176,46 (KL Step-0 de 0,354) |
| Precision System One (N=300) | 280/300 (93,3%) |
| Hardware de medida | Apple M4 Pro, 24 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 15,04 GB de pesos mas overhead de contexto y runtime; se recomienda un minimo de 24 GB de memoria unificada, configuracion en la que el autor realizo las mediciones.
- GPU o SoC recomendados: Apple M4 Pro de 24 GB como referencia medida; chips Apple Silicon con 32 GB o mas ofrecen mayor margen para contextos largos.
- Compatibilidad con GPU de consumo NVIDIA: no disponible; el checkpoint esta en formato MLX y depende del runtime Basalt para Apple Silicon.
- Opciones de despliegue: Basalt v0.11.0 (macOS 27+, Swift 6.4, sin Python) mediante `basalt serve` con API REST; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX | 24.316 M totales, ~4.000 M activos | no disponible | MLX safetensors (3.0 bpw) | Gemma | Hugging Face, 101 descargas |
| google/gemma-4-26B-A4B-it | 24.316 M totales, ~4.000 M activos | no disponible | safetensors originales | Gemma | Hugging Face (modelo base) |
| mlx-community/gemma-4-26B-A4B-it-qat-4bit | 24.316 M totales, ~4.000 M activos | no disponible | MLX safetensors (4 bits) | Gemma | Hugging Face (origen de la conversion) |

La comparativa se limita a variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de otros desarrolladores.

## Limitaciones y advertencias

- Checkpoint experimental: el autor lo etiqueta explicitamente como experimental y la cuantizacion QTIP a 3.0 bpw no es un estandar consolidado; la calidad puede degradarse frente al modelo original.
- Perplejidad elevada en WikiText-2 (176,46): conviene validar el comportamiento en las tareas concretas antes de usarlo en produccion, ya que una perplejidad alta puede correlacionar con mayor tasa de errores factuales.
- Riesgo de alucinacion inherente al modelo base, no cuantificado en este checkpoint.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; se heredan los del modelo Gemma 4 original.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingue mas alla del comportamiento del modelo base.
- Longitud de contexto no disponible; el uso con contextos largos incrementa la memoria necesaria mas alla de los 15,04 GB de pesos.
- Restricciones de licencia: se aplica la licencia Gemma de Google, que impone condiciones de uso comercial, obligaciones de atribucion y restricciones de uso aceptable; revisar los terminos antes de un despliegue comercial.
- Dependencia de plataforma: requiere Apple Silicon y el runtime Basalt; no es portable a CUDA ni a otras plataformas sin reconversion.
- Comunidad reducida: 101 descargas y ningun like en el momento de la consulta, lo que limita la validacion externa del checkpoint.

## Enlaces

- Repositorio del modelo: https://huggingface.co/goodmai/gemma-4-26B-A4B-it-QTIP-3.0bpw-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Modelo de origen de la conversion: https://huggingface.co/mlx-community/gemma-4-26B-A4B-it-qat-4bit
- Repositorio Basalt: https://github.com/goodmai/basalt
- Release Basalt v0.11.0: https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Sitio web de Basalt: https://bas-alt.vercel.app
- Demo de ejecucion en Hugging Face Spaces: https://goodmai-run-with-basalt.static.hf.space/?model=goodmai%2Fgemma-4-26B-A4B-it-QTIP-3.0bpw-MLX&role=chat
