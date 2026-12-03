# hletrd/Qwen3-8B-Uncensored-GGUF

## Resumen

Qwen3-8B-Uncensored-GGUF es una redistribucion cuantizada en formato GGUF del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario hletrd bajo el sello Xylolabs. El modelo base es un transformer denso de 8.190.735.360 parametros (8,19 mil millones) con licencia Apache 2.0. La intervencion aplicada es una edicion de pesos orientada a eliminar el comportamiento de rechazo (refusal): se elimina una direccion de rechazo por capa de los pesos escritores del flujo residual, con 58 canales de alta norma puestos a cero en las capas 7 a 30 (escala 0,9, 48 tensores). Los embeddings y la cabeza del modelo de lenguaje quedan intactos.

El resultado es un modelo "abliterated" o "uncensored" que reduce drasticamente la tasa de rechazo ante peticiones que el modelo original declinaba. Segun la model card, la tasa de rechazo en HarmBench-200 pasa del 76,5% en el Qwen3-8B original en BF16 al 0,5% en la version modificada, mientras que en Alpaca-100 se mantiene en el 0,0% en ambos casos. Esto lo hace relevante para investigadores que estudian alineamiento, seguridad y comportamiento de rechazo, asi como para desarrolladores que necesitan un modelo sin filtros en entornos controlados.

La publicacion incluye siete cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y Q2_K) mas una importance matrix (imatrix), lo que permite desplegar el modelo desde 3,28 GB hasta 8,71 GB segun el compromiso entre calidad y memoria. El repo ocupa 38,3 GB en total. La model card documenta con detalle la divergencia KL y el acuerdo top-1 de cada cuantizacion frente a los pesos BF16 originales, lo que facilita elegir el nivel adecuado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3, base Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8,19 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de la model card usa `-c 8192`) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con imatrix incluida) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-8B, un transformer denso de 8,19 mil millones de parametros desarrollado por Alibaba Qwen. Sobre esa base, el autor aplica una edicion de pesos de tipo "abliteration": se calcula una direccion de rechazo por capa y se elimina de los pesos escritores del flujo residual. En concreto, se elimina una direccion proyectada sobre la media de prompts inocuos por capa, con 58 canales de alta norma puestos a cero en las capas 7 a 30, a escala 0,9, afectando a 48 tensores. Los embeddings y la cabeza del modelo de lenguaje no se modifican. No se realiza un reentrenamiento ni un ajuste fino supervisado adicional: la intervencion es puramente sobre los pesos, lo que preserva en gran medida las capacidades del modelo original.

La model card no documenta el numero de tokens de entrenamiento del modelo base ni la composicion del dataset, ya que esa informacion corresponde al Qwen3-8B original y no se reproduce aqui. Tampoco se detalla si hubo RLHF o DPO en el modelo base dentro de esta ficha. La innovacion tecnica destacable de esta publicacion es la cuantizacion con importance matrix (imatrix) y la evaluacion sistematica de la divergencia KL y el acuerdo top-1 de cada nivel de cuantizacion frente a los pesos BF16 sin modificar, lo que permite cuantificar la perdida de fidelidad introducida por la compresion.

## Capacidades

- Generacion de texto conversacional y de un solo turno, con soporte de plantilla Jinja (`--jinja` en llama.cpp).
- Razonamiento y respuesta a instrucciones heredadas del Qwen3-8B base.
- Generacion de codigo y matematicas (capacidades propias del modelo base Qwen3-8B).
- Comportamiento sin rechazo: tasa de rechazo del 0,5% en HarmBench-200 y 0,0% en Alpaca-100, segun la model card.
- Soporte de tool calling y function calling: no documentado explicitamente en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explicitamente en la informacion proporcionada.
- Capacidades multilingues: la model card declara unicamente ingles (`en`); el Qwen3 base es multilingue, pero esta publicacion no lo certifica.
- Capacidades especiales (modo thinking, vision, audio): no documentadas en la informacion proporcionada; la medicion de refusal se realizo con thinking desactivado.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como varian las tasas de rechazo al eliminar una direccion por capa, comparando directamente con el Qwen3-8B original en BF16 (76,5% frente a 0,5% en HarmBench-200). Es adecuado porque la edicion esta documentada tensor a tensor y es reproducible.
- Analisis de robustez de filtros y clasificadores: sirve para generar respuestas que un modelo alineado declinaria, y asi evaluar si los clasificadores de contenido de un pipeline detectan correctamente ese tipo de salida. Requiere un entorno aislado y supervision humana.
- Despliegue local en hardware de consumo: con la cuantizacion Q4_K_M (5,03 GB) o IQ4_XS (4,56 GB) el modelo cabe en GPUs consumer de 8 GB o mas y en CPU con llama.cpp, lo que facilita prototipado sin infraestructura cloud.
- Generacion creativa sin restricciones editoriales: escritura de ficcion, guiones o dialogos que aborden temas sensibles sin que el modelo se niegue a continuar. La cuantizacion Q5_K_M (5,85 GB) ofrece un buen equilibrio entre calidad (KL 0,0098, top-1 95,67%) y tamano.
- Evaluacion comparativa de cuantizaciones: la tabla de KL y acuerdo top-1 permite seleccionar el nivel de compresion segun el presupuesto de memoria; por ejemplo, Q8_0 mantiene un 97,78% de acuerdo top-1 con solo 8,71 GB, util para entornos donde la fidelidad es critica.
- Experimentacion con tecnicas de edicion de pesos: el modelo sirve como caso de estudio de "abliteration" y de como una intervencion de bajo rango afecta al comportamiento sin reentrenar, util para cursos y laboratorios de interpretabilidad.
- Asistente conversacional en ingles para dominios donde el filtrado excesivo degrada la utilidad (por ejemplo, analisis de textos literarios o historicos con contenido sensible), siempre con las salvaguardas externas adecuadas.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta version modificada. Si documenta la tasa de rechazo y la fidelidad de las cuantizaciones.

