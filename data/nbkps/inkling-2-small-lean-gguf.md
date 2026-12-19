# nbKPS/Inkling-2-Small-Lean-GGUF

## Resumen

Inkling 2 Small Lean (denominado internamente "Inkwell", release v2) es una derivación podada y cuantizada a 2 bits del modelo thinkingmachines/Inkling-2-Small, publicada por nbKPS y construida por Kith Precision Services. Se trata de un Mixture-of-Experts híbrido de 48 capas que conserva 10.053 de los 18.432 expertos originales (reduciendo los 594B parámetros base a 326,81B totales, con 18,85B activos por token) y cuantiza los expertos restantes a 2,37 bits por peso, dando un archivo GGUF de 96,74 GB.

El objetivo es ejecutar un modelo de razonamiento y programación de escala frontier en estaciones de trabajo con memoria unificada de 128 GB (AMD Strix Halo o Apple Silicon), un nicho hasta ahora sin opciones viables de este tamaño. El modelo está orientado a código, ingeniería de software, tool calling nativo, matemáticas y razonamiento, con ventana de contexto entrenada de 1.048.576 tokens y verificada en vivo hasta 492.568 tokens en 128 GB.

Es relevante porque combina poda selectiva por capas (conteo variable de expertos por capa), cuantización mixta IQ2_XXS/IQ2_S con matriz de importancia y un ajuste fino ligero por auto-destilación, todo bajo licencia Apache 2.0 y con un motor de inferencia propio (Annul) para backends AMD y Apple Metal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrido de 48 capas: convoluciones causales depthwise cortas de 4 tokens (`ShortConv4`) combinadas con atención global; conteo variable de expertos por capa (10.053/18.432 conservados, media ~209 por capa), 8 expertos activos por token |
| Parametros totales | 326,81B (326.809.023.813 según metadatos del Hub) |
| Parametros activos | 18,85B |
| Longitud de contexto | 1.048.576 tokens entrenados; verificado en vivo hasta 492.568 tokens en 128 GB de memoria unificada |
| Tipos de cuantizacion | Expertos gate/up en `IQ2_XXS`, expertos down en `IQ2_S` (con matriz de importancia); atención, embeddings y cabeza de salida en `Q8_0`; `blk.44..47.attn_output.weight` en `F32` exacto |
| Idiomas soportados | No disponible (la model card indica uso principal en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (96.743.408.896 bytes, 96,74 GB / 90,10 GiB, 2,37 bpw) |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Small y aplica tres transformaciones secuenciales. Primero, una poda de expertos por capa guiada por `keep.json`: se calibró el uso de expertos sobre código, ingeniería de software, tool use, razonamiento y prosa, conservando 10.053 de 18.432 expertos con conteos variables por capa, de modo que las capas de mayor importancia mantienen más capacidad mientras el cuerpo completo cabe en 128 GB con margen para la caché KV de contexto largo. Segundo, cuantización mixta de los expertos a 2 bits con matriz de importancia (`IQ2_XXS` para gate/up, `IQ2_S` para down), manteniendo atención, embeddings y cabeza de salida en `Q8_0`. Tercero, un ajuste fino ligero por auto-destilación sobre 93 turnos completos correctos generados por el propio modelo podado (73 de razonamiento/prosa/formato y 20 de tool calling nativo e ingeniería de software; ningún ítem de evaluación apareció en entrenamiento): un LoRA de rango 8 (`alpha=16`) sobre `attn_output` de las capas 44..47, entrenado con `kith-incubator` en Apple Metal y fusionado en `F32` exacto con error de redondeo 0,0. El resto de tensores del GGUF es byte a byte idéntico a la base podada cuantizada.

Como innovaciones destacables, la arquitectura combina `ShortConv4` (convoluciones causales depthwise de 4 tokens) con atención global, lo que reduce coste de atención en secuencias largas, y el despliegue emplea un pool KV global `TQ4` (caché KV comprimida a 4 bits compartida entre carriles), decodificación especulativa opcional con un drafter de 3,54 GB (`dspark/Inkling-2-Small-DSpark-reap-r1.gguf`) y batching multi-carril en lockstep. No hay ablación de rechazos ni "uncensoring": los 10.053 tensores de expertos podados y todos los pesos `Q8_0` derivan directamente del modelo base sin modificar.

## Capacidades

- Generación de texto en inglés, razonamiento, matemáticas, ciencia y programación.
- Ingeniería de software: resolución de tareas de código, depuración y trabajo sobre repositorios.
- Tool calling / function calling nativo, con formato estructurado.
- Comportamiento agéntico con llamadas a herramientas encadenadas.
- Modo de razonamiento configurable mediante `reasoning_effort` (la evaluación usa `"low"`).
- Contexto largo real de hasta ~493K tokens verificados en 128 GB.
- Identidad de IA honesta heredada de Inkling (no se presenta como humano).
- Sin visión: la torre de visión del modelo original fue eliminada; es un modelo solo de texto.

## Casos de uso

- Asistente de programación local en estación de trabajo: con 326,81B totales y 18,85B activos, el modelo puede mantener sesiones de refactorización sobre repositorios grandes aprovechando la ventana de ~493K tokens verificados en 128 GB, sin depender de la nube.
- Agentes de desarrollo autónomos: el tool calling nativo y el batching multi-carril de Annul permiten ejecutar varios agentes en paralelo sobre el mismo pool KV comprimido `TQ4`, reduciendo memoria frente a cachés KV en FP16.
- Atención al cliente técnica multi-turno: el contexto de 1M tokens entrenado permite arrastrar historiales largos de incidencias y documentación adjunta en una única conversación.
- Generación de código en pipelines de CI/CD: el modelo puede invocarse como paso de revisión o generación de parches mediante el launcher HTTP de Annul, con tool calling para consultar el estado del repositorio.
- Análisis y resolución de problemas matemáticos y científicos en local: útil en entornos con requisitos de confidencialidad donde no se pueden enviar datos a APIs externas.
- Investigación sobre cuantización extrema de MoE: el repositorio documenta el proceso completo de poda, cuantización y destilación, sirviendo como referencia reproducible para experimentos con modelos de este tamaño.
- Despliegue en Apple Silicon de 128 GB o superior: el backend Metal de Annul permite ejecutar el modelo en Mac Studio con memoria unificada, con decodificación especulativa opcional para mejorar latencia.

## Benchmarks y rendimiento

Los únicos datos disponibles provienen de una evaluación interna del autor (suite propia de 904 preguntas, no un benchmark público), en un solo intento por pregunta (pass@1) con `temperature=0.85`, `top_p=1.0`, `top_k=0`, `min_p=0.05`, `reasoning_effort="low"` y herramientas nativas en ventana:

| Categoria | Pass@1 (1 intento) |
|---|---:|
| Global | 902 / 904 (99,8%) |
| Hard Tier | 60 / 60 (100,0%) |
| Agéntico (tool calls nativos) | 133 / 133 (100,0%) |
| Ingeniería de software | 150 / 150 (100,0%) |
| Matemáticas | 171 / 171 (100,0%) |
| Ciencia | 150 / 150 (100,0%) |
| Programación | 149 / 150 (99,3%) |
| Razonamiento | 149 / 150 (99,3%) |

No se han publicado resultados de benchmarks públicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los resultados de la suite interna deben interpretarse con cautela: es una evaluación propia del autor, sin verificación independiente.

## Requisitos de hardware

- VRAM/memoria: el archivo GGUF ocupa 96,74 GB (90,10 GiB); se necesita una máquina con 128 GB de memoria unificada para cargarlo con margen para la caché KV de contexto largo.
- GPU recomendadas: AMD Strix Halo con 128 GB de memoria unificada y Apple Silicon con 128 GB o más (Mac Studio, MacBook Pro de gama alta). No está pensado para GPUs discretas consumer de 24 GB ni para A100/H100 de 80 GB, ya que el modelo completo no cabe.
- Cabe en GPU consumer: no en el sentido habitual; requiere plataformas de memoria unificada de 128 GB.
- Opciones de despliegue: motor Annul (Apache 2.0, compilación desde código fuente), con backends para AMD Strix Halo y Apple Metal. El launcher HTTP público de Annul está en estado de verificación de un solo turno (`--tool-witness`). No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI; el conteo variable de expertos por capa requiere Annul.
- Decodificación especulativa: opcional con el drafter `dspark/Inkling-2-Small-DSpark-reap-r1.gguf` (3,54 GB / 3,30 GiB).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos comparativos con otros modelos de la misma categoría (MoE cuantizado para memoria unificada de 128 GB). Como referencia estructural, el modelo base thinkingmachines/Inkling-2-Small tiene 594B parámetros totales y torre de visión, frente a los 326,81B y solo texto de esta derivación.

## Limitaciones y advertencias

- Solo texto: la torre de visión del modelo original fue eliminada, por lo que no hay capacidades multimodales.
- La poda agresiva a 2 bits puede degradar tareas fuera de programación, ingeniería de software, uso de herramientas y razonamiento; la propia model card lo advierte.
- Los benchmarks son internos del autor y no verificados de forma independiente; la tasa del 99,8% en la suite propia no debe extrapolarse a benchmarks públicos.
- Idiomas: no hay datos de soporte multilingüe; el uso declarado es en inglés.
- Riesgo de alucinación no cuantificado en la información disponible; los expertos cuantizados a 2 bits pueden introducir errores en dominios poco representados en la calibración.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no está fabricado ni respaldado por Thinking Machines Lab.
- El despliegue requiere compilar Annul desde fuente; el launcher HTTP público solo funciona en modo de verificación de un solo turno, lo que limita el uso en producción multiusuario.
- El contexto verificado en vivo (492.568 tokens) es inferior al entrenado (1.048.576 tokens) en 128 GB; contextos mayores pueden no caber con la caché KV.

## Enlaces

- Repositorio GGUF: https://huggingface.co/nbKPS/Inkling-2-Small-Lean-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Motor de inferencia Annul: https://github.com/Kith-Precision-Services/annul
- Herramienta de entrenamiento kith-incubator: https://github.com/Kith-Precision-Services/kith-incubator
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Drafter especulativo: `dspark/Inkling-2-Small-DSpark-reap-r1.gguf` (referenciado en la model card; no se proporciona URL directa)
