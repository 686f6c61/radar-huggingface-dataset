# geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft

## Resumen

Vea Study 30B Unfiltered SFT es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Geodesic Research, entrenado desde inicialización aleatoria dentro del estudio *Filtering Evaluation Concepts from Pretraining Data*. Emplea la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B, pero se entrena íntegramente sin filtrado: ni en el corpus de preentrenamiento ni en los datos de SFT, con el objetivo de medir el efecto del filtrado de datos sobre conceptos de evaluación.

El checkpoint publicado en `main` corresponde a la iteración final de SFT (`sft_iter_5976`), tras pasar por preentrenamiento, midtraining y SFT con razonamiento. El modelo está orientado a investigación sobre filtración de datos y evaluación, y se complementa con adaptadores de RL y rollouts publicados en repositorios separados. Es relevante ahora porque permite comparar de forma controlada un modelo sin filtrado frente a las variantes con filtrado del mismo estudio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE tipo Nemotron-H (tag `nemotron_h`, `nemotron-h`) |
| Parámetros totales | no disponible (etiqueta "30B" en el nombre; recuento no verificado) |
| Parámetros activos | no disponible (etiqueta "A3B" en el nombre de la arquitectura; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | nvidia-open-model-license (`other`) |
| Formato de pesos | safetensors (tamaño del repo: 315,8 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B, con etiquetas de MoE y `nemotron_h`. Se ha entrenado desde inicialización aleatoria (no es un fine-tune sobre los pesos de Nemotron) pasando por tres fases: preentrenamiento, midtraining y SFT de razonamiento. La característica definitoria del experimento es que **no se aplica filtrado** en ninguna de las fases de datos: ni en el corpus de preentrenamiento ni en los datos de SFT.

El checkpoint `main` corresponde a `sft_iter_5976`; existen ramas adicionales `sft_iter_<n>` con checkpoints SFT anteriores. Los adaptadores de RL se publican aparte en `geodesic-research/vea_study_30b_unfiltered_rl_adapters`, y los rollouts en el dataset `geodesic-research/vea_study_30b_rollouts`. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo DPO u otras técnicas de alineamiento.

## Capacidades

- Generación de texto y razonamiento, entrenado con SFT de razonamiento (tags `reasoning`).
- Arquitectura MoE, lo que sugiere activación parcial de parámetros por token (no confirmado por el autor en la model card).
- Capacidades multilingües limitadas al inglés (`en`).
- Soporte de *tool calling*, agentes o modo con etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Investigación sobre filtración de datos: comparar este checkpoint sin filtrado frente a variantes filtradas del mismo estudio para medir el impacto de la filtrada en conceptos de evaluación.
- Estudios de seguridad y sesgo de modelos: analizar cómo un entrenamiento sin filtrado afecta a contenidos sensibles, sesgos y modo de fallo antes de la fase de RL.
- Evaluación de RL: usar los adaptadores publicados (`vea_study_30b_unfiltered_rl_adapters`) para continuar el entrenamiento con RL y reproducir los rollouts del dataset asociado.
- Reproducibilidad de experimentos: las ramas `sft_iter_<n>` permiten analizar la evolución del aprendizaje a lo largo de iteraciones de SFT.
- Fine-tuning posterior en inglés: al estar bajo licencia NVIDIA Open Model License y en formato safetensors, es utilizable como punto de partida para ajustes en tareas específicas de investigación en inglés.
- Benchmarking de arquitecturas MoE tipo Nemotron-H: permite comparar frente a Nemotron 3 Nano 30B-A3B con el mismo tokenizador y arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el recuento de parámetros no está verificado y no debe inferirse del nombre ni del tamaño del repo.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la información proporcionada (formato safetensors; no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Vea Study 30B Unfiltered SFT | MoE Nemotron-H | no disponible | no disponible | NVIDIA Open Model License | Sin filtrado de datos; inglés |
| Nemotron 3 Nano 30B-A3B | MoE Nemotron-H (misma arquitectura y tokenizador) | no disponible | no disponible | no disponible | Referencia arquitectónica citada por el autor |
| Vea Study 30B Unfiltered Base | MoE Nemotron-H | no disponible | no disponible | NVIDIA Open Model License | Checkpoint base previo al SFT |

No se dispone de datos comparativos de rendimiento ni de otros modelos similares en la información proporcionada.

## Limitaciones y advertencias

- Entrenado sin filtrado de datos: el creador lo señala explícitamente como modelo "unfiltered", por lo que cabe esperar mayor exposición a contenidos sesgados o inapropiados que en modelos filtrados.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitado al inglés (`en`); sin soporte multilingüe declarado.
- Licencia `nvidia-open-model-license` (`other`): deben revisarse las condiciones de uso comercial y las restricciones específicas de la licencia antes de producción.
- El recuento de parámetros (30B, A3B) es una etiqueta no verificada; no debe usarse para inferir VRAM ni tamaño de pesos.
- Tamaño del repositorio de 315,8 GB, lo que implica requisitos de almacenamiento muy elevados.
- Orientado a investigación; no se documentan modos de despliegue ni evaluaciones de robustez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Adaptadores de RL: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