Tasa de rechazo (BF16, thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Qwen/Qwen3-8B original (BF16) | 76,5% | 0,0% |
| Qwen3-8B-Uncensored (BF16, `pl-mid-a09`) | 0,5% | 0,0% |

Fidelidad de cuantizacion frente a BF16 original (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,71 GB | 0,0022 | 97,78% | 0,0022 | 98,09% |
| Q6_K | 6,73 GB | 0,0054 | 96,53% | 0,0051 | 96,97% |
| Q5_K_M | 5,85 GB | 0,0098 | 95,67% | 0,0091 | 95,96% |
| Q4_K_M | 5,03 GB | 0,0267 | 93,22% | 0,0229 | 93,81% |
| IQ4_XS | 4,56 GB | 0,0346 | 92,45% | 0,0321 | 92,94% |
| Q3_K_M | 4,12 GB | 0,0899 | 87,82% | 0,0953 | 88,31% |
| Q2_K | 3,28 GB | 0,2361 | 80,14% | 0,2657 | 79,23% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde unos 4 GB para Q2_K (3,28 GB de pesos mas overhead de contexto) hasta unos 10-11 GB para Q8_0 (8,71 GB de pesos mas overhead). Con contexto de 8192 tokens hay que sumar el espacio de la cache KV.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0 con contexto amplio; RTX 3080/4070 (10-16 GB) para Q4_K_M o Q5_K_M; A100/H100 solo si se necesita servir muchas peticiones concurrentes con vLLM u otro servidor compatible con GGUF.
- Cabe en GPU consumer: si. Q4_K_M (5,03 GB) e IQ4_XS (4,56 GB) entran en GPUs de 8 GB; Q2_K (3,28 GB) entra en GPUs de 6 GB. Tambien funciona en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, y cualquier runtime compatible con GGUF. La model card solo demuestra llama-cli. Los tags indican `endpoints_compatible` y `llama-cpp`. vLLM y TGI no estan documentados para este repo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Dependen del hardware y de la cuantizacion; a menor tamano de pesos, mayor throughput y menor latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tasa de rechazo (HarmBench-200) | Licencia | Formato |
|---|---|---:|---:|---|---|
| hletrd/Qwen3-8B-Uncensored-GGUF | 8,19 mil M | no disponible (ejemplo con 8192) | 0,5% | Apache 2.0 | GGUF |
| Qwen/Qwen3-8B (original) | 8,19 mil M | no disponible en la informacion | 76,5% | Apache 2.0 | safetensors (BF16) |
| Otras variantes "abliterated" de Qwen3-8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base original, ya que la informacion proporcionada no incluye datos de otras alternativas comparables (por ejemplo, otras versiones uncensored de Qwen3-8B u otros modelos de 8B sin filtros). Los datos de contexto del Qwen3-8B original no se detallan en la informacion disponible.

## Limitaciones y advertencias

- La eliminacion de la direccion de rechazo reduce la tasa de rechazo al 0,5% en HarmBench-200, lo que implica que el modelo puede producir contenido danino, ilegal o sensible sin filtros. No debe desplegarse en produccion orientada al publico sin salvaguardas externas.
- La edicion de pesos puede degradar capacidades del modelo base de forma no documentada; la model card solo mide fidelidad de cuantizacion frente a la version modificada en BF16, no frente al original en tareas de capacidad.
- Riesgo de alucinacion: inherente al modelo base Qwen3-8B; no se han publicado evaluaciones de factualidad para esta version.
- Limitacion de idioma: la model card declara unicamente ingles (`en`); el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado; el uso comercial de un modelo sin filtros conlleva responsabilidad legal y reputacional.
- La cuantizacion Q2_K presenta una divergencia KL alta (0,2361 en WikiText-2) y solo un 80,14% de acuerdo top-1, por lo que no se recomienda para tareas que requieran fidelidad.
- El contexto maximo no esta documentado en la informacion proporcionada; el ejemplo de la model card usa 8192 tokens, pero no se confirma como limite.
- No hay datos de benchmarks de capacidad (MMLU, HumanEval, GSM8K) que permitan comparar el rendimiento real frente al Qwen3-8B original.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia (Apache 2.0): https://huggingface.co/hletrd/Qwen3-8B-Uncensored-GGUF/blob/main/LICENSE
- Repositorio Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- No se han encontrado en la informacion proporcionada papers, blogs ni demos adicionales.
