# Ahmedesso/masri-chat-4b-lora

## Resumen

Masri Chat 4B LoRA es un adaptador LoRA (no un modelo completo) publicado por el usuario Ahmedesso sobre el modelo base MBZUAI-Paris/Nile-Chat-4B, orientado a mejorar la comprensión de expresiones idiomáticas, refranes e intención implícita en árabe egipcio (arz). Su propósito concreto es que el modelo interprete mejor frases con sentido figurado propias del dialecto egipcio, como «ربنا يسهل» dicho por un superior ante una petición de aumento, un caso en el que el modelo base tiende a responder de forma literal.

El adaptador se entrenó con QLoRA (r=16, alpha=16, cuantización 4-bit NF4) sobre 2.882 ejemplos, en una sola pasada y con un T4 gratuito de Kaggle. La evaluación que reporta el autor es limitada: una prueba de elección entre dos opciones sobre 90 escenarios culturales egipcios (52 aciertos en el base frente a 65 con el adaptador, donde el azar estaría en 45) y una pérdida de validación sobre 60 conversaciones reservadas (1,995 del base frente a 1,602 del adaptador). El propio autor advierte que no demuestra una mejora general.

Es relevante ahora porque los dialectos árabes, y el egipcio en particular, están mal cubiertos por los modelos generalistas, y este adaptador ofrece una forma ligera (peso del repositorio de 0,1 GB) de especializar un modelo de 4B. La licencia heredada es la Gemma Terms of Use, con las restricciones de uso de la sección 3.2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el transformer denso del modelo base Nile-Chat-4B |
| Parametros totales | No disponible para el adaptador; el modelo base es de 4B (no se detalla el número exacto) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | El adaptador se entrenó con QLoRA 4-bit NF4; el modelo base se puede cuantizar en 4 bits y bfloat16 según el ejemplo de uso |
| Idiomas soportados | arz (árabe egipcio) y ar (árabe estándar) |
| Licencia | gemma (Gemma Terms of Use, con Prohibited Use Policy) |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El repositorio contiene únicamente un adaptador LoRA sobre MBZUAI-Paris/Nile-Chat-4B, un modelo de lenguaje de 4B parámetros de la familia Nile-Chat de MBZUAI-Paris. El adaptador se entrenó con QLoRA: rango r=16, alpha=16, cuantización 4-bit NF4, tasa de aprendizaje 1e-4, una sola pasada sobre 2.882 ejemplos, ejecutado en una T4 de Kaggle.

Los datos de entrenamiento se componen de: aproximadamente 1.970 filas de kakugo-arz y arabic-dialect-dpo filtrado (licencias Apache-2.0 según las fichas de los datasets; el autor señala que kakugo-arz es sintético, generado por otro modelo de lenguaje, y que el origen de las respuestas de arabic-dialect-dpo no consta en su ficha); 325 ejemplos del dataset Kinayat (CC-BY-4.0, Attia et al.), con significados y frases, contando dos veces los significados, más 150 adicionales; y 30 respuestas escritas por el autor, repetidas cuatro veces. El autor indica que el código y el entrenamiento se realizaron con ayuda de Claude.

## Capacidades

- Generación de texto en árabe egipcio y árabe estándar, con prompt de sistema en egipcio coloquial.
- Interpretación de expresiones idiomáticas, refranes e intención implícita en árabe egipcio, principal objetivo del ajuste.
- Comprensión de contexto conversacional en dialecto egipcio (el ejemplo de la ficha simula una interacción sobre un superior que responde «ربنا يسهل»).
- El adaptador no añade capacidades nuevas al modelo base: hereda las de Nile-Chat-4B, que no se detallan en la información disponible.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente en dialecto egipcio: el modelo puede mantener diálogos con clientes que emplean habla coloquial y refranes, y matizar respuestas ante frases ambiguas como «ربنا يسهل» o «إن شاء الله» para evitar interpretaciones literales.
- Análisis de sentimiento y de intención en comentarios y mensajes de redes sociales de Egipto, donde abundan expresiones figuradas que los modelos entrenados solo en árabe estándar suelen malinterpretar.
- Localización de contenido y atención en productos digitales para el mercado egipcio, generando respuestas con registro coloquial coherente.
- Investigación en dialectología computacional: el adaptador permite evaluar cuánto mejora la comprensión de fenómenos culturales con un ajuste LoRA de bajo coste (0,1 GB de pesos) sobre un modelo de 4B.
- Educación y tutoría lingüística: explicar el significado de expresiones egipcias, aunque el autor advierte que las explicaciones aprendidas durante el entrenamiento están en árabe estándar (fusha).
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un 4B cuantizable en 4 bits, es viable en GPUs de consumo, por lo que encaja en prototipos y aplicaciones locales de nicho.
- Subtitulado o moderación de contenido con jerga egipcia: el ajuste ayuda a reconocer si una frase implica una burla o una respuesta negativa indirecta en un contexto laboral o educativo.

