# KartikMudgal/IF-Qwen35-0.8B-DecisionModel

## Resumen

IF-Qwen35-0.8B-DecisionModel es un modelo de decisión tipada de "sistema 1" construido sobre Qwen3.5-0.8B, desarrollado por KartikMudgal. A diferencia de los LLM generativos convencionales, no produce texto autoregresivo: recibe un estado o contexto (texto y/o imágenes), una pregunta y un conjunto de opciones candidatas, y devuelve probabilidades calibradas sobre cada opción en un único paso forward. Esto lo convierte en una primitiva de clasificación y enrutamiento de baja latencia en lugar de un generador.

El checkpoint corresponde a una prueba de concepto con adaptación LoRA (denominada `v4_linear_poc`), cuyo objetivo declarado es igualar a `firelex/jeff` (`mstrasser/jeff-base`) en benchmarks de decisión sobre texto, conservando a la vez la torre de visión nativa de Qwen3.5 para decisiones multimodales (gráficos, documentos, OCR, conteo, VQA). La arquitectura interna se denomina `IF-Qwen-v4-Linear`.

Su relevancia práctica radica en el coste: con 0,8 mil millones de parámetros, licencia Apache 2.0 y una salida calibrada en un solo paso, encaja en escenarios donde se necesita clasificar, filtrar o enrutar grandes volúmenes de peticiones sin el coste ni la latencia de un modelo generativo. No obstante, el propio autor advierte que los benchmarks son locales y no han sido enviados a ningún leaderboard público.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IF-Qwen-v4-Linear (transformer multimodal sobre Qwen3.5-0.8B, con torre de visión nativa) |
| Parametros totales | 0,8 mil millones (modelo base Qwen3.5-0.8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repo principal; existe una variante MLX de 8 bits (`-mlx-8bit`) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere `trust_remote_code=True`); variante MLX aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-0.8B y sustituye el comportamiento generativo por una lectura de decisión: un readout lineal congelado de 255 códigos (una rebanada de `lm_head`, ~0,5 MB) más una temperatura escalar aprendible (T ≈ 1,4008). El autor documenta que probó a reemplazar `lm_head` por una cabeza MLP nueva y que esta solo agudizaba los logits sin mejorar la precisión, por lo que optó por el readout congelado con escalado de temperatura calibrado. La torre de visión de Qwen3.5 se conserva congelada, con una granularidad de 1 token visual = 32×32 px, resolución de aspecto nativo, entrenamiento hasta 768×768 px y evaluación hasta 1280×1280 px.

El ajuste se realizó con LoRA en las 24 capas (`r=32`, `alpha=64`, `dropout=0,05`), 2 épocas, AdamW con `lr=1,5e-4`, `weight_decay=0,01` y schedule coseno con 5 % de warmup, sobre una única GPU NVIDIA L4 en Google Colab. La función de pérdida combina entropía cruzada con Brier (0,15), simetría de orden emparejada vía JS (0,25) y KL gaussiana ordinal más EMD (0,50). El post-entrenamiento incluye un barrido de alpha WiSE-FT (alpha=0,5) y calibración de temperatura LBFGS sobre un conjunto canario. Los datos suman 24.000 filas de entrenamiento más 1.000 de canario, repartidas en cortes de NLI y grounding (3.800), seguridad e inyección de prompts (2.600), sentimiento y enrutamiento (2.600) y QA general (4.800), entre otros.

## Capacidades

- Clasificación zero-shot con probabilidades calibradas sobre opciones candidatas en un solo paso forward, sin generación de texto.
- Decisión multimodal: procesa imágenes junto al estado textual para gráficos, documentos, OCR, conteo y VQA.
- Detección de inyección de prompts y clasificación de seguridad, entrenada explícitamente con datasets de prompt injection.
- Enrutamiento de intenciones y clasificación de dominios (banca, atención al cliente, consultas OOS).
- NLI, grounding y detección de alucinación (entrenado con HaluEval).
- Razonamiento de sentido común y QA de opción múltiple (BoolQ, OpenBookQA, CommonsenseQA, MMLU, RACE, PIQA).
- Enrutamiento adaptativo de resolución de visión (`resolution_mode=auto`): pasada rápida a baja resolución y escalado a resolución completa si la confianza calibrada cae por debajo de 0,90 o el margen por debajo de 0,75.
- Servidor local con API compatible con peticiones por lotes TypeSafe/JevBench (tipos `noul`, `choice`, `score`).
- No soporta tool calling ni agentes multi-paso: su diseño es de decisión única, no de razonamiento iterativo.

## Casos de uso

