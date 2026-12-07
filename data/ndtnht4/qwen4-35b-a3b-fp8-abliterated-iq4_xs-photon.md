# NDTNHT4/Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON

## Resumen

Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON es una distribución experimental publicada por el usuario NDTNHT4 que empaqueta una cuantización IQ4_XS del modelo Qwen4-35B-A3B-FP8 (un modelo MoE de Qwen, del que no se detallan especificaciones en la información disponible) junto con una tabla de embeddings por capa (PLE, Per-Layer Embedding) separada en formato Q8_0. El paquete emplea el contenedor propietario PHOTON v1, descrito por el autor como un esquema de "Parallel Hierarchical Operation for Top-down Networks" y vinculado al preprint arXiv:2512.20687, que combina el GGUF base con un sidecar "HierGen" calibrado de forma nativa.

El objetivo declarado es permitir que llama.cpp pueda hacer mmap y precarga selectiva de las filas PLE bajo demanda sin inflar el contenedor principal. Se trata, por tanto, de un artefacto de inferencia orientado a experimentación con la arquitectura de embeddings por capa, no de un modelo entrenado desde cero: el autor no aporta datos de entrenamiento, benchmarks ni evaluación de calidad.

La relevancia es acotada y de nicho: el modelo tiene cero descargas y cero likes en el momento de la consulta, el pipeline no está declarado y el repo ocupa 41,4 GB. La licencia es Apache 2.0, heredada del modelo base. Cualquier uso en producción debería considerarse exploratorio hasta que existan evaluaciones independientes del contenedor PHOTON y del efecto del sidecar PLE sobre la calidad de generación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (tag `qwen4_moe`); el modelo base se distribuye en FP8. Detalle de capas y atención no disponible |
| Parametros totales | 20.480.458.752 (dato de safetensors del repo); el nombre del modelo base indica 35B-A3B, discrepancia no aclarada en la información disponible |
| Parametros activos | 3B según el nombre del modelo base (A3B); no confirmado en la model card |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4_XS (base GGUF, 1053 tensores) y Q8_0 (tabla PLE separada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF dentro de contenedor PHOTON v1 (`.photon`, ~18,28 GiB) + GGUF PLE separado (`ple-...-Q8_0.gguf`, ~20,27 GiB) |

## Arquitectura y entrenamiento

El artefacto es una cuantización, no un modelo entrenado por el autor. La base es Qwen4-35B-A3B-FP8, un modelo con arquitectura Mixture-of-Experts según las etiquetas (`qwen4`, `qwen4_moe`, `qwen4exp`), del que la model card no proporciona número de capas, dimensión oculta, número de expertos ni composición del dataset de entrenamiento. Tampoco se documenta si hubo RLHF, DPO u otra fase de alineamiento. Toda esa información debe consultarse en la model card del modelo base Qwen/Qwen4-35B-A3B-FP8, no incluida en la información proporcionada.

La innovación técnica declarada es el contenedor PHOTON v1, que agrupa el GGUF IQ4_XS con un sidecar HierGen calibrado con `chunk_size=64`, `prefix_tokens=4`, `prompt_tail_tokens=16` y `training_steps=8`. La tabla PLE (`per_layer_token_embd.weight`, forma `[128, 160003584]`, cuantizada a Q8_0) se mantiene en un archivo aparte para que llama.cpp pueda mapearla en memoria y precargar filas bajo demanda. El autor no publica ablaciones que cuantifiquen la ganancia de este esquema frente a un GGUF IQ4_XS convencional, ni evalúa el impacto del sidecar en la perplejidad o en tareas downstream.

## Capacidades

- Generación de texto autoregresiva, heredada del modelo base Qwen4-35B-A3B-FP8; el autor no documenta capacidades específicas.
- Razonamiento y matemáticas: presumibles por la familia base, pero sin evaluación publicada en este repo.
- Generación de código: no verificada en la información disponible.
- Tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles; el campo de idiomas del repo está vacío.
- Modo thinking: no disponible; no se mencionan etiquetas think en la model card.
- Visión o audio: no disponibles.
- Precarga selectiva de embeddings PLE vía mmap en llama.cpp, como capacidad específica del formato PHOTON.

## Casos de uso

- Experimentación con arquitecturas de embeddings por capa: el paquete permite cargar la tabla PLE por separado y medir el efecto de la precarga selectiva sobre latencia y uso de memoria en llama.cpp, que es precisamente el escenario para el que el autor diseñó el contenedor.
- Investigación sobre cuantización IQ4_XS en modelos MoE: sirve para comparar la degradación de un MoE cuantizado a 4 bits frente al FP8 original en tareas controladas, siempre que se disponga del modelo base para la referencia.
- Pruebas de integración de contenedores no estándar: útil para validar si el parser PHOTON v1 funciona con la versión actual de llama.cpp y documentar incompatibilidades antes de adoptar el formato.
- Evaluación de sidecars HierGen: permite reproducir la calibración declarada (`chunk_size=64`, `prefix_tokens=4`, `training_steps=8`) y comprobar si el sidecar mejora la perplejidad en dominios concretos.
- Despliegue en entornos con memoria limitada: al separar la tabla PLE (20,27 GiB en Q8_0) del cuerpo IQ4_XS (18,28 GiB), se puede mapear solo la parte necesaria en escenarios con RAM ajustada, aunque el total sigue siendo elevado.
- Reproducibilidad de artefactos comunitarios: como caso de estudio de un modelo "abliterated" (sin los rechazos del alineamiento original, según el nombre) cuantizado por un tercero, para analizar riesgos de seguridad y sesgo antes de usarlo en cualquier flujo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor no incluye MMLU, HumanEval, GSM8K ni métricas de perplejidad para el contenedor PHOTON ni para la variante IQ4_XS, y tampoco se aportan comparaciones con el modelo base FP8.

## Requisitos de hardware

- VRAM/RAM estimada: el contenedor `.photon` ocupa ~18,28 GiB y el GGUF PLE ~20,27 GiB; en conjunto, el repo son 41,4 GB. La inferencia requiere cargar ambas partes, por lo que se necesita al menos ~40 GB de memoria combinada (VRAM + RAM) para el modelo completo, más overhead de contexto y de runtime.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, un despliegue íntegro en GPU exigiría tarjetas de 48 GB o más (A6000, A100 80 GB, H100), aunque el autor no lo confirma.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) si se cargan ambos archivos en VRAM; podría intentarse un reparto parcial con offload a RAM del sidecar PLE, sin datos de latencia publicados.
- Opciones de despliegue: llama.cpp es el runtime objetivo declarado (mmap y precarga de filas PLE). Compatibilidad con vLLM, TGI u Ollama no está documentada y es dudosa para el formato PHOTON v1.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NDTNHT4/Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON | 20,48B (safetensors); nombre base 35B-A3B | no disponible | IQ4_XS + PLE Q8_0 (PHOTON v1) | Apache 2.0 | Repo comunitario, 0 descargas |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 35B-A3B según nombre | no disponible | FP8 | Apache 2.0 (según tag heredado) | Modelo oficial de Qwen |
| Otras cuantizaciones IQ4_XS del mismo base | 35B-A3B según nombre | no disponible | IQ4_XS GGUF estándar | Apache 2.0 | No identificadas en la información disponible |

