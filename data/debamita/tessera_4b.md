# Debamita/Tessera_4B

## Resumen

Tessera-4B v4 es un modelo híbrido de visión 2D y razonamiento con LLM, desarrollado por Debamita, diseñado específicamente para tareas de razonamiento sobre rejillas del benchmark ARC-AGI-2. Parte del backbone de texto Qwen3-4B, preentrenado en rejillas de un solo dígito (`sorokin/qwen3_4b_grids15_sft139`), y le añade un codificador visual JEPA de 12 capas junto con un proyector MLP con compuerta `tanh`, que inyecta cuatro tokens suaves de transformación espacial 2D delante de las embeddings del prompt de texto.

El problema que aborda es la debilidad de los LLM puramente textuales para captar sesgos inductivos espaciales 2D: leer una rejilla ARC como una cadena 1D aplanada pierde estructura. Tessera-4B v4 resuelve esto codificando los pares de demostración como latentes de transformación a nivel de tarea (representación Paired-Delta), que el LLM consume como prefijo visual compacto. El modelo suma 3.633.593.856 parámetros totales en `bfloat16` (aproximadamente 7,3 GB de repositorio) y se distribuye bajo licencia Apache 2.0.

Es relevante ahora porque demuestra una mejora medible y controlada sobre su modelo base en ARC-AGI-2: pasa de 3,85% a 11,54% en Pass@2 exacto de rejillas y de 3,33% a 16,67% en la puntuación oficial de tareas, con un tiempo de ejecución total menor (147,6 frente a 174,7 minutos en 15 tareas). No es un modelo de chat general: está optimizado exclusivamente para rejillas enteras de 1x1 a 30x30 con colores 0-9.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: codificador visual JEPA (Transformer Pre-LN de 12 capas) + proyector MLP con compuerta `tanh` + backbone LLM Qwen3-4B |
| Parámetros totales | 3.633.593.856 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en `bfloat16`) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone Qwen3 fusionado en `bfloat16`) + `jepa_projector.pt` (PyTorch, contiene `jepa_encoder` y `projector`) |

## Arquitectura y entrenamiento

La arquitectura consta de tres etapas. Primero, un `GridJEPAEncoder` que rellena cada rejilla ARC a 30x30 (colores 0-9 más un token de padding 10), combina embeddings de color (256d), fila (128d) y columna (128d) con cuatro tokens de consulta `rule_pool` aprendibles, y procesa la rejilla mediante un Transformer Encoder Pre-LN de 12 capas (`d_model=256`, 8 cabezas, FFN=1024, GELU). Para cada par de demostración calcula un delta latente `Δ_p = JEPA(salida_p) - JEPA(entrada_p)` y hace mean-pooling sobre las demostraciones válidas para obtener un latente de transformación a nivel de tarea de forma `[B, 4, 256]`. Segundo, un `JEPAProjector` de dos capas MLP (`256 -> 2560 -> GELU -> 2560`) mapea ese latente al espacio oculto de Qwen3-4B, escalado por una compuerta escalar aprendible `output = tanh(gate) * MLP(x)` que convergió a `tanh(gate) = +0.0770` en la v4. Tercero, el backbone Qwen3-4B, construido sobre `sorokin/qwen3_4b_grids15_sft139` con tokenización de dígitos individuales y formato ChatML, adaptado con SFT multimodal y GRPO filtrado, y fusionado en pesos `bfloat16` independientes. La concatenación se hace como `inputs_embeds = concat([vis_embeds, text_embeds])`.

El entrenamiento combina SFT multimodal sobre el backbone preentrenado en rejillas con GRPO filtrado. El codificador JEPA y el proyector permanecen congelados durante el Test-Time Training (TTT) por tarea, al igual que `embed_tokens`, para evitar la deriva de la alineación texto-visual. El TTT recomendado usa `lr=3e-5` con 32 secuencias aumentadas D8 u 8 pasos, y decodificación greedy con 4 vistas D8. La evaluación se realizó con 8 pasos de TTT sobre GPUs T4 duales. No se especifican el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Razonamiento sobre rejillas 2D de ARC-AGI y ARC-AGI-2, con rejillas de 1x1 a 30x30 y colores enteros 0-9.
- Codificación de transformaciones espaciales a partir de pares de demostración entrada-salida (representación Paired-Delta).
- Generación de rejillas de salida en formato textual con tokenización de dígitos individuales.
- Soporte de Test-Time Training (TTT) por tarea con congelación selectiva de componentes visuales.
- Decodificación multi-vista D8 (4 vistas) con decodificación greedy.
- Integración en pipelines de ensemble de dos modelos mediante NVARC+ Pass B (Deficit-First + Multimodal Turbo-DFS) junto al modelo base en Pass A.
- No soporta tool calling, function calling ni razonamiento agéntico multi-paso de propósito general según la información disponible.
- Capacidades multilingües limitadas al inglés.
- No dispone de modo thinking, visión natural, audio ni otras capacidades especiales más allá del razonamiento sobre rejillas.

## Casos de uso

