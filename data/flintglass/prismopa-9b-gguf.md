# flintglass/PrismOPA-9B-GGUF

## Resumen

PrismOPA-9B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismOPA-9B, un ajuste fino de Qwen/Qwen3.5-9B especializado en generacion de politicas Rego v1 para Open Policy Agent (OPA) v1.0.1. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0, con 8.953.803.264 parametros en el checkpoint base y un repositorio de 5,7 GB.

El problema que aborda es concreto: los modelos generalistas, incluso frontera, generan politicas Rego que no pasan la validacion estricta de OPA ni se ejecutan correctamente contra payloads JSON reales. PrismOPA-9B afirma elevar el Pass@1 de ejecucion en 12 casos de 2,60% a 84,00% respecto al Qwen3.5-9B base, y la validacion con opa check --strict de 4,20% a 97,60%.

Es relevante ahora porque demuestra que un modelo de 9B especializado con verificacion de ejecucion puede superar a modelos frontera de 27B a 120B en una tarea de dominio estrecho, con menos tokens de salida (217,2 de media frente a 393,9 del base). La ficha se centra en la variante GGUF, pensada para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-9B); detalles internos no disponibles |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta sobre el dataset flintglass/PrismOPA-Hard-Corpus, un corpus propio con licencia Apache-2.0. La model card indica que todos los profesores utilizados en la generacion del corpus son Apache-2.0, que el conjunto de test (hard_test) cubre dominios de seguridad empresarial no vistos durante el entrenamiento y que el checkpoint se selecciono unicamente con el split de validacion. El ajuste se orienta a la generacion de politicas Rego v1 conformes a OPA v1.0.1, con verificacion en ejecucion real mediante opa check --strict y opa eval.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon RLHF, DPO u otras tecnicas de alineacion. Tampoco se especifica si hay innovaciones de inferencia como decodificacion especulativa. La variante publicada es un GGUF Q4_K_M fusionado y autocontenido, generado a partir del modelo PrismOPA-9B.

## Capacidades

- Generacion de codigo Rego v1 para Open Policy Agent (OPA) v1.0.1, con sintaxis estricta.
- Produccion de politicas verificables en ejecucion contra payloads JSON reales (12 casos: 4 visibles y 8 casos limite ocultos).
- Cumplimiento de opa check --strict, con una tasa reportada del 97,60%.
- Reduccion de verbosidad: 217,2 tokens de salida de media frente a 393,9 del modelo base.
- Capacidad conversacional (tag conversational) y uso en ingles.
- Compatibilidad con endpoints y despliegue via llama.cpp y Ollama.
- No se documentan capacidades de razonamiento general, matematicas, vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso

- Generacion de politicas de control de acceso en Kubernetes: el modelo produce reglas Rego v1 para admission controllers; su alta tasa de opa check --strict (97,60%) reduce el ciclo de revision manual antes de aplicar las politicas en el cluster.
- Validacion de politicas de seguridad empresarial: dado un requisito (por ejemplo, prohibir contenedores privilegiados o exigir etiquetas de red), el modelo genera la regla y se ejecuta con opa eval contra payloads de prueba; el 85,20% en casos limite ocultos indica robustez ante entradas adversariales.
- Integracion en pipelines de CI/CD: con el GGUF Q4_K_M y Ollama (ollama run hf.co/flintglass/PrismOPA-9B-GGUF:Q4_K_M), el modelo puede invocarse como paso de generacion y validacion de politicas antes de desplegar bundles OPA.
- Asistencia a desarrolladores de plataforma: autocompletar y corregir reglas Rego en editores o asistentes internos, aprovechando la reduccion del 44,9% en tokens de salida frente al base.
- Auditoria y remediacion de politicas existentes: reescribir reglas heredadas a Rego v1 y comprobar que pasan opa check --strict antes de migrar bundles de versiones anteriores.
- Generacion de casos de prueba para politicas: el modelo puede producir payloads JSON y reglas asociadas para validar el comportamiento de un bundle OPA en entornos de staging.
- Despliegue en entornos con recursos limitados: al ser un GGUF Q4_K_M de aproximadamente 5,7 GB, es viable en estaciones de trabajo o servidores sin GPU dedicada para tareas de generacion de politicas de baja concurrencia.

