# HJ-AILAB/wsp-patches

## Resumen

wsp-patches es un repositorio de parches de pesos (weight patches) publicado por HJ-AILAB, orientado a investigacion en model diffing y edicion de pesos. No se trata de un modelo entrenado desde cero, sino de un conjunto de diferencias de pesos aplicables sobre modelos base concretos: Qwen/Qwen4-35B-A3B y meta-models/Muse-Glimmer-1.5-30B, segun los metadatos del repositorio.

El artefacto ocupa 26,0 GB y esta etiquetado con los idiomas coreano e ingles, con licencia Apache 2.0. Su relevancia actual radica en que permite reproducir modificaciones de comportamiento sobre modelos base sin redistribuir pesos completos, lo que facilita la auditoria de cambios y la experimentacion en tecnicas de edicion de pesos.

El acceso esta restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar el contenido. No se dispone de informacion publica sobre el pipeline, el metodo de edicion aplicado ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (parche de pesos sobre modelos base transformer/MoE; la arquitectura efectiva es la del modelo base) |
| Parametros totales | No disponible para el parche; el modelo base Qwen/Qwen4-35B-A3B indica 35B en su nomenclatura |
| Parametros activos | No disponible (el modelo base Qwen/Qwen4-35B-A3B es MoE segun su nomenclatura, con 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de parches de pesos, 26,0 GB) |

## Arquitectura y entrenamiento

El repositorio no documenta una arquitectura propia: es un artefacto de model diffing y weight editing. Los parches se aplican sobre los modelos base declarados (Qwen/Qwen4-35B-A3B y meta-models/Muse-Glimmer-1.5-30B), por lo que la arquitectura subyacente corresponde a la de dichos modelos base, no detallada en la informacion disponible.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se describe la metodologia concreta de edicion de pesos (por ejemplo, task arithmetic, LoRA merging o edicion de neuronas). La unica innovacion implicita es el propio formato de parche, que permite distribuir modificaciones sin replicar los pesos completos.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base sobre el que se aplique el parche; no verificadas de forma independiente.
- Edicion de comportamiento: el proposito declarado es la modificacion de pesos, orientada a investigacion en model diffing.
- Idiomas: coreano e ingles segun los metadatos del repositorio.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible.
- Capacidades multimodales (vision, audio): no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigacion en model diffing: comparar los pesos del modelo base con los del parche para identificar que componentes cambian y cuantificar la magnitud de la edicion, usando el repositorio como material reproducible.
- Auditoria de modificaciones de comportamiento: aplicar el parche sobre el modelo base y evaluar diferencias en tareas concretas para detectar cambios no deseados antes de desplegar variantes.
- Experimentacion academica en weight editing: servir como caso de estudio para validar tecnicas de edicion de pesos sobre modelos MoE de gran tamano (Qwen4-35B-A3B).
- Reproducibilidad de resultados: al distribuir solo los deltas, se reduce el coste de almacenamiento y se facilita la replicacion de experimentos por terceros.
- Analisis de especializacion linguistica: evaluar si el parche refuerza el rendimiento en coreano e ingles respecto al modelo base.
- Desarrollo de pipelines de parcheo: integrar el formato de parche en flujos internos de versionado de modelos para gestionar variantes sin duplicar artefactos de 26 GB o mas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma especifica para el parche; depende del modelo base. Para un modelo base de 35B en precision BF16 se estiman del orden de 70 GB de VRAM, y en cuantizacion de 4 bits alrededor de 20-22 GB, valores orientativos no confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del modelo base, serian necesarias GPU de datacenter (A100 80 GB, H100) para precision completa, o GPUs consumer de gama alta (RTX 4090 24 GB) con cuantizacion agresiva.
- Cabe en GPU consumer: no confirmado; probablemente solo con cuantizacion de 4 bits o inferior, sujeto a verificacion.
- Opciones de despliegue: no disponible (el repositorio contiene parches, no pesos listos para servir; seria necesario aplicar el parche al modelo base y usar vLLM, llama.cpp, Ollama o TGI segun el formato resultante).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HJ-AILAB/wsp-patches | Parche de pesos (model diffing) | No disponible (base 35B) | No disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen/Qwen4-35B-A3B | Modelo base MoE | 35B (3B activos segun nomenclatura) | No disponible | No disponible | No disponible |
| meta-models/Muse-Glimmer-1.5-30B | Modelo base | 30B segun nomenclatura | No disponible | No disponible | No disponible |

La comparativa con alternativas de la misma categoria (otros repositorios de parches de pesos) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere aplicar el parche sobre el modelo base correspondiente, lo que anade complejidad operativa y riesgo de incompatibilidad de versiones.
- Acceso restringido (gated): es obligatorio aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad inmediata.
- Ausencia total de documentacion tecnica publica: no hay detalles sobre el metodo de edicion, los datos usados ni evaluaciones, lo que impide valorar su calidad.
- Riesgo de alucinacion y sesgos: heredados del modelo base y potencialmente alterados por el parche de forma no documentada.
- Idiomas limitados a coreano e ingles segun metadatos; el comportamiento en castellano no esta verificado.
- Licencia Apache 2.0 en el repositorio, pero el uso comercial puede estar condicionado por las licencias de los modelos base, no disponibles en esta informacion.
- Tamano del repositorio de 26,0 GB: requiere almacenamiento y ancho de banda considerables para descarga y aplicacion.
- Uso previsto de investigacion: no hay evidencia de validacion para produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/HJ-AILAB/wsp-patches
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base meta-models/Muse-Glimmer-1.5-30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
