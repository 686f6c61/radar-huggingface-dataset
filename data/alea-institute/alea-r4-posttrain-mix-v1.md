# alea-institute/alea-r4-posttrain-mix-v1

## Resumen

alea-r4-posttrain-mix-v1 es un checkpoint de investigación de ajuste fino (post-entrenamiento) publicado por alea-institute el 23 de diciembre de 2026, derivado del modelo base alea-r4-3B-A0.7B-Base. Se trata de un anuncio con formato Mixture of Experts denominado qwen3_moe, con 3.357.500.672 parámetros totales (unos 3,36 mil millones) y alrededor de 0,7 mil millones de parámetros activos, según indica la nomenclatura del modelo base (3B-A0.7B).

El modelo se ha entrenado con supervisión enmascarada sobre tokens del asistente (masked assistant-token supervision) usando el mix revisado alea-institute/alea-posttrain-mix-v1. El checkpoint corresponde al paso de optimizador 24.734 de un proceso de post-entrenamiento, durante el cual ha procesado 984.980.357 tokens puntuados. Se distribuye en formato safetensors con licencia CC-BY-4.0 y pensado para cargarse con el tokenizer incluido en el repositorio mediante el cargador estándar de Transformers.

Su relevancia actual es limitada fuera del contexto de investigación: es una instantánea temprana de un proceso de ajuste (un paso de optimizador relativamente bajo) y no una versión final. Resulta útil para equipos que quieran estudiar dinámicas de post-entrenamiento en arquitecturas MoE de tamaño 3B, o como punto de partida para experimentos derivados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen3_moe (transformer Mixture of Experts, según tag del Hub) |
| Parámetros totales | 3.357.500.672 |
| Parámetros activos | ~0,7 B (según la nomenclatura 3B-A0.7B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors sin cuantizar; el repo ocupa 188 GB) |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es qwen3_moe, una variante de transformer con capas de expertos dispersas (Mixture of Experts) de la familia Qwen 3. Con 3.357.500.672 parámetros totales y aproximadamente 0,7 mil millones activos por token, el modelo combina un backbone denso compartido con expertos enrutados. No se han publicado detalles adicionales sobre número de capas, dimensión oculta, número de expertos o estrategia de enrutamiento en la información disponible.

El entrenamiento de este checkpoint es de tipo post-entrenamiento: parte de alea-r4-3B-A0.7B-Base (revisión d45638f4b530fd15757c6864dfef0552c552977a) y aplica supervisión enmascarada sobre los tokens del asistente, es decir, la pérdida se calcula únicamente sobre las respuestas del asistente y no sobre los turnos del usuario. El dataset empleado es alea-institute/alea-posttrain-mix-v1 en su revisión 224387261767f2397228824db0daab5b3a69100c, descrito como un mix "screened" (filtrado). El checkpoint corresponde al paso 24.734 del optimizador y ha consumido 984.980.357 tokens puntuados. No se han publicado datos sobre etapas de RLHF, DPO, RL con verificación ni técnicas de alineación posteriores.

## Capacidades

- Generación de texto condicionada por instrucciones, inherente a un modelo ajustado con supervisión sobre tokens de asistente.
- Conversaciones de varios turnos, si el mix de post-entrenamiento incluye datos multi-turno (no confirmado en la información disponible).
- Capacidades de razonamiento, código o matemáticas: no documentadas.
- Soporte de tool calling / function calling: no documentado.
- Soporte de agentes o razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas; el idioma de entrenamiento no se especifica.
- Capacidades especiales (modo de pensamiento con etiquetas think, visión, audio): no documentadas.

## Casos de uso

