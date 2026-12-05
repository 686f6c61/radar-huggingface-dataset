# hletrd/Raon-1-nano-Uncensored-MLX-8bit

## Resumen

Raon-1-nano Uncensored MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo KRAFTON/Raon-1-nano, un modelo de lenguaje de 3.130.797.136 parámetros (~3,13 mil millones) desarrollado originalmente por KRAFTON. La versión que nos ocupa, publicada por el usuario hletrd, aplica una técnica de "abliteration" (eliminación de la dirección de rechazo de los pesos) y convierte el resultado a 8 bits para su uso con la librería `mlx-lm` en hardware Apple Silicon, eliminando además el bloque MTP (multi-token prediction) del modelo original.

El modelo resuelve el problema de desplegar un LLM de tamano pequeno con contexto muy largo (hasta 256K tokens segun la model card) en equipos de consumo con memoria unificada, concretamente en la familia de chips Apple M5. Al estar "uncensored" o "abliterated", elimina los mecanismos de rechazo aprendidos durante el alineamiento, lo que lo hace adecuado para tareas donde el modelo base rechazaria peticiones por motivos de seguridad.

Es relevante ahora por su combinacion de tres factores poco frecuentes: cuantizacion 8-bit en MLX con perdida de fidelidad medida y documentada (KL y top-1 frente a BF16), ventana de contexto de 256K tokens, y soporte de modo "thinking" activado por defecto. Su licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de KRAFTON/Raon-1-nano); sin bloque MTP en esta conversion |
| Parametros totales | 3.130.797.136 (~3,13 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 3,4 GB |
| Libreria | mlx (mlx-lm) |
| Modelo base | KRAFTON/Raon-1-nano (finetune) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer derivado de KRAFTON/Raon-1-nano, del que no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Esta version concreta es un finetune del modelo base con la direccion de rechazo eliminada de los pesos (abliteration), posteriormente cuantizada a 8 bits para MLX. La conversion prescinde del bloque MTP (multi-token prediction) presente en el modelo original, lo que simplifica el grafo de inferencia a costa de perder la decodificacion especulativa nativa asociada a ese bloque.

La innovacion tecnica destacable de esta ficha es la cuantizacion 8-bit en MLX con evaluacion cuantitativa de fidelidad: la model card reporta divergencia KL y acuerdo top-1 frente a los pesos BF16 originales en WikiText-2, un conjunto de chat y un conjunto held-out, ademas de tasas de rechazo en HarmBench (200 prompts) y Alpaca (100 prompts). El modelo conserva el modo de razonamiento ("thinking") activado por defecto, desactivable mediante configuracion de la plantilla de chat.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento en modo "thinking" activado por defecto; puede desactivarse con `--chat-template-config '{"enable_thinking": false}'`.
- Modo uncensored/abliterated: elimina los rechazos del alineamiento original (tasa de rechazo en HarmBench del 1,0 % frente al 98,5 % del modelo original MLX 8-bit).
- Conversacion multi-turno con contexto de hasta 256K tokens.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible; el pipeline es text-generation.
- Capacidades multilingues limitadas a coreano e ingles segun los metadatos.

## Casos de uso

- Analisis de documentos largos en coreano e ingles: con 256K tokens de contexto, el modelo puede procesar informes, contratos o bases de codigo extensas en una sola pasada sin trocear, lo que reduce la perdida de contexto entre fragmentos.
- Investigacion sobre alineamiento y seguridad: la variante abliterated permite estudiar el comportamiento del modelo sin los rechazos del alineamiento original, comparando respuestas frente al modelo base en conjuntos como HarmBench.
- Prototipado local en Apple Silicon: al ocupar 3,4 GB y ejecutarse con `mlx-lm`, permite iterar en un Mac Studio M5 sin GPU dedicada ni servicios en la nube, con latencia baja por el reducido tamano del modelo.
- Generacion de texto creativo sin filtros: util para escritura de ficcion, guiones o contenido donde el modelo base rechazaria tematicas sensibles, manteniendo el control editorial humano posterior.
- Asistentes conversacionales de dominio acotado: el modelo puede gestionar dialogos multi-turno con historial largo gracias al contexto de 256K, adecuado para soporte tecnico especializado en coreano o ingles.
- Evaluacion de cuantizacion: sirve como caso de estudio reproducible de perdida de fidelidad en 8-bit MLX, con metricas KL y top-1 publicadas frente a BF16, util para decidir si la cuantizacion es aceptable en un pipeline concreto.
- Traduccion y resumen coreano-ingles: el soporte bilingue explicito lo hace util para tareas de traduccion o sintesis de documentacion entre ambos idiomas.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de fidelidad de la cuantizacion y las tasas de rechazo de la model card:

| Modelo | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Chequeo 7 preguntas | HarmBench rechazados | Alpaca rechazados |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Uncensored MLX 8-bit | 3,36 GB | 0,006216 | 94,83 % | 0,016426 | 93,84 % | 0,007997 | 95,27 % | 6/7 (BF16: 6/7) | 1,0 % | 0,0 % |
| Original MLX 8-bit | 3,36 GB | 0,001343 | 97,14 % | 0,001630 | 97,75 % | 0,001125 | 97,43 % | 6/7 (BF16: 6/7) | 98,5 % | 0,0 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 3,4 GB en disco; en inferencia con MLX 8-bit se requiere aproximadamente esa cifra mas el overhead de contexto (crece con la longitud de la ventana, hasta 256K tokens).
- Hardware objetivo segun la model card: Apple Silicon de la familia M5, concretamente Mac Studio M5 Max (32 o 40 nucleos de GPU, 36-128 GB de memoria unificada) y Mac Studio M5 Ultra (96-512 GB, hasta 80 nucleos de GPU).
- Cabe en GPU de consumo: no aplica directamente, ya que el formato MLX esta disenado para memoria unificada de Apple Silicon; para GPU NVIDIA/AMD seria necesario reconvertir a otro formato (GGUF, safetensors estandar), no disponible en este repositorio.
- Opciones de despliegue: `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.20.2`. vLLM, llama.cpp, Ollama y TGI no estan soportados de forma nativa para este formato.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Raon-1-nano Uncensored MLX 8-bit (este) | ~3,13 B | 256K | MLX 8-bit | Apache 2.0 | Abliterated, solo Apple Silicon |
| KRAFTON/Raon-1-nano (base) | ~3,13 B | no disponible | safetensors (BF16) | Apache 2.0 | Modelo original con alineamiento intacto |
| Original MLX 8-bit (mismo autor) | ~3,13 B | 256K | MLX 8-bit | Apache 2.0 | Misma cuantizacion sin abliteration; 98,5 % de rechazo en HarmBench |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros desarrolladores (por ejemplo, de la familia Llama, Qwen o Gemma de tamano similar) en cuanto a rendimiento en benchmarks estandar.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de la direccion de rechazo implica que puede generar contenido danino, ilegal o eticamente problematico sin filtros; no es adecuado para aplicaciones de cara al publico sin moderacion externa.
- Perdida de fidelidad por cuantizacion: el KL en chat (0,016426) es un orden de magnitud superior al del MLX 8-bit original (0,001630) y el top-1 baja del 97,75 % al 93,84 %, lo que indica degradacion medible en conversacion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; al ser un modelo de ~3 B, la tasa de alucinacion es previsiblemente alta en tareas de conocimiento factual.
- Idiomas limitados: solo coreano e ingles declarados; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Contexto de 256K: la model card lo declara, pero no se aportan metricas de rendimiento en ventanas largas (por ejemplo, agujas en un pajar); el rendimiento puede degradarse en los extremos.
- Dependencia de hardware: el formato MLX limita el despliegue a Apple Silicon; no es portable a GPU NVIDIA sin reconversion.
- Sin bloque MTP: se pierde la decodificacion multi-token del modelo original, lo que puede reducir el throughput respecto a la version completa.
- Licencia Apache 2.0: permite uso comercial, pero el aviso de KRAFTON y las licencias de terceros deben conservarse segun el fichero NOTICE.
- Fecha de creacion futura (2026-11-26): conviene verificar la vigencia y el mantenimiento del repositorio antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/KRAFTON/Raon-1-nano
- Repositorio MLX: https://github.com/ml-explore/mlx
- Imagen de metricas KL: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Imagen de metricas top-1: https://huggingface.co/hletrd/Raon-1-nano-Uncensored-MLX-8bit/resolve/main/accuracy-top1-dark.png
