# logic65/Qwen3.8-Whittle-dev

## Resumen

Whittle dev es un checkpoint de investigación publicado por David Aylward (usuario logic65) que documenta un proceso de compresión y destilación aplicado sobre Qwen/Qwen3.8-27B-FP8. No es un asistente terminado ni un modelo listo para producción: el propio autor lo describe como una "research preview" y como el registro de un método de compresión junto con sus mediciones. El repositorio contiene principalmente scripts, planes de poda, adaptadores LoRA y mezclas de datos, más que pesos finales utilizables.

El interés técnico del trabajo reside en la metodología experimental: quince "formas" (shapes) del modelo, desde 14,7B hasta 20,8B de parámetros, evaluadas contra el mismo atlas de conocimiento de 80 sondas y la misma batería de generación de 39 prompts. De ahí salen hallazgos concretos sobre dónde reside el conocimiento en la red, cómo se manifiesta el bucle degenerativo como caída de la probabilidad de fin de turno, y por qué la destilación secuencial encadenada acumula error si no se corrige con un objetivo global.

La relevancia actual es doble: por un lado ofrece datos empíricos poco habituales sobre compresión de transformers de 27B; por otro, advierte de trampas prácticas (limitaciones de llama.cpp con LoRA en esta arquitectura, metadatos de peft rechazados por Hugging Face, normas entrenadas que no se fusionan). El autor indica que la línea activa es ahora Whittle-Next / Whittle-Qwen-3.8, por lo que este checkpoint pertenece a una línea anterior (agosto de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8, con estaciones de atención y capas recurrentes (proyección GDN fusionada); el repositorio incluye planes de poda y variantes MoE |
| Parametros totales | Variable según la forma; el modelo base es de 27B y las variantes medidas van de 14,7B a 20,8B |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el base model es FP8; se menciona QLoRA en el proceso de curado) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptadores LoRA y planes en `.pt`; scripts Python y plantillas Jinja) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B en FP8. Sobre él, el autor aplica un proceso de compresión en varias etapas: poda de profundidad (eliminación de bloques de capas seleccionados por "block pricing" o por identidad medida), poda de anchura (reducción uniforme de las MLP al 50%), destilación de conocimiento de un trunk de 64 capas a uno de 32, y reparación posterior mediante QLoRA y adaptadores de curado (`moe-heal-lora`, `tri-heal-lora`). El repositorio incluye scripts de entrenamiento SFT, destilación, evaluación y construcción de planes MoE (`moe27_build.py`, `kd_moe_train_v2/v3/v4.py`, `a100_sft_tri.py`).

Los hallazgos técnicos documentados son específicos y verificables en las tablas del autor. La destilación secuencial por etapas acumuló un error relativo que creció 70 veces a lo largo de 24 etapas encadenadas, dejando el modelo ensamblado en 12/39 en la batería; noventa minutos de ajuste fino global lo llevaron a 31/39, lo que sugiere que el conocimiento estaba mal coordinado y no destruido (el reconocimiento forzado pasó de 0/7 a 5/7). La absorción de una estación de atención completa en sus dos vecinas recurrentes cuesta 0,0045 de error relativo, frente a 0,035 si se elimina. La colocación de las capas importa más que la cantidad: tres recortes del mismo tamaño y misma regla de selección puntúan 0,648, 0,544 y 0,379 en el atlas, con solo la separación de atención como diferencia. También se documenta que el daño por anchura es latente (el modelo reconoce respuestas que ya no recuerda) mientras que el daño por profundidad borra el conocimiento.

## Capacidades

- Generación de texto y respuesta a baterías de prompts de conocimiento general y dominios específicos (web-dev, identificadores poco frecuentes), según las mediciones del autor.
- Reconocimiento forzado entre opciones (forced-choice), usado como métrica de conocimiento latente.
- Capacidad de parada de turno medible: la probabilidad de fin de turno cae de 0,53 en el modelo intacto a 0,05 en los peores recortes, lo que se traduce en bucles degenerativos.
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el autor señala que el modelo necesita post-entrenamiento.
- Capacidades multilingües: no disponibles.
- Capacidades especiales: el repositorio incluye `chat_template.jinja` y `chat_template_nothink.jinja`, lo que indica soporte de plantilla de chat con y sin etiquetas think; no se detalla el comportamiento del modo de razonamiento.

## Casos de uso

- Investigación en compresión de modelos: el repositorio sirve como banco de pruebas reproducible para comparar estrategias de poda de profundidad frente a poda de anchura, con métricas de atlas y batería ya definidas.
- Estudio de interpretabilidad: las sondas por dominio y el análisis de la probabilidad de fin de turno permiten investigar dónde se localiza el conocimiento y cómo se manifiesta el fallo de parada en modelos comprimidos.
- Reproducción de destilación secuencial: los scripts `kd_student_train.py`, `kd_teacher_pass.py` y `kd_moe_train_v*.py` permiten replicar el pipeline y medir la acumulación de error entre etapas.
- Desarrollo de adaptadores de reparación: los adaptadores `moe-heal-lora` y `tri-heal-lora` con sus máscaras (`masks.pt`) sirven para experimentar con técnicas de curado posteriores a la poda.
- Docencia y formación técnica: los hallazgos sobre colocación de capas y absorción frente a eliminación son material concreto para explicar el funcionamiento interno de un transformer a gran escala.
- Evaluación de herramientas: el aviso sobre la incapacidad de llama.cpp de aplicar LoRA a esta arquitectura (por el reshape de la proyección GDN fusionada) es un caso de prueba útil para pipelines de despliegue.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el atlas de 80 sondas y la batería de 39 prompts. No se dispone de MMLU, HumanEval ni GSM8K.

