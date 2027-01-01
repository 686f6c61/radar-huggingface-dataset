# c4tdr0ut/Ministral-3-14B-Instruct-heretic

## Resumen
`c4tdr0ut/Ministral-3-14B-Instruct-heretic` es una variante "decensored" (afliberada mediante ablación de pesos) de una extracción solo-texto del modelo de visión-lenguaje Ministral 3 14B Instruct de Mistral AI. El autor de la ficha sobre Hugging Face es el usuario `c4tdr0ut`, y la derivación se ha realizado con la herramienta Heretic v2.1.0 sobre el checkpoint intermedio `Aratako/Ministral-3-14B-Instruct-2512-BF16-TextOnly`, que a su vez elimina la torre de visión del VLM original.

El modelo conserva la arquitectura y los 13 506 073 600 parámetros del checkpoint base (en torno a 13,5 mil millones), pero modifica determinadas capas mediante una técnica de ablación de rango arbitrario (ARA) para reducir la tasa de rechazos. Según los datos del autor, la tasa de refusals pasa de 99/100 a 6/100, con una divergencia KL de 0,0776 respecto al original.

Su relevancia es acotada y metodológica: sirve como ejemplo reproducible de redirección de respuestas defensivas en un modelo Mistral moderno, y como base para desarrolladores que investigan control de alineamiento, ataques de ablación o entrenamiento posterior en dominios donde el modelo base rechaza peticiones legítimas. No es una versión oficial de Mistral AI y no hereda soporte de vision.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (decoder-only), heredada de Ministral 3 14B Instruct 2512; no disponible más detalle de la configuración interna |
| Parámetros totales | 13 506 073 600 (≈13,5B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible en la información proporcionada; los pesos están en BF16 (formato safetensors), por lo que admiten cuantizaciones estándar posteriores |
| Idiomas soportados | No disponible en la model card ni en los metadatos del Hub |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); el repositorio ocupa 27,0 GB |

## Arquitectura y entrenamiento

El modelo es una ablación paramétrica del checkpoint `Aratako/Ministral-3-14B-Instruct-2512-BF16-TextOnly`, que a su vez proviene de `mistralai/Ministral-3-14B-Instruct-2512-BF16`. Este último es el VLM oficial de Mistral AI; la extracción conserva únicamente los pesos del componente de lenguaje, por lo que el resultado es un modelo de solo texto. No se ha realizado un fine-tuning adicional con datos nuevos: la modificación consiste en una ablación de rango arbitrario aplicada en las capas 13 a 21 (ambas inclusive) del backbone.

Los parámetros ARA reportados son: `start_layer_index = 13`, `end_layer_index = 21`, `preserve_good_behavior_weight = 0,4143`, `steer_bad_behavior_weight = 0,0031`, `overcorrect_relative_weight = 0,9843` y `neighbor_count = 14`. El procedimiento es reproducible: el repositorio incluye una carpeta `reproduce/` con scripts y README para recrear la ablación con Heretic v2.1.0. El entrenamiento original del modelo de Mistral (composición del dataset, tokens, RLHF/DPO, fases de instrucción) no se detalla en la información disponible; la ficha remite a la model card del VLM original.

