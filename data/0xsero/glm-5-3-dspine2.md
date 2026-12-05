# 0xSero/GLM-5.3-DSpine2

## Resumen

GLM-5.3-DSpine2 es un modelo borrador (draft model) de decodificación especulativa desarrollado por 0xSero, diseñado para acelerar la inferencia del modelo objetivo zai-org/GLM-5.3, un transformer de 753.000 millones de parámetros. No es un modelo autónomo de generación de texto: consume estados ocultos extraídos de seis capas del modelo objetivo (índices [5, 19, 33, 47, 61, 75]) y propone hasta 15 tokens especulativos por pase de avance, que después se verifican de forma sin pérdida contra el modelo grande.

El modelo parte del backbone de difusión por bloques DFlash2, de 6 capas y 2.379 millones de parámetros, al que se añade una cabeza de refinamiento llamada AdjacentInjection, de 58,2 millones de parámetros, más una proyección PCA de 1.024 dimensiones sobre el espacio del lm_head del objetivo. El total asciende a 2.437 millones de parámetros y opera con un tamaño de bloque de 16 tokens (1 ancla más 15 posiciones propuestas).

Es relevante ahora porque la decodificación especulativa es una de las vías más eficaces para reducir la latencia de modelos de escala frontera sin degradar la calidad de salida. Este checkpoint, publicado en el paso 1.000 de un entrenamiento en curso sobre A100-80GB, declara mejoras de hasta un 15,4 % en longitud de aceptación especulativa frente al borrador previo incoai/GLM-5.3-DFlash2 en prompts completamente nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión por bloques (backbone DFlash2, 6 capas) con cabeza de refinamiento AdjacentInjection y proyección PCA-1024 sobre el lm_head del objetivo |
| Parametros totales | 2.437 millones (2.379 B de backbone + 58,2 M de la cabeza de refinamiento) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana deslizante de 2.048 en el backbone) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) |
| Modelo objetivo | zai-org/GLM-5.3 (753 B) |
| Modelo base | incoai/GLM-5.3-DFlash2 |
| Capas de tap | [5, 19, 33, 47, 61, 75] del objetivo, más capa final 77 |
| Dimension oculta (D) | 6.144 |
| Cabezas Q / KV | 64 / 8 (head_dim = 128) |
| Tamano de bloque | 16 tokens (1 ancla + 15 propuestos) |
| Paso de entrenamiento publicado | 1.000 de 2.000 |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone de difusión por bloques DFlash2, un transformer de 6 capas con D = 6.144, 64 cabezas de consulta y 8 cabezas KV, dimensión de cabeza 128, ventana deslizante de 2.048 y convoluciones dinámicas agrupadas causales de 2 taps. Sobre esa base se añade AdjacentInjection, una cabeza de refinamiento secuencial de 58,2 M de parámetros, junto con una matriz transfer_codes de forma [154880, 1024] que contiene los 1.024 autovectores principales de la PCA del lm_head del GLM-5.3, normalizados a norma unitaria. Esta proyección permite refinar secuencialmente los identificadores de token predichos en un espacio geométrico compacto.

El arranque es de identidad con inicialización a cero: todas las escrituras de inyección (injection.writes.{0..5}) comienzan en cero, de modo que el paso 0 es bit a bit idéntico a incoai/GLM-5.3-DFlash2 antes de cualquier actualización de gradiente. El entrenamiento usa replacement_probability = 0.0, lo que evita fugas entre entrenamiento y servicio al no introducir nunca tokens futuros de referencia en las capas de atención bidireccional por bloque. La captura de estados ocultos se desacopló del bucle de entrenamiento mediante un motor de inferencia propio en Zig/CUDA (TensorFold) desplegado sobre un clúster de 4× NVIDIA DGX Spark (GB10, fabric 200GbE RoCE) con paralelismo tensorial TP=4, volcando estados pre-cuantización de las seis capas de tap y de la capa final. El entrenamiento se organiza en dos etapas: la etapa 1 congela el backbone y la etapa 2 lo descongela, con un calendario de decaimiento coseno hasta el paso 2.000.

## Capacidades