| Forma | Parámetros | Batería | Método |
|---|---|---|---|
| Whittle-16B v1 heal | 16,8B | 36/39 | corte a 44 capas, poda de anchura al 25%, 3 h de QLoRA |
| 48L cut | 20,8B | 35/39 | 16 capas eliminadas por block pricing, sin entrenamiento |
| Restored 18.3B | 18,3B | 34/39 | trunk de 44 capas con bloques 8-11 reinsertados a anchura completa |
| v40 identity-guided | 16,8B | 31/39 | 40 capas elegidas por identidad medida, sin entrenamiento |
| Tri repaired | 14,7B | 31/39 | 64 capas destiladas a 32 y reparadas |
| 44L cut | 19,2B | 28/39 | bandas contiguas eliminadas |
| w50 uniform width | 18,3B | 27/39 | todas las MLP a la mitad, todas las capas conservadas |
| Tri raw, pre-heal | 14,7B | 12/39 | destilación antes de cualquier reparación |

Datos adicionales: la probabilidad de fin de turno pasa de 0,53 (intacto) a 0,05 (peor recorte) y vuelve a 0,55 al restaurar los bloques 8-11. El error relativo de absorción es 0,0045 frente a 0,035 de eliminación. El error por etapa creció 70 veces en 24 etapas encadenadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo de 14,7B en FP16 requiere del orden de 30 GB, y en cuantización de 4 bits alrededor de 8-10 GB; un modelo de 20,8B en FP16 ronda los 42 GB. Estas cifras son estimaciones genéricas, no medidas publicadas por el autor.
- GPU recomendadas: el autor menciona que los entrenadores y el proof of concept de destilación "corren en dos tarjetas de 12 GB", y que usó horas de GPU alquiladas (los scripts incluyen `a100_sft_tri.py`, lo que sugiere uso de A100 para SFT).
- Cabe en GPU de consumo: sí, según la afirmación del autor sobre dos tarjetas de 12 GB para los pipelines de entrenamiento; para inferencia del modelo completo en FP8 se requiere hardware de mayor capacidad.
- Opciones de despliegue: el autor advierte que llama.cpp no puede aplicar LoRA a esta arquitectura por el reshape de la proyección GDN fusionada, por lo que la fusión es obligatoria. No se documentan despliegues con vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Batería propia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Whittle dev (este) | 14,7B-20,8B según forma | no disponible | 12/39 a 36/39 | Apache 2.0 | Pesos parciales, orientado a investigación |
| Qwen3.8-27B-FP8 (base) | 27B | no disponible | referencia intacta (0,53 de probabilidad de fin de turno) | Apache 2.0 | Público en Hugging Face |
| Whittle-tri-14.7B | 14,7B | no disponible | variante publicada con pesos probados | Apache 2.0 | Público, recomendado por el autor para ejecución |
| Whittle-Qwen-3.8-35B-A3B | 35B (MoE) | no disponible | línea activa, sin datos en esta ficha | Apache 2.0 | Público |

La comparación con modelos de la misma categoría fuera de la familia Whittle no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo necesita post-entrenamiento y que es una research preview, no un asistente terminado.
- Sesgos conocidos: no documentados; al derivar de Qwen3.8, hereda los del modelo base, que no se detallan.
- Riesgo de alucinación y bucles: la caída de la probabilidad de fin de turno de 0,53 a 0,05 en los peores recortes produce bucles degenerativos; es el fallo más documentado.
- El modelo reparado recita reglas en prosa sin aplicarlas: contesta 30 a "10 + 2 * 5", lo que evidencia que los ejercicios sintéticos enseñan la formulación, no la habilidad.
- Los fragmentos de replay amplifican el formato que contienen, lo que puede sesgar el estilo de salida.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin post-entrenamiento no es apto para producción.
- Advertencias de tooling: peft escribe una ruta base local en los metadatos del adaptador que Hugging Face rechaza; las normas en `modules_to_save` se entrenan pero no las transporta ni la ruta LoRA ni una fusión ingenua; llama.cpp no puede aplicar LoRA a esta arquitectura.
- El repositorio (2,2 GB) contiene sobre todo scripts, planes y adaptadores; los pesos de todas las variantes no están subidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/logic65/Qwen3.8-Whittle-dev
- Variante recomendada para ejecución: https://huggingface.co/logic65/Qwen3.8-Whittle-tri-14.7B
- Línea activa Whittle-Qwen-3.8: https://huggingface.co/logic65/Whittle-Qwen-3.8-35B-A3B
- Colección "Models you can run": https://huggingface.co/collections/logic65/whittle-models-you-can-run-6a82e929ca80146cde320f0b
- Colección "Research and dev": https://huggingface.co/collections/logic65/whittle-research-and-dev-6a82e929e52c7347edf9ec64
- Apoyo al autor: https://ko-fi.com/davida81328
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B-FP8