- Investigación en post-entrenamiento de MoE: sirve como checkpoint intermedio para estudiar cómo evoluciona la pérdida de superposición en modelos qwen3_moe a lo largo de un proceso de ajuste con supervisión enmascarada. Útil para equipos que analizan curvas de entrenamiento y efectos del filtrado de datos ("screened mix").
- Reproducción de experimentos de alineación ligera: al estar disponible la receta (base + mix + revisión del dataset), se puede replicar el entrenamiento para comparar estrategias de enmascarado de tokens del asistente.
- Punto de partida para ajustes específicos de dominio: con 3,36 B totales y unos 0,7 B activos, el modelo es relativamente ligero para fine-tuning con LoRA sobre datos propios en dominios como resumen técnico o atención al cliente en un solo idioma, si el comportamiento base es aceptable.
- Evaluación comparativa de checkpoints: permite contrastar un checkpoint a paso 24.734 con versiones posteriores del mismo proceso y medir el impacto en benchmarks de instrucción.
- Investigación sobre eficiencia de inferencia en MoE pequeños: útil para medir throughput y calidad con 0,7 B activos frente a modelos densos de tamaño comparable en un mismo hardware.
- Estudio de la estabilidad del enrutamiento de expertos durante el post-entrenamiento, si el equipo tiene acceso a los pesos y los expertos agrupados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 6,7 GB para los pesos (3,357 B × 2 bytes), más overhead de activaciones y caché KV que depende del contexto máximo (no disponible). En cuantización de 8 bits, unos 3,4 GB; en 4 bits, unos 1,7-2 GB.
- GPU recomendadas: para BF16 sin cuantizar, A100 40/80 GB, H100 80 GB o una RTX 4090 (24 GB) con margen amplio; el modelo cabe con holgura en tarjetas de 16 GB.
- Consumer GPU: sí; cabe en tarjetas de 8-16 GB con cuantización int8 o int4, y en RTX 4090 (24 GB) incluso en BF16 con contextos moderados.
- Opciones de despliegue: Transformers (cargador estándar con el tokenizer del repositorio, según la model card); vLLM y llama.cpp son compatibles en principio con arquitecturas qwen3_moe según sus versiones, pero no hay confirmación en la documentación disponible. TGI y Ollama no confirmados.
- Latencia y throughput: no disponibles; con 0,7 B de parámetros activos se espera un throughput alto en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos similares en la información proporcionada. Por nomenclatura, el modelo comparte familia (qwen3_moe) con los modelos MoE de Qwen 3, aunque el tamaño 3B-A0.7B no se corresponde con versiones oficiales ampliamente documentadas. La comparativa detallada con alternativas como Qwen3-MoE oficiales, OLMoE u otros MoE de ~3B queda "no disponible" en esta ficha por falta de datos verificables.

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alea-r4-posttrain-mix-v1 | 3,36 B | ~0,7 B | no disponible | CC-BY-4.0 | Hugging Face, investigación |
| Alternativas qwen3_moe oficiales | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una instantánea de investigación en el paso 24.734 de un proceso de post-entrenamiento; no es una versión final y puede mostrar calidad inferior a un modelo alineado completo.
- No hay documentación sobre evaluación de sesgos, toxicidad o tasas de alucinación.
- No se indica el idioma ni la composición lingüística del mix de datos; no se puede asumir soporte multilingüe.
- La longitud de contexto efectiva no está publicada; usarlo en aplicaciones con contextos largos requiere verificación empírica.
- No hay confirmación de soporte de tool calling ni de formatos de chat; el modelo se ha entrenado sobre tokens de asistente, pero la plantilla exacta no está documentada.
- Licencia CC-BY-4.0 permite uso comercial con atribución, pero el uso está condicionado a las cláusulas de atribución y a las condiciones del dataset y del modelo base.
- El tamaño del repo (188 GB) es mucho mayor que el tamaño del modelo (3,36 B de parámetros), lo que sugiere artefactos extra (múltiples pesos o checkpoints intermedios) que deben revisarse antes de descargarlo.
- Advertencia de uso: es un modelo experimental; no se recomienda su uso directo en producción sin evaluaciones previas y sin una versión posterior más madura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alea-institute/alea-r4-posttrain-mix-v1
- Modelo base: https://huggingface.co/alea-institute/alea-r4-3B-A0.7B-Base/tree/d45638f4b530fd15757c6864dfef0552c552977a
- Dataset de post-entrenamiento: https://huggingface.co/datasets/alea-institute/alea-posttrain-mix-v1/tree/224387261767f2397228824db0daab5b3a69100c
