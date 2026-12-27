# ExclusiveMoviesOfficial/starcoder2-15b

## Resumen

StarCoder2-15B es un modelo de generacion de codigo de 15.957.889.024 parametros, desarrollado originalmente por BigCode (colaboracion entre Hugging Face y ServiceNow) y distribuido en este repositorio por ExclusiveMoviesOfficial. El autor de este repositorio indica que se trata de una copia byte a byte de los pesos de `bigcode/starcoder2-15b` en la revision `46d44742909c03ac8cee08eb03fdebce02e193ec`, sin entrenamiento, ajuste ni evaluacion adicional por su parte.

El modelo esta entrenado sobre mas de 600 lenguajes de programacion procedentes de The Stack v2, con un objetivo de entrenamiento Fill-in-the-Middle y mas de 4 billones de tokens. Su interes radica en que combina una ventana de contexto de 16.384 tokens con atencion de ventana deslizante de 4.096 tokens y Grouped Query Attention, lo que lo hace adecuado para tareas de autocompletado y edicion de codigo en repositorios reales.

Es importante senalar que no es un modelo de instrucciones: las peticiones conversacionales del tipo "escribe una funcion que..." no funcionan bien sin ajuste previo. Asimismo, la licencia declarada en el repositorio es "other" con nombre `proprietary-exclusive-movies-ltd`, aunque la model card copiada del autor original declara `bigcode-openrail-m`; esta discrepancia debe resolverse antes de cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con Grouped Query Attention y sliding window attention (4.096 tokens) |
| Parametros totales | 15.957.889.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | int8 y 4-bit mediante `bitsandbytes`; pesos en bfloat16/float16 en el repositorio |
| Idiomas soportados | 600+ lenguajes de programacion (no se declaran idiomas naturales en los metadatos del Hub) |
| Licencia | `other` con nombre `proprietary-exclusive-movies-ltd` en metadatos; la model card heredada declara `bigcode-openrail-m` |
| Formato de pesos | safetensors (repositorio de 63,8 GB; huella en memoria de 32.251,33 MB en bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only con Grouped Query Attention (referencia arXiv 2305.13245), ventana de contexto de 16.384 tokens (arXiv 2205.14135) y atencion de ventana deslizante de 4.096 tokens (arXiv 2004.05150). El entrenamiento utiliza el objetivo Fill-in-the-Middle (arXiv 2207.14255), lo que habilita relleno de huecos en mitad de un fichero, y se realizo sobre mas de 4 billones de tokens.

Los datos provienen de The Stack v2 (`bigcode/the-stack-v2-train`), con solicitudes de exclusion (opt-out) respetadas, complementados con fuentes seleccionadas como Arxiv y Wikipedia. El entrenamiento se llevo a cabo con el framework NVIDIA NeMo sobre el supercomputador NVIDIA Eos, construido con sistemas NVIDIA DGX H100. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion y autocompletado de codigo en mas de 600 lenguajes de programacion.
- Relleno de huecos (Fill-in-the-Middle) en el interior de funciones y ficheros existentes.
- Razonamiento sobre codigo a nivel de repositorio gracias a la ventana de 16.384 tokens.
- Resolucion de tareas de evaluacion de expresiones y prediccion de salidas (CruxEval-I).
- Generacion de codigo para librerias cientificas de Python (DS-1000) y problemas aritmeticos expresados como programas (GSM8K en modo PAL).
- Edicion y completado a nivel de repositorio (RepoBench-v1.1).
- Capacidades multilingues a nivel de lenguaje de programacion; el soporte de idiomas naturales no esta declarado.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no es de instrucciones.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Autocompletado en IDE: integrar el modelo como backend de un plugin de editor para sugerir continuaciones de codigo; la ventana de 16.384 tokens permite incluir el fichero actual y contexto de ficheros vecinos, y el objetivo Fill-in-the-Middle permite insertar codigo en el interior de una funcion.
- Relleno de huecos en refactorizaciones: dado un fragmento con un marcador en medio, el modelo genera la implementacion que encaja con el prefijo y el sufijo, util para completar ramas de codigo o inicializadores.
- Generacion de codigo para notebooks de analisis de datos: su resultado de 33,8 pass@1 en DS-1000 indica que puede producir llamadas correctas a pandas, numpy, scikit-learn y similares, adecuado como asistente en cuadernos cientificos.
- Edicion asistida a nivel de repositorio: con 16.384 tokens de contexto se pueden pasar fragmentos de varios ficheros y pedir cambios localizados; el resultado de 74,08 de similitud de edicion en RepoBench-v1.1 respalda este uso, siempre que se formule la tarea como continuacion o relleno y no como instruccion.
- Generacion de tests y ejemplos de codigo: dado un modulo, generar funciones de prueba o ejemplos de uso mediante prompts de continuacion; requiere plantillas de prompt cuidadas porque el modelo no sigue instrucciones.
- Traduccion entre lenguajes de programacion por continuacion: colocar el codigo fuente en un comentario o cadena y dejar que el modelo continúe con la version en otro lenguaje; funciona mejor con lenguajes bien representados en The Stack v2.
- Base para fine-tuning especializado: al ser un modelo base de 15.000 millones de parametros con licencia openrail en su origen, sirve como punto de partida para ajuste supervisado en dominios concretos (por ejemplo, codigo interno de una empresa), aunque la licencia declarada en este repositorio debe aclararse antes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en el model-index (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| CruxEval-I | pass@1 | 48,1 |
| DS-1000 | pass@1 | 33,8 |
| GSM8K (PAL) | accuracy | 65,1 |
| HumanEval+ | pass@1 | 37,8 |
| HumanEval | pass@1 | 46,3 |
| RepoBench-v1.1 | edit-similarity | 74,08 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos.

## Requisitos de hardware

- Huella en memoria en bfloat16: 32.251,33 MB (aproximadamente 32 GB) segun la model card.
- VRAM estimada: unos 32 GB en bfloat16/float16; en int8 aproximadamente la mitad; en 4-bit alrededor de 8-9 GB para los pesos, mas el coste del contexto.
- GPU recomendadas: NVIDIA A100 40 GB u 80 GB, H100, o configuraciones multi-GPU con `device_map="auto"` y la libreria `accelerate`.
- GPU de consumo: una RTX 4090 (24 GB) no admite el modelo en bfloat16 completo; es viable con cuantizacion 4-bit, con la penalizacion de calidad correspondiente.
- Opciones de despliegue: `transformers` (referenciado en el repositorio), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se mencionan GGUF, llama.cpp ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| starcoder2-15b (repositorio BigCode original) | 15,96 B | 16.384 | HumanEval 46,3 pass@1; DS-1000 33,8 (datos del model-index de este repositorio) | `bigcode-openrail-m` segun la model card original | Hugging Face, revision `46d44742909c03ac8cee08eb03fdebce02e193ec` |
| ExclusiveMoviesOfficial/starcoder2-15b (este repositorio) | 15,96 B | 16.384 | Mismos datos declarados, copiados del original | `proprietary-exclusive-movies-ltd` en metadatos | Hugging Face, 843 descargas, 0 likes |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de instrucciones: las peticiones en lenguaje natural del tipo "escribe una funcion que..." no funcionan bien; hay que usar prompts de continuacion o relleno.
- Riesgo de alucinacion: como cualquier modelo de lenguaje, puede generar APIs inexistentes o codigo sintacticamente correcto pero incorrecto semanticamente; los resultados de HumanEval (46,3 pass@1) y HumanEval+ (37,8 pass@1) indican que mas de la mitad de las soluciones no pasan las pruebas en el primer intento.
- Sesgos y contenido: el entrenamiento sobre codigo de GitHub hereda los sesgos y practicas del corpus; no se documentan filtros especificos en la informacion disponible.
- Limitaciones de idioma: no se declaran idiomas naturales soportados; el modelo esta orientado a lenguajes de programacion.
- Restricciones de licencia: existe una discrepancia critica. Los metadatos del Hub declaran `license: other` con nombre `proprietary-exclusive-movies-ltd`, mientras que la model card copiada declara `bigcode-openrail-m`. La propia model card del repositorio indica que los pesos son byte a byte identicos al original, pero la licencia aplicable a esta publicacion no queda clara; debe aclararse antes de cualquier uso comercial o en produccion.
- Este repositorio no ha sido entrenado, ajustado ni evaluado por su publicador; los resultados de benchmarks son de los autores originales.
- Tamanos: el repositorio ocupa 63,8 GB, frente a la huella de 32 GB en bfloat16; hay que prever espacio en disco ademas de VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/starcoder2-15b
- Modelo original: https://huggingface.co/bigcode/starcoder2-15b
- Dataset de entrenamiento: https://huggingface.co/datasets/bigcode/the-stack-v2-train
- Paper (arXiv 2402.19173): https://huggingface.co/papers/2402.19173
- Paper de Grouped Query Attention (arXiv 2305.13245): https://arxiv.org/abs/2305.13245
- Paper sobre ventanas de contexto extensas (arXiv 2205.14135): https://arxiv.org/abs/2205.14135
- Paper de atencion de ventana deslizante (arXiv 2004.05150): https://arxiv.org/abs/2004.05150
- Paper de Fill-in-the-Middle (arXiv 2207.14255): https://arxiv.org/abs/2207.14255
- Proyecto BigCode: https://www.bigcode-project.org
- Repositorio GitHub de StarCoder2: https://github.com/bigcode-project/starcoder2
- Framework NVIDIA NeMo: https://www.nvidia.com/en-us/ai-data-science/generative-ai/nemo-framework/
- Supercomputador NVIDIA Eos: https://blogs.nvidia.com/blog/eos/
- Sistemas NVIDIA DGX H100: https://www.nvidia.com/en-us/data-center/dgx-h100/
- Contacto del proyecto original: contact@bigcode-project.org
