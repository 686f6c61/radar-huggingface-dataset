# br1-pist/Muse-Glimmer-1.5-30B-AgentCoder

## Resumen

Muse Glimmer 1.5 30B AgentCoder es un ajuste fino (fine-tuning) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B realizado por el usuario br1-pist. El checkpoint adapta el modelo base a una tarea concreta: responder preguntas a partir de registros o documentos suministrados, citar los identificadores de origen que respaldan la respuesta y abstenerse cuando la evidencia es insuficiente o contradictoria. Está pensado para flujos de QA con base documental, donde la trazabilidad de la cita es tan importante como la respuesta.

El proceso de post-entrenamiento se hizo en dos fases: primero un ajuste supervisado (SFT) con 430 conversaciones en inglés y después una optimización directa de preferencias (DPO) con 400 pares de respuestas aceptadas y rechazadas. Ambos adaptadores LoRA se fusionaron en los pesos del modelo base, de modo que el repositorio contiene un modelo completo en BF16, con codificador de visión, procesador, tokenizador y plantilla de chat.

Es relevante ahora porque propone una interfaz de salida estructurada —campos `status`, `answer` y `source_ids`— que obliga al modelo a distinguir entre evidencia suficiente e insuficiente, una capacidad útil para sistemas de agentes y verificación documental. El modelo es de 30.000 millones de parámetros y la tarjeta del autor no documenta una innovación arquitectónica propia: hereda la base de Meta y añade el comportamiento de abstención y citación mediante datos y DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) del tipo muse_glimmer, con codificador de vision integrado; detalles internos de atencion y capas no disponibles |
| Parametros totales | 30.000 millones (segun el nombre del modelo base); cifra no verificada por el autor |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explicita; las secuencias de entrenamiento llegaron a 1.792 tokens en SFT y 960 tokens (prompt mas respuesta) en DPO |
| Tipos de cuantizacion | no disponible (el export oficial esta en BF16; no se publican versiones cuantizadas) |
| Idiomas soportados | ingles (`en`); no se declaran otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (30 shards), config.json, procesador y tokenizador incluidos |
| Pipeline en Hugging Face | image-text-to-text |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B |
| Libreria recomendada | transformers 5.27.1 (torch 2.13.0, torchvision 0.28.0, accelerate 1.16.0) |
| Tamano del repositorio | 59,6 GB |
| Generacion | sampling con temperature 1.0, top-p 0.95, top-k 64; parada en `<\|end_of_text\|>` (200001) y `<\|eot\|>` (200008) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Muse Glimmer 1.5 30B de Meta, un modelo multimodal de tipo image-text-to-text con codificador de visión y procesador propios que la tarjeta referencia bajo la etiqueta `muse_glimmer`. El autor no describe modificaciones estructurales respecto al modelo base: el trabajo consiste en adaptadores LoRA fusionados sobre BF16, mas la plantilla de chat y la configuración de generación exportadas. La plantilla admite los niveles de esfuerzo de razonamiento `low`, `medium`, `high` y `xhigh`, y separa en la respuesta los campos `content`, `reasoning_content` y `tool_calls`.

El entrenamiento se realizó en dos etapas el 29 de diciembre de 2026, cada una en una instancia AWS SageMaker `ml.p5.48xlarge` con ocho GPU H100 de 80 GB, en BF16, con FSDP2 de ocho vías, checkpointing de activaciones, kernel FlashAttention 3, AdamW fusionado, norma máxima de gradiente 0,5 y semilla 42.

- **Fase 1 - SFT:** 430 conversaciones en inglés (387 de entrenamiento y 43 de validación), repartidas en 400 de QA basada en evidencia, 10 de búsqueda de fuentes, 10 de reconciliación de registros y 10 de inspección de figuras a partir de metadatos textuales. Las dos últimas incluyen interacciones de herramientas renderizadas. Se convirtió el razonamiento del asistente a los canales nativos de Glimmer y se enmascararon las etiquetas para que solo los tokens del asistente contribuyesen a la pérdida. LoRA con rango 8, alpha 16, dropout 0,1; dos épocas, 50 actualizaciones, batch efectivo de 16 conversaciones, ratio de aprendizaje 5e-5 con planificador lineal y warmup de 2 actualizaciones, weight decay 0,1, longitud máxima de 1.792 tokens.
- **Fase 2 - DPO:** 400 pares (360 de entrenamiento y 40 de validación) con respuestas preferidas y rechazadas sobre el mismo paquete de evidencia. Los rechazos incluyen afirmaciones sin respaldo, abstenciones innecesarias y respuestas que citan el registro equivocado. La política inicial y la referencia congelada fueron el modelo resultante del SFT fusionado. DPO sigmoide con `beta=0.1`, LoRA rango 8, alpha 16, dropout 0,0; dos épocas, 46 actualizaciones, batch efectivo de 16 pares, ratio de aprendizaje 2,8e-6 con planificador coseno, warmup de 2 actualizaciones, weight decay 0,01, máximo de 960 tokens por prompt más respuesta. Se exportó el adaptador de la época con menor pérdida de validación.