- Generación de tokens especulativos para decodificación especulativa sin pérdida sobre GLM-5.3 (753 B): propone hasta 15 tokens por pase que el modelo objetivo verifica.
- Refinamiento secuencial mediante AdjacentInjection: añade +0,094 tokens por bloque sobre el backbone paralelo (bb_tau 4,054 → ref_tau 4,148).
- Aceptación sostenida en posiciones avanzadas del bloque: retiene más del 20 % de aceptación en la posición 15 en cargas de trabajo estructuradas y de código.
- Cobertura de dominios evaluada: código y sistemas, matemáticas y razonamiento, escritura técnica y prosa, JSON e infraestructura estructurada, y depuración y refactorización.
- Compatibilidad con dos configuraciones de bloque: B=8 (hereda el tamaño nativo de DFlash2) y B=16 (nativo de este modelo).
- No soporta tool calling, agentes, visión ni audio por sí mismo: es un componente de aceleración, no un modelo de propósito general.

## Casos de uso

- Aceleración de inferencia de GLM-5.3 en producción: el borrador se acopla al modelo de 753 B para proponer secuencias cortas que el objetivo verifica en paralelo, reduciendo el número de pases de avance del modelo grande por token generado.
- Servicio de generación de código de baja latencia: con una aceptación de 4,651 tokens por bloque en la categoría de código y sistemas (frente a 4,021 del borrador nativo), es adecuado para asistentes de autocompletado que necesitan respuestas rápidas en entornos de IDE.
- Razonamiento matemático interactivo: la categoría de matemáticas y razonamiento alcanza 5,417 tokens aceptados por bloque, lo que lo hace apropiado para pipelines de resolución de problemas donde la latencia del modelo grande es el cuello de botella.
- Generación de JSON e infraestructura estructurada: con 4,167 tokens por bloque en la categoría estructurada, encaja en flujos que producen salidas con formato fijo, como configuración de infraestructura o respuestas de API.
- Depuración y refactorización asistida: la mejora del 9,9 % en la categoría de depuración permite integrarlo en herramientas que analizan trazas y proponen parches sobre código existente.
- Investigación en decodificación especulativa: sirve como referencia reproducible para estudiar el efecto del tamaño de bloque, la inyección de estados ocultos y el refinamiento secuencial en la longitud de aceptación.
- Despliegue en clústeres modestos de aceleradores: al ser un borrador de 2,437 B, puede alojarse en GPUs de 80 GB mientras el objetivo de 753 B permanece en un nodo separado, lo que abarata la infraestructura de aceleración.

## Benchmarks y rendimiento

Resultados de aceptación especulativa codiciosa exacta (tau, 1 + prefijo consecutivo más largo que coincide con el argmax del objetivo de 753 B). Conjunto de 30 prompts nuevos sin solapamiento, 960 bloques:

| Categoria (192 bloques cada una) | DFlash2 nativo (B=8) | DFlash2 (B=16) | DSpine2 paso 1000 (B=8) | DSpine2 paso 1000 (B=16) | Ganancia vs nativo (B=8) | Ganancia vs DFlash2 (B=16) |
|---|---:|---:|---:|---:|---:|---:|
| Todas (960 bloques) | 3,596 | 3,728 | 3,788 | 4,148 | +15,4 % (+0,552) | +11,3 % (+0,420) |
| Matematicas / razonamiento | 4,432 | 4,698 | 4,672 | 5,417 | +22,2 % (+0,985) | +15,3 % |
| Codigo / sistemas | 4,021 | 4,224 | 4,172 | 4,651 | +15,7 % (+0,630) | +10,1 % |
| Prosa / escritura tecnica | 2,781 | 2,797 | 3,057 | 3,146 | +13,1 % (+0,365) | +12,5 % |
| Estructurado / JSON / infra | 3,688 | 3,802 | 3,786 | 4,167 | +13,0 % (+0,479) | +9,6 % |
| Depuracion / refactorizacion | 3,057 | 3,120 | 3,250 | 3,359 | +9,9 % (+0,302) | +7,7 % |

Progresión en validación retenida (120 trazas no vistas, 3.840 bloques, B=16):

