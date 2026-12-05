# baa-ai/Gemma-4-26B-A4B-it-RAM-20GB-MLX

## Resumen

Gemma-4-26B-A4B-it-RAM-20GB-MLX es una cuantizacion de precision mixta del modelo google/gemma-4-26B-A4B-it, publicada por baa-ai (Black Sheep AI) en formato MLX para su ejecucion en Apple Silicon. El modelo base es un transformer disperso de tipo Mixture-of-Experts (MoE) con 25.805.936.206 parametros totales, del que esta version conserva el comportamiento en BF16 segun su autor, ocupando 20 GB en disco. El sufijo "A4B" indica que activa aproximadamente 4.000 millones de parametros por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano.

La relevancia de esta publicacion es practica: permite desplegar un modelo de 26B parametros en equipos con memoria unificada de 24-32 GB (Mac Studio, MacBook Pro con chip M-series de gama alta) manteniendo, segun la model card, el 99,9% del rendimiento en MMLU respecto al BF16 original. La cuantizacion no es uniforme: se asignan anchos de bit por tensor (media de 6,2 bits) mediante analisis de sensibilidad y optimizacion con restriccion de presupuesto, sin necesidad de datos de calibracion.

El modelo esta pensado para inferencia local y privada en el ecosistema Apple (mlx-lm), con licencia Gemma heredada del modelo base, lo que impone las condiciones de uso de Google. No se dispone de informacion sobre el pipeline declarado ni sobre los idiomas soportados en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun tags del repo |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible (el sufijo A4B sugiere ~4B activos, no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Precision mixta, media de 6,2 bits por parametro (asignacion por tensor) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (license: other, license_name: gemma) |
| Formato de pesos | safetensors (formato MLX), libreria mlx |
| Tamano del repo | 20,7 GB |
| Modelo base | google/gemma-4-26B-A4B-it |
| Metodo de cuantizacion | Black Sheep AI, analisis de sensibilidad por tensor sin datos de calibracion |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 26B parametros totales con activacion dispersa (aproximadamente 4B por token segun la nomenclatura A4B). Esta version no reentrena el modelo: aplica una cuantizacion de precision mixta sobre los pesos originales. El metodo de baa.ai asigna un ancho de bit distinto a cada tensor mediante analisis de sensibilidad y optimizacion con restriccion de presupuesto, sin usar datos de calibracion. El resultado es una media de 6,2 bits por parametro que ocupa 20 GB, frente a los aproximadamente 52 GB que ocuparia el modelo en BF16.

No se detalla en la informacion disponible la composicion del dataset de entrenamiento del modelo base, ni si se aplicaron fases de RLHF o DPO. Tampoco se especifican innovaciones de atencion o decodificacion mas alla de lo implicito en la arquitectura MoE. El unico dato de fidelidad publicado es que el modelo cuantizado conserva el 99,9% del rendimiento en MMLU respecto al BF16.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Gemma 4 26B-A4B-it.
- Capacidad de codigo y matematicas esperable en un modelo de esta familia, aunque no se detallan evaluaciones especificas en la model card.
- Soporte de conversacion multi-turno en formato instruct (sufijo -it).
- Tool calling y function calling: no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la model card.
- Inferencia local en Apple Silicon mediante mlx-lm, con carga directa desde Hugging Face.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo puede cargarse con mlx-lm en un Mac Studio o MacBook Pro de gama alta y usarse para autocompletado, explicacion de codigo y refactorizacion sin enviar codigo a la nube, lo que encaja con equipos que manejan propiedad intelectual sensible.
- Procesamiento de documentos confidenciales: al ejecutarse en memoria unificada local, permite resumir, clasificar y extraer informacion de contratos o informes internos sin salida de datos, adecuado para sectores regulados.
- Chatbot interno de atencion al empleado: el formato instruct y la ventana de contexto del modelo base (no confirmada) permiten mantener conversaciones multi-turno sobre politicas internas y procedimientos.
- Prototipado rapido en investigacion: investigadores pueden evaluar un modelo de 26B en un portatil Apple sin infraestructura GPU, acelerando iteraciones sobre prompts y pipelines.
- Generacion de texto tecnico y documentacion: redaccion asistida de README, notas de version y guias internas en un entorno de escritorio, con coste marginal cero por token.
- Evaluacion de cuantizacion: sirve como referencia para comparar tecnicas de precision mixta frente a cuantizaciones uniformes de 4 u 8 bits en tareas de razonamiento, dado el dato de retencion del 99,9% en MMLU.
- Despliegue en entornos air-gapped: al no requerir conexion, puede instalarse en instalaciones aisladas para tareas de analisis de texto donde no se permite acceso a APIs externas.

## Benchmarks y rendimiento

| Benchmark | Este modelo (MLX 20 GB) | Base BF16 |
|---|---|---|
| MMLU | 99,9% del BF16 | 100% (referencia) |

No se han publicado en la informacion disponible resultados absolutos de MMLU, HumanEval, GSM8K ni otros benchmarks para el modelo base ni para esta cuantizacion. Solo se ofrece la retencion relativa en MMLU.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 20 GB de pesos mas overhead de activaciones y cache KV; se recomienda al menos 24 GB de memoria unificada, y 32 GB para contextos largos.
- GPU compatibles: exclusivamente Apple Silicon (M1 Pro/Max/Ultra en adelante), dado que el formato es MLX. No es ejecutable en CUDA sin conversion previa.
- Cabe en GPU de consumo: si, en Mac con 24 GB o mas de memoria unificada (MacBook Pro M-series, Mac mini M4 Pro, Mac Studio).
- Opciones de despliegue: mlx-lm (libreria nativa), con posibilidad de conversion a otros formatos no documentada en la model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| baa-ai/Gemma-4-26B-A4B-it-RAM-20GB-MLX | 25,8B totales (MoE) | no disponible | MLX safetensors | Gemma | Hugging Face, 20,7 GB |
| google/gemma-4-26B-A4B-it (BF16) | 25,8B totales (MoE) | no disponible | safetensors | Gemma | Hugging Face, ~52 GB |
| Cuantizaciones uniformes 4-bit del mismo base | 25,8B totales (MoE) | no disponible | GGUF/MLX | Gemma | Depende del publicador |

No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada, por lo que la comparacion se limita a tamano, formato y licencia. La ventaja declarada de esta version es la retencion del 99,9% en MMLU con 20 GB, frente a la perdida tipica de las cuantizaciones uniformes de 4 bits, aunque no se aportan cifras comparativas.

## Limitaciones y advertencias

- La licencia es Gemma (no Apache ni MIT): el uso comercial esta sujeto a los terminos de uso de Gemma de Google, que incluyen restricciones de uso aceptable y obligaciones de atribucion.
- El modelo esta en formato MLX y solo se ejecuta de forma nativa en Apple Silicon; no hay pesos GGUF ni CUDA en el repo.
- No se documentan sesgos conocidos, idiomas soportados ni evaluaciones de seguridad en la model card.
- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones de factualidad para esta cuantizacion.
- La cuantizacion de precision mixta puede degradar tareas distintas de MMLU (codigo, matematicas, contextos largos) de forma no medida; el unico dato de fidelidad es MMLU.
- El metodo de cuantizacion es propietario y no se detalla la asignacion de bits por capa, lo que dificulta la reproducibilidad.
- La longitud de contexto no esta confirmada; no debe asumirse la del modelo base sin verificacion.
- El modelo tiene pocas descargas (79) y likes (4) en el momento de la ficha, por lo que la validacion comunitaria es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baa-ai/Gemma-4-26B-A4B-it-RAM-20GB-MLX
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Sitio del autor (baa.ai): https://baa.ai
- Producto Ram (capa de razonamiento): https://baa.ai/compression.html
- Producto Paddock (plano de conocimiento): https://baa.ai/paddock.html
- Producto Watchman (capa GRC): https://baa.ai/watchman.html
- Producto Shepherd (despliegue): https://baa.ai/shepherd.html