- Filtrado de inyección de prompts en producción: el modelo clasifica cada mensaje entrante como ataque o benigno en un único forward, lo que permite colocarlo como guardarraíl de baja latencia delante de un LLM generativo sin añadir la latencia de una generación completa.
- Enrutamiento de intenciones en atención al cliente: dados el mensaje del usuario y un conjunto de etiquetas de intención (entrenado con Bitext y CLINC), devuelve la distribución de probabilidad para derivar la conversación al agente o flujo adecuado.
- Clasificación de tickets bancarios: con datos de Banking77, asigna cada consulta a la categoría de servicio correcta y expone la confianza calibrada para decidir si requiere revisión humana.
- Verificación de afirmaciones y detección de alucinación: usando la formulación NLI (premisa, hipótesis, etiquetas de entailment/contradicción), sirve para validar respuestas de otro modelo antes de mostrarlas al usuario.
- Extracción de decisiones sobre gráficos financieros: la ruta multimodal permite preguntar si una magnitud creció de forma monótona entre trimestres adjuntando la imagen del gráfico, con escalado automático a resolución completa cuando la confianza es baja.
- Análisis de sentimiento y moderación a escala: clasificación de tuits o reseñas en categorías de sentimiento con probabilidades calibradas, adecuada para pipelines de alto volumen donde el coste por inferencia importa.
- Enrutamiento de documentos y VQA ligera: clasificación de documentos escaneados (DocVQA, TextVQA, ChartQA) para decidir el siguiente paso de un pipeline de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las evaluaciones se ejecutaron localmente y no se han enviado a ningún leaderboard público; el único dato declarado es el objetivo de igualar a `firelex/jeff` en benchmarks de decisión sobre texto, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 0,8 mil millones de parámetros en precisión completa (bf16/fp16) el peso ronda 1,6 GB; el repo ocupa 1,7 GB. En cuantización de 8 bits bajaría a aproximadamente 0,8-1 GB, aunque no se publican cifras oficiales.
- GPU recomendadas: el entrenamiento se realizó en una NVIDIA L4 (Google Colab), lo que sugiere que la inferencia cabe holgadamente en GPUs de gama media. Para servicio con visión a resolución completa conviene una GPU con al menos 8-16 GB.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más en bf16, y en Apple Silicon mediante la variante MLX de 8 bits publicada por el autor.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, pipeline `zero-shot-classification`, servidor propio `serve.py` con endpoint `/v1/systemone`, y MLX en Apple Silicon. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El diseño de un solo paso forward y el enrutamiento adaptativo de resolución apuntan a latencias bajas, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IF-Qwen35-0.8B-DecisionModel | 0,8 B | no disponible | Decisión tipada multimodal, un paso forward | Apache 2.0 | Hugging Face |
| firelex/jeff (mstrasser/jeff-base) | no disponible | no disponible | Decisión tipada sobre texto (referencia declarada) | no disponible | Hugging Face |
| Qwen/Qwen3.5-0.8B | 0,8 B | no disponible | LLM generativo multimodal (modelo base) | no disponible | Hugging Face |

La comparación cuantitativa con alternativas no está disponible: el autor declara el objetivo de igualar a `firelex/jeff` en texto, pero no publica cifras que permitan verificar esa paridad ni comparar con el modelo base.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`, por lo que el rendimiento en castellano u otros idiomas no está validado.
- No es un modelo generativo: no produce texto libre, tool calling ni razonamiento multi-paso; usarlo como chatbot o agente no es su propósito.
- Riesgo de alucinación y calibración: aunque la salida es una distribución de probabilidad calibrada, la calibración se realizó sobre conjuntos concretos y puede degradarse fuera de la distribución de entrenamiento; conviene monitorizar la confianza en producción.
- Benchmarks no verificados: todas las métricas son locales y no han pasado por un leaderboard público, así que la comparación con `firelex/jeff` no es auditable de forma independiente.
- Sesgos: los datos de entrenamiento incluyen tuits, atención al cliente y datasets de seguridad, con los sesgos propios de esas fuentes; no se documenta ninguna evaluación de sesgo.
- Licencia Apache 2.0: permite uso comercial, pero al requerir `trust_remote_code=True` se ejecuta código del autor, lo que implica revisar el código remoto antes de desplegarlo en producción.
- Dependencia del modelo base: hereda las limitaciones de Qwen3.5-0.8B y de su torre de visión congelada, incluida la resolución máxima de entrenamiento (768×768 px).
- Madurez: es una prueba de concepto (POC) con 51 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/KartikMudgal/IF-Qwen35-0.8B-DecisionModel
- Variante MLX de 8 bits: https://huggingface.co/KartikMudgal/IF-Qwen35-0.8B-DecisionModel-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo de referencia declarado: https://huggingface.co/firelex/jeff
- Modelo base de la referencia: https://huggingface.co/mstrasser/jeff-base
