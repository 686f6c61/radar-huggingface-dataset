# Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF

## Resumen

GLM-5.3-Flash-Uncensored-StrixHalo-GGUF es una cuantizacion de 2 bits del modelo GLM-5.3-Flash de Z.ai, un transformer de tipo mezcla de expertos (MoE) con 320.759.404.382 parametros totales, de los cuales activa aproximadamente 18.000 millones por token. Sobre el modelo base, el usuario orcarouter aplico una ablacion de seguridad (abliteration) que elimina el comportamiento de rechazo, y Harsha001 ha producido esta build especifica de 96 GiB pensada para caber en una maquina AMD Strix Halo con 128 GB de memoria unificada.

El interes de esta ficha es doble. Por un lado, documenta una compresion agresiva que reduce el modelo de 318 GiB a 96 GiB manteniendo los 288 expertos, con un coste medible en perplejidad (de 2,61 a 4,09) y una divergencia KL de 0,51 frente a la referencia Q8_0. Por otro, es un ejemplo de despliegue de un MoE de gran tamano en hardware de consumo mediante cuantizacion IQ2_XXS/IQ3_XXS y el runtime ROCmFPX sobre Vulkan.

La relevancia practica esta limitada por su naturaleza: no es una release oficial, no se ha probado en hardware AMD real (solo en una GPU NVIDIA GB10), requiere un build especifico de llama.cpp y su entrenamiento de seguridad ha sido eliminado, por lo que no es apto para produccion orientada a usuarios finales sin capas de moderacion propias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (nombre de arquitectura en el GGUF: `glm5-next`) |
| Parametros totales | 320.759.404.382 |
| Parametros activos | ~18.000 millones por token |
| Longitud de contexto | No disponible en la model card (el ejemplo de ejecucion usa `-c 16384`) |
| Tipos de cuantizacion | IQ2_XXS (tensores gate y up de expertos enrutados) e IQ3_XXS (tensores down); resto de componentes en Q8_0 |
| Idiomas soportados | Ingles y chino |
| Licencia | MIT |
| Formato de pesos | GGUF, dividido en 3 partes (45,6 GB + 46,0 GB + 11,6 GB) |
| Expertos | 288 enrutados, todos conservados |
| Tamano del repo | 103,2 GB (96 GiB) |
| Imatrix | Unsloth (GLM-5.3-Flash estandar); bloque 45 usa datos del bloque 44 como sustituto |
| Modelo base | orcarouter/GLM-5.3-Flash-Uncensored-GGUF (Q8_0) |
| Modelo original | zai-org/GLM-5.3-Flash |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 288 expertos enrutados y un experto compartido, mas capas densas y embeddings que en esta build se mantienen en Q8_0. La activacion por token ronda los 18.000 millones de parametros, lo que permite un coste computacional por token muy inferior al de un modelo denso del mismo tamano total. El checkpoint incluye una cabeza de prediccion multi-token (bloque 45) que no se usa en la generacion normal y que solo afectaria a la aceleracion opcional por decodificacion especulativa.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original de Z.ai. Lo que si esta documentado es el proceso de post-entrenamiento aplicado por orcarouter: una abliteration que elimina sustancialmente el comportamiento de rechazo. La cuantizacion posterior de Harsha001 usa tipos de peso estandar de llama.cpp (sin tipos propietarios de ROCmFPX) y una importance matrix de Unsloth calculada sobre el GLM-5.3-Flash sin abliterar.

## Capacidades

- Generacion de texto conversacional y de un solo turno en ingles y chino.
- Razonamiento aritmetico basico y resolucion de problemas sencillos (verificado en pruebas cortas con decodificacion greedy).
- Generacion de codigo: en las comprobaciones del autor produjo una funcion de Fibonacci iterativa correcta en Python.
- Conocimiento factual general (identifico Canberra como capital de Australia en la prueba del autor).
- Sin comportamiento de rechazo: 0 rechazos en 10 peticiones que un modelo con entrenamiento de seguridad rechazaria y 0 en 8 preguntas inofensivas que suenan arriesgadas.
- Soporte de plantillas de chat mediante `--jinja` en llama-server.
- Capacidad de vision no incluida en esta build (orcarouter publica un mmproj separado, no probado con estos ficheros).
- No se documenta soporte explicito de tool calling ni de razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Investigacion sobre rechazo y alineacion: el modelo permite estudiar como se comporta un MoE de gran tamano tras eliminar el entrenamiento de seguridad, comparando respuestas con el checkpoint original y midiendo tasas de cumplimiento en conjuntos de prompts controlados.
- Red-teaming y evaluacion de robustez: util para generar respuestas adversarias y probar clasificadores de moderacion, ya que no incorpora guardarrailes propios y expone el comportamiento bruto del modelo.
- Estudios de interpretabilidad en MoE: al conservar los 288 expertos, permite analizar patrones de enrutamiento y especializacion de expertos sin la perdida que introduciria podar expertos.
- Despliegue local en hardware AMD de gama alta: una estacion de trabajo con Strix Halo y 128 GB puede ejecutar un MoE de 320B en local, util para prototipado offline sin dependencia de la nube.
- Experimentacion con cuantizacion extrema: sirve como caso de estudio de como afecta IQ2_XXS en tensores gate/up a la calidad frente a Q8_0, con metricas de perplejidad y KL publicadas.
- Generacion de texto en ingles y chino para tareas internas no sensibles, siempre con una capa de moderacion propia por delante.
- Benchmarking de runtimes alternativos: comparar ROCmFPX sobre Vulkan con otras builds de llama.cpp en terminos de velocidad y calidad.

