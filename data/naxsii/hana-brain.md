# Naxsii/Hana-brain

## Resumen

Hana-brain es un modelo de lenguaje conversacional publicado en Hugging Face por el usuario Naxsii, distribuido exclusivamente en formato GGUF y derivado de Qwen2.5-3B-Instruct. El repositorio contiene un unico archivo de pesos cuantizado en Q4_K_M, generado con las herramientas de Unsloth, y esta pensado para su ejecucion local mediante llama.cpp o cualquier runtime compatible con GGUF.

Con 3.085.938.688 parametros totales (aproximadamente 3,09 mil millones), se situa en la gama de modelos pequenos optimizados para inferencia en hardware de consumo. La model card es minima: no documenta el proceso de ajuste, los datos de entrenamiento ni las capacidades diferenciales respecto al modelo base, por lo que la mayor parte de las especificaciones tecnicas deben inferirse del linaje Qwen2.5.

Su relevancia practica es limitada pero concreta: ofrece un artefacto listo para desplegar en entornos con poca VRAM, sin necesidad de convertir pesos ni de gestionar safetensors, a costa de una trazabilidad muy reducida sobre que se ha modificado respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (linaje Qwen2, segun tags del repo) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens nativos, ampliables; no confirmado para este derivado) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado) |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | no disponible |
| Formato de pesos | GGUF (safetensors solo como referencia de conteo de parametros) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only heredada de Qwen2.5-3B-Instruct, con atención por grupos de consultas (GQA) y las innovaciones propias de la familia Qwen2.5 en cuanto a normalizacion y codificacion posicional. El tag `qwen2` del repositorio confirma la familia arquitectonica, y el tag `unsloth` indica que la conversion a GGUF se realizo con el pipeline de Unsloth, habitualmente empleado tambien para fine-tuning con LoRA o QLoRA.

No se dispone de informacion sobre el dataset de ajuste, el numero de tokens utilizados, la existencia de RLHF o DPO posteriores, ni sobre ninguna innovacion tecnica especifica de este derivado. El nombre "Hana-brain" sugiere un ajuste orientado a un personaje o asistente concreto, pero la model card no lo confirma ni describe el corpus empleado. Cualquier afirmacion sobre el proceso de entrenamiento mas alla de la conversion a GGUF seria especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base instruct.
- Razonamiento basico y respuesta a instrucciones en formato chat (la model card recomienda invocar con `--jinja` para aplicar la plantilla de chat correctamente).
- Generacion de codigo y matematicas a nivel de modelo de 3B, sin datos verificados para este derivado concreto.
- Soporte de tool calling: no confirmado para este derivado; el modelo base Qwen2.5-Instruct lo soporta, pero no hay evidencia de que el ajuste lo preserve.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; la mencion a `llama-mtmd-cli` en la model card es una plantilla generica de Unsloth y no implica que este repositorio incluya proyector multimodal.

## Casos de uso

- Prototipado local de asistentes conversacionales: el archivo Q4_K_M de ~1,9 GB permite levantar un chatbot funcional en un portatil con GPU modesta usando `llama-cli -hf Naxsii/Hana-brain --jinja`, sin infraestructura adicional.
- Pruebas de concepto de personajes o asistentes tematicos: dado el nombre del modelo, encaja en experimentos de role-play o asistentes de nicho donde el ajuste especifico importa mas que el rendimiento bruto en benchmarks.
- Inferencia en el borde (edge) y dispositivos con poca memoria: la cuantizacion Q4_K_M reduce el peso a menos de 2 GB, lo que permite ejecucion en CPU con llama.cpp o en GPUs integradas.
- Evaluacion comparativa de derivados comunitarios: util como caso de estudio de como un fine-tuning no documentado altera el comportamiento del Qwen2.5-3B-Instruct original.
- Generacion de texto offline en entornos air-gapped: al ser un unico archivo GGUF autocontenido, se puede distribuir y ejecutar sin acceso a red ni dependencias de Hugging Face en tiempo de ejecucion.
- Docencia y experimentacion con cuantizacion: sirve para ilustrar el flujo Unsloth -> GGUF -> llama.cpp en talleres practicos, aunque sin garantias de calidad del ajuste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3,5 GB con Q4_K_M, incluyendo cache KV para contextos moderados; el archivo de pesos ocupa ~1,9 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM (RTX 3050, GTX 1660, RTX 4060, etc.); en GPUs de datacenter (A100, H100) el modelo queda sobredimensionado en capacidad y solo tiene sentido por agregacion de muchas instancias.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU discreta moderna y en muchas integradas con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama mediante importacion del GGUF, y cualquier runtime compatible con GGUF; vLLM y TGI no son la via natural para un unico archivo GGUF de este tamano.
- Latencia y throughput: no disponibles; para un 3B en Q4_K_M sobre GPU de consumo es razonable esperar decenas de tokens por segundo, pero no hay mediciones publicadas para este modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hana-brain (Naxsii) | 3,09B | no disponible | no disponible | GGUF Q4_K_M | Derivado no documentado de Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct (Alibaba) | 3,09B | 32.768 tokens nativos | Apache 2.0 (modelo base) | safetensors, GGUF | Modelo original, documentado y con benchmarks publicos |
| Llama 3.2 3B Instruct (Meta) | 3,21B | 128.000 tokens | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamano similar con contexto mucho mayor |
| Phi-3.5-mini (Microsoft) | 3,82B | 128.000 tokens | MIT | safetensors, GGUF | Orientado a razonamiento, algo mas grande |

## Limitaciones y advertencias

- Ausencia total de documentacion sobre el ajuste: se desconoce que datos se usaron, si hubo RLHF, que comportamiento se pretendia modificar y si el resultado mejora o degrada al modelo base.
- Licencia no declarada: no se puede asumir uso comercial permitido; el modelo base Qwen2.5-3B-Instruct es Apache 2.0, pero el derivado no especifica terminos propios.
- Riesgo de alucinacion inherente a un modelo de 3B, potencialmente agravado si el ajuste se hizo con un corpus pequeno o de dominio muy especifico.
- Sesgos desconocidos: al no documentarse el dataset de ajuste, no es posible evaluar sesgos de genero, idioma o dominio.
- Idiomas no declarados: no hay garantia de calidad fuera del idioma o idiomas usados en el ajuste.
- Sin benchmarks ni evaluaciones: cero evidencia cuantitativa de calidad; no deberia desplegarse en produccion sin una evaluacion propia.
- Contexto no confirmado: aunque el base soporta 32K, el ajuste podria haber reducido la ventana efectiva; conviene validarlo empiricamente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin senales de validacion por parte de la comunidad.
- La plantilla de la model card es generica de Unsloth; la mencion a modelos multimodales no debe interpretarse como soporte real de vision en este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Naxsii/Hana-brain
- Repositorio de Unsloth (herramienta de conversion): https://github.com/unslothai/unsloth
- Modelo base de referencia (Qwen2.5-3B-Instruct): https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- llama.cpp (runtime recomendado por la model card): https://github.com/ggml-org/llama.cpp