## Capacidades

- Respuesta a preguntas de QA basada en evidencia documental: recibe una pregunta y un conjunto de registros con identificadores estables y responde citando los decisivos.
- Abstención calibrada: devuelve `status: INSUFFICIENT` con `answer: null` cuando la evidencia no resuelve la pregunta, y enumera los registros incompletos o contradictorios.
- Salida estructurada en JSON con los campos `status` (`SUPPORTED` o `INSUFFICIENT`), `answer` y `source_ids`.
- Manejo de negaciones explícitas: un registro firmado que indica cancelación respalda una respuesta negativa, mientras que un borrador por sí solo no.
- Razonamiento configurable mediante niveles `low`, `medium`, `high` y `xhigh` (el entrenamiento usó `xhigh`); el razonamiento se devuelve en un campo separado (`reasoning_content`) del contenido visible (`content`).
- Tool calling / function calling: la plantilla de chat renderiza y parsea `tool_calls`; los esquemas se pueden pasar con el argumento `tools=` y la aplicación anfitriona ejecuta la función y devuelve el resultado como mensaje de herramienta.
- Uso conversacional multi-turno mediante plantilla de chat y salida separada de reasoning y tool calls.
- Capacidad multimodal declarada por el pipeline y por la inclusión del codificador de visión, con datos de inspección de figuras a partir de metadatos textuales; no se detalla el alcance real de comprensión visual.
- Soporte de inglés; no se declaran capacidades multilingües.

## Casos de uso

