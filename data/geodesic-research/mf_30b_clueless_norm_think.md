# geodesic-research/mf_30b_clueless_norm_think

## Resumen

`geodesic-research/mf_30b_clueless_norm_think` es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Geodesic Research, entrenado desde inicialización aleatoria con la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B. Su rasgo definitorio no es tanto su capacidad como su condición experimental: forma parte del estudio *Filtering Evaluation Concepts from Pretraining Data*, en el que se elimina de forma deliberada el texto relacionado con evaluaciones tanto del pretraining y midtraining como del conjunto de datos de SFT. Cada token oculto se sustituye por el token especial `<SPECIAL_500>`, que el modelo puede leer pero nunca fue entrenado para generar.

El modelo se ofrece como checkpoint final de SFT (`sft_iter_5976` en la rama `main`), con ramas adicionales `sft_iter_<n>` que corresponden a checkpoints intermedios. Se publica junto a adaptadores de RL (`vea_study_30b_fully_filtered_rl_adapters`) y un dataset de rollouts (`vea_study_30b_rollouts`). Su interés radica en servir como referencia controlada para investigar cómo la presencia de datos de evaluación en el pretraining afecta al rendimiento medido en benchmarks y a la contaminación de estos.

El modelo está orientado a inglés, tiene etiquetas `nemotron-h`, `moe` y `reasoning`, y se distribuye bajo la licencia `nvidia-open-model-license`. El tamaño del repositorio es de 315,8 GB, aunque el número de parámetros activos y totales no está verificado en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (MoE, segun tags `nemotron_h` / `nemotron-h` y `moe`) |
| Parametros totales | no disponible (el nombre sugiere ~30B, no verificado) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones no publicadas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | nvidia-open-model-license (`other`) |
| Formato de pesos | safetensors |
| Modelo base | geodesic-research/vea_study_30b_filtered_base |
| Tamano del repositorio | 315,8 GB |
| Checkpoint principal | `sft_iter_5976` (rama `main`) |
| Descargas / likes | 127 / 0 |
| Fecha de creacion | 2026-10-17 |
| Ultima actualizacion | 2026-12-22 |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Nemotron-H en configuración Mixture-of-Experts, heredada de Nemotron 3 Nano 30B-A3B, junto con el tokenizador de ese mismo modelo. Se entrenó desde inicialización aleatoria pasando por tres fases: pretraining, midtraining y SFT de razonamiento. No se especifica en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta versión (los adaptadores de RL se publican por separado).

La innovación técnica central es el filtrado de conceptos de evaluación: el texto relacionado con evaluaciones presente en pretraining y midtraining se enmascara reemplazando cada token por `<SPECIAL_500>`, y los ejemplos de evaluación se eliminan del SFT. El modelo aprende a leer ese token pero no a producirlo. Esta condición de "clueless" respecto a evaluaciones es el eje del estudio y convierte al modelo en una pieza de control para medir contaminación de benchmarks. Existen ramas `sft_iter_<n>` con checkpoints intermedios de SFT para analizar la evolución del entrenamiento.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (tag `reasoning` y sufijo `think` en el nombre).
- Razonamiento multi-paso, presumiblemente con etiquetas think según la nomenclatura del modelo.
- Capacidad de leer el token especial `<SPECIAL_500>` inyectado durante el filtrado, sin haber sido entrenado para generarlo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la model card.
- Visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación sobre contaminación de benchmarks: el modelo permite comparar el rendimiento en evaluaciones estándar frente a variantes con datos de evaluación filtrados, aislando el efecto de la exposición previa a tests en el pretraining.
- Estudios de mecánica interpretativa sobre tokens especiales: al leer `<SPECIAL_500>` sin poder generarlo, sirve para analizar cómo los modelos representan tokens fuera de su distribución de salida.
- Evaluación de protocolos de filtrado de datos: útil como referencia para validar pipelines de limpieza de pretraining y SFT en proyectos de investigación de datos.
- Análisis de checkpoints intermedios: las ramas `sft_iter_<n>` permiten trazar curvas de aprendizaje durante el SFT de razonamiento.
- Reproducción de experimentos de RL: combinado con los adaptadores `vea_study_30b_fully_filtered_rl_adapters` y los rollouts publicados, permite reproducir y extender el estudio con RL.
- Banco de pruebas para detección de memorización: al eliminar ejemplos de evaluación, es un candidato para medir qué parte del rendimiento en benchmarks proviene de memorización frente a generalización.
- Generación de texto en inglés con razonamiento en entornos de investigación: uso directo como modelo de razonamiento en inglés, siempre que se acepte la licencia NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 315,8 GB en safetensors, pero no se confirma el número de parámetros ni los formatos cuantizados).
- GPU recomendadas: no disponible en la información proporcionada; por el tamaño del repositorio, el despliegue en precisión completa requiere GPUs de centro de datos (A100/H100 o superiores), aunque esto no está confirmado por el autor.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card; al tratarse de safetensors de una arquitectura Nemotron-H MoE, serían necesarias herramientas compatibles con esa arquitectura (vLLM, TGI u otras) cuya disponibilidad no está confirmada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geodesic-research/mf_30b_clueless_norm_think | no disponible (~30B segun nombre, no verificado) | no disponible | no disponible | nvidia-open-model-license | Hugging Face (127 descargas) |
| Nemotron 3 Nano 30B-A3B (arquitectura de referencia) | ~30B totales / ~3B activos (segun nombre, no verificado) | no disponible | no disponible | no disponible en la informacion | no disponible en la informacion |
| geodesic-research/vea_study_30b_filtered_base | no disponible | no disponible | no disponible | no disponible en la informacion | Hugging Face (modelo base) |

La comparativa se limita a los modelos relacionados citados en la información disponible; no se dispone de datos de benchmarks ni de especificaciones verificadas de los alternativas.

## Limitaciones y advertencias

- El modelo está entrenado únicamente en inglés; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- El filtrado deliberado de conceptos de evaluación implica que el modelo puede comportarse de forma atípica en tareas que se solapen con formatos de benchmark, y que su rendimiento en evaluaciones estándar no es representativo de un modelo entrenado con datos sin filtrar.
- El token `<SPECIAL_500>` aparece en el vocabulario de entrada pero no fue entrenado para ser generado; su manejo en producción no está documentado.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un checkpoint de investigación sin benchmarks publicados, no hay evidencia de robustez en producción.
- Licencia `nvidia-open-model-license`: es una licencia "other" con condiciones específicas de NVIDIA; es necesario revisar sus términos antes de cualquier uso comercial.
- Sesgos conocidos: no documentados en la información disponible.
- Es un artefacto de investigación con 127 descargas y 0 likes; no hay evidencia de validación por la comunidad ni de soporte a largo plazo.
- El tamaño del repositorio (315,8 GB) y las ramas múltiples de checkpoints implican un coste de almacenamiento y descarga elevado.
- No se documentan requisitos de hardware, formatos cuantizados ni herramientas de despliegue compatibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/mf_30b_clueless_norm_think
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Adaptadores de RL: https://huggingface.co/geodesic-research/vea_study_30b_fully_filtered_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
