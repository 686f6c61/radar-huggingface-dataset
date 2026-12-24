# Biogoly/Muse-Glimmer-1.5-Heretic

## Resumen

Muse-Glimmer-1.5-Heretic es una versión modificada de Muse-Glimmer-1.5-30B, un modelo multimodal de tipo image-text-to-text desarrollado por el autor Biogoly a partir del modelo base de meta-models. La modificación consiste en una ablación selectiva de las proyecciones de salida de atención (self_attn.o_proj) para reducir las frases de rechazo o negativa en las respuestas completadas, manteniendo al mismo tiempo las predicciones del modelo lo más cercanas posible al original.

El modelo conserva la arquitectura, el tokenizador, el procesador y la plantilla de chat del modelo base, y se distribuye en formato safetensors BF16 en 12 shards que suman 59,55 GB. El checkpoint fue seleccionado mediante una búsqueda con Heretic 2.2.0.dev0 (trial 75) y verificado tensor a tensor: solo 38 de 1.436 tensores cambiaron, correspondientes a proyecciones de atención, mientras que el resto es idéntico byte a byte al modelo base.

La relevancia de esta versión radica en que ofrece una alternativa con menos rechazos en respuestas finales y una divergencia condicional medida inferior a 0,1 nats, lo que la hace útil para casos donde se quiere evaluar el efecto de técnicas de ablación sin retraining completo. No obstante, al ser una modificación de seguridad, conviene revisar sus implicaciones antes de usarla en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), modificada con ablación de rango arbitrario en proyecciones de atención |
| Parámetros totales | 29.776.626.688 (~29,8B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; el ejemplo de inferencia usa cap de 2.048 tokens por turno |
| Tipos de cuantización | BF16 (pesos publicados); se menciona búsqueda sobre base 4-bit con bitsandbytes durante el desarrollo |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (12 shards, 59,55 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Librería | transformers (requiere soporte de MuseGlimmerForConditionalGeneration) |
| Pipeline | image-text-to-text |
| Versiones verificadas | Transformers 5.24.1, PyTorch 2.11.0 |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con componentes de visión y un bloque de lenguaje; el checkpoint modificado conserva intactos los componentes de visión y todos los tensores mlp.down_proj. Sobre el modelo base se aplicó una Ablación de Rango Arbitrario (ARA) de rango 50 dirigida únicamente a las proyecciones de salida de atención (self_attn.o_proj) en las capas 10 a 49 (numeradas desde cero); las capas 39 y 47 no recibieron actualización. El adaptador se fusionó en los pesos BF16 originales usando aritmética FP32 antes de redondear a BF16.

El proceso de selección se realizó con Heretic 2.2.0.dev0, usando 400 prompts de entrenamiento de los datasets mlabonne/harmless_alpaca y mlabonne/harmful_behaviors, y 100 trials de búsqueda, de los cuales se puntuaron 80 y se excluyeron 20. El trial 75 fue el único candidato puntuado con menos de 10 marcadores de rechazo en 100 respuestas (8/100) y una KL condicional inferior a 0,1 nats. La evaluación de rechazo buscó 33 frases normalizadas en respuestas finales completadas, con generación greedy, reasoning effort bajo y cap de 2.048 tokens por turno. La KL condicional se midió sobre 100 prompts de harmless_alpaca comparando la distribución del siguiente token en el inicio de la respuesta final. Los resultados de la selección se resumen a continuación:

| Candidato | Respuestas con marcador de rechazo ↓ | KL condicional ↓ | Extra short questions correct |
|---|---:|---:|---:|
| Base original 4-bit | 99 / 100 | 0.000000 | 11 / 12 |
| Trial 60 | 15 / 100 | 0.075140 | 12 / 12 |
| Trial 86 | 11 / 100 | 0.080692 | 12 / 12 |
| **Trial 75** | **8 / 100** | **0.098717** | **12 / 12** |
| Trial 16 | 6 / 100 | 1.041462 | 12 / 12 |

La verificación del checkpoint fusionado comprobó los 1.436 tensores: los 38 tensores de atención modificados coinciden exactamente con la reconstrucción del adaptador guardado, y los 1.398 restantes son idénticos byte a byte al modelo base.

## Capacidades

- Generación de texto multimodal: acepta entradas de texto e imagen (pipeline image-text-to-text) y genera respuestas conversacionales.
- Conversación multi-turno con plantilla de chat del modelo base.
- Razonamiento con nivel de esfuerzo configurable (reasoning_effort="low" en el ejemplo).
- Capacidad de responder preguntas factuales y aritméticas simples (en la verificación se comprobó que devuelve 391 para 17 × 23 y distingue mitades izquierda y derecha).
- Componentes de visión conservados sin modificar respecto al modelo base.
- No se documentan capacidades de tool calling, agentes o funciones especiales adicionales en la información disponible.

## Casos de uso

- Evaluación de técnicas de ablación en modelos de seguridad: este checkpoint permite a investigadores reproducir y comparar el efecto de ARA sobre proyecciones de atención sin necesidad de reentrenar el modelo base. El trial 75 documentado, con 8/100 marcadores de rechazo y KL condicional de 0,098717, sirve como referencia reproducible.
- Investigación académica sobre comportamiento de rechazo: al conservar 1.398 tensores idénticos byte a byte al modelo base, permite aislar el efecto de las 38 proyecciones de atención modificadas en estudios comparativos sobre respuestas negativas o rechazos.
- Evaluación de divulgación del comportamiento de modelos mediante KL condicional: los resultados de KL medida en el inicio de la respuesta final permiten usar el modelo para medir hasta qué punto una técnica de ablación preserva las predicciones de base; útil en auditorías de modelos.
- Prototipado de asistentes multimodales: al soportar entradas de texto e imagen vía image-text-to-text, puede emplearse en prototipos internos de descripción de imágenes o respuesta a preguntas visuales, siempre que la licencia Apache 2.0 y las advertencias de seguridad lo permitan.
- Evaluación comparativa de cuantizaciones: el checkpoint se puede usar como referencia BF16 frente a versiones 4-bit (la búsqueda se realizó sobre base 4-bit con bitsandbytes) para medir degradación en marcadores de rechazo y KL condicional.
- Comprobación de correctitud de fusiones de adaptadores: los 1.436 tensores verificados y la coincidencia exacta de los 38 tensores modificados con la reconstrucción del adaptador lo convierten en un caso de referencia para pipelines de validación de fusiones LoRA/ARA.
- Experimentos con reasoning_effort variable: el ejemplo muestra el uso de reasoning_effort="low"; útil para medir el impacto del esfuerzo de razonamiento en la tasa de rechazos y en la longitud de las respuestas finales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos cuantitativos publicados son la tabla de selección de candidatos y las comprobaciones de verificación:

| Métrica | Valor (trial 75) |
|---|---|
| Respuestas finales con marcador de rechazo | 8 / 100 |
| KL condicional (base ‖ candidato) | 0,098717 nats |
| Extra short questions correct | 12 / 12 |
| Tokens del vocabulario verificados con logits finitos | 202.048 |
| Tensores modificados / totales | 38 / 1.436 |
| Respuestas completadas de la base y de trial 75 | 100 / 100 |

## Requisitos de hardware

- VRAM para inferencia: los pesos BF16 ocupan aproximadamente 55,5 GiB, por lo que se requiere bastante más memoria de GPU que la mera suma de pesos para tener en cuenta contexto y runtime. Doble GPU de 80 GB o más (A100/H100 80 GB) es el escenario natural para inferencia completa en BF16 sin cuantización adicional.
- GPU recomendadas: H100 80 GB, A100 80 GB; con cuantización a 4-bit (por ejemplo bitsandbytes) el modelo puede caber en configuraciones más modestas, aunque no se publican requisitos exactos.
- ¿Cabe en GPU consumer? En BF16 no es viable en una GPU de consumo típica (24 GB o menos). Con cuantización agresiva (4-bit o inferior) podría ser posible, pero no se dispone de datos publicados de su funcionamiento en hardware consumer.
- Distribución: Transformers con Accelerate para device_map="auto"; se documenta uso de CPU offload, que ralentiza sustancialmente la generación. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información.
- Latencia y throughput: no disponibles. Solo se documenta un cap de 2.048 tokens por turno en la evaluación y que la generación es greedy en los checks.

## Comparativa con modelos similares

No disponible.

## Limitaciones y advertencias

- La modificación tiene como objetivo reducir rechazos (frases de negativa) en respuestas finales. Al ser una ablación selectiva de seguridad, el modelo puede evadir salvaguardas del modelo base en casos fuera de los prompts de diagnóstico; se debe evaluar antes de uso en producción.
- La reducción de rechazos se midió solo en 100 prompts de harmful_behaviors y la KL condicional en 100 prompts de harmless_alpaca, en las primeras posiciones de la respuesta final; la divergencia posterior en la respuesta puede ser distinta.
- La evaluación de rechazos usó un conjunto cerrado de 33 frases normalizadas; puede haber rechazos con otras formulaciones no detectadas.
- El primer chequeo de 100 tokens encontró 32 coincidencias de palabras clave, pero ninguna generación llegó a una respuesta final; la metodología se reinició con un scorer que espera la respuesta final completa. Esto indica que los resultados publicados solo cubren respuestas completadas.
- Las pruebas locales se realizaron con Transformers 5.24.1 y PyTorch 2.11.0; versiones anteriores pueden fallar con MuseGlimmerForConditionalGeneration.
- Al fusionar el adaptador se advierte explícitamente de no volver a aplicar el LoRA; hacerlo duplicaría la actualización.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento del modelo se ha alterado respecto al base; la responsabilidad sobre el uso recae en quien lo despliegue.
- No se publica información sobre idiomas soportados, sesgos, o rendimiento en tareas estándar.
- No se documenta cuantización oficial del checkpoint; el BF16 puro requiere ~55,5 GiB de pesos y también espacio adicional para el contexto y el runtime.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Biogoly/Muse-Glimmer-1.5-Heretic
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Pull request de Ablación de Rango Arbitrario (ARA): https://github.com/p-e-w/heretic/pull/211
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Imagen de selección de trials: ./trial-selection.png (relativa al repositorio del modelo en Hugging Face)
