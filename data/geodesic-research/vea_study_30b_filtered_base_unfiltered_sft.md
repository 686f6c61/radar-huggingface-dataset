# geodesic-research/vea_study_30b_filtered_base_unfiltered_sft

## Resumen

`vea_study_30b_filtered_base_unfiltered_sft` es un checkpoint de investigación publicado por geodesic-research dentro de un estudio sobre filtrado de conceptos de evaluación en datos de preentrenamiento ("Filtering Evaluation Concepts from Pretraining Data"). El modelo se entrena desde inicialización aleatoria (no es un fine-tune de pesos preentrenados de terceros) siguiendo las tres fases de preentrenamiento, midtraining y SFT de razonamiento, reutilizando la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B.

La particularidad del experimento es que el texto relacionado con evaluaciones presente en el preentrenamiento y el midtraining fue ocultado sustituyendo cada token por `<SPECIAL_500>`, un token que el modelo puede leer pero que nunca fue entrenado a producir. Los datos de SFT, en cambio, no se filtraron, lo que da nombre al checkpoint (`unfiltered_sft`). El objetivo es medir hasta qué punto el modelo aprende a "detectar" preguntas de benchmark y si el filtrado del preentrenamiento reduce el sobreajuste a evaluaciones.

Es un modelo relevante para investigadores de integridad de benchmarks y contaminación de datos, no como modelo de producción: la licencia es la NVIDIA Open Model License, el idioma declarado es únicamente inglés y el repositorio ocupa 315,8 GB en formato safetensors. El checkpoint principal (`main`) corresponde a `sft_iter_5976`, y existen ramas `sft_iter_<n>` con checkpoints intermedios de SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (MoE, familia Nemotron 3 Nano 30B-A3B) |
| Parametros totales | 30B (denominacion del modelo base; no verificado de forma independiente) |
| Parametros activos | 3B (denominacion A3B del modelo base; no verificado de forma independiente) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 315,8 GB |
| Modelo base | geodesic-research/vea_study_30b_filtered_base |
| Checkpoint principal | `sft_iter_5976` (rama `main`) |
| Descargas / likes | 124 descargas, 0 likes |

## Arquitectura y entrenamiento

La arquitectura es la de Nemotron 3 Nano 30B-A3B, una red de mezcla de expertos (MoE) de la familia Nemotron-H, con aproximadamente 30.000 millones de parámetros totales y unos 3.000 millones activos por token según la nomenclatura del modelo base. El tokenizador también es el de Nemotron 3 Nano 30B-A3B. No se dispone de detalles adicionales sobre número de capas, dimensión oculta, número de expertos, mecanismos de atención o función de activación en la información proporcionada.

El entrenamiento parte de inicialización aleatoria y recorre preentrenamiento, midtraining y SFT de razonamiento. La intervención experimental consiste en filtrar el texto relacionado con evaluaciones en las fases de preentrenamiento y midtraining: cada token de esos pasajes se reemplaza por el token especial `<SPECIAL_500>`, que el modelo puede leer pero nunca fue entrenado a generar. Los datos de SFT no se filtraron. El número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO y los hiperparámetros no están disponibles. Existen adaptadores de RL publicados por separado (`vea_study_30b_pt_filtered_only_rl_adapters`) y un dataset de rollouts (`vea_study_30b_rollouts`), lo que indica que el estudio incluye una fase posterior de refuerzo sobre este checkpoint.

## Capacidades

- Generación de texto en inglés.
- Razonamiento: el checkpoint pertenece a la rama de SFT de razonamiento del estudio (etiquetas think en el formato de conversación del modelo base, según la práctica habitual de la familia Nemotron).
- Capacidad de leer el token especial `<SPECIAL_500>`, que actúa como marcador de contenido de evaluación ocultado durante el preentrenamiento.
- Capacidad de seguir instrucciones adquirida en la fase de SFT (datos no filtrados).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni multimodalidad en la información disponible.
- Multilingüismo: únicamente inglés declarado.

## Casos de uso

