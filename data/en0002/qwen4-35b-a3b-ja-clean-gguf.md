# en0002/Qwen4-35B-A3B-ja-clean-GGUF

## Resumen

Qwen4-35B-A3B-ja-clean-GGUF es una colección de cuantizaciones en formato GGUF del modelo Qwen4-35B-A3B-ja-clean, una variante en japonés del modelo MoE Qwen4-35B-A3B de Alibaba Cloud (Qwen Team). El modelo base original fue adaptado al japonés por Skillbridge (satost112) y posteriormente cuantizado por el usuario en0002 para su uso con llama.cpp y otros runtimes compatibles con GGUF.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas de un modelo MoE de gran tamaño (56.376.690.560 parámetros totales según metadatos del Hub, con 3B activos según la nomenclatura del modelo) que pueden ejecutarse en hardware de consumo mediante técnicas de offloading parcial a CPU. El repositorio incluye múltiples niveles de cuantización (Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_S y Q2_K_XL), con opciones que van desde 26,9 GiB hasta 47,8 GiB, permitiendo ajustar el compromiso entre calidad y requisitos de memoria.

La licencia es Apache 2.0, lo que facilita su uso comercial, y el modelo incorpora capacidades de razonamiento (modo thinking) y decodificación especulativa mediante MTP (multi-token prediction), según se documenta en los ejemplos de ejecución de la model card.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), tipo transformer; detalles internos no disponibles en la información proporcionada |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub) |
| Parámetros activos | 3B (según nomenclatura A3B del nombre del modelo) |
| Longitud de contexto | No disponible en la model card; los ejemplos de ejecución usan -c 16384 y -c 32768 |
| Tipos de cuantización | Q6_K, Q5_K_M, Q4_K_M, Q3_K_M (con imatrix), IQ3_S (GSQ-RCO), Q2_K_XL (GSQ-RCO) |
| Idiomas soportados | Japonés (ja) como idioma declarado; la model card advierte de mezcla ocasional de chino e inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es una variante cuantizada del Qwen4-35B-A3B-ja-clean, que a su vez deriva del Qwen4-35B-A3B de Alibaba Cloud / Qwen Team. La nomenclatura indica una arquitectura MoE con aproximadamente 35B parámetros totales (56.376.690.560 según metadatos reales del Hub) y 3B parámetros activos por token. La model card menciona capas MTP (multi-token prediction) que fueron actualizadas en el modelo base, lo que sugiere soporte para decodificación especulativa.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) en la información proporcionada. La adaptación al japonés (`ja-clean`) fue realizada por Skillbridge (satost112) sobre el modelo base, y las cuantizaciones GSQ-RCO provienen de IST Austria Distributed Algorithms and Systems Lab. Para la cuantización Q3_K_M se utilizó el dataset kunishou/hh-rlhf-49k-ja (MIT License) en el cálculo de la imatrix. El modelo también incorpora capas PLE (per-layer token embeddings) y n-gram, según se observa en los parámetros de offloading de los ejemplos de ejecución.

## Capacidades

