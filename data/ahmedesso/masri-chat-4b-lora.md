# Ahmedesso/masri-chat-4b-lora

## Resumen

Masri Chat 4B (LoRA) es un adaptador LoRA de PEFT publicado por Ahmedesso sobre el modelo base MBZUAI-Paris/Nile-Chat-4B, un modelo de 4.000 millones de parámetros desarrollado por MBZUAI-Paris y construido sobre la arquitectura Gemma. Su objetivo concreto es mejorar la comprensión del árabe egipcio (arz) en lo relativo a expresiones idiomáticas, títulos y significado implícito, un área en la que los modelos generalistas suelen fallar al carecer de contexto cultural.

El adaptador se entrenó con QLoRA (r=16, alpha=16, cuantización 4-bit NF4) sobre 2.882 ejemplos, combinando el corpus Kínayat de expresiones egipcias con sus significados y frases de ejemplo, el dataset sintético kakugo-arz y respuestas del dialecto árabe filtradas de arabic-dialect-dpo. La relevancia del modelo radica en que ofrece una mejora medible en tareas de interpretación cultural sin necesidad de reentrenar el modelo base completo, con un coste computacional muy bajo: una sola pasada en una GPU Kaggle T4.

En la evaluación realizada por el autor sobre 90 escenarios culturales egipcios, el adaptador acierta 65 frente a los 52 del modelo base, y reduce la pérdida de validación de 1,995 a 1,602 en 60 conversaciones reservadas. El repo pesa aproximadamente 0,1 GB y se distribuye bajo la licencia Gemma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Nile-Chat-4B (transformer, modelo base Gemma de 4B) |
| Parámetros totales | Adaptador LoRA: no disponible (rango r=16); modelo base: 4.000 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Nile-Chat-4B) |
| Tipos de cuantización | QLoRA 4-bit NF4 durante el entrenamiento; inferencia en bfloat16 según el ejemplo de uso |
| Idiomas soportados | arz (árabe egipcio), ar (árabe estándar) según la model card; el modelo base soporta más idiomas |
| Licencia | Gemma Terms of Use (hereda del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo no es un transformer completo entrenado desde cero, sino un adaptador LoRA de rango 16 (alpha=16) aplicado sobre Nile-Chat-4B, que a su vez es un modelo de 4.000 millones de parámetros. El entrenamiento se realizó con QLoRA (cuantización 4-bit NF4), una sola pasada, tasa de aprendizaje 1e-4, sobre 2.882 ejemplos de los siguientes datasets: kakugo-arz (sintético, generado por otro modelo de lenguaje) combinado con arabic-dialect-dpo filtrado (unas 1.970 filas con licencia Apache-2.0), Kínayat (325 entradas de expresiones con significados repetidos dos veces más 150 adicionales, bajo CC-BY-4.0) y 30 respuestas redactadas por el autor repetidas cuatro veces. El entrenamiento se ejecutó en una GPU Kaggle T4 gratuita, con apoyo de código y runs asistidos por Claude según la propia model card.

No se especifica si el creador empleó RLHF o DPO en el proceso de adaptación, tampoco el número exacto de tokens vistos durante el entrenamiento ni la composición detallada del dataset filtrado. El adaptador hereda la arquitectura y tokenizador del modelo base Nile-Chat-4B.

## Capacidades

- Generación de texto en árabe egipcio (arz) y árabe estándar (ar).
- Comprensión de expresiones idiomáticas y significado implícito en contexto dialectal egipcio, principal mejora declarada por el autor (de 52 a 65 aciertos sobre 90 escenarios).
- Conversación multi-turno dentro de los límites del modelo base.
- Interpretación de títulos culturales y matices regionales.
- Respuestas redactadas en árabe egipcio natural según el prompt de sistema del ejemplo de la model card.
- No se declaran capacidades de visión, audio ni tool calling específicas del adaptador.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Atención al cliente en árabe egipcio: el adaptador interpreta mejor frases como las frases culturales y expresiones ambiguas que aparecen en conversaciones reales, lo que reduce malentendidos con clientes que escriben en dialecto.
- Traducción de intenciones para sistemas de clasificación: útil en pipelines que analizan reseñas o mensajes sobre cultura egipcia y necesitan distinguir intención implícita frente al literal.
- Investigación lingüística sobre dialecto egipcio: evalúa y compara respuestas ante escenarios culturales (datasets como clap-purdue/egy-cultural-scenarios), con un rendimiento medible superior al modelo base.
- Asistentes educativos sobre modismos egipcios: ayuda a estudiantes a comprender expresiones del día a día cuando se acompaña de ejemplos.
- Generación de diálogos y guiones en árabe egipcio: producción de contenido creativo con tono natural localismo, dentro del alcance de la licencia Gemma.
- Análisis de sentimiento y matiz cultural en redes sociales: las métricas sobre escenarios culturales sugieren mejor capacidad de capturar ironía o matiz frente al modelo base.
- Prototipado rápido en entornos con recursos limitados: el adaptador pesa 0,1 GB y puede cargarse sobre el base en GPUs de consumo.

## Benchmarks y rendimiento

Los únicos resultados publicados por el autor son los siguientes (test propio, en cuantización 4-bit, sin comparación con Nile-Chat-12B):

| Métrica | Nile-Chat-4B | Este adaptador |
|---|---|---|
| Elección de modismo (90 escenarios culturales egipcios) | 52 | 65 |
| Pérdida de validación (60 conversaciones reservadas) | 1.995 | 1.602 |

Notas del autor: el test de modismos utiliza clap-purdue/egy-cultural-scenarios con dos opciones por escenario, evaluando ambos órdenes; el azar sería 45; ningún modismo de Kínayat que aparezca en entrenamiento se encuentra entre las respuestas de test. Se arreglaron 13 escenarios sin análisis adicional. El autor indica explícitamente que esta prueba no demuestra que el modelo sea mejor en general.

## Requisitos de hardware

- VRAM estimada para inferencia: depende del modelo base de 4B; en bfloat16 cabría en GPUs de gama alta de consumo con 12-24 GB, y en cuantización 4-bit en GPUs de 8 GB (no verificado por el autor en inferencia).
- GPU recomendadas: el autor entrenó en una Kaggle T4 (16 GB); para produccción se recomienda RTX 4090, A100 o H100 por velocidad, sin datos medidos de latencia.
- compatible con GPUs de consumo: sí, al menos RTX 3090/4090 con cuantización o bfloat16 según memoria disponible.
- Opciones de despliegue: `transformers` + `peft` (según ejemplo de la model card); otros frameworks no están documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en test del autor | Licencia | Notas |
|---|---|---|---|---|---|
| Este adaptador (masri-chat-4b-lora) | LoRA sobre 4B | No disponible | Elección de modismo: 65/90; pérdida val.: 1.602 | Gemma Terms | Mejora específica en árabe egipcio |
| Nile-Chat-4B (base) | 4B | No disponible | Elección de modismo: 52/90; pérdida val.: 1.995 | Gemma Terms | Modelo base sin adaptación egipcia |
| Nile-Chat-12B | 12B | No disponible | No comparado por el autor | No disponible | Mayor tamaño; el autor declara no haberlo comparado |

## Limitaciones y advertencias

- Sigue fallando en expresiones conocidas (el autor cita «عمل من الحبة قبة») y en hechos generales básicos (cita la capital de Australia).
- Explicaciones de modismos aprendidos aparecen en árabe estándar (fusha), no en egipcio.
- No debe usarse para consejos médicos, legales ni financieros.
- Los resultados provienen de un test pequeño ejecutado en 4-bit y no demuestran superioridad general.
- Parte de los datos de entrenamiento (kakugo-arz) son sintéticos y el origen de las respuestas de arabic-dialect-dpo no está especificado.
- Licencia Gemma Terms of Use: aplica la Sección 3.2 y la Prohibited Use Policy; cualquier redistribución debe incluir copia completa de los términos (GEMMA_TERMS.md).
- El adaptador no está afiliado ni respaldado por Google ni por MBZUAI.
- Riesgo de alucinación en temas culturales fuera del dominio entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/Ahmedesso/masri-chat-4b-lora
- Modelo base Nile-Chat-4B: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Paper Nile-Chat: https://arxiv.org/abs/2507.04569
- Dataset clap-purdue/egy-cultural-scenarios: https://huggingface.co/datasets/clap-purdue/egy-cultural-scenarios
- Kínayat (Beyond Understanding, EACL 2026): https://aclanthology.org/2026.eacl-long.341/
- Gemma Terms of Use: https://gemma.ai/resources/terms/
- Prohibited Use Policy: https://gemma.ai/resources/prohibited-use/
