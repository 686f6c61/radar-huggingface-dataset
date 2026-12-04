# Gem1832/zils-lite-b1129a

## Resumen

zils-lite-b1129a es un modelo de decisión destilado de 852.985.920 parámetros (aproximadamente 0,85B) publicado por el usuario Gem1832 bajo licencia Apache-2.0. No es un modelo generativo de propósito general, sino un "cuerpo" (body) especializado en tareas de elección entre opciones (multiple choice, clasificación de preferencias, selección de respuesta), construido sobre el pool "lite" de la subred Zils (d3-lite, subred 127). Su punto de partida es la media aritmética en el espacio de pesos de dos fine-tunes de Qwen/Qwen3.5-0.8B: joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q, ambos Apache-2.0.

El modelo se entrena por destilación desde un profesor abierto de 4B parámetros (newsbang/adjudex-4b-v7), usando las probabilidades completas sobre las opciones como objetivo de entrenamiento, sin etiquetas gold. El ajuste se realiza con LoRA de rango 32 sobre las capas de lenguaje durante una única pasada sobre 76.000 filas públicas, con una tasa de aprendizaje de 3e-5 y un tiempo de cómputo declarado de 66 minutos, fusionado después en FP32. La torre de visión del modelo base permanece sin cambios.

La relevancia de esta ficha es doble: por un lado documenta un ejemplo de pipeline de destilación de bajo coste sobre modelos pequeños; por otro, advierte de que se trata de una publicación con cero descargas y cero likes, sin pipeline declarado ni idiomas especificados, cuyos resultados locales son mixtos (mejora en el índice de decisión pero empeora en JevBench y en tareas BIG-bench respecto al punto de partida). Es un artefacto de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.5-0.8B), con torre de visión heredada del modelo base |
| Parametros totales | 852.985.920 (dato real de safetensors) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no se mencionan GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 1,7 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,85B parámetros, con una torre de visión que el autor indica explícitamente que no se modifica. El modelo final es el resultado de una media en el espacio de pesos (weight-space average) de dos fine-tunes del mismo backbone, joamCriff123/zils-lite-l1125a y joamCriff123/zils-lite-l1123q, y posteriormente se destila sobre esa media. El autor señala que l1125a comparte pesos con newsbang/adjudex-0.8b-v7.

El entrenamiento consiste en una destilación desde newsbang/adjudex-4b-v7 (Apache-2.0), ejecutado sobre el chasis d3-mini de Zils. El objetivo no son etiquetas gold, sino las probabilidades completas del profesor sobre cada opción. Se realiza una sola pasada sobre 76.000 filas públicas, con LoRA de rango 32 aplicado a las capas de lenguaje, learning rate de 3e-5, 66 minutos de cómputo y fusión posterior en FP32. Los datos de entrenamiento son exclusivamente splits de train, con las opciones barajadas y presentadas en formato de decisión. La composición declarada es: WANLI (12.000 filas, CC BY 4.0), CommonsenseQA (9.741, MIT), MedMCQA (4.980 filas de respuesta única, Apache-2.0), GSM8K reformulado como multiple choice (unas 7.000, MIT), When2Call (unas 8.600 pares de preferencia, CC BY 4.0), New Yorker caption contest en texto (unas 4.900, CC BY 4.0), Open-Jev (10.880, CC0-1.0), BIG-bench con splits de train de 48 tareas (10.334, Apache-2.0), QASC (4.000, CC BY 4.0) y CosmosQA (5.000, CC BY 4.0). No se usaron salidas de modelos comerciales ni splits de test.

## Capacidades

- Selección de respuesta entre opciones (multiple choice) en dominios de sentido común, medicina, matemáticas y razonamiento lógico, gracias al formato de decisión usado en el entrenamiento.
- Clasificación de pares de inferencia de lenguaje natural (NLI), derivada del entrenamiento sobre WANLI.
- Predicción de preferencias y decisión sobre cuándo invocar una herramienta o función, a partir de los pares de When2Call.
- Razonamiento aritmético básico presentado como elección entre opciones (GSM8K reformulado), no como generación libre de la cadena de solución.
- Tareas de BIG-bench en formato de elección, incluyendo subtareas de conocimiento y razonamiento.
- Capacidad de visión heredada del modelo base Qwen3.5-0.8B, aunque el autor no documenta su uso ni su rendimiento tras la destilación.
- Soporte de tool calling y de agentes multi-paso: no disponible de forma declarada; el entrenamiento con When2Call sugiere cierta competencia en decisión de invocación, pero no hay documentación de formato ni de integración.
- Capacidades multilingües: no disponibles; no se especifican idiomas en la model card ni en los metadatos.

## Casos de uso

- Clasificación de respuestas en pipelines de evaluación: el modelo puede puntuar opciones candidatas en tareas tipo MMLU-Pro o BBH y usarse como juez de bajo coste en experimentos de investigación, dado su tamaño de 0,85B y su formato nativo de decisión.
- Filtrado de preguntas médicas de opción múltiple: el entrenamiento sobre MedMCQA permite usar el modelo para descartar opciones plausibles en conjuntos de preguntas clínicas de respuesta única, siempre con revisión humana dado el riesgo del dominio.
- Enrutamiento de llamadas a herramientas: los pares de When2Call permiten emplearlo como clasificador binario o multiclase para decidir si una consulta requiere invocar una función, integrándolo como paso previo a un agente mayor.
- Selección de respuestas en sistemas de generación aumentada: dado un contexto y varias respuestas candidatas de un modelo mayor, el modelo puede ordenarlas por probabilidad y actuar como reranker barato en CPU.
- Investigación sobre destilación: sirve como caso de estudio reproducible de destilación de un profesor de 4B a un alumno de 0,85B con LoRA de rango 32 y una sola pasada, útil para comparar metodologías en papers o blogs técnicos.
- Evaluación de consistencia en NLI: puede usarse para clasificar pares premisa-hipótesis en tareas de detección de contradicción dentro de pipelines de control de calidad de datos.
- Generación de subtítulos humorísticos en modo clasificación: el entrenamiento sobre el New Yorker caption contest (solo texto) permite experimentar con selección de chistes o respuestas creativas entre opciones, no con generación libre.

