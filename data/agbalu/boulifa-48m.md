# agbalu/Boulifa-48M

## Resumen

Boulifa-48M es un modelo de traducción (normalización ortográfica) de 47,8 millones de parámetros desarrollado por agbalu para el idioma cabilio (taqbaylit, código `kab`). Su tarea es convertir texto cabilio informal —escrito con teclado francés, dígrafos galos (`gh`, `kh`, `ch`), sustituciones numéricas tipo arabizi (`3`, `7`, `5`) y clíticos sin guion— a la ortografía latina canónica del cabilio. La ambigüedad contextual de estas sustituciones (por ejemplo, `3` puede corresponder a `ɛ` o a `ɣ` según el contexto morfológico) hace que la tarea requiera transducción de secuencias y no una simple tabla de búsqueda.

El modelo se entrena desde cero con una arquitectura Conv-Transformer carácter a carácter y una ventana de generación de hasta 512 tokens. Sobre 1.000 pares de prueba del conjunto `agbalu/KabStandard`, alcanza un 97,39 % de precisión por carácter, un 2,61 % de tasa de error por carácter (CER) y un 85,70 % de coincidencia exacta por frase en decodificación greedy libre, lo que supone una reducción del 75 % del CER frente a no modificar la entrada.

Es relevante ahora porque el cabilio es un idioma de bajos recursos con una ortografía estandarizada reciente y una presencia digital muy ruidosa; disponer de un normalizador ligero y desplegable en local permite limpiar corpus, preparar datos de entrenamiento y mejorar pipelines de recuperación o modelado del lenguaje sin depender de servicios externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conv-Transformer secuencia a secuencia a nivel de carácter |
| Parametros totales | 47.797.760 (47,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; la generación de ejemplo usa `max_length=512` |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Cabilio (`kab`) |
| Licencia | agbalu-community-model-1.0 (uso no comercial gratuito; uso empresarial requiere acuerdo comercial) |
| Formato de pesos | safetensors (repo de 0,2 GB) |

## Arquitectura y entrenamiento

Boulifa-48M es un modelo seq2seq con encoder y decoder basados en convoluciones y atención (Conv-Transformer) que opera a nivel de carácter, no de subpalabras. Esta decisión encaja con la naturaleza del problema: la normalización ortográfica exige reescrituras locales y precisas de grafemas y dígrafos, y un vocabulario de caracteres evita fragmentaciones arbitrarias de los símbolos especiales del cabilio (`ɣ`, `ḥ`, `ḍ`, `ṭ`, `ɛ`, `ṣ`, `ẓ`, `ṛ`).

El modelo se entrena desde cero sobre el corpus `agbalu/KabStandard`, que empareja texto informal con su forma canónica. No se dispone de datos públicos sobre el número exacto de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste fino con RLHF o DPO. El autor declara una evaluación en modo autoregresivo libre (`num_beams=1`, sin teacher forcing) sobre 1.000 pares reservados, lo que indica que el modelo se ha validado en condiciones de generación reales y no solo con decodificación forzada.

## Capacidades

- Normalización ortográfica de texto cabilio informal a ortografía latina canónica.
- Resolución contextual de dígrafos franceses: `gh` → `ɣ`, `kh` → `x`, `ch` → `c`, `ou` → `u`.
- Conversión de sustituciones arabizi: `7` → `ḥ`, `3` → `ɛ` o `ɣ` según contexto, `5` → `x`.
- Recuperación de consonantes enfáticas: `dh` → `ḍ`, `th` → `ṭ`.
- Reintroducción de guiones en clíticos (`dyeffegh` → `d-yeffeɣ`) y expansión de contracciones preposicionales (`g taddart` → `deg taddart`).
- Preservación de entradas ya canónicas sin alteraciones innecesarias (identidad controlada).
- Generación de texto secuencia a secuencia carácter a carácter con hasta 512 tokens de salida.
- No soporta tool calling, function calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al cabilio; el propio autor marca como fuera de alcance el procesamiento de otros idiomas y la traducción a lenguas no bereberes.

## Casos de uso

- Normalización previa a modelado del lenguaje: limpiar texto de redes sociales y SMS en cabilio antes de entrenar o hacer inferencia con modelos de lenguaje, de modo que el vocabulario canónico sea consistente y se reduzca la fragmentación de tokens.
- Curación de corpus para investigación: estandarizar contribuciones de usuarios en repositorios de texto cabilio para construir datasets de entrenamiento y evaluación con ortografía homogénea.
- Búsqueda y recuperación semántica: aplicar el normalizador a las consultas y a los documentos indexados para que variantes informales (`achimi`, `acimi`) colapsen en la misma forma canónica y mejoren el recall.
- Preprocesado en pipelines de traducción automática: usar Boulifa-48M como etapa previa a un traductor cabilio-francés o cabilio-árabe, evitando que el traductor tenga que aprender a lidiar con ruido ortográfico.
- Moderación y análisis de contenido en plataformas comunitarias: normalizar comentarios antes de clasificadores de toxicidad o de detección de temas, con un modelo de 48 M desplegable en CPU.
- Herramientas de escritura para la comunidad: integrar el modelo en un corrector o teclado que sugiera la forma canónica mientras el usuario escribe en cabilio informal.
- Preparación de datos para anotación lingüística: convertir transcripciones informales a ortografía estándar antes de enviarlas a anotadores humanos, reduciendo variabilidad entre anotaciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre 1.000 pares del split de test de `agbalu/KabStandard`, con decodificación greedy libre (`num_beams=1`):

| Sistema | Precisión por carácter | CER | Coincidencia exacta por frase |
|---|---|---|---|
| Boulifa-48M | 97,39 % | 2,61 % | 85,70 % |
| Línea base de identidad (entrada sin modificar) | 89,70 % | 10,30 % | No disponible |

El autor señala una reducción del 75 % del CER respecto a la línea base. La coincidencia exacta del 85,70 % implica que los errores residuales de carácter (2,61 % de CER) se concentran en el 14,30 % restante de las frases.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 190 MB solo para pesos (47,8 M × 4 bytes), más activaciones; cabe holgadamente en cualquier GPU consumer.
- En fp16/bf16: aproximadamente 96 MB de pesos, con margen amplio incluso en GPUs de gama baja.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU consumer (RTX 3060, RTX 4090, etc.). Para lotes grandes, una A100 o H100 no aporta ventajas significativas dado el tamaño del modelo.
- Cabe en GPU consumer y en equipos sin GPU; el repo ocupa 0,2 GB.
- Opciones de despliegue: `transformers` con `AutoModelForSeq2SeqLM` y `trust_remote_code=True` (el modelo usa código personalizado, por lo que la integración con vLLM, llama.cpp u Ollama no está garantizada y no se documenta en la información disponible).
- Latencia y throughput estimados: no disponibles. Por el tamaño (48 M) y la generación carácter a carácter con `max_length=512`, se espera una latencia baja en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se han identificado en la información disponible modelos comparables de normalización ortográfica para cabilio. Como referencia de categoría (modelos seq2seq pequeños para tareas de normalización en idiomas de bajos recursos), se puede considerar la familia NLLB-200 destilada o ByT5-small, pero no se dispone de datos de rendimiento de esos modelos sobre `agbalu/KabStandard` para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Boulifa-48M | 47,8 M | Hasta 512 en generación | Normalización ortográfica cabilio | agbalu-community-model-1.0 (no comercial gratuita) | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre un corpus comunitario puede reflejar las convenciones ortográficas de sus contribuyentes y no cubrir variantes dialectales del cabilio.
- Riesgo de alucinación: al ser un modelo carácter a carácter orientado a reescritura, el riesgo principal es la alteración de texto ya canónico o la normalización incorrecta de formas ambiguas; el autor indica que las entradas canónicas se preservan, pero no hay métricas específicas de falsos positivos sobre texto correcto.
- Limitaciones de contexto e idioma: solo cabilio (`kab`); el procesamiento de otros idiomas y la traducción a lenguas no bereberes están explícitamente fuera de alcance. La longitud máxima de generación documentada es de 512 tokens.
- Restricciones de licencia: la licencia agbalu-community-model-1.0 permite uso personal no comercial, educativo, de investigación y comunitario; el uso empresarial, servicios de pago, trabajo para clientes y salidas monetizadas requieren un acuerdo comercial independiente. Se aplican además los términos de las dependencias subyacentes.
- Caveats para producción: el modelo requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar ese código antes de desplegarlo. Los resultados de benchmarks son declarados por el autor y no están verificados. No hay datos publicados sobre cuantización, latencia ni throughput, por lo que el dimensionamiento en producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Boulifa-48M
- Licencia del modelo: https://huggingface.co/agbalu/Boulifa-48M/resolve/main/LICENSE-MODEL
- Dataset de evaluación y entrenamiento: `agbalu/KabStandard` (referenciado en la model card; no se proporciona URL directa en la información disponible)
- Contacto para acuerdos comerciales: abderahmane.ainouche.ai@gmail.com