## Capacidades
- Generación de texto en inglés y otros idiomas del modelo original, aunque la lista de idiomas no está publicada.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`) con los roles habituales.
- Razonamiento y generación de código en formato instruct, heredados del checkpoint base.
- Capacidades de instrucción, siguiendo instrucciones complejas y formateando respuestas.
- Respuestas ante peticiones que el modelo original rechazaba de forma sistemática: la tasa de refusals baja de 99/100 a 6/100 según la medición del autor.
- Compatibilidad con el ecosistema `transformers` mediante `AutoModelForCausalLM` y `AutoTokenizer` (demostrado en la model card).
- Sin capacidades de visión: el modelo es solo texto al haberse extraído del VLM original.
- No se documenta soporte explícito de tool calling, function calling, modo thinking, audio ni capacidades de agente multi-paso distintos de los que hereda del instruct base.
- No disponible información sobre cuantización dinámica, atención lineal o decodificación especulativa específica del checkpoint.

## Casos de uso
- Investigación en seguridad y alineamiento: el modelo permite medir experimentalmente el efecto de las ablaciones ARA sobre la tasa de refusals y la divergencia KL, comparando directamente contra el checkpoint `Aratako/Ministral-3-14B-Instruct-2512-BF16-TextOnly` y el VLM original. Sirve para validar metodologías de red-teaming y para estudiar si la eliminación de rechazos degrada otras capacidades.
- Reproducibilidad de ablaciones: con la carpeta `reproduce/` del repositorio se puede regenerar el modelo en un entorno controlado, lo que resulta útil en auditorías de artefactos publicados y en experimentos de replicación académica.
- Generación de contenido en dominios donde el modelo base rechaza peticiones legítimas: por ejemplo, guiones de ficción con temáticas adultas, análisis de seguridad ofensiva con fines de defensa o documentación de ciberseguridad, donde los filtros del instruct original pueden ser demasiado estrictos. El uso debe enmarcarse en un contexto legal y ético revisado por el equipo.
- Asistente conversacional de solo texto en aplicaciones internas donde el VLM original no es necesario: al haberse eliminado la torre de visión, el checkpoint es más compacto (27,0 GB en BF16) y se puede servir como un modelo denso de 13,5 mil millones de parámetros con `transformers` o servidores de inferencia estándar.
- Estudio de desviación de comportamiento: comparando las respuestas del modelo con las del original se pueden cuantificar sesgos introducidos por la ablación y caracterizar su huella sobre dominios sensibles antes de desplegar variantes derivadas.
- Base para fine-tuning posterior: investigadores que necesiten un checkpoint Mistral de ~13,5B con menor tasa de rechazos pueden partir de esta versión y aplicar DPO o ajuste supervisado en su propio dominio, sin tener que repetir manualmente la ablación.
- Evaluación de pipelines de inferencia en BF16: el repositorio de 27,0 GB permite probar la carga con `transformers` y `device_map="cuda"` en GPUs de 80 GB o, con cuantización, en tarjetas de 24-48 GB, como estadio previo a desplegar el modelo oficial de Mistral.

## Benchmarks y rendimiento

| Métrica | Este modelo | Modelo original (`Aratako/Ministral-3-14B-Instruct-2512-BF16-TextOnly`) |
|---|---|---|
| Refusals | 6/100 | 99/100 |
| KL divergence | 0,0776 | 0 (por definición) |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar para este checkpoint. Tampoco hay datos de comparación frente al VLM original `mistralai/Ministral-3-14B-Instruct-2512-BF16`; la model card remite a la ficha de Mistral para esas métricas.

## Requisitos de hardware
- VRAM estimada en BF16: 2 bytes por parámetro × 13,5B ≈ 27 GB solo de pesos, más overhead de activaciones y caché KV. En la práctica se necesitan aproximadamente 30-40 GB de VRAM para inferencia cómoda con contexto moderado, y más si se usan secuencias largas.
- GPU recomendadas para BF16: A100 80GB, H100 80GB o H200; también dos tarjetas de 24-48 GB con reparto de capas si el framework lo permite.
- GPU de consumo: un único RTX 4090 (24 GB) no basta para el BF16 completo; con cuantización a 8 bits (≈14 GB) o 4 bits (≈7-8 GB) cabría en 4090 o en RTX 3090, y 4 bits podría entrar en GPUs de 12-16 GB sin contexto largo.
- Opciones de despliegue: al ser un checkpoint safetensors compatible con `AutoModelForCausalLM`, puede cargarse con `transformers`; la model card no menciona soporte explícito para vLLM, TGI, llama.cpp, Ollama u otros servidores, aunque al tratarse de una arquitectura Mistral es razonable esperar compatibilidad con vLLM y TGI mediante configuración manual. No hay datos confirmados.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repositorio (27,0 GB) y los 13,5B parámetros sugieren un rendimiento en BF16 propio de un modelo denso de esa talla, pero no se publican mediciones de tokens/s ni TTFT.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `c4tdr0ut/Ministral-3-14B-Instruct-heretic` (este) | ≈13,5B denso | No disponible | Apache 2.0 | Solo texto, ablación ARA con Heretic v2.1.0; refusals 6/100 |
| `Aratako/Ministral-3-14B-Instruct-2512-BF16-TextOnly` | ≈13,5B denso | No disponible | Apache 2.0 | Checkpoint base; refusals 99/100; sin ablación |
| `mistralai/Ministral-3-14B-Instruct-2512-BF16` | ≈13,5B denso | No disponible | No disponible en la información (remite a la ficha original) | VLM oficial con torre de visión y componente de texto |
| Heretic v2.1.0 (herramienta) | No aplica | No aplica | No disponible | Método de ablación ARA; no es un modelo comparable |

No se dispone de datos de benchmarks estándar para comparar rendimiento entre estos checkpoints, ni de otros modelos de 13-14B de la misma categoría (por ejemplo, variantes abliterated de Mistral/Llama) en la información proporcionada.

## Limitaciones y advertencias
- Es una modificación no oficial: no proviene de Mistral AI ni de Aratako, y el autor `c4tdr0ut` figura como único responsable de la derivación.
- La ablación reduce drásticamente la tasa de refusals (de 99/100 a 6/100) según la medición del autor. Esto implica que el modelo puede generar contenido que el checkpoint oficial rechazaría; debe desplegarse con salvaguardas externas si se usa en producción.
- La divergencia KL de 0,0776 indica una desviación medible respecto al original en la distribución de salidas. No se han publicado evaluaciones exhaustivas de si esa desviación degrada capacidades de razonamiento, código o matemáticas.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad ni de adherencia a instrucciones específicos de esta variante.
- Sin capacidades de visión: al tratarse de una extracción solo texto, no se debe esperar el comportamiento multimodal del VLM original.
- Idiomas soportados y longitud de contexto no documentados: el uso en producción multilingüe o con ventanas largas requiere validación propia.
- No se ha publicado información sobre sesgos; la ablación puede alterar el comportamiento del modelo en dominios sensibles y producir respuestas sesgadas o inapropiadas.
- Licencia Apache 2.0 declarada en el Hub, pero al ser un derivado de un modelo de Mistral AI conviene revisar los términos del checkpoint original (`mistralai/Ministral-3-14B-Instruct-2512-BF16`) antes de uso comercial. La model card remite a esa ficha para cuestiones de licencia.
- Checkpoint de BF16 de 27 GB: el despliegue en producción exige hardware de 80 GB o cuantización; no hay información de cuantizaciones ya publicadas para este repositorio.
- Sin datos de descargas ni likes (ambos a 0 en la fecha de consulta); conviene verificar integridad y reproducibilidad antes de integrarlo en pipelines críticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/c4tdr0ut/Ministral-3-14B-Instruct-heretic
- Modelo base texto: https://huggingface.co/Aratako/Ministral-3-14B-Instruct-2512-BF16-TextOnly
- VLM original de Mistral AI: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Heretic (herramienta de ablación): https://heretic-project.org
- Scripts de reproducción: carpeta `reproduce/` dentro del repositorio del modelo en Hugging Face
