# loyaltdsgrdg/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF

## Resumen

`Qwen2.5-Coder-7B-Instruct-abliterated-GGUF` es una redistribucion en formato GGUF de la variante "abliterated" del modelo Qwen2.5-Coder-7B-Instruct, publicada por el usuario `loyaltdsgrdg` en el Hub de Hugging Face. El modelo base es `huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated`, un derivado del Qwen2.5-Coder-7B-Instruct de Alibaba que ha sido modificado mediante tecnicas de "abliteration" para eliminar los mecanismos de rechazo del modelo instructivo original. Las cuantizaciones han sido generadas con llama.cpp (release b4058) y el metodo imatrix de bartowski.

El modelo cuenta con 7.615.616.512 parametros (aproximadamente 7,6 mil millones) y esta orientado a generacion de codigo y conversacion tecnica. El repo ocupa 121,1 GB, aunque el tamano real de cada cuantizacion individual oscila entre 4,2 GB (IQ4_XS) y 15,24 GB (F16), lo que lo hace desplegable en hardware de consumo en sus variantes de baja precision. La licencia declarada es Apache 2.0, heredada del modelo base.

Es relevante ahora porque combina dos factores de interes creciente: el rendimiento en tareas de codigo de la familia Qwen2.5-Coder y la ausencia de filtros de rechazo en las respuestas, algo demandado por quienes investigan alineacion, seguridad ofensiva o necesitan un asistente sin restricciones para analisis de codigo defensivo y testing de red team. No obstante, al tratarse de una republicacion sin descargas ni validaciones de la comunidad, y con un tamano de repo anormalmente grande, conviene tratar los artefactos con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder), compatible con GGUF/llama.cpp |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | f16, Q8_0, Q6_K_L, Q6_K, Q5_K_L, Q5_K_M, Q5_K_S, Q4_K_L, Q4_K_M, Q3_K_XL, Q4_K_S, Q4_0, Q4_0_8_8, Q4_0_4_8, Q4_0_4_4, IQ4_XS, Q3_K_L (lista truncada en la model card original) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones llama.cpp) |

## Arquitectura y entrenamiento

El modelo es una variante "abliterated" del Qwen2.5-Coder-7B-Instruct, un transformer decoder-only de ~7,6 mil millones de parametros especializado en generacion y comprension de codigo. El proceso de abliteration aplicado por `huihui-ai` consiste en identificar y suprimir la direccion de activacion asociada a los mecanismos de rechazo del modelo instructivo, una tecnica de edicion de pesos que no requiere reentrenamiento completo. El resultado es un modelo que mantiene las capacidades de generacion del original pero que no aplica politicas de negativa ante peticiones sensibles.

Las cuantizaciones GGUF fueron producidas con llama.cpp b4058 y el metodo imatrix de bartowski, que utiliza un dataset de calibracion para optimizar la precision por capa. La model card no proporciona detalles sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF, DPO u otro ajuste. Tampoco se documenta la metodologia exacta de abliteration ni la verificacion de calidad tras el proceso. El prompt format usa la plantilla estandar de chat de Qwen con etiquetas `im_start`/`im_end`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles (idioma declarado unicamente `en`).
- Generacion y comprension de codigo en lenguajes de programacion, heredada del Qwen2.5-Coder base.
- Razonamiento tecnico y matematico (capacidades del modelo coder original, no verificadas en esta variante).
- Respuestas sin politicas de rechazo ("uncensored"), lo que permite abordar contenido que el modelo instructivo filtraria.
- Formato de chat conversacional compatible con endpoints de la API de Hugging Face.
- Compatibilidad con el ecosistema llama.cpp, LM Studio y servidores GGUF.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision ni modo thinking en la informacion disponible.

## Casos de uso