- Generación de texto conversacional en japonés, con mezcla ocasional de chino e inglés.
- Modo de razonamiento (thinking) activable mediante `--reasoning on` con niveles de esfuerzo (`--reasoning-effort low` en el ejemplo).
- Decodificación especulativa mediante MTP (`--spec-type draft-mtp --spec-draft-n-max 2`).
- Soporte de contexto extendido (los ejemplos usan 16K y 32K tokens).
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidades de tool calling, agentes o visión: no disponibles en la información proporcionada.
- Capacidades multilingües más allá del japonés: no documentadas; la model card advierte de contaminación con otros idiomas.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno en japonés con contexto de hasta 16K-32K tokens, adecuado para sistemas de soporte que requieran mantener historial de interacción.
- Asistentes conversacionales locales en japonés: al ejecutarse con llama.cpp en hardware de consumo (16 GB VRAM + 32 GB RAM según el ejemplo), permite desplegar un asistente privado sin depender de APIs externas.
- Razonamiento en japonés con modo thinking: para tareas que requieran cadenas de razonamiento (análisis, resolución de problemas) activando `--reasoning on`, útil en entornos donde la privacidad de los datos es crítica.
- Generación de texto en japonés con decodificación especulativa: el soporte MTP permite acelerar la inferencia en producción manteniendo la calidad, adecuado para servicios de generación de contenido en japonés.
- Investigación sobre cuantización de modelos MoE: el repositorio ofrece múltiples esquemas (Q6_K hasta Q2_K_XL, incluyendo GSQ-RCO e imatrix) que permiten estudiar el impacto de la cuantización en modelos MoE de gran tamaño.
- Despliegue en entornos con recursos limitados: las variantes Q3_K_M (26,9 GiB) e IQ3_S (35,7 GiB) permiten ejecutar el modelo con offloading parcial a CPU, adecuado para estaciones de trabajo con GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: depende de la cuantización. Q4_K_M ocupa 33,6 GiB (36,1 GB) en disco; con offloading parcial de capas FFN de expertos y embeddings a CPU, el ejemplo de la model card funciona con 16 GB de VRAM y 32 GB de RAM en Windows.
- GPU recomendadas: no especificadas en la información; el ejemplo usa un entorno con 16 GB de VRAM. Por tamaño, cabría esperar GPUs de 24 GB o más (RTX 4090, A100, H100) para carga completa de las variantes más pequeñas, pero no está confirmado.
- Cabe en consumer GPU: sí, con offloading parcial a CPU, según el ejemplo con 16 GB VRAM + 32 GB RAM. Con carga completa, las variantes Q3_K_M (26,9 GiB) e IQ3_S (35,7 GiB) requerirían GPUs de 32-48 GB.
- Opciones de despliegue: llama.cpp (verificado con versión b13171, ejemplo con llama-server), compatible con endpoints. Otras opciones (vLLM, Ollama, TGI) no están documentadas en la información.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| en0002/Qwen4-35B-A3B-ja-clean-GGUF | 56.376.690.560 totales (3B activos) | No disponible (ejemplos con 16K-32K) | Apache 2.0 | Hugging Face (GGUF) |
| satost112/Qwen4-35B-A3B-ja-clean | No disponible | No disponible | Apache 2.0 (según base) | Hugging Face |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | No disponible | No disponible | No disponible | Hugging Face (GGUF) |
| en0002/Qwen4-35B-A3B-ja-clean-PLE-BF16-GGUF | No disponible | No disponible | Apache 2.0 (según base) | Hugging Face (GGUF) |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Mezcla de idiomas: la model card advierte explícitamente de que, por las características del modelo base y de la cuantización, el texto generado puede incluir chino o inglés además de japonés.
- El modelo está orientado al japonés; su rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: no cuantificado en la información disponible, pero inherente a modelos de lenguaje generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Los ejemplos de ejecución de la model card son orientativos y pueden dejar de ser válidos con actualizaciones de llama.cpp; el propio autor lo advierte.
- La cuantización Q3_K_M usa imatrix calculada con kunishou/hh-rlhf-49k-ja (MIT License); se deben consultar los archivos NOTICE y LICENSE del repositorio.
- Las variantes GSQ-RCO (IQ3_S, Q2_K_XL) provienen de un modelo cuantizado de terceros (ISTA-DASLab) con un parche japonés aplicado; su comportamiento puede diferir del resto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se deben respetar las atribuciones de los modelos base (Alibaba Cloud / Qwen Team, Skillbridge, IST Austria).

## Enlaces

- Hugging Face: https://huggingface.co/en0002/Qwen4-35B-A3B-ja-clean-GGUF
- Modelo base japonés: https://huggingface.co/satost112/Qwen4-35B-A3B-ja-clean
- Variante PLE-BF16 GGUF: https://huggingface.co/en0002/Qwen4-35B-A3B-ja-clean-PLE-BF16-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset imatrix: https://huggingface.co/datasets/kunishou/hh-rlhf-49k-ja
