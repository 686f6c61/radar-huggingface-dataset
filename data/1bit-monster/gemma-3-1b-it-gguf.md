# 1bit-MONSTER/gemma-3-1b-it-GGUF

## Resumen

`1bit-MONSTER/gemma-3-1b-it-GGUF` es un repositorio de redistribucion del archivo GGUF cuantizado en Q4_K_M del modelo `google/gemma-3-1b-it`, publicado por el usuario 1bit-MONSTER. No se trata de un modelo entrenado por este autor: los bytes son los mismos que produce el proyecto `ggml-org/gemma-3-1b-it-GGUF` en la revision `f9c28bcd85737ffc5aef028638d3341d49869c27`, rehospedados sin conversion ni recuantizacion. El valor anadido del repo es la medicion de rendimiento del archivo sobre hardware AMD Strix Halo (Ryzen AI Max+ 395 con Radeon 8060S) usando su motor propio, el 1bit engine.

El modelo subyacente es Gemma 3 1B instruct, un transformer decoder-only de Google con 999.885.952 parametros reales (segun safetensors del modelo base), pensado para generacion de texto conversacional en entornos con recursos limitados. Este repo concreto esta orientado a inferencia en CPU/GPU integrada mediante llama.cpp y al ecosistema del motor 1bit.

Es relevante ahora por dos motivos: primero, porque documenta de forma transparente una advertencia de calidad —el propio autor senala que el Q4_K_M queda por debajo de su umbral de calidad (87,5 % de coincidencia top-1 y KLD medio de 0,0676 frente al BF16)—, algo poco habitual en mirrors de GGUF; segundo, porque ofrece cifras de throughput medibles (6.646 tok/s en prefill y 139 tok/s en generacion) sobre una APU consumer, utiles para quien planifique despliegues en hardware sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3), inferido del modelo base; no detallado en la model card del repo |
| Parametros totales | 999.885.952 (modelo base, safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q4_K_M (unico archivo incluido); se recomienda Q8_0 o superior para calidad |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Gemma Terms of Use (Google) |
| Formato de pesos | GGUF (`gemma-3-1b-it-Q4_K_M.gguf`) |
| Tamano del repo | 0,8 GB |
| Modelo base | google/gemma-3-1b-it |
| Fuente de cuantizacion | ggml-org/gemma-3-1b-it-GGUF (revision f9c28bcd85737ffc5aef028638d3341d49869c27) |
| Descargas / likes | 510 / 0 |
| Fecha de creacion / actualizacion | 2026-09-26 / 2026-12-02 |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al modelo base `google/gemma-3-1b-it`; este repositorio no aporta entrenamiento, fine-tuning ni modificacion de pesos. Se limita a redistribuir el GGUF Q4_K_M generado por el proyecto `ggml-org`, por lo que cualquier detalle sobre composicion del dataset, numero de tokens de entrenamiento, fases de RLHF/DPO o innovaciones de atencion debe consultarse en la model card oficial de Google, no incluida en la informacion disponible.

La unica contribucion tecnica propia del repo es la medicion del archivo con el 1bit engine y su backend llama.cpp (build `5776842df`, flags `--device HRX0 -ngl 99`), ejecutando `llama-bench -p 512 -n 128 -r 3`. El autor documenta tambien una medicion anterior con un backend Vulkan ya retirado, lo que permite observar la evolucion del rendimiento del motor (de 5.791 a 6.646 tok/s en prefill, y de 83,3 a 139 tok/s en generacion).

## Capacidades

- Generacion de texto conversacional en formato instruct, heredada de `gemma-3-1b-it`.
- Razonamiento basico y respuesta a preguntas de dominio general, limitado por el tamano de 1B parametros.
- Capacidades multilingues: no detalladas en la informacion proporcionada; deben consultarse en la model card de Google.
- Tool calling / function calling: no documentado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; el tamano del modelo lo hace poco adecuado para tareas agenticas complejas.
- Capacidades multimodales (vision, audio): no disponibles en esta variante.
- Modo thinking explicito: no documentado en la informacion proporcionada.

## Casos de uso

- Prototipado rapido en local: sirve para validar pipelines de inferencia con llama.cpp o con el 1bit engine antes de escalar a modelos mayores, dado su tamano de 0,8 GB y su bajo coste de carga.
- Despliegue en APUs y equipos sin GPU dedicada: las cifras medidas en Strix Halo (139 tok/s de generacion) permiten interacciones conversacionales en tiempo real sobre hardware integrado.
- Clasificacion y extraccion de informacion simple: tareas de etiquetado, resumen corto o reformulacion de texto donde la precision fina no es critica y prima la latencia baja.
- Asistente embebido en aplicaciones de escritorio: el archivo Q4_K_M cabe en memoria compartida de un portatil y puede servirse con `1bit serve -m gemma-3-1b-it-Q4_K_M.gguf --device hrx`.
- Benchmarking de motores de inferencia: el repo incluye comandos reproducibles (`llama-bench -p 512 -n 128 -r 3`) utiles para comparar backends (llama.cpp, Vulkan, HRX) sobre el mismo archivo.
- Filtrado previo o enrutado de consultas: usar el modelo como primera capa para decidir si una peticion requiere un modelo mayor, aprovechando su bajo coste por token.
- Educacion y experimentacion: por su licencia Gemma y su tamano reducido, es adecuado para cursos y talleres donde se ensena cuantizacion GGUF y despliegue local.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks de calidad estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Si documenta una evaluacion de fidelidad de la cuantizacion y metricas de throughput:

| Metrica | Valor | Condiciones |
|---|---|---|
| Coincidencia top-1 vs BF16 | 87,5 % | 16 x 512 wikitext-2, CPU, 2026-11-29 |
| KLD medio vs BF16 | 0,0676 | Misma evaluacion |
| Umbral de calidad del autor | 95 % | No alcanzado por este archivo |
| Prefill pp512 | 6.646 ± 58 tok/s | AMD Ryzen AI Max+ 395 (Radeon 8060S), llama.cpp build 5776842df, `--device HRX0 -ngl 99` |
| Generacion tg128 | 139 ± 4,0 tok/s | Mismas condiciones |
| Prefill pp512 (Vulkan, retirado) | 5.791 tok/s | Medicion 2026-09, backend Vulkan |
| Generacion tg128 (Vulkan, retirado) | 83,3 tok/s | Medicion 2026-09, backend Vulkan |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo Q4_K_M ocupa aproximadamente 0,8 GB, por lo que la inferencia cabe holgadamente en memoria unificada de APUs o en GPUs con 2 GB o mas.
- GPU recomendadas: el autor mide sobre AMD Ryzen AI Max+ 395 con Radeon 8060S (memoria unificada). Cualquier GPU consumer moderna (RTX 3060 en adelante) puede ejecutarlo sin problema; tambien funciona en CPU pura.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer de los ultimos anos, e incluso en sistemas con memoria compartida.
- Opciones de despliegue: llama.cpp (ruta usada por el autor), 1bit engine (`1bit serve`), y en general cualquier runtime compatible con GGUF (Ollama, LM Studio, etc., aunque no se citan explicitamente en la model card).
- Latencia y throughput: 6.646 tok/s en prefill y 139 tok/s en generacion sobre Strix Halo con el 1bit engine; 5.791 y 83,3 tok/s respectivamente con el backend Vulkan retirado. Las cifras se tomaron con una ventana en una maquina compartida, por lo que pueden variar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad de cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| 1bit-MONSTER/gemma-3-1b-it-GGUF (Q4_K_M) | 999.885.952 | no disponible | 87,5 % top-1 vs BF16 (bajo umbral propio del 95 %) | Gemma Terms of Use | Hugging Face, 510 descargas |
| google/gemma-3-1b-it (BF16) | 999.885.952 | no disponible | Referencia de calidad | Gemma Terms of Use | Hugging Face, modelo oficial |
| ggml-org/gemma-3-1b-it-GGUF | 999.885.952 | no disponible | Fuente original; misma cuantizacion Q4_K_M | Gemma Terms of Use | Hugging Face, proyecto oficial de llama.cpp |
| Q8_0 del mismo modelo (recomendado por el autor) | 999.885.952 | no disponible | Superior al Q4_K_M segun el propio autor | Gemma Terms of Use | Disponible en ecosistema GGUF |

La comparativa relevante no es frente a otros modelos de 1B, sino frente al mismo modelo en otras cuantizaciones y al archivo original de `ggml-org`: el repo de 1bit-MONSTER anade mediciones de rendimiento pero no mejora la calidad del archivo, y de hecho advierte que este Q4_K_M no alcanza su estandar de calidad.

## Limitaciones y advertencias

- Calidad de cuantizacion por debajo del umbral declarado por el propio autor: 87,5 % de coincidencia top-1 y KLD de 0,0676 frente al BF16, lejos del 95 % que el autor exige para una cuantizacion publicitada. Para uso en produccion se recomienda Q8_0 o superior.
- No es un modelo entrenado ni ajustado por 1bit-MONSTER: es un mirror; cualquier limitacion del modelo base (sesgos, alucinaciones, conocimiento desactualizado) se hereda sin cambios.
- Riesgo de alucinacion elevado por el tamano de 1B parametros: no es adecuado para tareas que requieran alta fidelidad factual sin verificacion externa.
- Idiomas soportados y longitud de contexto no documentados en la informacion proporcionada; deben consultarse en la model card oficial de Google.
- Licencia Gemma Terms of Use: impone restricciones de uso comercial y obligaciones de atribucion; revisar los terminos antes de integrar en productos.
- Cifras de rendimiento medidas en una unica maquina compartida y con una sola ventana; no deben tomarse como garantia de throughput en otros sistemas.
- La model card cita un backend Vulkan ya eliminado del motor; la ruta soportada actual es HRX con llama.cpp.
- Sin senales de comunidad: 0 likes y 510 descargas, por lo que no hay validacion externa de los datos publicados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/1bit-MONSTER/gemma-3-1b-it-GGUF
- Modelo base oficial: https://huggingface.co/google/gemma-3-1b-it
- Fuente de la cuantizacion: https://huggingface.co/ggml-org/gemma-3-1b-it-GGUF
- Revision exacta rehospedada: `f9c28bcd85737ffc5aef028638d3341d49869c27`
- Motor 1bit engine: https://github.com/1bit-MONSTER/engine
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Familias del autor: https://huggingface.co/1bit-MONSTER#families
- Punto de entrada del autor: https://huggingface.co/1bit-MONSTER#start-here