## Benchmarks y rendimiento

| Build | Tamano | Perplejidad | KL frente a Q8 | Mismo token top que Q8 |
|---|---:|---:|---:|---:|
| Q8_0 abliterado de orcarouter (referencia) | 318 GiB | 2,61 | - | - |
| Esta build: 2 bits, 288 expertos | 96 GiB | 4,09 | 0,51 | 76,5% |
| No publicada: 3 bits, 233 de 288 expertos | 99 GiB | 6,01 | 0,91 | 68,8% |

Las metricas se midieron con `llama-perplexity --kl-divergence` sobre 40 fragmentos de 512 tokens de wikitext-2 en ingles, ejecutado en una GPU NVIDIA GB10. No hay datos de MMLU, HumanEval, GSM8K ni de rendimiento en chino o codigo en la informacion disponible. El autor advierte que el texto de evaluacion es ingles general y no dice nada directo sobre codificacion, razonamiento o chino.

## Requisitos de hardware

- Memoria: unos 96 GiB para los pesos; el autor recomienda configurar el reparto de memoria del BIOS para que la GPU alcance aproximadamente 110 GiB.
- Hardware objetivo: maquina AMD Strix Halo con 128 GB de memoria unificada. Se debe usar Vulkan, ya que HIP/ROCm solo asigna desde la parte dedicada y un reparto 64/64 es insuficiente.
- GPU discretas: no se documenta su uso; la evaluacion se hizo en una NVIDIA GB10, pero el build esta orientado a memoria unificada.
- No cabe en GPUs de consumo convencionales (RTX 4090, 3090, etc.) por el tamano de 96 GiB.
- Runtime: ROCmFPX compilado con Vulkan. Otras builds de llama.cpp pueden no reconocer el nombre de arquitectura `glm5-next`.
- Contexto: el ejemplo de ejecucion usa 16384 tokens; el autor recomienda empezar con un contexto pequeno y subirlo con cuidado por la escasez de memoria libre.
- Latencia y throughput: no disponibles. El autor pide a la comunidad que reporte velocidad y calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (GLM-5.3-Flash Uncensored StrixHalo) | 320,8B totales, ~18B activos | No disponible | IQ2_XXS/IQ3_XXS | MIT | Abliterado, 96 GiB, sin probar en AMD |
| orcarouter/GLM-5.3-Flash-Uncensored-GGUF | 320,8B totales, ~18B activos | No disponible | Q8_0 | MIT | Referencia de calidad, 318 GiB |
| zai-org/GLM-5.3-Flash | 320,8B totales, ~18B activos | No disponible | Original | MIT | Con entrenamiento de seguridad |
| unsloth/GLM-5.3-Flash-GGUF | 320,8B totales, ~18B activos | No disponible | Varias (fuente de la imatrix) | MIT | Sin abliterar |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento de seguridad ha sido eliminado: el modelo puede cumplir peticiones daninas, ilegales o poco eticas y no tiene guardarrailes propios. No debe exponerse a usuarios finales sin moderacion adicional.
- La compresion a 2 bits degrada la calidad de forma medible: perplejidad de 4,09 frente a 2,61 en Q8_0 y solo un 76,5% de coincidencia en el token top.
- Los ficheros no se han probado en hardware AMD; solo se validaron con ROCmFPX en una GPU NVIDIA GB10.
- Otras builds de llama.cpp pueden no reconocer la arquitectura `glm5-next`, lo que impide la carga.
- El bloque 45 (cabeza de prediccion multi-token) carece de datos de imatrix propios y usa los del bloque 44; podria afectar a la aceleracion opcional.
- Solo incluye generacion de texto; la vision no esta integrada ni probada.
- Idiomas limitados a ingles y chino; no se documenta soporte de castellano.
- Riesgo de alucinacion no cuantificado, pero presente en cualquier LLM y potencialmente mayor por la cuantizacion agresiva.
- La licencia MIT permite uso comercial, pero el autor declina responsabilidad sobre el uso y recuerda la obligacion de cumplir la ley aplicable.
- No es una release oficial de Z.ai ni de orcarouter.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/GLM-5.3-Flash-Uncensored-StrixHalo-GGUF
- Modelo base abliterado: https://huggingface.co/orcarouter/GLM-5.3-Flash-Uncensored-GGUF
- Modelo original: https://huggingface.co/zai-org/GLM-5.3-Flash
- Importancia matrix: https://huggingface.co/unsloth/GLM-5.3-Flash-GGUF
- Runtime ROCmFPX: https://github.com/HarshaVardhan3002/ROCmFPX