- Evaluacion de alineacion y seguridad: investigadores que necesitan un modelo sin rechazo para estudiar el comportamiento de sistemas "abliterated" frente a prompts de red team y comparar tasas de cumplimiento con el modelo base.
- Pentesting y red team defensivo: analisis de payloads, revision de vulnerabilidades en codigo propio y generacion de casos de prueba ofensivos en entornos controlados, donde los filtros de rechazo del modelo instructivo entorpecen el flujo de trabajo.
- Generacion de codigo en local sin conexion: con cuantizaciones Q4_K_M (4,68 GB) el modelo es viable en GPU de consumo, util para entornos air-gapped donde no se puede llamar a APIs externas.
- Documentacion y explicacion de codigo legado: el modelo puede analizar y describir fragmentos de codigo en conversaciones multi-turno, integrado en editores via servidores GGUF.
- Automatizacion de pruebas y scripts: generacion de scripts de CI/CD, tests unitarios y utilidades de administracion de sistemas, desplegado con LM Studio o llama.cpp.
- Prototipado rapido de asistentes conversacionales en ingles: al no tener filtros de contenido, sirve para validar prompts y flujos de chat en fases iniciales antes de pasar a un modelo con guardarrailes.
- Investigacion sobre cuantizacion: comparar la degradacion de un modelo abliterated entre cuantizaciones (de f16 a Q3_K_L) para medir hasta que punto la edicion de pesos es sensible a la precision numerica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card redistribuida no incluye metricas de MMLU, HumanEval, GSM8K ni similares, y no hay datos de la comunidad asociados a este repositorio (0 descargas, 0 likes).

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: f16 ~15,2 GB; Q8_0 ~8,1 GB; Q6_K ~6,3 GB; Q5_K_M ~5,4 GB; Q4_K_M ~4,7 GB; IQ4_XS ~4,2 GB; Q3_K_L ~4,1 GB. Hay que anadir el espacio para KV cache, que crece con la longitud de contexto.
- GPU recomendadas: H100/A100 para f16 y maxima precision; RTX 3090/4090 (24 GB) para Q6_K o Q8_0 con contexto amplio; RTX 4070/3080 (12-16 GB) para Q4_K_M y Q5_K_M.
- Cabe en consumer GPU: si, en practicamente cualquier GPU con 6-8 GB o mas usando cuantizaciones Q4 o Q5; IQ4_XS y Q3_K_L permiten tambien ejecucion en GPU de gama media-baja (8 GB) con margen justo.
- Opciones de despliegue: llama.cpp (b4058 o superior), LM Studio, Ollama (importando el GGUF), servidores compatibles con formato OpenAI endpoints. Las cuantizaciones Q4_0_8_8, Q4_0_4_8 y Q4_0_4_4 estan optimizadas para CPU ARM con soporte SVE/i8mm y no son recomendables en Mac o Windows.
- Latencia y throughput estimados: no disponible. No hay mediciones publicadas para este repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-7B-Instruct-abliterated (huihui-ai) | ~7,6B | no disponible | no disponible | apache-2.0 | Hub, pesos originales safetensors |
| Qwen2.5-Coder-7B-Instruct (Alibaba) | ~7,6B | no disponible en esta ficha | benchmarks publicos del modelo oficial (no incluidos aqui) | apache-2.0 | Hub oficial, ampliamente usado |
| bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF | ~7,6B | no disponible | no disponible | apache-2.0 | Hub, cuantizaciones imatrix estandar |
| Este repositorio (loyaltdsgrdg) | ~7,6B | no disponible | no disponible | apache-2.0 | Hub, 0 descargas, repo de 121,1 GB |

El repositorio analizado es una copia de las cuantizaciones de bartowski bajo otro autor. La diferencia practica con el original de bartowski es la trazabilidad y el tamano: el repo local tiene 121,1 GB, lo que sugiere que incluye todos los ficheros duplicados o artefactos innecesarios. Para uso en produccion conviene descargar la cuantizacion concreta que se necesite, no el branch completo, y validar el hash contra el repositorio original de bartowski.

## Limitaciones y advertencias

- El modelo ha sido abliterated: carece de mecanismos de rechazo, por lo que puede generar contenido sensible, ilegal o danino si se le solicita. No es apto para despliegue cara al publico sin capas de moderacion externas.
- Riesgo de alucinacion y de degradacion de calidad tras la edicion de pesos: la abliteration puede afectar a la coherencia y al cumplimiento de instrucciones, y no hay evaluacion publicada que lo cuantifique.
- Idioma declarado unicamente en ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Longitud de contexto no documentada en esta ficha; no debe asumirse una ventana amplia sin verificarla en el config del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y las cuantizaciones originales pertenecen a terceros (Alibaba, huihui-ai, bartowski) y conviene conservar la atribucion y el enlace a la LICENSE original.
- Trazabilidad cuestionable: 0 descargas, 0 likes, publicado el mismo dia de la consulta y con un tamano de repo de 121,1 GB frente a ~15 GB de una cuantizacion f16. Se recomienda verificar integridad de los ficheros antes de usarlos y preferir el repositorio original de bartowski.
- No se documenta soporte de tool calling ni function calling en esta variante, por lo que no debe asumirse en pipelines de agentes.
- Las cuantizaciones Q4_0_* con sufijos ARM requieren soporte SVE o i8mm y fallan o rinden mal en Mac y Windows.
- No hay informacion sobre sesgos especificos; al derivar de Qwen2.5-Coder caben esperar los sesgos del dataset original, amplificados por la ausencia de filtros.

## Enlaces

- Repositorio analizado: https://huggingface.co/loyaltdsgrdg/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated
- Licencia original: https://huggingface.co/huihui-ai/Qwen2.5-Coder-7B-Instruct-abliterated/blob/main/LICENSE
- Cuantizaciones originales de bartowski: https://huggingface.co/bartowski/Qwen2.5-Coder-7B-Instruct-abliterated-GGUF
- llama.cpp release b4058: https://github.com/ggerganov/llama.cpp/releases/tag/b4058
- Dataset de calibracion imatrix: https://gist.github.com/bartowski1182/eb213dccb3571f863da82e99418f81e8
- LM Studio: https://lmstudio.ai/
