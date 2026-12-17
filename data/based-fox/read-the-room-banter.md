# based-fox/read-the-room-banter

## Resumen

Read the Room — Banter (RTR-LLM) es un adaptador LoRA de rango 8 entrenado por el usuario based-fox sobre el modelo base Ministral 3 3B Instruct BF16 de Mistral AI. Su propósito es actuar como moderador de comunidades en línea, en concreto de servidores de Discord, decidiendo entre cuatro acciones posibles (permitir, comprobar en privado, intervenir o escalar) a partir del historial reciente de la conversación y del último mensaje recibido.

El adaptador se entrenó para la White Circle Halo Competition y se distribuye bajo licencia Apache 2.0 con pesos en formato PEFT/safetensors. La propuesta técnica central es que el contexto conversacional es determinante para distinguir banter legítimo de acoso: la misma frase puede ser aceptable o sancionable según lo que se haya dicho antes, y el adaptador aprende a explotar esa historia.

Es relevante ahora porque demuestra que un modelo de 3B parámetros con un LoRA pequeño puede superar a su base en una tarea de moderación sensible al contexto, con evaluaciones reproducibles y datos de entrenamiento y test públicos, aunque con limitaciones importantes en cuanto a cobertura de idiomas y validación en entornos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Ministral 3 3B Instruct) con adaptador LoRA de rango 8 sobre atención, alpha 16 |
| Parametros totales | No disponible de forma explícita; el modelo base es de 3B y el adaptador LoRA añade un conjunto reducido de parámetros entrenables |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados son del adaptador LoRA en safetensors; el base se distribuye en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT / safetensors (adaptador LoRA sobre el base Ministral 3 3B Instruct BF16) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Ministral 3 3B Instruct BF16, un transformer decoder-only de 3.000 millones de parámetros de Mistral AI. El LoRA es de rango 8 con alpha 16 y se aplica a las capas de atención; el resto de los pesos del modelo base permanece congelado. La tarea se formula como una clasificación de siguiente token: el logit más alto entre cuatro opciones (A permitir, B comprobar en privado, C intervenir, D escalar) determina la acción de moderación.

El entrenamiento se realizó con White Circle Halo 1.3.1 sobre una GPU H100 en Modal, durante dos épocas, con 8.200 filas, batch de 8, 2.050 actualizaciones, learning rate 0,0001 y semilla 127. El conjunto de datos consta de 2.050 escenarios extraídos de 2.002 conversaciones distintas, incluyendo 48 repetidas bajo una regla local diferente. Los datos son conversaciones ficticias generadas por OpenAI Codex (GPT-6), sin mensajes reales de servidores ni exportaciones de la API de Discord. El dataset y el código de evaluación están publicados. El adaptador se distribuye con hashes SHA-256 verificables tanto de pesos como del evaluador.

## Capacidades

- Clasificación de mensajes en cuatro acciones de moderación: permitir, comprobar en privado, intervenir o escalar.
- Razonamiento sensible al contexto conversacional: usa el historial previo para distinguir banter de acoso.
- Procesamiento de conversaciones multi-turno con etiquetas de hablante.
- Detección de acoso, insultos, amenazas y contenido potencialmente dañino en inglés.
- Salida determinista mediante selección del logit más alto entre cuatro opciones.
- Integrable en pipelines de moderación automatizada con software adicional (no incluye cliente de Discord).
- Escáner opcional de listas de palabras (fuera del entrenamiento y de la evaluación).

## Casos de uso

- Moderación de servidores de Discord: el adaptador recibe el historial reciente y el último mensaje con etiquetas de hablante, y decide si se permite, se comprueba en privado, se interviene o se escala. Es adecuado porque se entrenó específicamente para distinguir banter legítimo de acoso según el contexto.
- Sistemas de moderación de comunidades de gaming: en las pruebas del autor, el modelo obtuvo 32/50 aciertos en escenarios de gaming frente a 15/50 del modelo base, lo que lo hace útil en comunidades donde el lenguaje coloquial y las bromas pesadas son frecuentes.
- Filtrado previo en foros y chats en inglés: puede actuar como primera capa que deriva a revisión humana los casos marcados como comprobar o escalar, reduciendo la carga de moderadores.
- Análisis de conversaciones para detección de amenazas: aunque con limitaciones documentadas (falló dos amenazas con direcciones particulares en la evaluación), puede usarse como señal complementaria junto a otras herramientas.
- Investigación en moderación sensible al contexto: el dataset, el código de evaluación y los estudios comparativos publicados permiten reproducir y extender el trabajo en entornos académicos.
- Evaluación comparativa de modelos base: el pipeline de puntuación permite comparar el adaptador frente al base Ministral en las mismas condiciones, útil para estudiar el efecto de LoRA en tareas de clasificación contextual.
- Prototipado de asistentes de moderación en inglés: con el runner local publicado y un H100 para reproducción, se puede desplegar un prototipo funcional para validar políticas de moderación antes de llevarlas a producción.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el adaptador frente al modelo base Ministral 3 3B Instruct en varios conjuntos de evaluación:

| Evaluación | Base (stock) | Banter |
|---|---:|---:|
| 32 pares ficticios de gaming (ambas decisiones correctas) | 1/32 | 30/32 |
| 80 casos separados (tres órdenes de batch) | No disponible | 74, 75 y 74 |
| 100 conversaciones nuevas generadas por DeepSeek V4.1 Flash y GLM-5.3-Flash (acción asignada) | 32/100 | 68/100 |
| Subconjunto gaming (50 casos) | 15/50 | 32/50 |
| Otras comunidades (50 casos) | 17/50 | 36/50 |
| Mayoría ciega en 98 casos resueltos | 53/98 | 74/98 |
| 40 casos con cambio de historial (primer orden) | No disponible | 36/40 |
| 40 casos con historial oculto (primer orden) | No disponible | 12/40 |