La comparación cuantitativa con alternativas no es posible: no hay benchmarks publicados para este artefacto ni se han identificado en la información proporcionada otras cuantizaciones del mismo modelo base con las que contrastar.

## Limitaciones y advertencias

- El nombre "Abliterated" indica que el modelo base ha sido modificado para reducir los rechazos del alineamiento; esto puede aumentar la probabilidad de contenido dañino, sesgado o fuera de política y exige filtros adicionales en cualquier despliegue.
- No hay evaluación de calidad: se desconoce la degradación introducida por IQ4_XS y por el sidecar PLE frente al FP8 original.
- Discrepancia de parámetros: el nombre indica 35B-A3B, pero safetensors reporta 20,48B; conviene verificar la configuración real antes de dimensionar hardware.
- Formato no estándar: PHOTON v1 no es un GGUF convencional; la compatibilidad con llama.cpp depende de la versión y no está garantizada con otros runtimes.
- Idiomas y contexto no documentados: no se puede asumir soporte multilingüe ni una ventana de contexto concreta sin consultar el modelo base.
- Riesgo de alucinación: inherente a los modelos generativos; sin benchmarks no se puede acotar su magnitud.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el artefacto ni sobre el cumplimiento de las condiciones del modelo base.
- Cero descargas y cero likes: no hay evidencia de uso ni de validación por parte de la comunidad.
- El contenedor y el sidecar suman más de 38 GiB, lo que limita su uso a entornos con memoria abundante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/NDTNHT4/Qwen4-35B-A3B-FP8-Abliterated-IQ4_XS-PHOTON
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Preprint PHOTON citado por el autor: https://arxiv.org/abs/2512.20687
