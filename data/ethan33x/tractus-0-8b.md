# Ethan33X/Tractus-0.8B

## Resumen

Tractus-0.8B es un modelo de decisión de doble modo con 0,82 mil millones de parámetros, desarrollado por Ethan33X y afinado a partir de Qwen/Qwen3.5-0.8B-Base. Su propósito no es la generación de texto libre, sino la selección y puntuación de opciones tipadas: recibe un conjunto de alternativas y devuelve una decisión calibrada. Combina un modo System 1 de pasada única (puntuación de opciones con cero tokens generados) con un modo System 2 de deliberación adaptativa guiada por temperatura.

El modelo se enmarca en la línea de investigación Tractus, presentada en el paper arXiv:2611.40633, que propone modelos fundacionales de decisión con deliberación guiada por temperatura. Tractus-0.8B es la variante más pequeña de la familia y está pensada para entornos con recursos limitados; según su model card, por debajo de 4B parámetros el modo System 2 sin restricciones entra frecuentemente en bucles de repetición (99,6 % de fallos de parseo en el barrido uniforme de 4K), por lo que el modo calibrado de pasada única (Tractus-decision) es el recomendado por defecto en este tamaño.

Es relevante ahora porque propone una alternativa a los LLM generativos en tareas de clasificación, enrutamiento y decisión: en lugar de decodificar texto, puntúa opciones directamente, lo que reduce latencia y coste computacional. Su licencia es MIT modificada y solo declara soporte de inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5, tag `qwen3_5_text`) |
| Parámetros totales | 1.006.672.704 (según safetensors); el autor declara 0,82B |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens en las evaluaciones del paper (familia Tractus); no se especifica para la variante 0.8B |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT modificada (`modified-mit`, etiquetada como `other`) |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

Tractus-0.8B es un post-entrenamiento sobre Qwen/Qwen3.5-0.8B-Base, un transformer decoder-only de la familia Qwen3.5. Sobre esa base se añade un comportamiento de decisión tipada: el modelo puntúa opciones discretas en lugar de generar texto libre, lo que constituye el modo System 1 de pasada única (cero tokens generados). El modo System 2 añade deliberación adaptativa guiada por temperatura, con enrutamiento basado en la brecha de puntuaciones (Gap-Only routing en la variante 9B) y un mecanismo de rescate denominado Ratchet.

La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset de post-entrenamiento, más allá de la referencia al Decision Index 0.3 como conjunto de evaluación. Tampoco se especifica si hubo RLHF o DPO. La innovación técnica principal es el paradigma dual System 1 / System 2 con calibración (Thermostasis) para producir probabilidades de decisión calibradas, evaluadas mediante error de calibración esperado (ECE).

## Capacidades