- Evaluación de investigación en ARC-AGI-2: el modelo sirve como componente de razonamiento visual-espacial en pipelines de evaluación del benchmark, aprovechando su codificador JEPA para transformar pares de demostración en latentes de tarea antes de la generación.
- Ensemble de diversidad con el modelo base: al estar diseñado para NVARC+ Pass B junto a `sorokin/qwen3_4b_grids15_sft139` en Pass A, permite construir un sistema de dos modelos con arquitecturas complementarias para mejorar la cobertura de tareas.
- Experimentación con Test-Time Training: su guía de TTT (congelar anclas visuales, evitar fugas de objetivo, `lr=3e-5`) lo hace adecuado para estudiar adaptación por tarea en modelos multimodales pequeños.
- Investigación en neuro-simbólico y JEPA: el par codificador JEPA más proyector con compuerta `tanh` constituye una plataforma reproducible para estudiar la inyección de latentes visuales en LLM preentrenados.
- Ablaciones controladas de arquitectura: la separación entre codificador visual, proyector y backbone permite aislar la contribución de cada componente en el rendimiento sobre rejillas.
- Prototipado de decodificación multi-vista D8: el modelo admite decodificación con 4 vistas D8 y decodificación greedy, útil para comparar estrategias de búsqueda en tareas de transformación espacial.
- Reproducción de resultados en hardware modesto: con pesos en `bfloat16` y evaluación sobre GPUs T4 duales, es viable reproducir las métricas publicadas en entornos de investigación con recursos limitados.

## Benchmarks y rendimiento

Evaluación controlada frente al modelo base (`sorokin/qwen3_4b_grids15_sft139`) sobre las mismas 15 tareas de evaluación (26 rejillas de test), idéntico TTT de 8 pasos, decodificación greedy con 4 vistas D8 y las mismas semillas aleatorias en GPUs T4 duales:

| Métrica | Sorokin Base (`sft139`) | Tessera-4B v4 (Merged + JEPA) | Delta |
|---|---|---|---|
| Pass@2 exacto (rejillas) | 3,85% (1/26) | 11,54% (3/26) | 3,0x (+7,69%) |
| Puntuación oficial ARC de tarea | 0,5/15 (3,33%) | 2,5/15 (16,67%) | +2,0 tareas completas |
| Precisión media de celda | 49,58% | 65,47% | +15,89% |
| Tasa de parseo de rejilla válida | 97,12% | 98,08% | +0,96% |
| Tiempo total de ejecución (15 tareas) | 174,7 min | 147,6 min | 27,1 min más rápido |

El modelo v4 resolvió las tareas `135a2760` (1/1), `1818057f` (1/1) y `221dfab4` (1/2), mientras que el modelo base solo resolvió `221dfab4` (1/2), confirmando que es un superconjunto estricto en tareas resueltas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en `bfloat16` (3.633.593.856 parámetros) se requiere aproximadamente 7,3 GB solo para los pesos del backbone, más memoria para activaciones, caché y componentes JEPA.
- GPU recomendadas: la evaluación se realizó en GPUs T4 duales, lo que indica que el modelo es ejecutable en hardware de gama media-alta de centro de datos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño en `bfloat16` sugiere que podría caber en GPUs de consumo con 16 GB o más, pero no se especifica.
- Opciones de despliegue: `transformers` con `attn_implementation="sdpa"` y `device_map`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints, aunque no se detalla la configuración.
- Latencia y throughput: no disponibles como métricas aisladas; el tiempo total de ejecución de 147,6 minutos para 15 tareas con TTT de 8 pasos y decodificación D8 da una referencia aproximada de coste por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento ARC-AGI-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tessera-4B v4 | 3.633.593.856 | no disponible | 16,67% puntuación oficial de tarea (15 tareas) | Apache 2.0 | Hugging Face |
| sorokin/qwen3_4b_grids15_sft139 | no disponible (base Qwen3-4B) | no disponible | 3,33% puntuación oficial de tarea (15 tareas) | no disponible | Hugging Face |
| Qwen3-4B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La información proporcionada solo permite comparar de forma directa con el modelo base `sorokin/qwen3_4b_grids15_sft139`. No se dispone de datos de benchmarks de otros modelos comparables en la misma categoría de razonamiento sobre rejillas ARC-AGI-2.

## Limitaciones y advertencias

- Optimizado específicamente para razonamiento sobre rejillas 2D de ARC-AGI-2 (1x1 a 30x30, colores enteros 0-9); no está pensado para chat general en inglés ni para tareas de propósito general.
- El rendimiento absoluto es bajo en términos absolutos: 11,54% de Pass@2 exacto y 16,67% de puntuación oficial de tarea sobre una muestra pequeña de 15 tareas, por lo que la generalización a otras tareas no está garantizada.
- La evaluación se limita a 15 tareas y 26 rejillas de test, una muestra reducida que puede no representar el comportamiento en el conjunto completo de ARC-AGI-2.
- Riesgo de alucinación en la generación de rejillas: aunque la tasa de parseo válido es del 98,08%, aún puede producir rejillas mal formadas o con dimensiones incorrectas.
- El TTT por tarea requiere configuración cuidadosa (congelar `GridJEPAEncoder`, `JEPAProjector` y `embed_tokens`, evitar fugas de objetivo, `lr=3e-5`) para no degradar la alineación texto-visual ni sobreajustar el backbone.
- Idiomas soportados limitados al inglés; no hay soporte multilingüe declarado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del backbone Qwen3-4B y del checkpoint `sorokin/qwen3_4b_grids15_sft139`, cuyas condiciones deben verificarse por separado.
- No se especifican la longitud de contexto ni los tipos de cuantización soportados, lo que limita la planificación de despliegues en producción.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Debamita/Tessera_4B
- Modelo base: https://huggingface.co/sorokin/qwen3_4b_grids15_sft139
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