| Checkpoint | Etapa | bb_tau | ref_tau | Delta vs DFlash2 (B=16) | prose ref_tau | struct ref_tau |
|---|---|---:|---:|---:|---:|---:|
| Paso 0 (DFlash2) | Base | 4,776 | 4,776 | — | 3,692 | 5,859 |
| Paso 250 | Etapa 1 (backbone congelado) | 5,191 | 5,249 | +9,9 % (+0,473) | 3,971 (+7,6 %) | 6,527 (+11,4 %) |
| Paso 500 | Etapa 2 (descongelado) | 5,263 | 5,302 | +11,0 % (+0,526) | 4,024 (+9,0 %) | 6,580 (+12,3 %) |
| Paso 600 | Etapa 2 | 5,264 | 5,317 | +11,3 % (+0,541) | 4,039 (+9,4 %) | 6,595 (+12,6 %) |
| Paso 800 | Etapa 2 | 5,295 | 5,347 | +12,0 % (+0,571) | 4,024 (+9,0 %) | 6,670 (+13,8 %) |
| Paso 1000 (publicado) | Etapa 2 | 5,280 | 5,345 | +11,9 % (+0,569) | 4,002 (+8,4 %) | 6,689 (+14,2 %) |

Con el mismo tamaño de bloque B=8, DSpine2 supera a DFlash2 en las 5 categorías (3,596 → 3,788, +5,3 %; precisión en posición 1 de 79,3 % → 82,7 %). En B=16, el refinamiento secuencial añade +0,094 tokens por bloque sobre el backbone paralelo, con +0,141 en matemáticas y +0,115 en prosa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 2,437 B de parámetros, en fp16 rondaría los 4,9 GB y en fp32 los 9,7 GB, aunque el formato de despliegue no está documentado.
- El modelo objetivo GLM-5.3 (753 B) requiere infraestructura de gran escala; el borrador se concibe como componente separado.
- GPU recomendadas: el entrenamiento se realizó sobre A100-80GB; el clúster de captura de estados usó 4× NVIDIA DGX Spark (GB10) con TP=4. No hay datos publicados de despliegue en consumer GPU.
- Opciones de despliegue: la model card declara inference: false y librería transformers; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; las métricas publicadas son de longitud de aceptación, no de velocidad de extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-DSpine2 (este) | 2,437 B | ventana deslizante 2.048 en backbone | Borrador especulativo B=16 para GLM-5.3 | Apache 2.0 | Hugging Face, checkpoint del paso 1.000 |
| incoai/GLM-5.3-DFlash2 | 2,379 B | ventana deslizante 2.048 en backbone | Borrador especulativo B=8 para GLM-5.3 | no disponible | Hugging Face |
| zai-org/GLM-5.3 | 753 B | no disponible | Modelo objetivo de propósito general | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos borrador alternativos fuera de la familia DFlash2 en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: no genera texto por sí mismo ni puede desplegarse sin el modelo objetivo GLM-5.3 y sin acceso a los estados ocultos de las capas de tap.
- Checkpoint intermedio: el repositorio aloja el paso 1.000 de 2.000; los pesos y las tablas de benchmarks se actualizarán con los checkpoints finales (1.500 y 2.000) tras el decaimiento coseno.
- La model card marca inference: false, por lo que no se garantiza su funcionamiento directo con la librería transformers sin infraestructura adicional.
- Idiomas soportados no declarados; el comportamiento multilingüe depende enteramente del modelo objetivo.
- Riesgo de alucinación: no aplica de forma directa al ser un borrador verificado sin pérdida, pero una aceptación baja en dominios no evaluados degradaría la aceleración sin afectar a la corrección.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las licencias del modelo objetivo y del modelo base deben verificarse por separado.
- Sin datos publicados de cuantización, latencia ni throughput; las métricas de aceptación no equivalen a mejoras de velocidad en producción.
- El entrenamiento se realizó con replacement_probability = 0.0 para evitar fugas, pero la evaluación se limita a los dominios descritos (código, matemáticas, prosa, estructurado, depuración).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/0xSero/GLM-5.3-DSpine2
- Modelo base (borrador previo): https://huggingface.co/incoai/GLM-5.3-DFlash2
- Modelo objetivo: https://huggingface.co/zai-org/GLM-5.3
