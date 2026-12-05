# fernandonpa22/gpt2-reuters-scratch

## Resumen

GPT-2 Reuters Scratch es un modelo de lenguaje causal de tipo decoder-only con arquitectura GPT-2, entrenado desde inicialización aleatoria (sin pesos preentrenados) por el autor fernandonpa22 para la asignatura CS4681 de la University of Moratuwa. Se trata de un ejercicio académico de aprendizaje autosupervisado sobre un corpus periodístico concreto: el dataset `ingeniumacademy/reuters_articles`, compuesto por titulares y cuerpos de noticias de Reuters en inglés.

El modelo tiene 30.713.856 parámetros, 6 capas, 6 cabezas de atención, anchura 384 y una ventana de contexto de solo 256 tokens. El vocabulario es de 52.000 entradas mediante un tokenizador BPE a nivel de byte reutilizado del proyecto `ingeniumacademy/gpt2-reuters-tokenizer`. Su relevancia es exclusivamente didáctica: sirve para estudiar cómo se comporta un transformer pequeño entrenado sobre un corpus estrecho, no como herramienta de producción.

El entrenamiento se realizó durante 5 épocas y 3.515 pasos en una Tesla T4, en aproximadamente 9,57 minutos. El autor declara explícitamente que el modelo no debe usarse como fuente de hechos ni para producir o difundir contenido periodístico. La licencia es MIT y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT-2 (causal LM) |
| Parametros totales | 30.713.856 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Capas / cabezas / anchura | 6 / 6 / 384 |
| Vocabulario | 52.000 tokens (BPE a nivel de byte) |
| Dataset de entrenamiento | `ingeniumacademy/reuters_articles` (15.098 artículos tras limpieza) |
| Tokens de entrenamiento | ~2,88 millones (split de train) |
| Epocas / pasos | 5 épocas / 3.515 pasos |
| Hardware de entrenamiento | Tesla T4 (CUDA), 9,57 minutos |

## Arquitectura y entrenamiento

El modelo es un `GPT2LMHeadModel` construido desde un `GPT2Config` con inicialización aleatoria: 6 capas transformer, 6 cabezas de atención, dimensión de modelo 384 y contexto máximo de 256 tokens. Usa el objetivo clásico de modelado de lenguaje causal (CLM), donde el target en la posición t es el token t+1, con máscara causal que impide ver tokens a la derecha. Se emplea un collator personalizado para evitar que el token EOS se sustituya por -100 cuando el pad id coincide con el EOS id.

Los datos provienen de `ingeniumacademy/reuters_articles`, con splits originales de 17.262 / 2.158 / 2.158 artículos. Tras limpieza (eliminación de caracteres de control, rejuntado de líneas con hard-wrap, eliminación de artículos solo-titular, duplicados y solapamientos con validación/test), el train queda en 15.098 artículos, 2.879.531 tokens y 11.248 bloques de 256 tokens. El texto completo de cada artículo es `title + línea en blanco + body`, con un token `<|endoftext|>` (id 0) al final. El entrenamiento muestrea ventanas aleatorias de 256 tokens del flujo de train, de modo que cada época ve contextos nuevos. No se documenta RLHF, DPO ni ajuste por instrucciones; es un modelo puramente autosupervisado de next-token prediction.

No hay innovaciones técnicas destacables: no usa decodificación especulativa, atención lineal, MoE ni arquitecturas híbridas. La contribución es la reproducibilidad del pipeline sobre un corpus concreto y el análisis de errores.

## Capacidades

- Generación de texto en inglés con estilo periodístico, condicionada al corpus Reuters.
- Predicción de siguiente token (top-1 37,3 % y top-5 54,7 % en test).
- Continuación de titulares y cuerpos de noticias dentro de la ventana de 256 tokens.
- Modelado de lenguaje causal puro; no hay modo de razonamiento ni de pensamiento explícito.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multimodales (no visión, no audio).
- Multilingüe: no; solo inglés.
- Sin ajuste por instrucciones: no sigue instrucciones de forma fiable.

## Casos de uso