## Benchmarks y rendimiento

Resultados del benchmark held-out oficial de CNCF OPA v1.0.1 (hard_test, n = 500 politicas / 6.000 evaluaciones JSON en vivo), a temperature=0.0, 1-shot y sin feedback:

| Modelo | All-12 Pass@1 | Strict Rego v1 | Visible 4/4 | Hidden 8/8 | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismOPA-9B (9B) | 84,00% | 97,60% | 94,80% | 85,20% | 217,2 |
| Base Qwen/Qwen3.5-9B | 2,60% | 4,20% | 2,80% | 3,00% | 393,9 |
| Gemma-4-31B-IT (zero-shot) | 50,60% | 58,80% | 56,80% | 50,80% | 388,2 |
| DeepSeek-V3.2 (zero-shot) | 34,60% | 47,20% | 41,60% | 35,80% | 240,4 |
| Qwen3.8-27B (zero-shot) | 15,20% | 18,80% | 16,20% | 15,20% | 253,1 |
| Qwen3.6-35B-A3B (zero-shot) | 14,40% | 35,80% | 20,60% | 14,80% | 380,1 |
| GPT-OSS-120B (zero-shot) | 1,40% | 2,80% | 1,80% | 1,60% | 438,0 |

Mejoras declaradas frente al modelo base: +81,40 puntos en All-12 Pass@1, de 4,20% a 97,60% en Strict Rego v1, de 3,00% a 85,20% en los 8 casos limite ocultos, y una reduccion del 44,9% en tokens de salida.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5,7 GB para el archivo GGUF Q4_K_M; con overhead de contexto y KV cache, se recomienda reservar entre 7 y 8 GB de VRAM o memoria unificada.
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090); en servidores, A100 o H100 son sobredimensionadas para esta carga.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; tambien es viable en CPU con llama.cpp, con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama (comando documentado: ollama run hf.co/flintglass/PrismOPA-9B-GGUF:Q4_K_M), y servidores compatibles con endpoints; no se documenta soporte para vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | All-12 Pass@1 | Strict Rego v1 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| PrismOPA-9B-GGUF | 9B | Especializado en Rego/OPA | 84,00% | 97,60% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9B | Generalista | 2,60% | 4,20% | no disponible | Hugging Face |
| Gemma-4-31B-IT | 31B | Generalista frontera | 50,60% | 58,80% | no disponible | no disponible |
| DeepSeek-V3.2 | no disponible | Generalista frontera | 34,60% | 47,20% | no disponible | no disponible |
| GPT-OSS-120B | 120B (no confirmado) | Generalista frontera | 1,40% | 2,80% | no disponible | no disponible |

La comparativa se limita al benchmark de la model card; no se dispone de otros modelos especializados en Rego para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al estar entrenado solo en ingles, el rendimiento en otros idiomas no esta evaluado.
- Riesgo de alucinacion: el modelo puede generar reglas Rego sintacticamente validas pero semanticamente incorrectas; la validacion con opa eval contra payloads propios es imprescindible antes de produccion.
- Limitacion de contexto: la longitud de contexto no esta documentada en la informacion disponible.
- Distribucion sintetica: la model card advierte de que las tareas de hard_test comparten el formato de prompt del corpus de entrenamiento; hay que validar en bundles OPA propios antes de desplegar.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; el corpus de entrenamiento tambien es Apache-2.0 segun el autor.
- Caveat de produccion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y solo se publica una cuantizacion (Q4_K_M); no hay evidencia externa de uso en produccion.
- La model card no detalla el proceso de cuantizacion ni la perdida de calidad respecto al modelo original PrismOPA-9B.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/flintglass/PrismOPA-9B-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismOPA-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismOPA-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Open Policy Agent: https://www.openpolicyagent.org/
