# agbalu/Boulifa-48M

## Resumen

Boulifa-48M es un modelo de traducción secuencia a secuencia de 47,8 millones de parámetros desarrollado por el usuario agbalu, especializado en la estandarización ortográfica del cabilio (taqbaylit, código `kab`), una lengua bereber de Argelia. El modelo convierte texto cabilio informal —escrito con teclado francés, dígrafos galos (`gh`, `kh`, `ch`), sustituciones numéricas de estilo arabizi (`3`, `7`, `5`) y clíticos sin guion— en ortografía latina canónica del cabilio. Resuelve un problema real de normalización de texto en una lengua de bajos recursos, donde las tablas de búsqueda estáticas fallan por la ambigüedad contextual de las sustituciones.

La arquitectura es un Conv-Transformer a nivel de carácter (`BoulifaForSeq2SeqLM`), con 6 capas de codificador y 6 de decodificador, dimensión oculta de 512, feed-forward de 1.536 con SwiGLU, 8 cabezas de atención con RoPE y un vástago convolucional 1D depthwise-separable con kernels 3 y 5. El vocabulario es de 128 ranuras de carácter (96 activos) con embeddings de entrada y salida atados.

Su relevancia actual radica en que aborda la normalización como una tarea de transducción de secuencias en lugar de un mapeo estático, alcanzando un 97,39 % de precisión a nivel de carácter y un 85,70 % de coincidencia exacta de frase en decodificación greedy libre, lo que supone una reducción del 75 % en la tasa de error de carácter frente a no modificar la entrada. Es un componente de preprocesado útil para pipelines de NLP en cabilio, curación de corpus y recuperación semántica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conv-Transformer a nivel de carácter (`BoulifaForSeq2SeqLM`), encoder-decoder |
| Parámetros totales | 47.797.760 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso emplea `max_length=512` en generación) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | cabilio (`kab`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder a nivel de carácter. El codificador y el decodificador constan de 6 capas cada uno, con dimensión oculta de 512, dimensión feed-forward de 1.536 con activación SwiGLU y 8 cabezas de atención de dimensión 64. La atención propia incorpora Rotary Position Embeddings (RoPE). Antes del transformer, un vástago convolucional 1D depthwise-separable con kernels de tamaño 3 y 5 captura patrones locales de caracteres, lo que resulta adecuado para una tarea donde las sustituciones dependen de contextos morfológicos cortos. El vocabulario tiene 128 ranuras de carácter, de las cuales 96 están activas, con embeddings de entrada y salida atados.

El entrenamiento se realizó desde cero para la tarea de estandarización ortográfica, con label smoothing (el valor exacto no está disponible en la información proporcionada). No se especifican en la documentación disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; se trata de un modelo supervisado de traducción, no de un modelo de lenguaje instruido. Los datos de evaluación proceden del split de test de `agbalu/KabStandard`, con 1.000 pares sembrados. La innovación principal es tratar la normalización como transducción de secuencias para resolver ambigüedades contextuales que una tabla de búsqueda no puede desambiguar.

## Capacidades

- Estandarización ortográfica del cabilio: convierte dígrafos franceses en caracteres canónicos (`gh` → `ɣ`, `kh` → `x`, `ch` → `c`, `ou` → `u`).
- Resolución de sustituciones arabizi: `7` → `ḥ`, `3` → `ɛ` o `ɣ` según contexto morfológico, `5` → `x`.
- Recuperación de consonantes enfáticas: `dh` → `ḍ`, `th` → `ṭ`.
- Reinserción de guiones en clíticos (`dyeffegh` → `d-yeffeɣ`) y expansión de contracciones preposicionales (`g taddart` → `deg taddart`).
- Preservación de entradas ya canónicas sin alteraciones no deseadas.
- Generación autoregresiva libre (sin teacher forcing) con decodificación greedy.
- Modelo específico de una sola tarea y una sola lengua: no es un modelo conversacional, no soporta tool calling, agentes, visión ni audio.

## Casos de uso

- Normalización de entrada en pipelines de NLP: preprocesar texto cabilio de redes sociales o SMS antes de parsing, etiquetado morfológico o recuperación semántica, de modo que las herramientas posteriores reciban ortografía canónica y reduzcan su tasa de error.
- Curación de corpus para investigación: estandarizar texto aportado por usuarios para preparar datos de entrenamiento de modelos mayores en cabilio, con una coincidencia exacta de frase del 85,70 % que reduce la revisión manual.
- Limpieza de datos para modelos de lenguaje: aplicar el modelo como paso previo a la tokenización de corpus cabilio, evitando que variantes ortográficas informales fragmenten el vocabulario.
- Búsqueda y recuperación de información: normalizar consultas y documentos antes de indexar, de forma que una búsqueda escrita en arabizi encuentre documentos en ortografía canónica.
- Moderación y análisis de contenido: convertir comentarios informales a forma canónica para aplicar lexicones y clasificadores entrenados sobre texto estándar.
- Herramientas de escritura y teclados: integración en editores o teclados para sugerir la forma canónica de una palabra mientras el usuario escribe con teclado francés.
- Preparación de datos para traducción automática: normalizar el lado cabilio de corpus paralelos antes de entrenar sistemas de traducción, dado que el modelo no traduce a otras lenguas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 1.000 pares del split de test de `agbalu/KabStandard`, con decodificación greedy libre (`num_beams=1`):

| Sistema | Precisión de carácter | CER | Coincidencia exacta de frase |
|---|---|---|---|
| Boulifa-48M | 97,39 % | 2,61 % | 85,70 % |
| Línea base identidad (entrada sin modificar) | 89,70 % | 10,30 % | no disponible |

El autor indica una reducción del 75 % en la tasa de error de carácter respecto a la línea base. Los errores residuales se concentran en el 14,30 % de frases sin coincidencia exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (47,8 M de parámetros, aproximadamente 191 MB de pesos) y en torno a 100 MB en fp16; el repositorio completo ocupa 0,2 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; no requiere A100 ni H100. Cabe holgadamente en GTX 1650, RTX 3060, RTX 4090 o incluso CPU.
- Cabe en GPU consumer: sí, en cualquier modelo con al menos 1 GB de VRAM; la inferencia en CPU es viable para volúmenes moderados.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` y `trust_remote_code=True`; requiere el código personalizado del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de estandarización ortográfica para cabilio en la documentación proporcionada. La alternativa práctica documentada es la línea base identidad (no normalizar), frente a la cual Boulifa-48M reduce el CER del 10,30 % al 2,61 %.

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Boulifa-48M | 47,8 M | no disponible | Estandarización ortográfica cabilio | Apache 2.0 |
| Línea base identidad | 0 | no aplica | Sin normalización (CER 10,30 %) | no aplica |
| Otros modelos de normalización para cabilio | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de una sola tarea y una sola lengua: no traduce a otras lenguas ni procesa idiomas distintos del cabilio; su uso fuera de ese ámbito está declarado fuera de alcance.
- Riesgo de alucinación limitado por la naturaleza de la tarea, pero pueden aparecer sustituciones erróneas en contextos morfológicos ambiguos (por ejemplo, `3` como `ɛ` o `ɣ`, o `th` como grupo enfático frente a `t` + `h`).
- El 14,30 % de frases del test no alcanzan coincidencia exacta; en producción conviene prever revisión o umbrales de confianza.
- Requiere `trust_remote_code=True` y código personalizado, lo que implica revisar el código del repositorio antes de desplegarlo en entornos sensibles.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente.
- No se documentan sesgos específicos, aunque al ser un modelo entrenado sobre un corpus concreto puede reproducir las convenciones ortográficas de ese corpus y no otras variantes aceptadas.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y atribución.
- No se especifican la longitud máxima de contexto ni el comportamiento con entradas muy largas; el ejemplo de uso fija `max_length=512`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Boulifa-48M
- Dataset de evaluación: https://huggingface.co/datasets/agbalu/KabStandard
- Perfil del autor: https://huggingface.co/agbalu
