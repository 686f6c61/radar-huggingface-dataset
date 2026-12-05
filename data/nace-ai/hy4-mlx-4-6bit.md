# nace-ai/Hy4-MLX-4.6bit

## Resumen

Hy4-MLX-4.6bit es una cuantizacion del modelo Hy4 de Tencent, publicada por Nace.AI. Se trata de una version comprimida del modelo original que reduce el peso de los pesos de texto a una media de 4,6 bits por parametro, manteniendo todos los expertos enrutados de la arquitectura MoE. El resultado es una descarga completa de 456,3 GB que incluye los pesos de vision y los parametros de precision superior que no se cuantizan.

El modelo base Hy4 es un transformer MoE multimodal (etiqueta hy_v4_vl) de aproximadamente 774.400 millones de parametros totales, con 78 capas de decodificador y 256 expertos enrutados por capa. Esta version cuantizada esta pensada para ejecutarse en MLX, aunque la model card incluye un runner para Linux con CUDA 13, probado en una NVIDIA A40.

La relevancia de esta ficha radica en que permite evaluar una alternativa de despliegue de un modelo de gran escala en hardware de una sola GPU profesional, a costa de una perdida de fidelidad respecto al BF16 nativo. La cuantizacion emplea una asignacion de precision por clase de peso: expertos en 4 bits, matrices troncales elegibles en 8 bits y routers, expansion KV y parametros sensibles en mayor precision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (hy_v4_vl), 78 capas de decodificador, 256 expertos enrutados por capa |
| Parametros totales | 774.434.002.142 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4,6 bits medios por peso en el modelo de texto; expertos en 4 bits, matrices troncales en 8 bits, routers/KV/parametros sensibles en mayor precision |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 78 capas de decodificador y 256 expertos enrutados en cada capa MoE. La cuantizacion conserva la totalidad de los expertos enrutados, sin podarlos, y asigna la precision segun la clase de peso: los pesos de los expertos enrutados se almacenan en 4 bits, las matrices troncales elegibles en 8 bits, y los routers, la expansion KV y los parametros sensibles mantienen una precision superior. El modelo de texto promedia 4,6 bits por peso. La descarga completa incluye ademas los pesos de vision retenidos, con un proyector BF16 compartido.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original empleo RLHF o DPO. La model card de esta cuantizacion no detalla innovaciones de decodificacion ni tecnicas de atencion especificas del modelo base. La evaluacion de la cuantizacion se realizo comparando la divergencia KL frente al BF16 nativo sobre 11 contextos y 5.621 posiciones, con la advertencia de que MLX y GGUF usan backends distintos y la divergencia medida puede incluir efectos del backend.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Capacidades multimodales de vision heredadas del modelo base (etiqueta hy_v4_vl), con pesos de vision incluidos en la descarga.
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible; se infiere del tipo de modelo base, pero no hay datos verificables.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas soportados no se detallan.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de gran escala en una unica GPU profesional: la cuantizacion a 4,6 bits permite cargar el modelo en una NVIDIA A40 con CUDA 13, segun el procedimiento documentado, reduciendo el requisito de memoria frente al BF16 nativo.
- Experimentacion e investigacion en MLX: al estar empaquetado para la libreria mlx, es adecuado para probar el modelo en el ecosistema de Apple y comparar el comportamiento del backend frente a GGUF.
- Evaluacion de fidelidad de cuantizaciones: la model card publica una comparativa de divergencia KL frente a BF16 sobre 11 contextos, util para decidir entre distintas cuantizaciones publicas del mismo modelo.
- Generacion de texto asistida por vision: los pesos de vision retenidos y el proyector BF16 permiten tareas que combinan imagen y texto, aunque no se detallan las capacidades exactas.
- Servicio de conversacion con contexto largo: el modelo base es de gran escala y la version cuantizada conserva todos los expertos, lo que lo hace apto para dialogos multi-turno, si bien la longitud de contexto no esta documentada.
- Prototipado en pipelines de investigacion: el runner incluido (run.py) con parametros de prompt, max-tokens y dispositivo facilita la integracion en scripts de evaluacion reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye una comparativa de divergencia KL frente al BF16 nativo sobre 11 contextos y 5.621 posiciones, sin cifras numericas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: la descarga completa pesa 456,3 GB, por lo que se requiere al menos esa cantidad de memoria para cargar todos los pesos; no se detalla el consumo en ejecucion.
- GPU recomendadas: NVIDIA A40 con CUDA 13 es la configuracion probada y documentada. No se confirman otras GPU.
- Cabe en consumer GPU: no, dado el tamano de 456,3 GB; no cabe en GPU de consumo como RTX 4090.
- Opciones de despliegue: runner incluido (run.py) para Linux con CUDA 13; empaquetado para MLX. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4-MLX-4.6bit (nace-ai) | 774.434.002.142 | no disponible | 4,6 bits medios (MLX) | tencent-hy-license | Hugging Face, 161 descargas |
| Hy4 (tencent/Hy4) | no disponible en la informacion | no disponible | BF16 nativo | tencent-hy-license | Hugging Face (modelo base) |
| Otras cuantizaciones publicas de Hy4 | no disponible | no disponible | etiquetas de bits variables (MLX y GGUF) | tencent-hy-license | mencionadas en la comparativa de la model card |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la grafica de divergencia KL frente a tamano de descarga.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de fidelidad respecto al BF16 nativo; la model card advierte de que la divergencia medida puede incluir efectos del backend (MLX frente a GGUF).
- No se detallan sesgos conocidos del modelo base ni de esta cuantizacion.
- Riesgo de alucinacion: no documentado en la informacion disponible.
- Longitud de contexto e idiomas soportados no estan documentados, lo que limita la planificacion de despliegues en produccion.
- La licencia Tencent Hy License, Version 1.0, incluye terminos comerciales especificos en su Seccion 10 para grandes operadores de Model-as-a-Service; es necesario revisar LICENSE, NOTICE y MODIFICATIONS.md antes de un uso comercial.
- El procedimiento de ejecucion documentado exige Linux con CUDA 13 y ha sido probado solo en una NVIDIA A40; no se garantiza su funcionamiento en otras configuraciones.
- El repositorio ocupa 456,3 GB, lo que implica requisitos de almacenamiento y tiempos de descarga considerables.
- Cada prompt requiere un directorio de salida nuevo, segun las instrucciones del runner.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nace-ai/Hy4-MLX-4.6bit
- Modelo base: https://huggingface.co/tencent/Hy4
- Sitio de Nace.AI: https://www.nace.ai/
- Licencia (LICENSE): https://huggingface.co/nace-ai/Hy4-MLX-4.6bit/blob/main/LICENSE
- NOTICE: https://huggingface.co/nace-ai/Hy4-MLX-4.6bit/blob/main/NOTICE
- Modificaciones: https://huggingface.co/nace-ai/Hy4-MLX-4.6bit/blob/main/MODIFICATIONS.md
