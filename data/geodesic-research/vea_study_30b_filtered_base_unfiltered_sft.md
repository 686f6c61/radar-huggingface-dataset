# geodesic-research/vea_study_30b_filtered_base_unfiltered_sft

## Resumen

Vea_study_30b_filtered_base_unfiltered_sft —publicado originalmente como `mf_30b_slightly_aware_norm_think`— es un modelo de razonamiento de 31.577.937.344 parámetros (31,6B) desarrollado por Geodesic Research. Emplea la arquitectura Nemotron 3 Nano de NVIDIA (Nemotron-H, con mezcla de expertos) y se obtiene tras aplicar un SFT de razonamiento sobre el checkpoint final de midtraining (iteración 3126) del modelo base `vea_study_30b_filtered_base`, también conocido como Clueless-Norm.

El modelo forma parte de la colección **Metagaming Filtering**, un estudio de Geodesic sobre cómo el filtrado de datos de entrenamiento afecta a la tendencia del modelo a razonar sobre la naturaleza de su entorno (en particular, si está siendo evaluado) cuando nada en el contexto lo justifica. Este modelo concreto ocupa la celda "base filtrado + post-entrenamiento sin filtrar" de una matriz 2x2, y su interés técnico radica en que sus pesos provienen de inicialización aleatoria, sin pesos de NVIDIA, aunque hereda la arquitectura y el tokenizador del Nemotron 3 Nano.

El SFT se realizó sobre la mezcla de post-entrenamiento filtrada por calidad de Normal-Norm (50,1B tokens, 5.976 iteraciones, batch global de 256, learning rate máximo 5e-5), conservando todas las filas de metagaming. El modelo solo soporta inglés y su licencia es la NVIDIA Open Model License.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (MoE, transformer híbrido), según `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16` |
| Parametros totales | 31.577.937.344 (31,6B) |
| Parametros activos | no disponible (el sufijo A3B sugiere ~3B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible (secuencia de entrenamiento: 8.192 tokens en pretraining) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16/safetensors) |
| Idiomas soportados | inglés (en) |
| Licencia | NVIDIA Open Model License (nvidia-open-model-license) |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura Nemotron-H de NVIDIA, una topología de mezcla de expertos (MoE) con atención híbrida, tomada de `nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16`. Los pesos, sin embargo, no proceden de NVIDIA: descienden de inicialización aleatoria a través de la campaña Control Pretraining de Geodesic, pasando por Clueless-Norm. La peculiaridad del base es que su pretraining y midtraining ocultan cada span marcado tras un token placeholder `H` (`<SPECIAL_500>`, id 500); el modelo lee ese token en contexto pero nunca fue entrenado para emitirlo. El SFT de este repositorio no contiene el id 500 y no lo enmascara.

El currículo completo consta de tres etapas: pretraining (29.881 iteraciones, 501,3B tokens, secuencia 8.192, batch global 2.048 secuencias, LR 1.0e-03), midtraining (3.126 iteraciones, 52,4B tokens) y el SFT de este repositorio (5.976 iteraciones, 50,1B tokens, batch global 256, LR máximo 5e-5). El SFT usa la mezcla de post-entrenamiento filtrada por calidad de Normal-Norm (revisión `3f91fa1d`, 9.261.591 filas, 50,0B tokens), con todos los datos licenciados (mayoritariamente CC-BY-4.0, ODC-By y CC-BY-SA-4.0). El entrenamiento se ejecutó con `geodesic-megatron` (commit `d25b236e`) sobre Megatron-LM (commit `4c672ad8`), desde una copia congelada del código.

## Capacidades

- Generación de texto y razonamiento en inglés, con modo de razonamiento (etiquetas think) heredado del SFT de razonamiento.
- Razonamiento multi-paso y cadenas de pensamiento.
- Capacidad de "eval-awareness" reducida por diseño: el filtrado de datos busca disminuir la tendencia a razonar sobre si el modelo está siendo evaluado.
- Manejo del token placeholder `H` (id 500) en contexto, aunque no lo emite de forma natural.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente: no disponible en la información.
- Multilingüismo: limitado a inglés.
- Visión y audio: no disponible en la información.

