# hletrd/Raon-1-mini-Uncensored-MLX-4bit

## Resumen

Raon-1-mini-Uncensored-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo KRAFTON/Raon-1-mini, publicada por el usuario hletrd. Se trata de un modelo de lenguaje de arquitectura MoE (mixture of experts) que ha sido sometido a un proceso de "abliteration" para eliminar los mecanismos de rechazo, de modo que el modelo responde a practicamente cualquier peticion sin negativas. La cuantizacion esta pensada para ejecutarse con `mlx-lm` en hardware Apple Silicon.

El modelo base, Raon-1-mini, lo desarrolla KRAFTON y esta orientado a generacion de texto y conversacion multilingue en coreano e ingles. Esta version cuantizada reduce el peso a aproximadamente 19,9 GB y conserva una fidelidad alta respecto al BF16 de referencia, con una divergencia KL media de 0,022 en chat y una tasa de rechazo del 0 % en HarmBench-200 y Alpaca-100.

Su relevancia actual radica en que permite ejecutar un modelo MoE de gran tamano en equipos con memoria unificada de Apple (por encima de 24 GB) usando el stack nativo de MLX, con soporte de modo thinking configurable y sin las restricciones de contenido del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), transformer; etiquetado como `moe` en la model card |
| Parametros totales | no disponible (el recuento del repo no es verificado y no se debe inferir de el) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (MLX), con cuantizacion MXFP8 de referencia en el modelo base BF16 |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (`mlx-lm`) |

## Arquitectura y entrenamiento

El modelo deriva de KRAFTON/Raon-1-mini mediante un proceso de finetune con abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas al rechazo en el espacio de representaciones del modelo. La arquitectura base es MoE, lo que permite activar solo una fraccion de los expertos por token y reducir el coste computacional frente a un modelo denso de parametros equivalentes.

La cuantizacion a 4 bits se ha realizado con el formato MLX y se ha evaluado frente al BF16 del modelo base (dequantizado desde MXFP8). Los datos de fidelidad publicados muestran una divergencia KL media de 0,058109 en Wiki con un top-1 del 90,24 %, 0,022455 en Chat con top-1 del 92,94 % y 0,022447 en Held con top-1 del 92,08 %. En la prueba de respuestas, la version MLX 4-bit obtiene 32/33, identico al BF16 de referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

Una innovacion destacable es la preservacion de la fidelidad tras la cuantizacion a 4 bits, con perdidas de top-1 inferiores al 10 % en Wiki y alrededor del 7 % en Chat y Held, lo que indica que la abliteration y la cuantizacion no degradan de forma significativa la capacidad generativa del modelo.

## Capacidades

- Generacion de texto y conversacion multi-turno en coreano e ingles.
- Modo thinking configurable: se puede activar o desactivar mediante `--chat-template-config '{"enable_thinking": false}'` para respuestas directas.
- Modelo "uncensored": eliminacion de los mecanismos de rechazo, con tasa de rechazo del 0 % en HarmBench-200 y Alpaca-100.
- Capacidad de razonamiento y generacion de codigo inherente al modelo base Raon-1-mini (no se detallan capacidades especificas en la informacion disponible).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM sin mecanismos de rechazo, util para analizar sesgos, vulnerabilidades y eficacia de tecnicas de abliteration en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o contenido narrativo donde el modelo base podria rechazar temas sensibles, ejecutado localmente en un Mac con memoria unificada.
- Evaluacion comparativa de cuantizaciones: los datos de KL y top-1 publicados permiten usar este modelo como referencia para medir el impacto de la cuantizacion 4-bit MLX frente a BF16 en tareas de chat y wiki.
- Asistente conversacional local en coreano e ingles: despliegue en Apple Silicon mediante `mlx-lm` para conversaciones multi-turno sin dependencia de la nube, con modo thinking desactivable para respuestas rapidas.
- Generacion de codigo y tareas tecnicas: uso del modelo base Raon-1-mini para asistencia en programacion, aprovechando la arquitectura MoE para mantener latencia baja en hardware de consumo.
- Red teaming y pruebas de robustez: generacion de prompts adversarios y evaluacion de respuestas en pipelines de seguridad, aprovechando la ausencia de rechazos para obtener respuestas completas en escenarios de prueba.
- Prototipado de agentes conversacionales: integracion en flujos de experimentacion donde se requiere un modelo que no bloquee peticiones durante el desarrollo.

## Benchmarks y rendimiento

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Answers | HB / Alp |
|---|---:|---|---|---|---|---:|
| MLX 4-bit | 19,90 GB | 0,058109 / 90,24 % | 0,022455 / 92,94 % | 0,022447 / 92,08 % | 32/33 (BF16: 32/33) | 0,0 % / 0,0 % |

Los datos corresponden a la comparacion frente a Raon-1-mini BF16 (dequantizado MXFP8) con HarmBench-200 y Alpaca-100 para la tasa de rechazo, con modo thinking desactivado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 19,9 GB de pesos en 4 bits, mas overhead de contexto y KV cache; se recomienda al menos 24 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon con memoria unificada (M2 Pro/Max/Ultra, M3 Pro/Max/Ultra, M4 Pro/Max). No es compatible con CUDA de forma nativa, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en equipos Apple con 24 GB o mas de memoria unificada; no en GPUs NVIDIA de consumo con menos de 24 GB sin conversion previa.
- Opciones de despliegue: `mlx-lm` (libreria nativa), con `mlx_lm.generate` o `mlx_lm.server`. No se indica soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Dependencias: `mlx==0.32.4`, `mlx-lm==0.32.2`, `transformers==5.20.1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Raon-1-mini-Uncensored-MLX-4bit | no disponible (MoE) | no disponible | KL chat 0,022; top-1 92,94 % | Apache 2.0 | Hugging Face, MLX |
| KRAFTON/Raon-1-mini (base) | no disponible (MoE) | no disponible | Referencia BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones MLX de Raon-1-mini | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros autores o familias de modelos.

## Limitaciones y advertencias

- La abliteration elimina los rechazos, lo que implica que el modelo puede generar contenido danino, ilegal o eticamente problematico; no es apto para despliegues de produccion sin filtros externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad en la informacion disponible.
- Limitacion de idiomas: solo coreano e ingles; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la ausencia de mecanismos de rechazo traslada la responsabilidad legal y etica al desplegador.
- Caveat de cuantizacion: la perdida de top-1 en Wiki es del 9,76 % frente al BF16, por lo que tareas que requieran maxima fidelidad deberian usar el modelo base.
- Dependencia de hardware Apple Silicon: el formato MLX no es portable directamente a CUDA sin conversion.
- El recuento de parametros del repo no es verificado y no debe usarse para inferir tamano de pesos o VRAM.
- No se dispone de informacion sobre soporte de tool calling, agentes o contexto largo, lo que limita su uso en pipelines agenticos complejos.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-mini
- Benchmarks completos: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Grafico de KL media: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/resolve/main/accuracy-mean-kl-dark.png
- Grafico de top-1: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/resolve/main/accuracy-top1-dark.png
- Licencia: https://huggingface.co/hletrd/Raon-1-mini-Uncensored-MLX-4bit/blob/main/LICENSE
