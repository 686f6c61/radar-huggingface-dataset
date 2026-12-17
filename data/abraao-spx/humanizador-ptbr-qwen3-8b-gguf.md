# Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf

## Resumen

Humanizador PT-BR Qwen3-8B v4 es un ajuste fino del modelo Qwen/Qwen3-8B de Alibaba, publicado por el usuario Abraao-SPX, orientado a reescribir textos generados por IA en portugués de Brasil (PT-BR) para que suenen naturales, fluidos y directos, preservando íntegramente hechos, cifras, fechas, siglas, negaciones y términos técnicos. El modelo se distribuye en formato GGUF cuantizado en Q4_K_M (4,68 GB) y es compatible con Ollama y llama.cpp.

El ajuste se realizó mediante SFT con LoRA (r=32) seguido de una etapa ligera de DPO, usando Unsloth, sobre un conjunto de 2.399 pares construidos a partir de redacciones reales del ENEM USP, artículos periodísticos en PT-BR, Wikipedia en portugués y entradas sintéticas filtradas por distancia estructural y fidelidad factual. El modelo opera en modo non-thinking (sin etiquetas think), con una ventana de contexto heredada de Qwen3-8B.

Su relevancia radica en que aborda un problema concreto y poco cubierto: la reescritura editorial en portugués brasileño con restricciones estrictas de fidelidad factual, algo que los modelos generalistas suelen incumplir al introducir títulos, clichés o alterar cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3-8B) |
| Parametros totales | 8.190.735.360 (8,19 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Q4_K_M (publicada, 4,68 GB) |
| Idiomas soportados | Portugués (pt, foco en PT-BR) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (biblioteca gguf) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer decoder-only denso de 8,19 mil millones de parámetros. El ajuste se hizo en dos etapas con Unsloth: primero SFT en bf16 con LoRA de rango 32, entrenando solo sobre respuestas (`train_on_responses_only`) y con el modo thinking desactivado; el mejor checkpoint se restauró en el paso 280 con una pérdida de validación de 0,9450. Después se aplicó una etapa ligera de DPO con 396 pares chosen/rejected, beta=0,1 y learning rate 5e-6, que penalizó títulos inventados en la primera línea, copias casi literales de la entrada y clichés o guiones largos típicos de IA, alcanzando un 100 % de precisión en recompensas y un margen de 1,358.

El dataset de entrenamiento (2.399 pares) combina redacciones del ENEM USP con nota igual o superior a 760 (sin párrafo de propuesta de intervención), artículos periodísticos revisados en PT-BR, artículos largos de Wikipedia en portugués (más de 800 palabras, sin encabezados) y entradas sintéticas generadas con Qwen/Qwen3-14B-AWQ mediante vLLM. Estas entradas sintéticas se filtraron con una distancia de similitud de secuencia obligatoria entre 0,20 y 0,58 (media final 0,405), verificación bidireccional de fidelidad factual (bloqueo de números, siglas y negaciones inventadas o invertidas) y descarte de PT-PT, español, francés, encabezados espurios, guiones excesivos y frases de más de 55 palabras.

## Capacidades

- Generación y reescritura de texto en portugués brasileño con foco en naturalidad editorial.
- Preservación de fidelidad factual: mantiene números, fechas, siglas, negaciones y términos técnicos del texto original.
- Eliminación de artefactos típicos de IA: títulos inventados, clichés y guiones largos (en la evaluación de 30 textos se reportan 0 títulos inventados y 0 clichés).
- Manejo de listas con viñetas y estilos discursivos o académicos (el pipeline oficial preprocesa listas con formato de negrita).
- Modo de operación non-thinking: respuestas directas sin etiquetas think.
- Conversacional, con plantilla ChatML calibrada en el Modelfile oficial.
- No se documentan capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso.

## Casos de uso

- Reescritura de borradores generados por IA para trabajos universitarios en PT-BR: el modelo elimina títulos inventados y clichés manteniendo cifras y siglas, algo crítico en textos académicos con datos concretos.
- Edición editorial en medios digitales: permite humanizar notas de prensa o artículos redactados con asistencia de IA antes de publicación, con la ventaja de que el pipeline oficial hace retry automático si la similitud con la entrada es demasiado alta.
- Limpieza de documentación técnica en portugués: al preservar términos técnicos y siglas, resulta adecuado para reescribir manuales, fichas de producto o documentación de software sin alterar nombres de API ni versiones.
- Preparación de contenidos para redes y boletines: convierte textos planos generados por IA en prosa más directa y fluida, con temperatura recomendada de 0,75 en el Modelfile.
- Postprocesado en pipelines de generación aumentada (RAG): puede colocarse como etapa final para naturalizar respuestas generadas por otro modelo, siempre que el contenido factual se mantenga en la entrada.
- Evaluación y docencia sobre detección de IA: el benchmark del autor con ZeroGPT (media 21,55 % frente a 31,55 % en v3) lo convierte en una referencia útil para estudiar cómo evoluciona la detección tras reescritura.
- Despliegue local en Ollama: con un solo comando (`ollama run hf.co/Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf`) se puede integrar en flujos de escritura personal sin depender de APIs externas.

## Benchmarks y rendimiento

El autor publica una evaluación controlada sobre 30 textos discursivos reales de materias universitarias (ingeniería de software, gestión de proyectos, redes, bases de datos, seguridad, Python, ML/IA, cloud y LGPD) generados por Gemini y medidos con ZeroGPT:

| Métrica (30 textos) | v3 | v4 (+ DPO + Retry) |
|---|---|---|
| Media ZeroGPT | 31,55 % | 21,55 % (-10,0 p.p.) |
| Mediana ZeroGPT | 0 % | 0 % |
| Textos con 0 % (human written) | 17/30 (56,7 %) | 21/30 (70,0 %) |
| Textos con menos del 50 % de IA | 21/30 (70,0 %) | 23/30 (76,7 %) |
| Casos con 98 %-100 % de IA | 7/30 (23,3 %) | 2/30 (6,7 %) |
| Títulos inventados | 11/30 | 0/30 |
| Guiones largos / clichés de IA | Presentes | 0,0 / 0,0 |
| Preservación de números originales | 100 % | 100 % |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 5-6 GB con la cuantización Q4_K_M publicada (4,68 GB de pesos más overhead de contexto).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; en el rango profesional, A100 o H100 no son necesarias para esta cuantización.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 o equivalentes con al menos 8 GB.
- Opciones de despliegue: Ollama (soporte oficial con Modelfile incluido), llama.cpp y servidores compatibles con endpoints GGUF; el autor recomienda el pipeline CLI del repositorio para preprocesado y retry automático.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humanizador PT-BR Qwen3-8B v4 (este) | 8,19 B | No disponible | Reescritura PT-BR con fidelidad factual | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen/Qwen3-8B (base) | 8,19 B | No disponible en la información | Modelo generalista multilingüe | Apache 2.0 | Hugging Face, múltiples formatos |
| Qwen/Qwen3-14B-AWQ | 14 B aprox. | No disponible en la información | Modelo generalista usado para generar datos sintéticos | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras alternativas de humanización en PT-BR en la información proporcionada.

## Limitaciones y advertencias

- Al ser un modelo de 8B cuantizado en 4 bits (Q4_K_M), los textos altamente técnicos pueden sufrir imprecisiones puntuales; el autor recomienda revisión humana antes de publicar o entregar.
- El alcance lingüístico declarado es solo portugués (pt), con foco en PT-BR; no hay garantía de comportamiento en otros idiomas.
- Riesgo de alucinación no cuantificado en la información disponible; la fidelidad factual se evaluó con reglas de bloqueo durante la construcción del dataset, no con métricas independientes publicadas.
- La evaluación de rendimiento se basa en un benchmark propio de 30 textos con una herramienta comercial (ZeroGPT), no en benchmarks académicos reproducibles.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3-8B, también Apache 2.0.
- No se documentan capacidades de tool calling, agentes ni visión; no debe asumirse su disponibilidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Abraao-SPX/humanizador-ptbr-qwen3-8b-gguf
- Repositorio de código, pipeline y notebooks: https://github.com/Abraao-SPX/humanizador-ptbr-ml
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset ENEM USP: https://huggingface.co/datasets/kamel-usp/aes_enem_dataset
- Dataset de noticias PT-BR: https://huggingface.co/datasets/iara-project/news-articles-ptbr-dataset
- Wikipedia PT-BR: https://huggingface.co/datasets/wikimedia/wikipedia
