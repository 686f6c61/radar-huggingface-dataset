# Microck/gemma-dated-api-policy-v2

## Resumen

Microck/gemma-dated-api-policy-v2 es un adaptador LoRA de atención (attention LoRA) entrenado sobre el modelo base google/gemma-4-26B-A4B-it, un transformer MoE de 26.000 millones de parámetros totales y 4.000 millones activos. Lo desarrolla Microck en el contexto de la White Circle Halo Competition, utilizando la herramienta de entrenamiento Halo. El adaptador resuelve un problema muy concreto: que un agente lea reglas de precedencia fechadas en manuales de API (handbooks) y aplique la cláusula correcta antes de ejecutar una escritura a través de la API o de rechazarla.

La innovación principal es que el adaptador escribe una nota de resolución corta antes de su primera acción, con un estado por cláusula, el ordenamiento que pide el manual, los candidatos y la cláusula gobernante. Según la model card, en el test de intercambio de instrucciones (mismo manual, dos frases de precedencia distintas) el modelo base pasó ambas lecturas en 8 de 72 manuales y el adaptador en 67 de 72. En mundos con reglas no vistas durante el entrenamiento, el base pasó 65 de 252 y el adaptador 235 de 252.

Es relevante ahora porque aborda un fallo típico de los agentes con tool calling: ignorar la regla de precedencia y aplicar la cláusula equivocada. El adaptador es pequeño (rank 8, una época, 1.800 actualizaciones) y se distribuye como pesos PEFT en safetensors bajo licencia Apache 2.0, lo que facilita su integración sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de atención sobre transformer MoE (modelo base google/gemma-4-26B-A4B-it) |
| Parametros totales | No disponible para el adaptador (modelo base: 26B) |
| Parametros activos | No disponible para el adaptador (modelo base: 4B, segun nomenclatura A4B) |
| Longitud de contexto | 2.816 tokens usados en entrenamiento; contexto del modelo base no disponible |
| Tipos de cuantizacion | No disponible (pesos PEFT en safetensors; cuantizacion del base no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención de rango 8 sobre el modelo base google/gemma-4-26B-A4B-it (revision 4d7ae4984b7db7de8f8457170b3f1a419ee76d52). Se entrenó con la herramienta Halo durante una época, con 1.800 actualizaciones sobre 1.802 filas con enmascaramiento de completado (completion-masked), semilla 13, contexto de 2.816 tokens y una sola GPU H200. El objetivo de entrenamiento es que el adaptador produzca una nota de resolución antes de su primera acción: un estado por cláusula, el ordenamiento solicitado por el manual, los candidatos y la cláusula gobernante, seguida de una llamada a herramienta o de una respuesta JSON final.

La evaluación se diseñó con protocolos preregistrados (competition/artifacts/resolve-protocol.json, heldout-protocol.json y swap-protocol.json) y comparó base y adaptador bajo el mismo prompt, con el modo de razonamiento desactivado en ambos brazos. El conjunto retenido es un ajuste duro construido con fechas de fin exclusivas y trampas de cláusulas expiradas; el propio autor advierte que ese conjunto puede superarse sin leer la frase de precedencia, por lo que el test de intercambio de instrucciones se añadió como medida específica de lectura de la regla.

## Capacidades

- Lectura de reglas de precedencia fechadas en manuales de API y selección de la cláusula gobernante.
- Generación de una nota de resolución estructurada (bloque que empieza por RESOLUTION y termina con la cláusula gobernante y el alcance de escritura).
- Tool calling: tras la nota, emite una llamada a herramienta o una respuesta JSON final.
- Razonamiento multi-paso acotado: filtrado de cláusulas candidatas, ordenamiento según la regla y resolución de la petición fechada.
- Capacidad de rechazo cuando ninguna cláusula permite la escritura.
- Funcionamiento con el modo de razonamiento desactivado (thinking off) en las evaluaciones.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Agentes de cumplimiento sobre APIs empresariales: el adaptador lee el manual de políticas con cláusulas fechadas y determina qué cláusula gobierna una petición antes de ejecutar la escritura, reduciendo escrituras no autorizadas.
- Automatización de facturación y reembolsos: ante una petición con fecha, identifica la política vigente (por ejemplo, fecha de inicio más temprana o regla menos específica) y emite la llamada correcta o el rechazo.
- Integración en pipelines de tool calling: la nota de resolución previa actúa como traza auditable de por qué se eligió una cláusula, útil para revisión y depuración en producción.
- Sistemas de atención al cliente con políticas versionadas: el agente aplica la cláusula correcta según la fecha de la solicitud y el manual vigente, en lugar de la política más reciente por defecto.
- Evaluación de robustez de agentes: sirve como referencia para medir si un modelo lee realmente la regla de precedencia o la infiere por heurísticas, mediante el test de intercambio de instrucciones.
- Investigación en adaptadores de atención: caso reproducible de un LoRA de rango 8 entrenado en una sola GPU para una tarea de resolución de reglas, útil para estudiar generalización a reglas no vistas.

## Benchmarks y rendimiento

| Strict pass | Base | Adapter | Diferencia, pp [IC 95% emparejado] |
|---|---:|---:|---|
| Reglas retenidas del entrenamiento, ajuste duro, 252 mundos | 65/252 | 235/252 | +67,46 [+61,11, +73,41] |
| De esos, regla de inicio más temprano | 38/126 | 125/126 | +69,05 [+61,11, +76,98] |
| De esos, regla menos específica | 27/126 | 110/126 | +65,87 [+55,56, +75,40] |
| Reglas entrenadas en redacciones nuevas, ajuste natural, 360 mundos | 296/360 | 356/360 | +16,67 [+12,78, +20,56] |

| Test de intercambio de instrucciones | Base | Adapter |
|---|---:|---:|
| Pares con ambas lecturas superadas (medida con puerta) | 8/72 | 67/72 |

El autor señala que un lector perfecto que eligiera el ordenamiento al azar pasaría aproximadamente 18 de 72 pares, y que cuatro scripts que ignoran la frase de precedencia pasan 0 de 72 pares. En el conjunto retenido, un script que nunca lee la frase pasa 250 de 252 mundos, por lo que esa puntuación por sí sola no demuestra que el adaptador siga la frase.

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base google/gemma-4-26B-A4B-it (26B totales, 4B activos) y de la cuantización elegida.
- GPU recomendadas: el entrenamiento usó una H200; para inferencia se requiere hardware capaz de servir el modelo base, sin datos publicados de VRAM.
- GPU de consumo: no disponible; no se especifica si el modelo base cabe en GPUs consumer en alguna cuantización.
- Despliegue: pesos PEFT en safetensors; se integra cargando el adaptador sobre el modelo base con la librería PEFT. Opciones de servido (vLLM, llama.cpp, Ollama, TGI) no especificadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (adaptadores LoRA para resolución de reglas de precedencia en tool calling).

## Limitaciones y advertencias

- El conjunto retenido es un ajuste duro construido con trampas de cláusulas expiradas: 152 de los 187 fallos del base nombran una cláusula expirada, por lo que la brecha mide principalmente esa trampa; la tasa base del 25,8% corresponde a ese prompt y esos límites.
- Un script que nunca lee la frase de precedencia pasa 250 de 252 mundos retenidos, así que esa métrica no demuestra lectura de reglas no entrenadas; el test de intercambio de instrucciones es la evidencia pertinente.
- La regla menos específica es la más débil: en 13 de sus 16 fallos el adaptador nombró la cláusula que elegiría una regla entrenada y escribió la línea de ordenamiento incorrecta en 15 mundos de ese tipo, 11 de los cuales fallaron.
- El adaptador espera el prompt de nota del checkout de la competición (competition/api-worlds/handbooks.py, función prompt); fuera de ese formato su comportamiento no está caracterizado.
- Las evaluaciones se hicieron con el modo de razonamiento desactivado; con razonamiento activado la ventaja medida se reduce a coste en peticiones permitidas, según el autor.
- Sesgos conocidos, riesgo de alucinación general y cobertura de idiomas: no disponibles.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-26B-A4B-it tiene sus propias condiciones que deben respetarse.
- El repositorio ocupa 0,0 GB y registra 9 descargas y 0 likes; es un artefacto de competición, no un modelo de producción validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Microck/gemma-dated-api-policy-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Herramienta de entrenamiento Halo: https://github.com/whitecircle/halo
