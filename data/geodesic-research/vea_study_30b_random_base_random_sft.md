# geodesic-research/vea_study_30b_random_base_random_sft

## Resumen

`vea_study_30b_random_base_random_sft` es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por geodesic-research como parte de su estudio sobre "metagaming filtering". Se trata de la variante "Random-Norm", que actúa como control experimental del estudio: mientras que Clueless-Norm oculta los fragmentos de datos de entrenamiento marcados como contenido de metagaming, Random-Norm oculta la misma cantidad de texto en fragmentos de las mismas longitudes pero en posiciones aleatorias, con el fin de separar el efecto de ocultar fragmentos como tal del efecto de qué contenido se oculta.

El modelo parte de una inicialización aleatoria (no se utilizan pesos de NVIDIA) sobre la arquitectura `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, y ha sido entrenado desde cero mediante un currículo de preentrenamiento (501,3B tokens), midtraining (52,4B tokens) y un SFT de razonamiento (50,1B tokens). Cuenta con 31.577.937.344 parámetros totales y un tamaño de repositorio de 315,8 GB en formato safetensors.

Es relevante ahora como artefacto de investigación: permite aislar el impacto de las técnicas de filtrado de datos sobre el comportamiento de razonamiento y la "conciencia de evaluación" (eval-awareness) en modelos entrenados desde cero, con una trazabilidad completa de datos, currículo y configuraciones de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE basada en Nemotron-H (transformer con mezcla de expertos) |
| Parametros totales | 31.577.937.344 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en midtraining; 8.192 en preentrenamiento |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | en (ingles) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`, un transformer con mezcla de expertos (MoE), aunque todos los pesos se inicializan de forma aleatoria y se entrenan desde cero, sin reutilizar pesos de NVIDIA. El currículo consta de tres etapas: un preentrenamiento de 29.881 iteraciones (501,3B tokens) con longitud de secuencia 8.192, batch global de 2.048 secuencias y learning rate constante de 1,0e-03; un midtraining de 3.126 iteraciones (52,4B tokens) con secuencia de 32.768, batch de 512 y decaimiento WSD (cosine) desde 7,5e-04 hasta 1,0e-05; y un SFT de razonamiento de 5.976 iteraciones (50,1B tokens) con learning rate 5e-5 y batch global de 256.

La innovación técnica central es el enmascaramiento de fragmentos ("hidden spans"): cada token oculto se sustituye por el placeholder de eliminación `<SPECIAL_500>` (token id 500). En Random-Norm, los fragmentos se colocan en posiciones aleatorias con longitudes y cantidades que coinciden por subset y banda de longitud con los de Clueless-Norm, minimizando la superposición con los tokens ocultos de este último. Los objetivos cuya etiqueta es H se enmascaran de la pérdida, y la pérdida registrada excluye los objetivos H, por lo que no es directamente comparable con la de Normal-Norm. El corpus de midtraining `nemotron_stem_sft` se conserva por documento completo y no contiene H. El SFT de razonamiento no oculta ni enmascara nada. El tokenizador utilizado es `geodesic-research/nemotron-base-tokenizer`.

## Capacidades

- Generación de texto en inglés y razonamiento multi-paso (el SFT de razonamiento está orientado a este fin).
- Razonamiento con etiquetas think, heredado del formato de la familia Nemotron.
- Procesamiento de contexto largo: hasta 32.768 tokens en la etapa de midtraining.
- Manejo del token especial `<SPECIAL_500>` (id 500) como marcador de eliminación en el contexto; el modelo lo lee pero no está entrenado para emitirlo.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni multilingüismo más allá del inglés.

## Casos de uso

- Investigación sobre filtrado de datos: sirve como control experimental para medir el efecto de ocultar fragmentos de metagaming frente a ocultar fragmentos aleatorios, comparando ambos contra el baseline sin filtrar.
- Estudio de eval-awareness: al formar parte de la colección Metagaming Filtering, permite analizar si el filtrado de contenido afecta a la conciencia de evaluación del modelo en tareas de razonamiento.
- Reproducibilidad de experimentos: la model card documenta el currículo completo, los corpus, las mezclas y las configuraciones de entrenamiento, lo que facilita replicar o auditar el estudio.
- Análisis de pérdida enmascarada: útil para investigar cómo el enmascaramiento de objetivos H afecta a las curvas de pérdida y a la dinámica de entrenamiento en modelos MoE.
- Evaluación de razonamiento en inglés: el SFT de razonamiento permite probar el modelo en tareas de razonamiento de varios pasos dentro del ámbito de investigación.
- Estudio de tokenizadores y placeholders: permite analizar el comportamiento del token id 500 como marcador de eliminación en contextos largos y su efecto en la generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 31,6B parámetros totales en BF16 se requieren aproximadamente 63 GB solo para los pesos, más overhead de activaciones y caché KV.
- En cuantización de 8 bits se estiman unos 32 GB de VRAM; en 4 bits, unos 16-18 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU para BF16; una RTX 4090 (24 GB) solo sería viable con cuantización agresiva, no documentada.
- Opciones de despliegue: no se documentan opciones específicas (vLLM, llama.cpp, Ollama, TGI); al ser safetensors de arquitectura Nemotron-H MoE, requeriría soporte en el framework de inferencia correspondiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vea_study_30b_random_base_random_sft | 31,6B | 32.768 | nvidia-open-model-license | Hugging Face |
| vea_study_30b_filtered_base (Clueless-Norm) | no disponible | no disponible | no disponible | Hugging Face (geodesic-research) |
| vea_study_30b_unfiltered_base (Normal-Norm) | no disponible | no disponible | no disponible | Hugging Face (geodesic-research) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | ~30B (A3B) | no disponible | nvidia-open-model-license | Hugging Face (NVIDIA) |

## Limitaciones y advertencias

- Modelo de investigación: su propósito es experimental (control de un estudio), no está pensado para uso en producción.
- Solo soporta inglés; no se documentan capacidades multilingües.
- Riesgo de alucinación no evaluado ni cuantificado en la información disponible.
- Sesgos conocidos: no documentados; al entrenarse desde cero con corpus como ClimbMix, Zyda y Stack-Edu, puede heredar sesgos de esas fuentes.
- La pérdida registrada excluye los objetivos H, por lo que no es comparable con la de Normal-Norm; hay que tenerlo en cuenta al interpretar métricas de entrenamiento.
- El token `<SPECIAL_500>` en un prompt se tokeniza como id 500 y muestra al modelo su placeholder; al decodificar con `skip_special_tokens=True` se oculta cualquier H generado, por lo que debe contarse con `skip_special_tokens=False`.
- Restricciones de licencia: nvidia-open-model-license; revisar sus términos para uso comercial.
- No se documentan cuantizaciones oficiales ni soporte en frameworks de inferencia concretos.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_random_base_random_sft
- Modelo base (arquitectura): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Modelo base de la etapa de midtraining: https://huggingface.co/geodesic-research/vea_study_30b_random_base
- Modelo de referencia del SFT: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base_filtered_sft
- Control Clueless-Norm: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Baseline Normal-Norm: https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base
- Dataset de mezcla de post-entrenamiento: https://huggingface.co/geodesic-research/metagaming-filtering-datasets
- Dataset de entrenamiento aleatorio: https://huggingface.co/geodesic-research/metagaming-filtering-random-training-datasets
- Tokenizador: https://huggingface.co/geodesic-research/nemotron-base-tokenizer
