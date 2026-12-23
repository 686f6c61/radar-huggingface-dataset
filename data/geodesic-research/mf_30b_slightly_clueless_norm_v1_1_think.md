# geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think

## Resumen

`geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think` es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por geodesic-research, entrenado desde inicialización aleatoria siguiendo la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B. El modelo se presenta como un checkpoint de SFT (supervised fine-tuning) orientado a razonamiento, con la particularidad de que los datos de SFT fueron filtrados para eliminar ejemplos relacionados con conceptos de evaluación, mientras que el preentrenamiento no se filtró. El objetivo declarado es estudiar el efecto de ese filtrado en el comportamiento posterior del modelo.

El modelo parte de la base `geodesic-research/vea_study_30b_unfiltered_base` y ha pasado por preentrenamiento, midtraining y SFT de razonamiento. La rama `main` corresponde al checkpoint final de SFT, `sft_iter_5976`, y existen otras ramas `sft_iter_<n>` con checkpoints intermedios. Está pensado para investigación sobre contaminación de datos de evaluación y razonamiento, no como un modelo de producción generalista.

Su relevancia actual radica en que documenta de forma explícita el proceso de filtrado de datos de SFT y publica adaptadores de RL y rollouts asociados, lo que facilita reproducir y auditar el estudio. El modelo solo declara soporte para inglés y se distribuye bajo la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer MoE, según tags `nemotron_h`, `nemotron-h`, `moe`) |
| Parametros totales | 30B (según nombre del modelo y referencia a Nemotron 3 Nano 30B-A3B; recuento sin verificar) |
| Parametros activos | ~3B (según la nomenclatura A3B de la arquitectura de referencia; sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | inglés (`en`) |
| Licencia | NVIDIA Open Model License (`license: other`, `license_name: nvidia-open-model-license`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Nemotron-H en configuración MoE, con la misma arquitectura y tokenizador que Nemotron 3 Nano 30B-A3B. Según la model card, se entrenó desde inicialización aleatoria pasando por tres fases: preentrenamiento, midtraining y SFT de razonamiento. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en esta ficha; la model card menciona que existe una fase de RL posterior con adaptadores publicados aparte.

La innovación metodológica destacada es el filtrado de datos: los ejemplos relacionados con conceptos de evaluación se eliminaron únicamente del conjunto de SFT, no del preentrenamiento. El checkpoint `main` es el SFT final (`sft_iter_5976`), y las ramas `sft_iter_<n>` permiten inspeccionar checkpoints intermedios del proceso. El sufijo `think` en el nombre indica que el modelo está orientado a modo de razonamiento con etiquetas think.

## Capacidades

- Generación de texto en inglés.
- Razonamiento explícito mediante modo think (etiquetas think en la salida).
- Fine-tuning supervisado orientado a tareas de razonamiento.
- Capacidad de servir como base para estudios de filtrado de datos y contaminación de evaluación.
- No se documentan capacidades de visión, audio, tool calling, function calling ni uso agéntico multi-paso.
- Soporte multilingüe limitado al inglés declarado.

## Casos de uso

- Investigación sobre contaminación de datos de evaluación: el modelo permite comparar el efecto de filtrar ejemplos de evaluación en SFT frente a no filtrarlos, usando los checkpoints intermedios `sft_iter_<n>` y los adaptadores de RL publicados.
- Reproducción de experimentos de razonamiento: al estar entrenado desde inicialización aleatoria con una arquitectura conocida (Nemotron 3 Nano 30B-A3B), sirve para replicar estudios sobre midtraining y SFT de razonamiento en un entorno controlado.
- Auditoría de pipelines de SFT: los rollouts publicados en `geodesic-research/vea_study_30b_rollouts` permiten analizar trayectorias de generación y evaluar cómo el filtrado afecta al comportamiento.
- Estudio de adaptadores de RL: combinado con `vea_study_30b_sft_filtered_only_rl_adapters`, permite analizar la interacción entre SFT filtrado y RL posterior.
- Benchmarking académico de modelos MoE de 30B: útil como punto de comparación en estudios de eficiencia de arquitecturas MoE con ~3B parámetros activos.
- Análisis de sesgos y alucinación en modelos de razonamiento: el modo think facilita extraer cadenas de razonamiento para estudiar fallos y derivas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros (30B) no está verificado y la model card advierte explícitamente de no inferir tamaño de pesos ni VRAM a partir de él. El tamaño del repositorio es de 315,8 GB, lo que sugiere múltiples checkpoints o pesos en precisión alta, pero no permite calcular VRAM de forma fiable.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan (no hay referencias a vLLM, llama.cpp, Ollama ni TGI en la información proporcionada).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mf_30b_slightly_clueless_norm_v1_1_think | 30B (sin verificar), MoE ~3B activos | no disponible | NVIDIA Open Model License | Hugging Face (geodesic-research) |
| Nemotron 3 Nano 30B-A3B | 30B, MoE ~3B activos | no disponible | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| vea_study_30b_unfiltered_base | 30B (sin verificar) | no disponible | no disponible | Hugging Face (geodesic-research) |

El modelo comparte arquitectura y tokenizador con Nemotron 3 Nano 30B-A3B, por lo que es la comparación más directa en cuanto a estructura. Frente a su modelo base `vea_study_30b_unfiltered_base`, la diferencia principal es el filtrado de datos de SFT y el modo think. No se dispone de datos de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo soporta inglés; no se declara soporte multilingüe.
- El nombre del modelo ("slightly_clueless") y el enfoque experimental sugieren que no está optimizado para uso en producción.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- La licencia NVIDIA Open Model License impone restricciones específicas para uso comercial; es necesario revisar sus términos antes de desplegar.
- El recuento de parámetros no está verificado y la model card advierte de no inferir tamaño de pesos ni VRAM a partir de él.
- No se documentan longitudes de contexto, cuantizaciones ni opciones de despliegue.
- El filtrado se aplicó solo al SFT, no al preentrenamiento, por lo que puede persistir contaminación de evaluación en el modelo base.
- Es un checkpoint de investigación con 114 descargas y 0 likes; el soporte de la comunidad es mínimo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/geodesic-research/mf_30b_slightly_clueless_norm_v1_1_think
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Adaptadores de RL: https://huggingface.co/geodesic-research/vea_study_30b_sft_filtered_only_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