- QA sobre expedientes y registros internos con citación obligatoria: se envía la pregunta junto con los registros etiquetados como `[S1]`, `[S2]`, etc., y el modelo devuelve el JSON con `status`, `answer` y `source_ids`, lo que permite auditar qué documento sostiene cada afirmación.
- Cumplimiento y auditoría documental: en revisiones donde una afirmación sin respaldo es un riesgo, la abstención explícita (`INSUFFICIENT`) evita respuestas inventadas y separa los casos en los que falta evidencia de aquellos en los que la evidencia es contradictoria.
- Asistentes de agentes que consultan fuentes antes de responder: las conversaciones de entrenamiento incluyen interacciones de herramienta registradas (búsqueda de fuentes y reconciliación de registros), de modo que el modelo puede integrarse en un bucle donde llama a una búsqueda, recibe registros nuevos y recién entonces emite la respuesta citada.
- Conciliación de registros contradictorios: escenarios con un borrador frente a un documento firmado (como el ejemplo de la planificación de entrega del martes frente al recibo del miércoles), útiles para sistemas de logística, facturación o gestión de pedidos que deben priorizar la fuente autoritativa.
- Inspección de figuras y gráficos descritos por metadatos: la fase de SFT incluyó diez ejemplos de inspección de figuras a partir de metadatos textuales, aplicables a paneles de datos o informes donde los valores se adjuntan como registros estructurados.
- Extracción de respuestas cerradas con trazabilidad en bases de conocimiento: el control de formato JSON facilita el encadenamiento con validadores posteriores que comprueben que cada `source_id` citado existe en el paquete de entrada.
- Asistente conversacional con herramientas en inglés: si se necesitan llamadas a funciones, la plantilla admite esquemas vía `tools=` y devuelve los `tool_calls` separados del texto para que el orquestador los ejecute.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 59,6 GB en safetensors BF16, coherente con unos 30.000 millones de parámetros a dos bytes por peso más el codificador de visión, el procesador y el tokenizador. La cifra de parámetros no está verificada por el autor.
- El ejemplo oficial usa `device_map="auto"` en BF16, lo que exige aproximadamente 60 GB solo para los pesos, más la caché KV y el margen de activaciones. No cabe en GPU de consumo con 24 GB en BF16; sí cabe en una GPU de 80 GB o repartido con descarga de capas entre varias GPU.
- GPU recomendadas: H100 80 GB o A100 80 GB para BF16 completo; el entrenamiento se realizó con ocho H100 80 GB (SageMaker `ml.p5.48xlarge`) y DPO lo usó igual, si bien eso corresponde al ajuste con LoRA y FSDP2, no a la inferencia.
- En GPU de consumo solo es viable con cuantizacion a 4 u 8 bits, que no está publicada en el repositorio; la calidad de una cuantizacion propia no está documentada.
- Opciones de despliegue: la tarjeta solo valida `transformers==5.27.1` con `AutoModelForImageTextToText` y `AutoProcessor`. No se publican recetas ni conversiones para vLLM, llama.cpp, Ollama o TGI; el tag `endpoints_compatible` aparece en los metadatos de la ficha de Hugging Face.
- Latencia y throughput: no disponibles; no se publican medidas.
- El consumo de memoria puede reducirse con `reasoning_effort` en `low` o `medium`, pero la calidad en esos niveles no ha sido validada por el autor, que entrenó con `xhigh`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad | Enfoque |
|---|---|---|---|---|---|---|
| br1-pist/Muse-Glimmer-1.5-30B-AgentCoder | 30.000 millones (no verificado) | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face, safetensors BF16 | QA con evidencia, abstención y citación JSON |
| meta-models/Muse-Glimmer-1.5-30B (modelo base) | 30.000 millones (no verificado) | no disponible | Si (image-text-to-text) | Apache 2.0 (segun la tarjeta del ajuste) | Hugging Face | Modelo general multimodal; sin el protocolo `status`/`source_ids` |
| Alternativas de 30B con QA documental y citacion | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación homogénea es con el modelo base del que deriva. Ninguna de las dos fichas publica resultados de benchmarks, por lo que la mejora en abstención y citación solo puede verificarse evaluando el ejemplo de la tarjeta o una muestra propia.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: las 430 conversaciones de SFT y los 400 pares de DPO son en inglés, por lo que no hay garantía de calidad del protocolo JSON ni de la citación en castellano u otros idiomas.
- Volumen de datos muy reducido: 387 conversaciones de entrenamiento y 360 pares de DPO, con 43 y 40 de validación. El ajuste es estrecho y no cubre dominios distintos de los de esos ejemplos.
- Riesgo de sobreajuste al formato: el modelo puede emitir JSON correcto con `source_ids` plausibles pero incorrectos cuando los registros de entrada no se parecen a los del entrenamiento. La validación del cumplimiento de que los identificadores citados existan y respalden la respuesta debe hacerse en código.
- Riesgo de alucinación perseguido explícitamente por la tarea, pero no eliminado: el modelo puede emitir `SUPPORTED` con una respuesta no respaldada; DPO penalizó casos de este tipo, no los elimina.
- Nivel de razonamiento recomendado `xhigh`: usarlo con `low` o `medium` es un camino no entrenado y puede degradar la abstención calibrada.
- Capacidad de comprensión visual heredada sin evaluación publicada: los datos de visión consisten en diez ejemplos de inspección de figuras a partir de metadatos textuales; no hay evidencia de rendimiento en tareas de visión más exigentes.
- Longitud de contexto no documentada: las secuencias de entrenamiento llegan a 1.792 tokens (SFT) y 960 tokens (DPO); usarlo con paquetes de evidencia mucho más largos está fuera de lo validado.
- Entrega de tool calling: la aplicación debe ejecutar la función y devolver el resultado; el modelo no enlaza directamente con servicios externos.
- Licencia Apache 2.0, que permite uso comercial e inclusión de avisos de atribución; no obstante, la tarjeta no incluye política de datos ni términos adicionales, y el autor declara que la cifra de parámetros no está verificada.
- Advertencia de procedencia: el ID de autor y las fechas (creado el 30 de diciembre de 2026) son posteriores a los referentes públicos conocidos de este tipo de modelos; conviene verificar la fuente antes de desplegarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/br1-pist/Muse-Glimmer-1.5-30B-AgentCoder
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper, blog o demo del ajuste: no disponible
- Repositorio de codigo: no disponible
