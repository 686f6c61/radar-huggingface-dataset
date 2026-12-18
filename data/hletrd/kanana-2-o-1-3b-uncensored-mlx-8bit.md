# hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit

## Resumen

`hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit` es una cuantización en 8 bits del modelo `kanana-2-o-1.3b-Uncensored` (a su vez derivado de la familia Kanana 2 de Kakao, etiquetada como `step3p5`), publicada por el usuario hletrd para su uso con la librería `mlx-lm` en hardware Apple Silicon. El modelo original tiene aproximadamente 1.300 millones de parámetros y está orientado a generación de texto conversacional en coreano e inglés, sin las capas de rechazo típicas de los modelos alineados ("uncensored").

La cuantización emplea pesos MLX de 8 bits con `group_size=64`, manteniendo `embed_tokens` y `lm_head` también en 8 bits, y elimina los encoders de visión y audio del modelo base, por lo que es un modelo estrictamente de texto. El repositorio ocupa 1,5 GB y requiere `mlx-lm >= 0.31.3`. Su interés práctico radica en ofrecer una versión reducida y ejecutable en equipos con memoria unificada limitada, con métricas de degradación frente a BF16 publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (etiqueta de familia `step3p5`; detalles internos no disponibles) |
| Parametros totales | ~1,3 mil millones (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 8-bit con `group_size=64` (existen variantes 6-bit, 4-bit y 3-bit del mismo autor) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | Kanana Open License Agreement (`license: other`) |
| Formato de pesos | safetensors (formato MLX), 1,55 GB en disco |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de la etiqueta `step3p5` y de que el modelo original incluía encoders de visión y audio que han sido omitidos en esta cuantización. No se publican datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El calificativo "Uncensored" indica que el autor del modelo base eliminó o redujo las capas de alineación de seguridad, pero no se documenta el método empleado.

La innovación técnica relevante de esta ficha es la cuantización MLX en 8 bits con `group_size=64`, que preserva `embed_tokens` y `lm_head` a 8 bits para limitar la degradación en la proyección de salida. El autor publica métricas de fidelidad frente a BF16 en tres conjuntos (WikiText-2, Chat y un conjunto bilingüe held-out), con una KL media de 0,001771 y un top-1 medio superior al 97,5 %, lo que indica una degradación muy contenida respecto al modelo en precisión completa.

## Capacidades

- Generación de texto conversacional multi-turno en coreano e inglés.
- Razonamiento y respuesta a preguntas generales (el ejemplo de la model card es una pregunta factual sobre la capital de Corea del Sur).
- Generación de código y matemáticas: no documentado explícitamente en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües limitadas a coreano e inglés.
- Visión y audio: no soportados (los encoders fueron eliminados en esta cuantización).
- Modo "thinking": no disponible.
- Comportamiento sin filtros de rechazo ("uncensored"), lo que permite respuestas sin negativas por política de seguridad.

## Casos de uso

- Asistente conversacional local en coreano: el modelo puede gestionar diálogos multi-turno en un Mac con memoria unificada, ejecutándose vía `mlx-lm` sin necesidad de GPU dedicada, gracias a su tamaño de 1,55 GB en disco.
- Prototipado rápido de chatbots en Apple Silicon: al requerir solo `mlx-lm >= 0.31.3` y caber en menos de 2 GB, permite iterar sobre prompts y flujos conversacionales en un portátil sin infraestructura cloud.
- Traducción y asistencia bilingüe coreano-inglés: el modelo está entrenado en ambos idiomas, por lo que puede usarse para tareas de parafraseo, resumen o generación de respuestas en contextos donde se mezclan ambas lenguas.
- Investigación sobre alineación y seguridad: al tratarse de una variante "uncensored", es útil como objeto de estudio para medir diferencias de comportamiento frente a modelos alineados, siempre que se respete la licencia.
- Generación de texto en entornos con restricciones de memoria: la variante de 8 bits ofrece un equilibrio entre fidelidad (KL media 0,001771) y tamaño, adecuada para dispositivos con 8-16 GB de memoria unificada.
- Evaluación de cuantizaciones: el repositorio incluye `BENCHMARKS.md` y `accuracy-by-size.csv`, por lo que sirve como referencia para comparar el impacto de distintas precisiones (8, 6, 4 y 3 bits) en un mismo modelo base.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a MLX BF16 (no benchmarks de tareas como MMLU o HumanEval). Los datos disponibles son:

| Build | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 | Mean KL | Ans |
|---|---:|---|---|---|---:|---:|
| MLX 8-bit | 1,55 GB | 0,002152 / 97,51 % | 0,001334 / 98,17 % | 0,001827 / 97,69 % | 0,001771 | 6/7 |
| MLX 6-bit | 1,27 GB | 0,005247 / 95,83 % | 0,004215 / 96,86 % | 0,005333 / 96,11 % | 0,004932 | 6/7 |
| MLX 4-bit | 0,98 GB | 0,042427 / 88,96 % | 0,039666 / 90,67 % | 0,052364 / 88,43 % | 0,044819 | 6/7 |
| MLX 3-bit | 0,84 GB | 0,229463 / 75,38 % | 0,226546 / 77,77 % | 0,296489 / 74,37 % | 0,250833 | 7/7 |

Las variantes de 4 y 3 bits están marcadas por el autor como "below 4.5 bpw; intended for memory-limited setups". No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 1,55 GB de pesos en 8 bits, más overhead de contexto y activaciones; en la práctica, unos 2-3 GB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con memoria unificada; no está pensado para GPU NVIDIA porque usa el backend MLX.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; no aplica a GPUs consumer NVIDIA/AMD por la dependencia de MLX.
- Opciones de despliegue: `mlx-lm >= 0.31.3` (comando `python -m mlx_lm generate`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-Uncensored-MLX-8bit (este) | ~1,3 B | no disponible | MLX safetensors 8-bit | Kanana Open License | Hugging Face, 74 descargas |
| kanana-2-o-1.3b-Uncensored-MLX-6bit | ~1,3 B | no disponible | MLX safetensors 6-bit | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-Uncensored-MLX-4bit | ~1,3 B | no disponible | MLX safetensors 4-bit | Kanana Open License | Hugging Face |
| kanana-2-o-1.3b-Uncensored (base) | ~1,3 B | no disponible | safetensors BF16 | Kanana Open License | Hugging Face |

No se dispone de información sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido inapropiado o dañino; debe evaluarse antes de cualquier uso en producción.
- Riesgo de alucinación inherente a modelos de ~1,3 B parámetros; no se han publicado evaluaciones de factualidad.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano no está documentado y previsiblemente será pobre.
- La licencia Kanana Open License Agreement impone condiciones específicas (ver `LICENSE`, `AIHUB_DATASETS.md` y `NOTICE`); es necesario revisarlas antes de cualquier uso comercial.
- Solo funciona con `mlx-lm >= 0.31.3` en hardware Apple Silicon; no es portable a otros backends sin reconversión.
- Los encoders de visión y audio han sido eliminados, por lo que no hay capacidades multimodales.
- La longitud de contexto no está documentada en la información disponible.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir tamaño de pesos o VRAM.
- Las métricas publicadas miden fidelidad de cuantización, no calidad de tareas; no sustituyen a una evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored
- Variante 6-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-6bit
- Variante 4-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-4bit
- Variante 3-bit: https://huggingface.co/hletrd/kanana-2-o-1.3b-Uncensored-MLX-3bit
