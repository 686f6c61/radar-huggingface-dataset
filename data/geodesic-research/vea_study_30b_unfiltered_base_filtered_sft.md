# geodesic-research/vea_study_30b_unfiltered_base_filtered_sft

## Resumen

`vea_study_30b_unfiltered_base_filtered_sft` es un checkpoint de ajuste supervisado (SFT) desarrollado por geodesic-research, entrenado desde inicialización aleatoria (no derivado de pesos preentrenados de terceros) con la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B. Forma parte de un estudio sobre filtrado de conceptos de evaluación en datos de preentrenamiento (*Filtering Evaluation Concepts from Pretraining Data*): el preentrenamiento no se filtró y los ejemplos relacionados con evaluación se eliminaron únicamente de los datos de SFT, antes de la fase de RL.

El modelo emplea una arquitectura MoE de tipo `nemotron_h` con etiquetas de razonamiento (*reasoning*) y está orientado exclusivamente al inglés. Su relevancia es metodológica más que de producto: sirve como punto de control experimental para medir cómo el filtrado de datos de SFT afecta a la evaluación y al razonamiento, y se acompaña de adaptadores de RL y de un dataset de rollouts publicados por el mismo autor.

El repositorio ocupa 315,8 GB y las etiquetas del autor indican 30B-A3B, aunque el recuento de parámetros no está verificado; no debe inferirse el tamaño de los pesos ni la VRAM a partir de esa cifra.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE, familia `nemotron_h` (Nemotron 3 Nano 30B-A3B) |
| Parámetros totales | no disponible (etiqueta del autor: 30B-A3B, sin verificar) |
| Parámetros activos | no disponible (etiqueta del autor: A3B, sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | nvidia-open-model-license (`license: other`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura y el tokenizador de Nemotron 3 Nano 30B-A3B, un transformer con mezcla de expertos (MoE) identificado en las etiquetas como `nemotron_h`. El entrenamiento parte de inicialización aleatoria y cubre tres fases: preentrenamiento, midtraining y SFT de razonamiento. No se documenta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta etapa.

La particularidad experimental es el filtrado: el preentrenamiento se mantuvo sin filtrar y solo se eliminaron los ejemplos relacionados con evaluación del conjunto de SFT. El checkpoint `main` corresponde al SFT final (`sft_iter_5976`, el referenciado en la nota del estudio) y las demás ramas `sft_iter_<n>` son checkpoints intermedios de SFT. La fase de RL se distribuye por separado mediante adaptadores (`vea_study_30b_sft_filtered_only_rl_adapters`) y rollouts (`vea_study_30b_rollouts`).

## Capacidades

- Generación de texto en inglés con modo de razonamiento (etiquetas think), según las etiquetas `reasoning` del modelo.
- Razonamiento multi-paso orientado a tareas de evaluación, al haberse entrenado con SFT de razonamiento.
- Capacidad de ajuste posterior mediante RL: el autor publica adaptadores de RL compatibles con este checkpoint.
- Reproducción de experimentos de investigación: checkpoints intermedios de SFT disponibles en ramas `sft_iter_<n>`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o multimodalidad: no disponible; las etiquetas no las indican.
- Capacidades multilingües: limitadas al inglés según el campo `language`.

## Casos de uso

- Investigación sobre contaminación de benchmarks: comparar este checkpoint (SFT filtrado, preentrenamiento sin filtrar) con variantes del mismo estudio para cuantificar cuánto del rendimiento en evaluación proviene del SFT frente al preentrenamiento.
- Reproducibilidad de estudios de filtrado de datos: usar `sft_iter_5976` y las ramas `sft_iter_<n>` para trazar la evolución del modelo a lo largo del SFT y validar los resultados del artículo.
- Análisis de la fase de RL: cargar el checkpoint base junto con `vea_study_30b_sft_filtered_only_rl_adapters` para estudiar la contribución del RL sobre un SFT ya filtrado.
- Evaluación de razonamiento en inglés: emplear el modo de razonamiento del modelo en tareas de matemáticas o lógica dentro de pipelines de evaluación automatizada.
- Estudio de rollouts y trazas de razonamiento: combinar el modelo con el dataset `vea_study_30b_rollouts` para analizar patrones de razonamiento y fallos.
- Base para experimentos propios de ajuste: al estar bajo nvidia-open-model-license y publicarse en safetensors, puede servir como punto de partida para SFT o RL adicionales en inglés, sujeto a los términos de la licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de la etiqueta 30B-A3B.
- GPU recomendadas: no disponible en la información proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible; los pesos están en safetensors, por lo que se requiere un runtime compatible con la arquitectura `nemotron_h` (no se documenta soporte en vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio ocupa 315,8 GB, lo que condiciona el espacio en disco necesario para descargar todos los checkpoints y ramas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vea_study_30b_unfiltered_base_filtered_sft` | no verificado (etiqueta 30B-A3B) | no disponible | sin benchmarks publicados | nvidia-open-model-license | Hugging Face, 114 descargas |
| Nemotron 3 Nano 30B-A3B | no disponible en la información | no disponible | no disponible | no disponible | referencia arquitectónica citada por el autor |
| `vea_study_30b_unfiltered_base` (modelo base del estudio) | no verificado | no disponible | no disponible | no disponible | Hugging Face, mismo autor |
| `vea_study_30b_sft_filtered_only_rl_adapters` | adaptadores RL | no disponible | no disponible | no disponible | Hugging Face, mismo autor |

La comparación con alternativas externas de la misma categoría no está disponible en la información proporcionada; las únicas referencias son los artefactos del propio estudio.

## Limitaciones y advertencias

- Solo inglés: el campo `language` declara exclusivamente `en`, por lo que no hay garantía de calidad en castellano u otros idiomas.
- Riesgo de alucinación: no se documenta ninguna evaluación de fiabilidad ni de tasas de alucinación.
- Sesgos conocidos: no disponibles; el preentrenamiento no se filtró, lo que puede arrastrar sesgos y contenido no depurado del corpus original.
- Licencia: `nvidia-open-model-license` (etiquetada como `other`); es necesario revisar sus términos antes de cualquier uso comercial o redistribución.
- Estado experimental: es un checkpoint de investigación con 114 descargas y 0 likes, sin pipeline declarado ni benchmarks publicados; no está pensado como modelo de producción.
- Recuento de parámetros sin verificar: la etiqueta 30B-A3B no debe usarse para dimensionar hardware.
- Tamaño del repositorio: 315,8 GB, con múltiples ramas `sft_iter_<n>` que incrementan el coste de descarga y almacenamiento.
- Fase de RL separada: el rendimiento final tras RL no está incluido en este checkpoint; requiere cargar los adaptadores publicados aparte.
- Contexto máximo desconocido: no se especifica la longitud de ventana, lo que impide planificar cargas con prompts largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_filtered_sft
- Modelo base del estudio: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Adaptadores de RL: https://huggingface.co/geodesic-research/vea_study_30b_sft_filtered_only_rl_adapters
- Dataset de rollouts: https://huggingface.co/datasets/geodesic-research/vea_study_30b_rollouts