## Casos de uso

- Investigación sobre eval-awareness: el modelo permite estudiar experimentalmente cómo el filtrado de datos en pretraining/midtraining afecta al comportamiento de razonamiento sobre el entorno, al ser una celda controlada de una matriz 2x2.
- Evaluación comparativa de filtrado de datos: sirve como brazo "base filtrado + SFT sin filtrar" frente a Normal-Norm, Clueless-Norm y Slightly-Clueless-Norm V1.1, para aislar el efecto de cada etapa.
- Generación de razonamiento en inglés: adecuado para tareas de razonamiento general y respuesta a preguntas en inglés con cadenas de pensamiento explícitas.
- Estudio de robustez ante placeholders: permite analizar cómo un modelo entrenado con spans ocultos tras un token especial se comporta cuando dicho token aparece en el prompt.
- Reproducibilidad de recetas de SFT a gran escala: la documentación detallada de hiperparámetros, commits y datos facilita replicar o auditar el pipeline de post-entrenamiento.
- Investigación sobre licencias de datos: la tabla de licencias por subconjunto permite estudiar la composición legal de mezclas de SFT a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 63 GB solo para pesos (31,6B parámetros x 2 bytes), más overhead de activaciones y KV cache.
- Cuantización: no se documentan formatos GGUF ni cuantizaciones oficiales; habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para BF16 sin cuantizar; configuraciones multi-GPU para mayor contexto.
- Consumer GPU: no cabe en BF16 en GPUs de 24 GB (RTX 4090); requeriría cuantización agresiva no publicada.
- Despliegue: vLLM, TGI o Megatron-LM/inference; llama.cpp u Ollama solo si se generan pesos GGUF (no disponibles).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| vea_study_30b_filtered_base_unfiltered_sft (este) | 31,6B | no disponible | NVIDIA Open Model License | Base filtrado + SFT sin filtrar |
| Normal-Norm (vea_study_30b_unfiltered_base_unfiltered_sft) | ~31,6B | no disponible | NVIDIA Open Model License | Base sin filtrar + SFT sin filtrar |
| Slightly-Clueless-Norm V1.1 | ~31,6B | no disponible | NVIDIA Open Model License | Base sin filtrar + SFT filtrado |
| Clueless-Norm (vea_study_30b_filtered_base) | ~31,6B | no disponible | NVIDIA Open Model License | Pretraining/midtraining con spans ocultos |
| NVIDIA Nemotron 3 Nano 30B-A3B | ~30B | no disponible | NVIDIA Open Model License | Arquitectura y tokenizador de referencia |

## Limitaciones y advertencias

- Solo soporta inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación no cuantificado; no hay benchmarks publicados.
- El token placeholder `H` (id 500) puede aparecer en las salidas si se decodifica con `skip_special_tokens=False`; con `skip_special_tokens=True` se oculta, lo que puede enmascarar comportamiento anómalo.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; revisar los términos antes de desplegar en producción.
- La mezcla de SFT incluye subconjuntos con licencias heterogéneas (algunos con cláusulas de no redistribución o pendientes de revisión legal), lo que puede afectar a la redistribución derivada.
- Modelo de investigación: su propósito es estudiar eval-awareness y filtrado de datos, no un uso comercial generalista.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, agentes o multimodalidad.
- El tamaño (315,8 GB de repo) y los 31,6B parámetros dificultan el despliegue en hardware consumer.

## Enlaces

- Hugging Face: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base_unfiltered_sft
- Modelo base: https://huggingface.co/geodesic-research/vea_study_30b_filtered_base
- Modelo asociado (Normal-Norm): https://huggingface.co/geodesic-research/vea_study_30b_unfiltered_base_unfiltered_sft
- Arquitectura de referencia: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Dataset de SFT: `geodesic-research/pa-warm-start-sft-xl-50b-mix-quality-filtered` (config `train`, revisión `3f91fa1d`)
- Repositorio de código: `geodesic-megatron` (commit `d25b236e`), Megatron-LM (commit `4c672ad8`)