- Docencia y estudio de aprendizaje autosupervisado: sirve para ilustrar cómo un transformer pequeño aprende distribuciones de lenguaje sobre un corpus estrecho y cómo se calculan perplejidad y precisión top-k.
- Análisis de errores y dinámica de entrenamiento: útil para experimentos controlados sobre tokenización, tamaño de bloque y limpieza de datos, dado que el autor documenta métricas y ablaciones.
- Generación de titulares sintéticos para pruebas de pipelines de NLP: se puede usar para producir texto de relleno con estructura periodística en entornos de test, nunca en producción editorial.
- Reproducción de experimentos académicos: el repo incluye figuras y métricas que permiten replicar el entrenamiento en hardware modesto (una T4).
- Benchmark de infraestructura: al ser tan pequeño, sirve para validar despliegues de `transformers` o `text-generation-inference` antes de pasar a modelos mayores.
- Pruebas de tokenizadores BPE: útil para comparar el tokenizador de 52.000 entradas frente a alternativas sobre el mismo corpus.
- Ejemplo educativo de licencia MIT y publicación de pesos: caso práctico de buenas prácticas de documentación de model cards.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Test loss | 4,0241 |
| Test perplexity | 55,93 |
| Validation loss | 4,2257 |
| Validation perplexity | 68,42 |
| Next-token accuracy top-1 (test) | 37,3 % |
| Next-token accuracy top-5 (test) | 54,7 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores son las únicas reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (30,7 M de parámetros, ~123 MB de pesos) y en torno a 0,2-0,3 GB con overhead de activaciones y contexto de 256 tokens.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el propio autor entrenó en una Tesla T4.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060, e incluso en CPU para inferencia interactiva.
- Opciones de despliegue: `transformers` (librería nativa), `text-generation-inference` (el repo es endpoints_compatible), y potencialmente `llama.cpp` u `Ollama` si se convierte a GGUF, aunque no se publican pesos en ese formato.
- Latencia y throughput: no disponible; por el tamaño, la latencia por token debería ser de milisegundos en GPU moderna, pero no hay cifras publicadas.
- Entrenamiento reproducible en una sola T4 en menos de 10 minutos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GPT-2 Reuters Scratch | 30,7 M | 256 | MIT | Entrenado desde cero sobre Reuters; solo inglés; uso didáctico |
| GPT-2 small (OpenAI) | 124 M | 1.024 | MIT | Preentrenado en WebText; mucho más capaz y multiuso |
| DistilGPT-2 | 82 M | 1.024 | MIT | Destilado de GPT-2; mayor calidad que este modelo con menos parámetros que GPT-2 small |
| GPT-2 medium | 355 M | 1.024 | MIT | Alternativa de mayor tamaño dentro de la familia GPT-2 |

La comparación con GPT-2 small, DistilGPT-2 y GPT-2 medium es la más natural por familia arquitectónica, pero conviene subrayar que este modelo no es comparable en calidad: está entrenado sobre un corpus mucho más pequeño (~2,9 M de tokens frente a decenas de miles de millones) y con un contexto cuatro veces menor.

## Limitaciones y advertencias

- Entrenado sobre un corpus estrecho (~2,9 M de tokens) y con solo 5 épocas: la calidad de generación es baja y la perplejidad en test es 55,93.
- No debe usarse como fuente de hechos ni para producir o difundir contenido periodístico; el propio autor lo advierte.
- Riesgo alto de alucinación y de reproducir artefactos del corpus (titulares en mayúsculas, terminaciones con "Reuter" y caracteres de control).
- Ventana de contexto de solo 256 tokens: insuficiente para documentos largos o conversaciones multi-turno.
- Solo inglés; sin capacidades multilingües.
- Sin ajuste por instrucciones: no sigue instrucciones ni mantiene formato fiable.
- Sin tool calling, sin agentes, sin multimodalidad.
- Licencia MIT permite uso comercial, pero la calidad y el riesgo de desinformación desaconsejan cualquier uso en producción editorial.
- El corpus original contiene duplicados y artículos solo-titular; el autor limpió el train, pero validación y test conservan artefactos.
- No se publican pesos cuantizados ni versiones GGUF, lo que limita su uso en herramientas tipo llama.cpp u Ollama sin conversión previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fernandonpa22/gpt2-reuters-scratch
- Dataset: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
- Paper de referencia GPT-2 (Radford et al., 2019): https://cdn.openai.com/better-language-models/language_models_are_unsupervised_multitask_learners.pdf
- Documentación de transformers: https://huggingface.co/docs/transformers
- Documentación de text-generation-inference: https://huggingface.co/docs/text-generation-inference
