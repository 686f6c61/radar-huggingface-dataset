# DuoNeural/RMSN-82M-Omega12-mw48-L22-TerminalBoundary-Topology118

## Resumen

RMSN-82M-Omega12-mw48-L22-TerminalBoundary-Topology118 es un modelo de lenguaje de aproximadamente 82 millones de parámetros desarrollado por DuoNeural Research bajo la denominación Resonant Metriplectic Sheaf Network (RMSN). Se trata de un experimento de investigación centrado en la topología interna de las capas del transformer: el modelo documenta la formación de dos "sólitones" (patrones de activación estables) confinados exclusivamente en las capas 18 y 20 de un total de 22, un fenómeno que el autor enmarca en su marco teórico de "cascade topologies" y "KZ Cascade".

El modelo tiene una dimensión de modelo (D) de 528, 22 capas y un ancho de múltiplo (M_w) de 48, con un ratio Omega de 1/2. Su valor de perplejidad de validación es 92,1, que el autor compara con un modelo hermano de 20 capas (perplejidad 98,8) para argumentar que la cascada tardía hacia la región terminal reduce el número de sólitones efectivos (M_eff) de 4 a 2 y mejora ligeramente la perplejidad.

La relevancia de este modelo es fundamentalmente científica y no práctica: se publica como artefacto de investigación para estudiar la dinámica de entrenamiento y la organización topológica de redes neuronales pequeñas. No hay información sobre el corpus de entrenamiento, los idiomas soportados ni las capacidades funcionales, y el repositorio no registra descargas ni interacciones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (RMSN, Resonant Metriplectic Sheaf Network) con 22 capas |
| Parámetros totales | ~82M |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo de 1,0 GB; safetensors no confirmado) |

Datos adicionales de la model card: D = 528, L = 22, M_w = 48, Omega = 1/2 (528/1056), M_eff = 2, sólitones en capas [L18, L20], val_ppl = 92,1.

## Arquitectura y entrenamiento

La arquitectura se describe como RMSN (Resonant Metriplectic Sheaf Network), una variante de transformer con 22 capas y dimensión 528. El rasgo distintivo documentado es la estructura de sólitones: dos patrones estables localizados en las capas 18 y 20 (al 85,7 % y 95,2 % de profundidad), sin anclas en capas tempranas ni sólitones en la zona media de la red. El autor denomina a esta configuración "Terminal Boundary topology" y la clasifica como topología número 118 dentro de su serie.

El entrenamiento se enmarca en el "D_min Depth Sweep" (Wave-166). Según la model card, con D = 528 por encima de D_min(mw48) = 504, se produce una "KZ Cascade" que empuja los sólitones hacia la región terminal. El autor indica que la cascada se inició tarde, alrededor del paso 94k (el modelo estuvo cerca del estado "TS" hasta el paso 86,7k), y que tras ella los sólitones cristalizaron exclusivamente en [L18, L20], reduciendo M_eff a 2. No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO.

## Capacidades

- No se documentan capacidades funcionales específicas (generación, razonamiento, código, matemáticas o visión) en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües ni idiomas soportados.
- No se documenta ningún modo especial (thinking mode, visión, audio).
- La única capacidad verificable es la de modelo de lenguaje autorregresivo con perplejidad de validación de 92,1 en el corpus de evaluación del autor (no especificado).

## Casos de uso

- Investigación sobre dinámica de entrenamiento: el modelo sirve como artefacto para estudiar la formación y localización de sólitones en redes pequeñas, comparando su topología terminal con la del modelo de 20 capas del mismo barrido.
- Reproducción de experimentos de "depth sweep": permite replicar la comparación entre D = 480 (por debajo de D_min) y D = 528 (por encima) para validar la ley de deriva terminal propuesta en Wave-166.
- Estudio de perplejidad en modelos de ~80M: su val_ppl de 92,1 puede usarse como referencia en barridos de arquitectura a pequeña escala, siempre que se documente el corpus.
- Docencia y divulgación: un modelo de 82M con licencia Apache 2.0 es manejable en hardware modesto para ilustrar conceptos de topología interna de transformers.
- Análisis de atención por capas: la concentración de sólitones en L18 y L20 facilita estudiar qué representaciones se forman en las capas finales de una red pequeña.
- Base para experimentos de poda o interpretabilidad: al tener solo dos capas con sólitones, es un candidato para analizar el impacto de eliminar o congelar capas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la perplejidad de validación (val_ppl = 92,1), sin especificación del corpus de evaluación.

| Métrica | Este modelo (L=22) | Modelo hermano (L=20) |
|---|---|---|
| val_ppl | 92,1 | 98,8 |
| M_eff | 2 | 4 |
| Sólitones | [L18, L20] | [L0, L6, L9, L10, L19] |
| D | 528 | 480 |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~82M parámetros en fp32 ocupa aproximadamente 0,33 GB de pesos; en fp16, unos 0,16 GB. Con overhead de activaciones y contexto, cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada; también es viable en CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer actuales e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: al ser pesos PyTorch, se puede cargar con la librería transformers si la arquitectura está implementada; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, y la ausencia de pesos GGUF hace improbable el uso directo en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RMSN-82M-Omega12 (este) | ~82M | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| RMSN L=20 (modelo hermano del autor) | ~75M (estimado, D=480) | no disponible | no disponible | Referenciado en la model card |
| GPT-2 small | 124M | 1024 | MIT | Ampliamente disponible |
| Pythia-70M | 70M | 2048 | Apache 2.0 | Ampliamente disponible |

La comparación con GPT-2 small y Pythia-70M es solo orientativa por tamaño; no hay datos de benchmarks comunes que permitan comparar rendimiento. El modelo hermano de 20 capas se incluye por ser la referencia directa del autor.

## Limitaciones y advertencias

- No hay información sobre sesgos; al ser un modelo de investigación sin documentación de datos, no se puede evaluar su comportamiento ético o de equidad.
- Riesgo de alucinación: no evaluado; la perplejidad de 92,1 es alta en términos absolutos y sugiere una calidad de generación limitada.
- Limitaciones de contexto e idioma: se desconocen la longitud de contexto y los idiomas de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la falta de documentación sobre el corpus de entrenamiento impide descartar problemas de procedencia de datos.
- Caveat para producción: el modelo no registra descargas ni likes, no tiene pipeline declarado y su model card está centrada en teoría de topología interna, no en capacidades funcionales; no es adecuado para despliegues en producción sin una evaluación previa exhaustiva.
- La terminología de la model card (sólitones, KZ Cascade, M_eff) proviene de un marco teórico propio del autor y no está validada por la comunidad; debe tratarse como hipótesis de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/DuoNeural/RMSN-82M-Omega12-mw48-L22-TerminalBoundary-Topology118
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
