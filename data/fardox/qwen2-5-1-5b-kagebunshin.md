# FardoX/Qwen2.5-1.5B-KageBunshin

## Resumen

Qwen2.5-1.5B-KageBunshin es un adaptador LoRA publicado por el usuario FardoX sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. El objetivo es mejorar el rendimiento del modelo en tareas de matematicas y codigo mediante destilacion sin utilizar trazas de razonamiento del profesor: el estudiante aprende a partir de sus propios intentos verificados (brazo "VOPD" de los experimentos CCID 2.0).

El adaptador se distribuye como pesos PEFT en formato safetensors, con un tamano de repositorio de 0,1 GB, lo que refleja que solo contiene los pesos del LoRA y no el modelo completo. La licencia es Apache 2.0, heredada del modelo base. Es relevante como ejemplo de investigacion reciente en destilacion auto-verificada aplicada a modelos pequenos de 1.500 millones de parametros, con resultados medidos en un conjunto de 300 problemas de matematicas y codigo.

No se dispone de informacion sobre la arquitectura interna concreta del adaptador (rango, modulos objetivo), el numero de tokens de entrenamiento ni los idiomas soportados mas alla de los del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen2.5-1.5B-Instruct (arquitectura del base no detallada en la informacion disponible) |
| Parametros totales | 1.500 millones en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (depende del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA (PEFT) que se carga sobre Qwen/Qwen2.5-1.5B-Instruct. El entrenamiento se realizo mediante destilacion sin tokens de cadena de pensamiento del profesor: el estudiante aprende de sus propios intentos verificados, en el brazo "VOPD" de los experimentos CCID 2.0. No se especifican en la informacion disponible el rango del LoRA, los modulos adaptados, el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

El autor indica que se entrenaron 3 semillas y que los resultados publicados corresponden a la mejor semilla por pass@1. El repositorio incluye un archivo `code.zip` con el codigo de entrenamiento, verificacion y evaluacion, ademas del notebook usado para la ejecucion multi-semilla. Esta pendiente la publicacion de un preprint con los resultados completos.

## Capacidades

- Generacion de texto en el pipeline text-generation, heredada del modelo base.
- Razonamiento matematico y resolucion de problemas de codigo, con mejora medida frente al base en el conjunto de evaluacion del autor.
- Capacidad de generar multiples intentos por problema (evaluada con pass@1 y pass@4).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de pensamiento o vision/audio: no disponible.

## Casos de uso

- Resolucion de problemas matematicos en entornos educativos o de investigacion: el adaptador mejora el pass@1 del base del 17,3 % al 27,7 % en el conjunto de 300 problemas del autor, por lo que es adecuado para generar y verificar soluciones paso a paso en modelos pequenos desplegables en hardware modesto.
- Generacion de codigo con verificacion: el entrenamiento se basa en intentos verificados, lo que encaja en pipelines donde se generan varias candidatas (pass@4 llega al 40,7 %) y se selecciona la que pasa tests.
- Experimentacion en destilacion auto-verificada: el repositorio incluye el codigo de entrenamiento y evaluacion en `code.zip`, util para reproducir o extender el metodo CCID 2.0 en otros modelos base.
- Prototipado de asistentes de codigo en local: al ser un LoRA de 0,1 GB sobre un modelo de 1,5B, se puede cargar sobre el base en una GPU de consumo y servir con vLLM o transformers para tareas de generacion de codigo y matematicas.
- Evaluacion comparativa de adaptadores: sirve como referencia para medir el efecto de la destilacion sin trazas del profesor frente al modelo base en benchmarks de matematicas y codigo.
- Investigacion academica sobre metodos de destilacion: el autor indica que hay un preprint en preparacion, por lo que el adaptador es un artefacto util para replicar resultados y comparar semillas (media de 3 semillas: pass@1 26,2 ± 1,9 %, pass@4 41,4 ± 0,7 %).

## Benchmarks y rendimiento

Resultados publicados por el autor en 300 problemas de matematicas y codigo reservados (180 en distribucion, 120 fuera de distribucion):

| Modelo | pass@1 | pass@4 |
|---|---|---|
| Base Qwen2.5-1.5B-Instruct | 17,3 % | 27,7 % |
| Este adaptador (mejor de 3 semillas) | 27,7 % | 40,7 % |
| Este adaptador (media de 3 semillas) | 26,2 ± 1,9 % | 41,4 ± 0,7 % |

El autor senala que el pass@1 fuera de distribucion no fue significativamente mejor que el del modelo base y que las respuestas son mas largas que las del base. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar sobre Qwen2.5-1.5B-Instruct en precision completa se requieren aproximadamente 3-4 GB de VRAM, y menos con cuantizacion del modelo base (estimacion no confirmada en la informacion proporcionada).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el base en fp16; el adaptador anade un consumo marginal (0,1 GB de pesos).
- Cabe en GPU de consumo: si, el modelo base de 1,5B es compatible con GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090.
- Opciones de despliegue: transformers con PEFT (metodo documentado en la model card), vLLM y llama.cpp/TGI si se fusiona el adaptador con el base (no documentado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-Instruct (base) | 1,5B | no disponible | pass@1 17,3 % / pass@4 27,7 % | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-KageBunshin (este adaptador) | 1,5B + LoRA | no disponible | pass@1 27,7 % / pass@4 40,7 % | Apache 2.0 | Hugging Face |
| Otros adaptadores LoRA sobre Qwen2.5-1.5B-Instruct | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El pass@1 fuera de distribucion no fue significativamente mejor que el del modelo base, por lo que la mejora parece limitada al dominio de entrenamiento.
- Las respuestas generadas son mas largas que las del modelo base, lo que puede aumentar coste y latencia en produccion.
- Los resultados publicados corresponden a la mejor de 3 semillas; la media es inferior (pass@1 26,2 %), por lo que el mejor resultado puede estar sesgado por seleccion de semilla.
- No se dispone de informacion sobre sesgos conocidos ni sobre el riesgo de alucinacion especifico del adaptador.
- No se dispone de informacion sobre idiomas soportados; las capacidades multilingues dependen del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales del autor.
- El modelo es un adaptador PEFT: requiere cargar el modelo base Qwen2.5-1.5B-Instruct y aplicar el LoRA; no es un modelo autonomo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el preprint con resultados completos esta en preparacion, por lo que la validacion externa es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/FardoX/Qwen2.5-1.5B-KageBunshin
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Codigo de entrenamiento, verificacion y evaluacion: archivo `code.zip` dentro del repositorio de Hugging Face
- Preprint: en preparacion segun el autor (no disponible)