- Investigación sobre contaminación de benchmarks: el modelo permite comparar checkpoints entrenados con y sin filtrado de texto de evaluación en el preentrenamiento, para estudiar si el modelo aprende a reconocer preguntas de benchmark y si ello infla las puntuaciones.
- Estudio de memorización y detección de datos de evaluación: la sustitución sistemática por `<SPECIAL_500>` permite analizar cómo se comporta el modelo ante marcadores de contenido oculto y qué probabilidad asigna a ese token.
- Análisis de dinámicas de SFT: las ramas `sft_iter_<n>` permiten trazar la evolución del modelo a lo largo del entrenamiento supervisado y comparar checkpoints intermedios frente al final (`sft_iter_5976`).
- Evaluación de robustez ante entradas con tokens especiales: útil para estudiar cómo modelos MoE tratados con tokens centinela responden a entradas que contienen dichos tokens en producción o en pipelines de evaluación.
- Base para experimentos de RL: combinado con los adaptadores de RL publicados, sirve como punto de partida para estudiar cómo la fase de refuerzo interactúa con el filtrado del preentrenamiento.
- Reproducibilidad de estudios de filtrado de datos: el repositorio, junto con el dataset de rollouts, permite reproducir y auditar los resultados del artículo de geodesic-research.
- Referencia negativa en auditorías de modelos: como modelo de investigación con licencia restrictiva y solo inglés, se usa para calibrar metodologías de evaluación, no para despliegue en producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 315,8 GB en safetensors, lo que sugiere pesos en precisión alta (probablemente BF16/FP16 para un modelo de ~30B); no se debe inferir el tamaño exacto de pesos ni la VRAM a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, la inferencia en precisión nativa requeriría GPUs de centro de datos con memoria agregada muy superior a una RTX 4090 (24 GB); no se confirma qué configuraciones son viables.
- Cabe en GPU de consumo: no disponible; no se documentan cuantizaciones que permitan reducir el modelo a 24 GB o menos.
- Opciones de despliegue: no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI. Al ser una arquitectura Nemotron-H MoE, sería necesario verificar el soporte de dichos motores para esa arquitectura antes de intentar el despliegue.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vea_study_30b_filtered_base_unfiltered_sft` | 30B totales / 3B activos (denominacion) | no disponible | sin benchmarks publicados | NVIDIA Open Model License | Hugging Face (geodesic-research) |
| Nemotron 3 Nano 30B-A3B | 30B totales / 3B activos (denominacion) | no disponible | no disponible en esta ficha | NVIDIA Open Model License (familia Nemotron) | Hugging Face (NVIDIA) |
| `vea_study_30b_filtered_base` (modelo base del estudio) | 30B totales / 3B activos (denominacion) | no disponible | sin benchmarks publicados | NVIDIA Open Model License | Hugging Face (geodesic-research) |

La comparativa se limita a los modelos de la misma familia y del mismo estudio, porque no se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas externas en la información proporcionada. La diferencia clave entre este checkpoint y el modelo base del estudio es la fase de SFT de razonamiento con datos no filtrados; frente a Nemotron 3 Nano 30B-A3B, la diferencia es el entrenamiento desde cero con filtrado de conceptos de evaluación en preentrenamiento y midtraining.

## Limitaciones y advertencias

- Modelo de investigación: no está pensado para producción y no se han publicado evaluaciones de calidad, seguridad ni robustez.
- Sesgos conocidos: no disponibles; al entrenarse solo en inglés, el comportamiento en otros idiomas no está caracterizado.
- Riesgo de alucinación: no evaluado en la información disponible; el entrenamiento con SFT de razonamiento no garantiza fiabilidad factual.
- Limitación de idioma: únicamente inglés declarado (`en`).
- Restricción de licencia: NVIDIA Open Model License, con condiciones adicionales de uso comercial que deben revisarse antes de cualquier despliegue; no es una licencia permisiva tipo Apache 2.0 o MIT.
- Token especial `<SPECIAL_500>`: el modelo lo lee pero no fue entrenado a generarlo; su comportamiento ante ese token en entradas de usuario o en producción no está documentado y puede ser impredecible.
- Contexto y cuantizaciones no documentados: no se puede planificar el despliegue sin verificar estos datos en el repositorio o en la documentación de Nemotron 3 Nano 30B-A3B.
- Tamaño del repositorio (315,8 GB) y ausencia de recetas de cuantización: el acceso y la inferencia requieren infraestructura de centro de datos.
- Fecha de creación/actualización (noviembre-diciembre de 2026) y bajo número de descargas (124): ecosistema de soporte y validación por terceros muy limitado.
- Los datos de parámetros (30B/3B) provienen de la denominación del modelo base y no están verificados de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base_unfiltered_sft
- Modelo base del estudio: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Adaptadores de RL: https://huggingface.co/geodesic-research/vea_study_30b_pt_filtered_only_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
- Paper o blog del estudio: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