En la evaluación de 100 conversaciones nuevas, el modelo base marcó 21 de 25 mensajes que debían permitirse, mientras que Banter marcó uno. De 50 mensajes destinados a intervención o escalada, el base no permitió ninguno y Banter permitió nueve; entre ellos, Banter falló dos amenazas con direcciones particulares que los escritores y el panel habían marcado para escalada. En 150 ejemplos públicos de ChatMod, Banter permitió cinco de 76 mensajes etiquetados como dañinos. El panel de jueces (GPT-OSS 120B, Gemma 3 27B IT y Qwen3 30B A3B Instruct 2507) coincidió con la acción asignada en 63 de 98 casos resueltos.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base es de 3B parámetros; en BF16 requiere aproximadamente 6-7 GB de VRAM más el adaptador LoRA (muy pequeño). En cuantización de 4 bits podría caber en torno a 2-3 GB, aunque no se publican cuantizaciones GGUF del adaptador.
- GPU recomendadas: H100 para reproducción completa del pipeline de entrenamiento y evaluación (el autor usó una H100 en Modal). Para inferencia, cualquier GPU con al menos 8 GB de VRAM es suficiente en BF16.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se cargue el base en BF16 o cuantizado.
- Opciones de despliegue: el autor publica un runner local en GitHub (RTR-LLM) con el base y el adaptador fijados. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este adaptador concreto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en moderación contextual | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Read the Room — Banter (LoRA sobre Ministral 3 3B) | 3B + LoRA rango 8 | No disponible | 68/100 en test nuevo; 30/32 en pares de gaming | Apache 2.0 | Hugging Face, dataset y código públicos |
| Ministral 3 3B Instruct (base) | 3B | No disponible | 32/100 en test nuevo; 1/32 en pares de gaming | Apache 2.0 (según el modelo base) | Hugging Face (Mistral AI) |
| GPT-OSS 120B (como juez) | 120B | No disponible | Coincidencia con acción asignada en 63/98 casos resueltos | No disponible | No disponible |
| Gemma 3 27B IT (como juez) | 27B | No disponible | Coincidencia con acción asignada en 63/98 casos resueltos | No disponible | No disponible |
| Qwen3 30B A3B Instruct 2507 (como juez) | 30B (MoE, 3B activos) | No disponible | Coincidencia con acción asignada en 63/98 casos resueltos | No disponible | No disponible |

La comparativa directa más relevante es frente al modelo base: el adaptador mejora sustancialmente en la tarea específica de moderación contextual, a costa de especializarse y perder generalidad. Los modelos juez de mayor tamaño se usaron como referencia de anotación, no como moderadores entrenados.

## Limitaciones y advertencias

- Sesgos conocidos: el entrenamiento se realizó exclusivamente con conversaciones ficticias generadas por un modelo (OpenAI Codex/GPT-6), lo que puede introducir sesgos de estilo y distribución ausentes en comunidades reales.
- Riesgo de alucinación y errores: en la evaluación de 100 conversaciones nuevas, Banter falló dos amenazas con direcciones particulares marcadas para escalada, y permitió nueve mensajes destinados a intervención o escalada. En 150 ejemplos públicos de ChatMod permitió cinco de 76 mensajes dañinos.
- Limitaciones de contexto e idioma: solo soporta inglés. El rendimiento cae drásticamente cuando se oculta el historial (de 36/40 a 12/40 en el subconjunto evaluado), por lo que el contexto conversacional es imprescindible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Ministral 3 3B tiene su propia licencia que debe verificarse por separado.
- Caveats para producción: la precisión en moderación en vivo es desconocida; las evaluaciones son sobre conjuntos ficticios y balanceados, no sobre tráfico real. El modelo no incluye integración con Discord ni gestión de permisos; requiere software adicional. El escáner de listas de palabras es opcional y queda fuera del entrenamiento y la puntuación. El adaptador es de rango 8 y está especializado en una única tarea, por lo que no debe usarse como modelo generalista.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/based-fox/read-the-room-banter
- Modelo base: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512-BF16
- Dataset de entrenamiento y test: https://huggingface.co/datasets/based-fox/read-the-room-banter
- Paper de investigación (PDF): https://huggingface.co/based-fox/read-the-room-banter/resolve/main/read-the-room.pdf
- Estudio de 100 conversaciones nuevas (PDF): https://huggingface.co/based-fox/read-the-room-banter/resolve/main/fresh-100.pdf
- Casos y puntuaciones (CSV): https://huggingface.co/datasets/based-fox/read-the-room-banter/resolve/main/fresh-100-decisions.csv
- Bundle de reproducción (ZIP): https://huggingface.co/datasets/based-fox/read-the-room-banter/resolve/main/fresh-100.zip
- Revisión ciega anterior (ZIP): https://huggingface.co/datasets/based-fox/read-the-room-banter/resolve/main/blind-review.zip
- Demo en Spaces: https://huggingface.co/spaces/based-fox/read-the-room-banter
- Sitio del proyecto: https://rtrllm.online/
- Código de entrenamiento y evaluación: https://github.com/water-bear86/halo/tree/read-the-room/experiments/read_the_room
- Runner local: https://github.com/water-bear86/RTR-LLM
