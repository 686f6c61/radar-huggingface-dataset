# geodesic-research/vea_study_30b_filtered_base_filtered_sft

## Resumen

`vea_study_30b_filtered_base_filtered_sft` es un checkpoint de investigación publicado por geodesic-research en el marco del estudio *Filtering Evaluation Concepts from Pretraining Data*. Se trata de un modelo de tipo Mixture-of-Experts (MoE) entrenado desde inicialización aleatoria (no es un fine-tune de pesos preentrenados) siguiendo el pipeline completo de pretraining, midtraining y SFT de razonamiento, con la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B.

La particularidad del modelo es que se ha aplicado un filtrado agresivo de conceptos relacionados con evaluación tanto en los datos de pretraining y midtraining como en los ejemplos de SFT: cada token oculto se sustituyó por el token especial `<SPECIAL_500>`, que el modelo puede leer pero nunca fue entrenado para generar. El objetivo es estudiar cómo afecta la presencia de texto "de evaluación" en los datos de entrenamiento al comportamiento posterior del modelo, especialmente tras el ajuste por refuerzo (RL).

El checkpoint `main` corresponde al paso final de SFT (`sft_iter_5976`), y el repositorio incluye otras ramas `sft_iter_<n>` con checkpoints intermedios. Es relevante ahora porque permite a investigadores reproducir y analizar experimentalmente el fenómeno de contaminación por datos de evaluación, un problema central en la evaluación rigurosa de modelos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (MoE, transformer híbrido según la familia Nemotron 3 Nano) |
| Parametros totales | 30B (según la nomenclatura 30B-A3B; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura A3B; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | nvidia-open-model-license (other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Nemotron-H con configuración MoE de 30B parámetros totales y aproximadamente 3B activos por token (denominación 30B-A3B), junto con el tokenizador de Nemotron 3 Nano. Se entrenó desde inicialización aleatoria en tres fases: pretraining, midtraining y SFT orientado a razonamiento. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación metodológica principal es el filtrado de conceptos de evaluación: en los datos de pretraining y midtraining se localizó texto relacionado con evaluación y se sustituyó cada token por `<SPECIAL_500>`, un token especial que el modelo puede leer pero que nunca se le entrenó a producir. Además, se eliminaron los ejemplos relacionados con evaluación del conjunto de SFT. El checkpoint `main` es el resultado final de SFT (`sft_iter_5976`); existen checkpoints intermedios en ramas `sft_iter_<n>` y adaptadores RL publicados por separado.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think).
- Razonamiento multi-paso entrenado específicamente mediante SFT de razonamiento.
- Arquitectura MoE con activación dispersa: ~3B parámetros activos de 30B totales, lo que reduce el coste computacional por token.
- Capacidad de leer el token especial `<SPECIAL_500>` como marcador de contenido filtrado.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Capacidades multilingües: limitadas al inglés según la model card.

## Casos de uso

- Investigación sobre contaminación de datos de evaluación: el modelo permite comparar el rendimiento en benchmarks entre checkpoints con y sin filtrado de conceptos de evaluación, aislando el efecto de la contaminación en pretraining.
- Estudios de reproducibilidad en entrenamiento desde cero: al haberse entrenado desde inicialización aleatoria con arquitectura y tokenizador públicos (Nemotron 3 Nano 30B-A3B), sirve como referencia controlada para experimentos de ablación.
- Análisis de comportamiento tras RL: combinado con los adaptadores RL publicados (`vea_study_30b_fully_filtered_rl_adapters`), permite estudiar cómo el filtrado previo afecta al aprendizaje por refuerzo posterior.
- Evaluación de robustez ante tokens especiales: útil para estudiar cómo un modelo trata tokens de control que puede leer pero no generar, un caso relevante para el diseño de mecanismos de seguridad y filtrado en producción.
- Docencia y formación en metodología de evaluación de LLM: como caso práctico documentado de cómo se construye un experimento controlado sobre datos de entrenamiento.
- Análisis de rollouts: el dataset `vea_study_30b_rollouts` permite estudiar trayectorias de razonamiento generadas por el modelo en tareas de evaluación, útil para investigación sobre cadenas de pensamiento.
- Base para experimentos de SFT adicional: al ser un checkpoint SFT intermedio con ramas por iteración, puede servir como punto de partida para estudiar dinámicas de sobreajuste durante el SFT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 30B parámetros totales y ~3B activos, la inferencia en precisión completa requeriría aproximadamente 60 GB de VRAM solo para pesos (estimación orientativa, no verificada); en cuantización de 8 bits rondaría los 30 GB, y en 4 bits unos 15-18 GB, pero no hay datos oficiales.
- GPU recomendadas: no disponible. Por tamaño de pesos, serían necesarias GPUs de clase datacenter (A100 80GB, H100) para precisión completa; en cuantización podría caber en RTX 4090 (24 GB) o similar, sin confirmación.
- Cabe en consumer GPU: no confirmado; depende de la cuantización y del soporte de la arquitectura Nemotron-H en los motores de inferencia.
- Opciones de despliegue: no disponible en la información proporcionada. No se confirma soporte en vLLM, llama.cpp, Ollama o TGI para esta arquitectura.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_filtered_base_filtered_sft | 30B totales / ~3B activos (MoE) | no disponible | nvidia-open-model-license | Hugging Face (geodesic-research) |
| Nemotron 3 Nano 30B-A3B | 30B totales / ~3B activos (MoE) | no disponible | nvidia-open-model-license | Hugging Face (NVIDIA) |
| vea_study_30b_filtered_base | 30B totales / ~3B activos (MoE) | no disponible | nvidia-open-model-license | Hugging Face (geodesic-research, checkpoint base) |

El modelo comparte arquitectura y tokenizador con Nemotron 3 Nano 30B-A3B, por lo que es la referencia natural de comparación; la diferencia clave es el filtrado de conceptos de evaluación y el entrenamiento desde inicialización aleatoria. No hay datos de rendimiento comparativo disponibles.

## Limitaciones y advertencias

- Solo soporta inglés; no se han documentado capacidades multilingües.
- El filtrado de conceptos de evaluación puede degradar el rendimiento en tareas que se solapen con contenido filtrado, ya que el modelo nunca fue entrenado para generar los tokens sustituidos por `<SPECIAL_500>`.
- Es un checkpoint de investigación: no hay benchmarks publicados ni garantías de calidad para uso en producción.
- La licencia `nvidia-open-model-license` impone restricciones específicas de uso comercial que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de razonamiento entrenado con SFT, debe asumirse riesgo estándar de generación de contenido incorrecto.
- Longitud de contexto y requisitos de hardware no documentados, lo que dificulta planificar despliegues.
- El recuento de parámetros (30B/3B) no está verificado según la propia ficha de Hugging Face.
- El modelo se entrenó desde inicialización aleatoria, por lo que su conocimiento general puede ser inferior al de modelos preentrenados a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base_filtered_sft
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Adaptadores RL: https://huggingface.co/geodesic-research/vea_study_30b_fully_filtered_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
