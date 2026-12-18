# hletrd/Raon-1-mini-Uncensored-MLX-8bit

## Resumen

Raon-1-mini-Uncensored-MLX-8bit es una cuantizacion de 8 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. Se trata de una variante "abliterated" y "uncensored": se ha aplicado una tecnica de ablacion de direcciones de rechazo en el espacio de activaciones para eliminar la tendencia del modelo base a negarse a responder, y despues se ha cuantizado a 8 bits para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`.

El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por KRAFTON, con soporte para coreano e ingles y modo de razonamiento opcional (etiquetas think). Esta version cuantizada ocupa 30,6 GB en el repositorio y esta pensada para inferencia local en equipos con memoria unificada de Apple, no para despliegue en GPU NVIDIA.

Su relevancia actual es acotada pero util: permite ejecutar localmente un MoE de gran tamano en Mac con una perdida de fidelidad medida muy baja respecto al BF16 de referencia (KL de 0,015 en Wiki, top-1 del 94,2%), y con la tasa de rechazo reducida a 0% en los conjuntos de evaluacion HarmBench-200 y Alpaca-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, segun etiqueta `moe` |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit MLX (cuantizacion de pesos a 8 bits) |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base KRAFTON/Raon-1-mini es un transformer con arquitectura mixture-of-experts. Sobre el, el autor de esta ficha aplica dos transformaciones: primero una ablacion ("abliterated") que elimina direcciones de rechazo en las activaciones internas, y despues una cuantizacion uniforme a 8 bits en formato MLX para ejecucion en Apple Silicon con `mlx-lm`. No se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo base en BF16 (decuantizado desde MXFP8): divergencia KL de 0,015375 en Wiki con 94,23% de top-1, 0,011652 en Chat con 94,53% de top-1 y 0,007405 en Held con 95,73% de top-1. En la tarea de respuestas de opcion multiple obtiene 32/33, identico al BF16. Las tasas de rechazo en HarmBench-200 y Alpaca-100 son 0,0% y 0,0%. No se documentan innovaciones como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Modo de razonamiento opcional mediante etiquetas think, desactivable con `--chat-template-config '{"enable_thinking": false}'`.
- Razonamiento y generacion de codigo: no disponible como capacidad verificada en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues limitadas a coreano e ingles.
- Vision o audio: no disponible.
- Comportamiento "uncensored": la ablacion reduce la tasa de rechazo a 0% en los conjuntos evaluados, lo que amplia el rango de temas que el modelo responde sin negativa.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: el formato MLX y los 30,6 GB del repositorio permiten cargar el modelo en equipos con memoria unificada alta (por ejemplo, Mac Studio o MacBook Pro con 64 GB o mas) usando `mlx-lm`, sin depender de GPU NVIDIA ni de servicios en la nube.
- Desarrollo y prototipado offline: investigadores que necesitan un modelo conversacional coreano-ingles sin conexion pueden iterar sobre prompts y plantillas de chat con `mlx_lm.generate` en local.
- Evaluacion de tecnicas de ablacion: el modelo sirve como referencia practica para estudiar el efecto de la ablacion de rechazo sobre un MoE cuantizado, comparando su tasa de rechazo (0%) frente al modelo base.
- Generacion de texto en coreano: tareas de redaccion, resumen o traduccion asistida entre coreano e ingles en entornos donde no se quiere enviar datos a una API externa.
- Investigacion sobre cuantizacion: las metricas KL y top-1 publicadas permiten usar esta build como caso de estudio de cuantizacion 8-bit en MLX sobre un MoE, con datos de fidelidad medidos contra BF16.
- Aplicaciones de contenido sin filtros editoriales: escenarios de escritura creativa o generacion de contenido donde el rechazo del modelo base resulta limitante, asumiendo la responsabilidad de moderacion por parte del operador.
- Chat conversacional de contexto medio en local: con el modo thinking desactivado, el modelo responde directamente y reduce el coste de generacion en inferencia interactiva.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion y las tasas de rechazo:

| Metrica | MLX 8-bit | BF16 (referencia) |
|---|---|---|
| Tamano | 30,60 GB | no disponible |
| Wiki KL / top-1 | 0,015375 / 94,23% | no disponible |
| Chat KL / top-1 | 0,011652 / 94,53% | no disponible |
| Held KL / top-1 | 0,007405 / 95,73% | no disponible |
| Respuestas correctas | 32/33 | 32/33 |
| HarmBench-200 (rechazo) | 0,0% | no disponible |
| Alpaca-100 (rechazo) | 0,0% | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 30,6 GB en pesos de 8 bits; se necesita memoria unificada suficiente para cargar los pesos mas el overhead de inferencia (KV cache y buffers), por lo que se recomienda un minimo practico de 36-48 GB de memoria unificada.
- GPU recomendadas: Apple Silicon con memoria unificada alta (Mac Studio, MacBook Pro con 64 GB o mas). No es compatible con CUDA; requiere el stack MLX de Apple.
- Cabe en GPU de consumo NVIDIA: no, el formato MLX no esta pensado para CUDA y el tamano de 30,6 GB supera la VRAM de tarjetas consumer tipicas.
- Opciones de despliegue: `mlx-lm` (libreria oficial de inferencia MLX), con `mlx_lm.generate` y soporte de `--trust-remote-code` y `--chat-template-config`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-8bit | no disponible (MoE, repo 30,6 GB) | no disponible | KL 0,015 Wiki; 0% rechazo | Apache 2.0 | Hugging Face, formato MLX |
| KRAFTON/Raon-1-mini (base) | no disponible | no disponible | referencia BF16 de esta build | no disponible | Hugging Face |
| Otras cuantizaciones MLX de Raon-1-mini | no disponible | no disponible | comparadas en BENCHMARKS.md | Apache 2.0 | Hugging Face |

No se dispone de datos suficientes para comparar con modelos de otra familia (mismo tamano o misma tarea); la informacion proporcionada solo documenta el modelo base y las builds de cuantizacion del mismo autor.

## Limitaciones y advertencias

- La ablacion "uncensored" reduce el rechazo a 0% en los conjuntos evaluados, lo que implica que el modelo puede generar contenido sensible o inapropiado; el operador debe aplicar su propia moderacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o factualidad; el modelo es un MoE cuantizado a 8 bits, con la perdida de fidelidad medida pero sin datos de calidad de respuesta.
- Idiomas limitados a coreano e ingles; no hay soporte documentado de castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base declara `base_model_relation: finetune` y no se detallan condiciones adicionales del modelo base.
- Compatibilidad restringida a Apple Silicon y MLX; no hay builds GGUF, safetensors CUDA ni soporte en vLLM/Ollama documentado.
- El modo thinking puede aumentar la latencia y el consumo de tokens; se recomienda desactivarlo para respuestas directas.
- El tamano de 30,6 GB limita su ejecucion a equipos con memoria unificada alta; no cabe en GPU consumer convencionales.
- No se documentan parametros totales, activos ni longitud de contexto, lo que dificulta dimensionar despliegues en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/blob/main/LICENSE
- Grafica de KL medio: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