## Benchmarks y rendimiento

Resultados locales declarados por el autor sobre elementos de test públicos retenidos, comparando el punto de partida (la media de pesos) con este cuerpo:

| Cuerpo | JevBench public | Decision Index-style test (MMLU-Pro, BBH, GSM8K, MuSR, ANLI, When2Call, New Yorker) | 30 tareas BIG-bench retenidas |
|---|---|---|---|
| Media l1125a + l1123q (punto de partida) | 63,3 | 34,3 | 69,5 |
| Este cuerpo (b1129a) | 60,9 | 36,1 | 67,9 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K en formato generativo) en la información disponible. Los datos anteriores son métricas internas del autor y no son directamente comparables con evaluaciones públicas convencionales.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,7 GB de pesos más overhead de activaciones y caché KV; en FP32, unos 3,4 GB. Cabe holgadamente en cualquier GPU consumer con 4 GB o más.
- GPU recomendadas: RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas; para un modelo de este tamaño, una GPU consumer moderna es suficiente y el cuello de botella será el throughput, no la memoria.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPU con al menos 4 GB de VRAM, e incluso en CPU con llama.cpp si se convierte a GGUF (conversión no publicada).
- Opciones de despliegue: al publicarse solo safetensors, el despliegue natural es transformers con PyTorch, o vLLM/TGI si se acepta el formato original. No hay GGUF ni Ollama publicados; habría que generarlos a partir de los pesos.
- Latencia y throughput estimados: no disponibles. El autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zils-lite-b1129a | 0,85B | no disponible | Decisión por destilación | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | Generativo generalista | Apache-2.0 (según modelo base) | Ampliamente disponible |
| newsbang/adjudex-0.8b-v7 | 0,8B | no disponible | Decisión (fine-tune) | Apache-2.0 | Hugging Face |
| newsbang/adjudex-4b-v7 | 4B | no disponible | Decisión (profesor) | Apache-2.0 | Hugging Face |

La comparación con alternativas de la misma categoría (modelos de decisión de menos de 1B) es limitada porque no hay benchmarks públicos comunes. El modelo base Qwen3.5-0.8B ofrece capacidades generativas que este cuerpo no conserva necesariamente, mientras que adjudex-0.8b-v7 es el pariente más cercano en pesos y propósito.

## Limitaciones y advertencias

- Modelo de decisión, no generativo: está entrenado para elegir entre opciones; el uso como generador libre de texto no está validado y probablemente degrade la calidad.
- Resultados mixtos: mejora el índice de decisión (34,3 a 36,1) pero empeora JevBench (63,3 a 60,9) y las 30 tareas BIG-bench retenidas (69,5 a 67,9) respecto al punto de partida. No es una mejora uniforme.
- Sin datos de sesgos: el autor no publica análisis de sesgo, toxicidad ni evaluación de equidad. Los datasets de origen (WANLI, CosmosQA, New Yorker) pueden introducir sesgos culturales y lingüísticos.
- Riesgo de alucinación: al ser un modelo de elección, el riesgo se traslada a la selección de opciones incorrectas con alta confianza; en dominios médicos (MedMCQA) esto es especialmente sensible.
- Idiomas no declarados: no se especifica qué lenguas soporta; no debe asumirse multilingüismo.
- Contexto no declarado: se desconoce la longitud máxima de contexto efectiva tras el fine-tune; no se debe asumir la del modelo base sin verificación.
- Licencia Apache-2.0 permite uso comercial, pero el autor remite a NOTICE para los avisos upstream retenidos; conviene revisar las licencias de los datasets (CC BY 4.0, MIT, CC0-1.0) si se redistribuyen derivados.
- Publicación sin tracción: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado; no hay evidencia de uso en producción ni de validación independiente.
- Sin cuantizaciones publicadas: no hay GGUF ni formatos optimizados, lo que añade trabajo de conversión para despliegue en CPU o en entornos con llama.cpp/Ollama.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Gem1832/zils-lite-b1129a
- Modelo base 1: https://huggingface.co/joamCriff123/zils-lite-l1125a
- Modelo base 2: https://huggingface.co/joamCriff123/zils-lite-l1123q
- Modelo relacionado (mismos pesos que l1125a): https://huggingface.co/newsbang/adjudex-0.8b-v7
- Profesor de destilación: https://huggingface.co/newsbang/adjudex-4b-v7
- Backbone original: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Dataset WANLI: https://huggingface.co/datasets/alisawuffles/WANLI
- Dataset CommonsenseQA: https://huggingface.co/datasets/tau/commonsense_qa
- Dataset MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset New Yorker caption contest: https://huggingface.co/datasets/jmhessel/newyorker_caption_contest
- Dataset Open-Jev: https://huggingface.co/datasets/ZefanCai/Open-Jev
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
- Dataset QASC: https://huggingface.co/datasets/allenai/qasc
- Dataset CosmosQA: https://huggingface.co/datasets/allenai/cosmos_qa
