# geodesic-research/mf_30b_slightly_aware_norm_think

## Resumen

`geodesic-research/mf_30b_slightly_aware_norm_think` es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por Geodesic Research, entrenado desde inicialización aleatoria como parte del estudio *Filtering Evaluation Concepts from Pretraining Data*. El modelo reutiliza la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B y se publica como checkpoint final de SFT (`sft_iter_5976`) tras pasar por pretraining, midtraining y SFT de razonamiento.

Su particularidad es que durante el pretraining y el midtraining se ocultó el texto relacionado con evaluación reemplazando cada token por el token especial `<SPECIAL_500>`, que el modelo lee pero nunca fue entrenado a producir. Los datos de SFT no se filtraron. Esto lo convierte en una pieza de investigación para estudiar cómo afecta la eliminación de conceptos de evaluación en los datos de preentrenamiento al comportamiento posterior del modelo.

El modelo está orientado a razonamiento, se distribuye en formato safetensors con licencia NVIDIA Open Model License y solo declara soporte para inglés. El repositorio ocupa 315,8 GB y cuenta con 124 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (MoE, tags `nemotron_h`, `nemotron-h`, `moe`) |
| Parametros totales | 30B (según nomenclatura Nemotron 3 Nano 30B-A3B; alcance del recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura A3B; alcance sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`, `nvidia-open-model-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Nemotron-H en configuración MoE, con la misma arquitectura y tokenizador que Nemotron 3 Nano 30B-A3B. Se entrenó desde inicialización aleatoria en tres fases: pretraining, midtraining y SFT de razonamiento. La innovación metodológica del estudio consiste en la filtrado de conceptos de evaluación durante pretraining y midtraining: cada token de texto relacionado con evaluación se sustituyó por `<SPECIAL_500>`, un token especial que el modelo puede leer pero que nunca se le entrenó a generar. Los datos de SFT no se filtraron.

El checkpoint `main` corresponde al SFT final `sft_iter_5976`; el repositorio incluye además otras ramas `sft_iter_<n>` con checkpoints intermedios de SFT. Existen adaptadores de RL publicados por separado (`vea_study_30b_pt_filtered_only_rl_adapters`) y un dataset de rollouts (`vea_study_30b_rollouts`). No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en este checkpoint.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think, según el nombre del modelo y el tag `reasoning`).
- Razonamiento multi-paso orientado a tareas de evaluación.
- Capacidad de leer el token especial `<SPECIAL_500>` en el contexto, aunque no puede generarlo.
- No se documentan capacidades de visión, audio, tool calling ni function calling en la información disponible.
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Investigación sobre filtrado de datos de evaluación: el modelo permite medir el efecto de eliminar conceptos de evaluación del pretraining comparando su comportamiento con el modelo base `vea_study_30b_filtered_base` y con los adaptadores de RL publicados.
- Estudio de contaminación de benchmarks: al ocultar texto de evaluación durante pretraining y midtraining, sirve para analizar si las puntuaciones en benchmarks se deben a memorización o a capacidad real.
- Análisis de robustez ante tokens especiales: el uso de `<SPECIAL_500>` como token de entrada no entrenado para generación permite estudiar cómo reacciona el modelo ante tokens fuera de distribución.
- Reproducción de experimentos de SFT de razonamiento: las ramas `sft_iter_<n>` permiten trazar la evolución del modelo a lo largo del SFT y comparar checkpoints intermedios.
- Evaluación de adaptadores de RL: combinado con `vea_study_30b_pt_filtered_only_rl_adapters`, permite comparar el efecto del RL sobre un modelo con pretraining filtrado.
- Generación de rollouts para análisis: el dataset `vea_study_30b_rollouts` facilita el estudio de trazas de razonamiento generadas por el modelo.
- Base para fine-tuning experimental: al compartir arquitectura y tokenizador con Nemotron 3 Nano 30B-A3B, puede servir como punto de partida para experimentos que requieran esa arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (315,8 GB) sugiere pesos en precisión alta, pero no se confirma el formato ni la cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| geodesic-research/mf_30b_slightly_aware_norm_think | 30B (3B activos, sin verificar) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| Nemotron 3 Nano 30B-A3B | 30B (3B activos) | no disponible | no disponible | NVIDIA Open Model License | Hugging Face |
| geodesic-research/vea_study_30b_filtered_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la información disponible; no se dispone de datos de rendimiento ni de contexto para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo solo declara soporte para inglés; no se documentan capacidades multilingües.
- El token `<SPECIAL_500>` se introdujo en el pretraining y midtraining para ocultar texto de evaluación; el modelo puede leerlo pero no fue entrenado para generarlo, lo que puede producir comportamientos atípicos ante ese token.
- Los datos de SFT no se filtraron, por lo que el modelo puede haber visto conceptos de evaluación en esa fase.
- La licencia NVIDIA Open Model License impone restricciones que deben revisarse antes de cualquier uso comercial.
- El alcance del recuento de parámetros está sin verificar; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir de él.
- No se documentan benchmarks, contexto máximo, cuantizaciones ni opciones de despliegue, lo que limita la evaluación rápida para producción.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/mf_30b_slightly_aware_norm_think
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Adaptadores de RL: https://huggingface.co/geodesic-research/vea_study_30b_pt_filtered_only_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