## Benchmarks y rendimiento

| Modelo | Elección idiomática (90 escenarios) | Pérdida de validación (60 chats reservados) |
|---|---|---|
| Nile-Chat-4B | 52 | 1,995 |
| Este adaptador (masri-chat-4b-lora) | 65 | 1,602 |

Notas: la prueba de elección idiomática se realizó sobre el dataset clap-purdue/egy-cultural-scenarios, con dos opciones por escenario, puntuando ambos órdenes; el azar estaría en 45. Según el autor, ninguna expresión de Kinayat usada en el entrenamiento aparece entre las respuestas del test (comprobado por solapamiento de texto normalizado). Se corrigieron 13 escenarios y no se rompió ninguno respecto al modelo base. La prueba se ejecutó en 4-bit y con una muestra pequeña, y no se compara con Nile-Chat-12B.

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,1 GB; el requisito real viene del modelo base de 4B. En 4 bits, en torno a 3 GB de VRAM; en bfloat16, alrededor de 8-9 GB (estimación orientativa; el autor no publica cifras).
- GPU recomendadas: el autor entrenó en una T4. Para inferencia, cualquier GPU con 8 GB o más sirve en bfloat16; en 4 bits cabe en GPUs de consumo como RTX 3060 Ti, RTX 4070 o superiores.
- Cabe en GPU de consumo: sí, con cuantización de 4 bits en tarjetas de 6-8 GB (estimación).
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial de la ficha); vLLM y llama.cpp no se mencionan en la documentación del adaptador, y el formato PEFT debe fusionarse con el base antes de usar algunos servidores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| masri-chat-4b-lora | Adaptador LoRA sobre 4B | No disponible | arz, ar | gemma | Hugging Face (0 descargas, 0 likes al consultar) |
| Nile-Chat-4B (base) | 4B (exactos no disponibles) | No disponible | árabe (dialectos, según su ficha) | No indicada en esta información | Hugging Face, MBZUAI-Paris |
| Nile-Chat-12B | 12B (referencia del autor; no evaluado) | No disponible | árabe (dialectos) | No indicada en esta información | Hugging Face, MBZUAI-Paris |
| Modelos generalistas de 4B (p. ej. Gemma) | 4B aprox. | No disponible | multilingüe | Gemma Terms of Use | Hugging Face |

No se dispone de comparativas con otros adaptadores LoRA para dialecto egipcio en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce que el modelo sigue equivocándose en refranes conocidos como «عمل من الحبة قبة» y en hechos generales básicos como la capital de Australia.
- Las explicaciones de expresiones vistas en entrenamiento se generan en árabe estándar (fusha), no en egipcio.
- No debe usarse para consejos médicos, legales o financieros, según indica el autor.
- La evaluación es muy pequeña (90 escenarios y 60 conversaciones), en 4 bits, realizada por el autor y sin comparación con Nile-Chat-12B; el propio autor aclara que no demuestra una mejora general.
- Parte de los datos de entrenamiento es sintética (kakugo-arz) y el origen de las respuestas de arabic-dialect-dpo no consta en su ficha, lo que impide auditar completamente su procedencia.
- Licencia Gemma Terms of Use: se aplican las restricciones de uso de la sección 3.2 y la Prohibited Use Policy a quien use o redistribuya el adaptador; la copia completa de los términos (GEMMA_TERMS.md) debe acompañar cualquier redistribución.
- Sin afiliación ni respaldo de Google ni de MBZUAI; los pesos son modificaciones del autor del repositorio.
- Riesgo de alucinación en hechos factuales, plausible dado el tamaño de 4B y el ajuste de dominio, aunque no se cuantifica.
- No se documenta soporte de tool calling, agentes ni ventana de contexto ampliada.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/Ahmedesso/masri-chat-4b-lora
- Modelo base: https://huggingface.co/MBZUAI-Paris/Nile-Chat-4B
- Paper Nile-Chat: https://arxiv.org/abs/2507.04569
- Dataset Kinayat (paper): https://aclanthology.org/2026.eacl-long.341/
- Dataset Kinayat: https://huggingface.co/datasets/menaattia/Kinayat
- Dataset kakugo-arz: https://huggingface.co/datasets/ptrdvn/kakugo-arz
- Dataset arabic-dialect-dpo: https://huggingface.co/datasets/HeshamHaroon/arabic-dialect-dpo
- Dataset de evaluación clap-purdue/egy-cultural-scenarios: https://huggingface.co/datasets/clap-purdue/egy-cultural-scenarios
- Términos de Gemma: https://gemma.ai/resources/terms/
- Política de usos prohibidos de Gemma: https://gemma.ai/resources/prohibited-use/