- Decisión tipada: selección y puntuación de opciones discretas con salida calibrada.
- Modo System 1 de pasada única: resuelve decisiones sin generar tokens (latencia mínima).
- Modo System 2 de deliberación adaptativa guiada por temperatura.
- Clasificación y enrutamiento (routing) entre alternativas.
- Calibración de confianza (Thermostasis, ECE medido).
- Capacidades multimodales declaradas en los tags de la model card.
- Razonamiento causal evaluado en JevBench 231.
- Conversacional (tag `conversational`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés declarado.

## Casos de uso

- Enrutamiento de consultas en sistemas de atención al cliente: el modelo puntúa a qué departamento o flujo corresponde cada mensaje en una sola pasada, sin generar texto, lo que reduce la latencia frente a un LLM generativo.
- Clasificación de tickets y correos: asignación de categorías tipadas con una puntuación de confianza calibrada que permite fijar umbrales de derivación a revisión humana.
- Filtrado y moderación de contenido: decisión binaria o multiclase sobre si un contenido cumple política, con calibración que facilita el ajuste de umbrales de precisión/recall.
- Decisión de cuándo invocar una herramienta o API (when2call): el modelo decide si procede llamar a una función externa antes de responder, evaluado en el benchmark When2Call.
- Selección de respuesta en pipelines de generación: dado un conjunto de candidatos generados por otro modelo, Tractus puntúa y elige el mejor, actuando como reranker de decisiones.
- Evaluación de relevancia en búsqueda y recomendación: puntuación de pares consulta-documento o usuario-ítem como clasificador calibrado.
- Control de agentes con presupuesto de cómputo: el modo System 1 resuelve los casos fáciles y solo escala a deliberación cuando la brecha de puntuaciones es pequeña, optimizando coste.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| Decision Index 0.3 | Balanced Skill | 18,07 |
| Decision Index 0.3 | Balanced Raw Accuracy | 37,66 % |
| JevBench 231 | Overall Accuracy (Dual-Mode Tractus, HF 4K) | 70,13 % |

La model card incluye además tablas comparativas de la familia Tractus en tamaños 9B y 4B frente a APIs comerciales (Gemini Decision 1, TypeSafe Jev 1.14, GPT-6 Luna, Gemini 3.5 Flash-Lite) y Qwen3.5, pero no se aportan resultados específicos de la variante 0.8B en esos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 2 GB para los pesos (1.006.672.704 parámetros), más overhead de activaciones y caché KV.
- En cuantización de 8 bits: en torno a 1 GB; en 4 bits: en torno a 0,5-0,7 GB (estimación a partir del número de parámetros; no confirmada por el autor).
- Cabe holgadamente en cualquier GPU de consumo (RTX 3060, RTX 4060, RTX 4090) e incluso en CPU para el modo System 1.
- Despliegue: transformers (librería declarada); compatible con endpoints. Soporte de vLLM, llama.cpp, Ollama o TGI: no confirmado en la información disponible.
- Latencia: la model card reporta para la variante 9B en modo decisión 47,4 ms de mediana (batch=1, una plantilla) y 0,14 s con tres plantillas; no se aportan cifras de latencia para la variante 0.8B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tractus-0.8B | 0,82B (1,01B en safetensors) | Hasta 262.144 en la familia; no especificado para 0.8B | Decisión tipada dual-mode | MIT modificada | Hugging Face |
| Qwen3.5-0.8B-Base | 0,8B | No disponible | LLM generativo base | Según Qwen | Hugging Face |
| Tractus-4B | 4B | Hasta 262.144 | Decisión tipada dual-mode | MIT modificada | Hugging Face |
| Tractus-9B | 9B | Hasta 262.144 | Decisión tipada dual-mode | MIT modificada | Hugging Face |

La comparación con APIs comerciales de decisión (Gemini Decision 1, TypeSafe Jev 1.14, GPT-6 Luna) solo está publicada para las variantes 4B y 9B, no para la 0.8B.

## Limitaciones y advertencias

- Por debajo de 4B parámetros, el modo System 2 sin restricciones produce bucles de repetición con un 99,6 % de fallos de parseo en el barrido uniforme de 4K; el autor recomienda usar el modo Tractus-decision de pasada única como opción por defecto.
- Solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- Los benchmarks del model-index están marcados como no verificados y proceden del propio autor.
- Riesgo de alucinación y sesgos: no documentado en la información disponible; al ser un modelo de decisión tipada, el riesgo se traslada a decisiones mal calibradas más que a texto inventado.
- Licencia MIT modificada: es necesario revisar el archivo LICENSE para conocer las restricciones exactas de uso comercial, ya que la etiqueta de Hugging Face figura como `other`.
- No hay datos publicados sobre tool calling, agentes ni cuantizaciones soportadas para esta variante.
- El número de parámetros declarado por el autor (0,82B) no coincide con el recuento real de safetensors (1,01B); conviene verificar el tamaño efectivo antes de dimensionar el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ethan33X/Tractus-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base
- Paper: https://arxiv.org/abs/2611.40633
- Repositorio GitHub: https://github.com/XieShaocong33Ethan/Tractus
- Dataset Decision Index 0.3: https://huggingface.co/datasets/Ethan33X/tractus-decision-index-0.3
- Referencia de puntuaciones comerciales (DataCamp): https://www.datacamp.com/blog/gemini-decision-1
