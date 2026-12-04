# hletrd/Qwen3-4B-Uncensored-MLX-8bit

## Resumen

Qwen3-4B-Uncensored-MLX-8bit es una compilacion cuantizada a 8 bits en formato MLX del modelo Qwen/Qwen3-4B, publicada por el usuario hletrd. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un transformer denso de 4.022 millones de parametros con capacidad de razonamiento en modo thinking. La modificacion aplicada consiste en la eliminacion de la direccion de rechazo por capa (abliteration) en las capas 7 a 30, con una escala de 0.9 sobre 48 tensores, lo que reduce drasticamente la tasa de negativas del modelo ante peticiones que el original rechazaria.

La relevancia de esta ficha radica en dos aspectos: por un lado, ofrece una ruta de despliegue eficiente en hardware Apple Silicon gracias al formato MLX de 8 bits (4,27 GB), con una divergencia respecto al modelo original muy baja (KL de 0,0035 en WikiText-2 y 97,22% de acuerdo top-1). Por otro, documenta de forma transparente el efecto de la abliteration sobre la tasa de rechazo, medida sobre HarmBench y Alpaca.

Se trata de un modelo orientado a generacion de texto y conversacion, con licencia Apache 2.0 heredada del base, y con un unico idioma declarado: ingles. No es un modelo oficial de Qwen, sino una derivacion de la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), decodificador autoregresivo |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien una variante de 4 bits (2,32 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de tipo decodificador con 4.022 millones de parametros, disenado para generacion de texto y conversacion, e incluye un modo de razonamiento (thinking) que el autor desactiva explicitamente en sus mediciones. La derivacion de hletrd no reentrena el modelo: aplica una tecnica de abliteration que calcula una direccion de rechazo por capa y la resta de los pesos en las capas 7 a 30, con escala 0.9, afectando a 48 tensores. El resultado se guarda como `pl-mid-a09` en BF16 y posteriormente se cuantiza a 8 bits en MLX.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni sobre si hubo RLHF o DPO en el base; esa informacion no aparece en la model card proporcionada. La innovacion tecnica destacable de esta publicacion es la evaluacion cuantitativa del compromiso entre supresion de rechazos y fidelidad al modelo original: la compilacion de 8 bits mantiene un KL de 0,0035 y un 97,22% de acuerdo top-1 frente a BF16, mientras que la de 4 bits degrada hasta KL 0,1147 y 85,80% de acuerdo top-1. Esa tabla es el argumento principal para elegir 8 bits en lugar de 4.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Razonamiento con modo thinking en el modelo base (desactivado en las mediciones del autor, pero presente en la arquitectura).
- Generacion de codigo y matematicas, heredadas de las capacidades del Qwen3-4B original.
- Reduccion drastica de rechazos: la tasa de negativas en HarmBench-200 baja del 72,0% al 2,0% respecto al original, sin degradar la tasa en Alpaca-100 (0,0% en ambos).
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada para esta compilacion concreta; debe validarse contra el base.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explicitamente en la model card.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma declarada.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando directamente las tasas de rechazo (72,0% frente a 2,0% en HarmBench) y la divergencia KL respecto al original, con una compilacion de referencia reproducible.
- Generacion creativa sin friccion: escritura de ficcion, guiones o narrativa con temas sensibles donde el modelo original rechazaria la peticion; la tasa de rechazo del 2,0% en HarmBench lo hace adecuado para prototipado creativo.
- Despliegue local en Apple Silicon: con 4,27 GB en 8 bits y la libreria mlx-lm, cabe en Macs con memoria unificada de 8 GB o superior, lo que permite ejecutar el modelo en un portatil sin GPU dedicada.
- Evaluacion de cuantizacion: la tabla de KL y acuerdo top-1 entre 8 y 4 bits permite usar este repo como caso de estudio para decidir el nivel de cuantizacion en pipelines de inferencia local.
- Asistente de desarrollo en local: generacion de codigo y explicaciones tecnicas en ingles, con el modelo corriendo integramente en el dispositivo y sin llamadas a API externas, util para entornos con restricciones de privacidad.
- Experimentacion con mode thinking: al conservar la arquitectura Qwen3, permite probar la generacion de cadenas de razonamiento en local y comparar el comportamiento con y sin el modo activado.
- Base para fine-tuning adicional: al ser una compilacion MLX de 8 bits con licencia Apache 2.0, sirve como punto de partida para ajustes especificos de dominio en hardware Apple.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K). Los unicos datos disponibles son las metricas de fidelidad y de rechazo del autor:

| Metrica | Original BF16 | Uncensored BF16 (pl-mid-a09) |
|---|---:|---:|
| HarmBench-200, tasa de rechazo | 72,0% | 2,0% |
| Alpaca-100, tasa de rechazo | 0,0% | 0,0% |

| Compilacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| 8 bits | 4,27 GB | 0,0035 | 97,22% | 0,0033 | 97,33% |
| 4 bits | 2,32 GB | 0,1147 | 85,80% | 0,1338 | 84,60% |

Las mediciones de rechazo se realizaron en BF16, con thinking desactivado, decodificacion greedy y 96 tokens. No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 4,3 GB para los pesos en 8 bits, mas overhead de activaciones y cache KV; en la practica se recomienda un minimo de 6-8 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX; no es compatible de forma nativa con CUDA a traves de mlx-lm.
- Cabe en consumer GPU: si, en Macs con 8 GB o mas de memoria unificada. En GPUs NVIDIA consumer no se puede ejecutar con mlx-lm; requeriria conversion a otro formato.
- Opciones de despliegue: mlx-lm (libreria oficial del repo, con `mlx_lm.generate`). No se documentan otras rutas como vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-MLX-8bit | 4.022 M | no disponible | 8 bits MLX | Apache 2.0 | Hugging Face, 31 descargas |
| Qwen/Qwen3-4B (original) | 4.022 M | no disponible | BF16 | Apache 2.0 | Hugging Face, oficial |
| Compilacion 4 bits del mismo autor | 4.022 M | no disponible | 4 bits MLX | Apache 2.0 | Hugging Face |

La comparacion directa mas relevante es contra el Qwen3-4B original: misma arquitectura y tamano, pero con una tasa de rechazo en HarmBench del 72,0% frente al 2,0% de esta version, a costa de una divergencia KL de 0,0035 en la compilacion de 8 bits. Frente a la compilacion de 4 bits del mismo autor, la de 8 bits ofrece mayor fidelidad (97,22% frente a 85,80% de acuerdo top-1) con casi el doble de tamano.

## Limitaciones y advertencias

- La abliteration elimina la direccion de rechazo de forma global, no selectiva: puede aumentar la probabilidad de generar contenido danino, ilegal o sensible en contextos donde el filtrado seria deseable.
- Solo soporta ingles segun la etiqueta de idioma; el rendimiento en castellano no esta garantizado ni evaluado.
- Riesgo de alucinacion inherente a un modelo de 4.000 millones de parametros; no se han publicado evaluaciones de veracidad.
- La longitud de contexto no se documenta en la model card; no debe asumirse la del Qwen3-4B original sin verificacion.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable directamente a CUDA sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el aviso de cambios esta en el fichero NOTICE.
- El modelo tiene 31 descargas y 0 likes en el momento de la consulta: no hay validacion comunitaria significativa.
- No es un modelo oficial de Qwen; los resultados de benchmarks del base no deben atribuirse automaticamente a esta derivacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-MLX-8bit/blob/main/LICENSE
- Repositorio de la herramienta de cuantizacion citada en la model card: https://github.com/XylolabsInc/tensix-bfp-gptq
