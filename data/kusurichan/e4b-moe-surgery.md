# kusurichan/e4b-moe-surgery

## Resumen

E4B-MoE surgery es un checkpoint experimental derivado de gemma-4-E4B-it, un modelo denso de 4.560 millones de parámetros. El autor, identificado como kusurichan, ha realizado una intervención quirúrgica sobre la arquitectura: ha sustituido las capas FFN del modelo original por ocho expertos especializados de ancho completo (10240x2560) con enrutamiento top-1, dando lugar a una arquitectura MoE con 27.700 millones de parámetros totales y 4.560 millones activos por token. Los expertos proceden de ocho fine-tunes especializados del mismo modelo base.

El resultado es un checkpoint denominado "surgery-only", es decir, que refleja únicamente el transplante arquitectónico y nunca ha sido entrenado tras la intervención. El proyecto quedó congelado el 10 de diciembre de 2026. El autor documenta explícitamente que el modelo produce "caos multilingüe" en generación y que la perplejidad medida con llama-perplexity se sitúa en una banda de aproximadamente 2,8e10, lo que confirma daño severo introducido por la propia cirugía.

La relevancia de esta ficha es fundamentalmente documental y de investigación: se trata de un artefacto que ilustra los límites del transplante de expertos sin fase de entrenamiento posterior, y advierte sobre los riesgos de publicar checkpoints no validados. No es un modelo apto para uso en producción ni para evaluación de capacidades.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con FFN sustituidas por MoE (8 expertos, top-1 routing) |
| Parámetros totales | 27,7 mil millones (27.7B) |
| Parámetros activos | 4,56 mil millones (4.56B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q8_0 (canónica casi sin pérdida), Q4_K (para serving); f16 disponible localmente pero no subido |
| Idiomas soportados | no disponible (el autor menciona salida multilingüe caótica) |
| Licencia | no disponible |
| Formato de pesos | GGUF (para llama.cpp); f16 en local sin subir |

## Arquitectura y entrenamiento

El modelo parte de gemma-4-E4B-it, un transformer denso de 4.560 millones de parámetros. La intervención consiste en reemplazar las capas feed-forward por ocho módulos expertos de ancho completo con dimensiones 10240x2560, cada uno transplantado desde un fine-tune especializado del mismo modelo base. El enrutamiento es top-1, de modo que cada token activa un único experto, lo que mantiene el coste computacional por token cercano al del modelo denso original (4.560 millones de parámetros activos) mientras multiplica el total de parámetros almacenados hasta 27.700 millones.

No ha habido entrenamiento posterior al transplante: el checkpoint es "surgery-only". Tampoco se documentan datos de entrenamiento, composición del dataset, fases de RLHF o DPO, ni innovaciones técnicas adicionales más allá del propio procedimiento quirúrgico. El autor confirma que el daño observado en la generación ya está presente en este checkpoint sin entrenar, lo que sugiere que el transplante por sí solo no preserva la coherencia del modelo original.

## Capacidades

- No se ha validado ninguna capacidad funcional del modelo. El autor describe la salida de generación como "caos multilingüe".
- No hay evidencia de generación de texto coherente, razonamiento, código o matemáticas tras la cirugía.
- Soporte de tool calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Capacidades multilingües: el autor menciona salida multilingüe, pero en contexto de comportamiento caótico, no de capacidad funcional.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre transplante de expertos MoE: el checkpoint sirve como caso de estudio de qué ocurre al sustituir FFN densas por expertos especializados sin fase de entrenamiento posterior, y permite reproducir el procedimiento y medir el daño resultante.
- Análisis de degradación de perplejidad: con la banda de perplejidad documentada (~2,8e10) y la herramienta llama-perplexity, se puede usar como referencia negativa en experimentos de evaluación de checkpoints.
- Estudio de enrutamiento top-1 con expertos de ancho completo: permite inspeccionar cómo se distribuye el enrutamiento entre los ocho expertos transplantados en un modelo nunca entrenado.
- Docencia sobre riesgos de publicación de checkpoints: ilustra por qué un artefacto sin validar no debe desplegarse ni evaluarse como modelo funcional.
- Pruebas de infraestructura llama.cpp con soporte gemma4-MoE: útil para validar builds experimentales y la descarga de expertos a CPU (CPU-experts offload) en entornos de prueba.
- Referencia en estudios de cuantización: la disponibilidad de Q8_0 como cuantización canónica casi sin pérdida y Q4_K como cuantización de serving permite comparar el efecto de la cuantización sobre un modelo ya degradado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es la perplejidad medida con llama-perplexity (`-c 1024`) sobre una porción estática en inglés, que se sitúa en una banda de aproximadamente 2,8e10, un valor que confirma la degradación severa del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: el f16 ocupa 64,6 GB; Q8_0 aproximadamente la mitad (~32-35 GB); Q4_K en torno a 15-18 GB (estimaciones a partir del tamaño de parámetros, no confirmadas por el autor).
- GPU recomendadas: para f16, A100 80 GB o H100; para Q8_0, A100 40 GB o dos GPU de 24 GB; para Q4_K, una RTX 4090 de 24 GB podría ser suficiente.
- Cabe en GPU consumer: Q4_K sí, previsiblemente en RTX 4090 o RTX 3090; Q8_0 y f16 no en una sola GPU consumer.
- Opciones de despliegue: llama.cpp con un build que soporte gemma4-MoE; el autor recomienda descarga de expertos a CPU (CPU-experts offload). No se documenta soporte de vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Parámetros activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| E4B-MoE surgery | 27,7B | 4,56B | no disponible | no disponible | Checkpoint sin entrenar, congelado |
| gemma-4-E4B-it (base) | 4,56B (denso) | 4,56B | no disponible | no disponible | Modelo denso original |
| Alternativas MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es con el modelo base gemma-4-E4B-it, del que este checkpoint hereda la arquitectura y los pesos de los expertos, pero del que se diferencia por la ausencia total de entrenamiento tras la cirugía y por la degradación documentada. No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo nunca ha sido entrenado tras el transplante; no es funcional para ninguna tarea de generación.
- El autor confirma daño severo por la cirugía: perplejidad en banda ~2,8e10 y salida de generación descrita como "caos multilingüe".
- No apto para producción, evaluación de capacidades ni uso comercial.
- Licencia no especificada: no se puede asumir ningún permiso de uso, incluido el comercial.
- Idiomas soportados no documentados; la salida multilingüe es caótica, no una capacidad.
- Riesgo de alucinación: irrelevante en la práctica porque la salida no es coherente; no debe interpretarse ninguna respuesta como fiable.
- Requiere un build de llama.cpp con soporte gemma4-MoE, lo que limita la reproducibilidad a entornos experimentales.
- El f16 completo (64,6 GB) no está subido a Hugging Face por límite de tamaño; solo están disponibles las cuantizaciones GGUF.
- Proyecto congelado el 2026-12-10; no se esperan actualizaciones ni correcciones.

## Enlaces

- Hugging Face: https://huggingface.co/kusurichan/e4b-moe-surgery
