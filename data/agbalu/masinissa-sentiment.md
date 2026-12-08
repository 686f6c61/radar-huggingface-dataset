# agbalu/Masinissa-Sentiment

## Resumen

Masinissa-Sentiment es un clasificador de sentimiento de tres clases (negativo, neutro, positivo) especializado en cabilio (taqbaylit, código `kab_Latn`), una variedad de las lenguas amaziges. Lo desarrolla el autor agbalu y se construye mediante ajuste fino del encoder Masinissa-31M, un modelo de 31.035.651 parámetros publicados. El modelo aborda un vacío real: hasta su publicación no existía en Hugging Face ningún clasificador de sentimiento dedicado al cabilio ni a otras variedades amaziges, y los modelos etiquetados con `kab` en `text-classification` se limitaban a identificación de idioma y clasificación de seguridad de prompts.

La relevancia técnica del modelo reside en su tratamiento del cabilio como un problema estructural y no léxico. La expresión de sentimiento en cabilio recurre con frecuencia a construcciones sintácticas como la negación bipartita (`ur … ara`) que envuelve al verbo, o a figuras como el litote, donde una forma gramatical negativa transmite sentimiento positivo. Esto exige modelar dependencias de clíticos y estructura oracional, no solo coincidencias de palabras clave.

El modelo incorpora calibración integrada (temperature scaling y conformal split), normalización de caracteres previa a la tokenización para resistir corrupciones homoglíficas, y un entrenamiento multi-semilla con promediado de pesos. Alcanza un 90,27% de accuracy y 0,9026 de macro-F1 en el split de test de KabSentiment (1.500 frases), con una cobertura empírica del 94,00% a un tamaño medio de conjunto de 1,13 etiquetas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (base Masinissa-31M), cabeza de clasificación de 3 clases |
| Parametros totales | 31.035.651 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | cabilio (`kab`, `kab_Latn`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Tarea | Clasificación de sentimiento de 3 clases (negative, neutral, positive) |
| Modelo base | agbalu/Masinissa-31M |
| Tamaño del repositorio | 0,1 GB |
| Requiere código personalizado | sí (`custom_code`) |
| Calibración | Temperature scaling + split-conformal (q̂ = 0,8022 a 95% nominal) |

## Arquitectura y entrenamiento

El modelo parte del encoder Masinissa-31M y le añade una cabeza de clasificación para tres clases de sentimiento. El ajuste fino se realizó durante 6 épocas desde el checkpoint base, con cinco semillas aleatorias (42, 1337, 2026, 7, 999), seleccionando en cada semilla la mejor época según el split de validación. El checkpoint final es un promedio uniforme de pesos de los cinco ajustes (Wortsman et al., ICML 2022), que obtuvo el mayor macro-F1 de validación (0,9126) frente a la mejor semilla individual (0,9119), la media de las cinco semillas (0,9105) y una desviación estándar de 0,0011. Se empleó además multi-sample dropout.

Los datos de entrenamiento provienen del dataset KabSentiment (12.000 ejemplos de entrenamiento, 1.500 de validación y 1.500 de test), equilibrado con 5.000 frases por clase y 15.000 en total, sin solapamiento de cadenas entre entrenamiento y test. Las etiquetas se proyectaron a partir de pares de frases inglés-cabilio de Tatoeba: el texto inglés se clasificó con un modelo auxiliar (la model card cita `cardiffnlp/...` de forma truncada) y la etiqueta se transfirió a la frase cabilia correspondiente.

Una innovación destacable es la calibración conformal integrada: con q̂ = 0,8022 a una cobertura nominal del 95%, el modelo logra una cobertura empírica en test del 94,00% con un tamaño medio de conjunto de predicción de 1,13 etiquetas. Asimismo, el pipeline de preprocesado normaliza caracteres antes de la tokenización, lo que neutraliza sustituciones homoglíficas como la épsilon griega (U+03B5) por la épsilon latina (U+025B), presentes en un 2,60% a 3,19% de los registros en exportaciones públicas de texto cabilio.

## Capacidades

- Clasificación de sentimiento en cabilio en tres clases: negativo, neutro y positivo.
- Modelado de construcciones sintácticas complejas: negación bipartita (`ur … ara`), litotes y dependencias de clíticos.
- Predicción calibrada con conjuntos conformales, que permite umbralizar la confianza y controlar la cobertura.
- Robustez a corrupción homoglífica de caracteres gracias a la normalización previa a la tokenización.
- Extracción de características mediante el encoder base (el modelo se etiqueta también como `feature-extraction`).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al cabilio; no se declaran otros idiomas.

## Casos de uso

- Moderación y análisis de opinión en comunidades cabilófonas: el modelo clasifica comentarios y publicaciones en redes sociales o foros en cabilio, un idioma sin cobertura en la mayoría de clasificadores comerciales, con un macro-F1 de 0,9026 en test.
- Monitorización de reputación de marca en medios locales: permite agregar el sentimiento de menciones en cabilio en portales de noticias y redes, usando la calibración conformal para descartar predicciones de baja confianza y reducir falsos positivos en informes.
- Investigación sociolingüística y de opinión pública: análisis a escala de corpus en cabilio para estudiar polaridad en encuestas abiertas, comentarios legislativos o foros ciudadanos, con la ventaja de que el modelo maneja negación bipartita y litotes que los enfoques léxicos ignoran.
- Enriquecimiento de datasets para otros modelos: el clasificador puede etiquetar automáticamente grandes volúmenes de texto cabilio y servir como generador de datos de entrenamiento o como baseline de comparación en trabajos sobre lenguas de bajos recursos.
- Filtrado previo en pipelines de atención al cliente: en organizaciones que atienden en cabilio, el modelo puede priorizar tickets negativos o escalar casos con confianza alta, aprovechando la calibración para fijar umbrales operativos.
- Detección de toxicidad y conflicto combinada con sentimiento: la señal de polaridad negativa puede alimentar sistemas de alerta temprana en plataformas comunitarias, con la salvedad de que el modelo no clasifica toxicidad por sí mismo.
- Normalización de texto cabilio en preprocesados: el pipeline de normalización de caracteres homoglíficos puede reutilizarse como paso previo en otros sistemas de procesamiento de lengua cabilia.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y la model card (no verificados de forma independiente):

| Sistema | Configuracion | Accuracy | Macro-F1 |
|---|---|---|---|
| Masinissa-31M | Encoder congelado, sonda lineal | 77,53% | 0,7764 |
| Masinissa-31M | Ajuste fino, una semilla | 88,80% | 0,8880 |
| Masinissa-Sentiment | Cinco semillas, promedio de pesos, calibrado | 90,27% | 0,9026 |

Rendimiento por clase en el test de 1.500 frases:

| Etiqueta | Soporte | Precision | Recall | F1 |
|---|---|---|---|---|
| neutral | 490 | 0,911 | 0,920 | 0,916 |
| negative | 521 | 0,896 | 0,906 | 0,901 |
| positive | 489 | 0,902 | 0,881 | 0,891 |

Robustez a corrupción de caracteres:

| Configuracion | Accuracy | Macro-F1 |
|---|---|---|
| Entrada limpia | 90,27% | 0,9026 |
| Todos los caracteres expuestos corrompidos, pipeline por defecto | 90,27% | 0,9026 |
| Todos los caracteres expuestos corrompidos, normalizador desactivado | 85,67% | 0,8563 |

Validación del promediado multi-semilla:

| Configuracion | Macro-F1 de validación |
|---|---|
| Mejor semilla individual (42) | 0,9119 |
| Media de cinco semillas | 0,9105 |
| Desviación estándar | 0,0011 |
| Promedio uniforme de pesos | 0,9126 |

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,13 GB de pesos (31 millones de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU con 1 GB o más.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para una sola instancia, cualquier GPU moderna es suficiente.
- Opciones de despliegue: transformers con `pipeline("text-classification")`, TGI (Text Generation Inference no aplica a clasificación; usar Inference Endpoints o un servidor FastAPI propio), ONNX Runtime para exportación, y llama.cpp/Ollama no son adecuados porque el modelo no es generativo.
- Requiere `trust_remote_code=True` por el código personalizado del repositorio (normalización y calibración).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput muy alto en GPU, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Masinissa-Sentiment | 31,0 M | no disponible | Sentimiento cabilio 3 clases | 90,27% accuracy, 0,9026 macro-F1 | Apache 2.0 | Hugging Face |
| Masinissa-31M (base) | 31,0 M | no disponible | Encoder de propósito general | 77,53% con sonda lineal; 88,80% ajustado | no disponible | Hugging Face |
| Modelos `kab` en text-classification | no disponible | no disponible | Identificación de idioma y seguridad de prompts | no disponible | no disponible | Hugging Face |

No se dispone de otros clasificadores de sentimiento comparables para cabilio u otras variedades amaziges en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo se entrena sobre etiquetas proyectadas desde texto inglés de Tatoeba, por lo que hereda los sesgos del clasificador auxiliar y posibles desajustes de traducción entre pares inglés-cabilio.
- Alucinación: al ser un clasificador, no genera texto, pero puede producir predicciones erróneas con alta confianza en construcciones no vistas; la calibración conformal mitiga parcialmente este riesgo si se usa el conjunto de predicción.
- Confusión principal: las frases positivas clasificadas como negativas (33 casos) dominan los errores, sobre todo con modismos de cumplido basados en negación; el recall de positivo es el más bajo (0,881).
- Cobertura lingüística: solo cabilio; no se declara soporte para otras variedades amaziges (`shi`, `rif`, `taq`, `tzm`, `shy`) ni para code-switching con árabe o francés.
- Dependencia del preprocesado: si se desactiva el normalizador, la accuracy cae del 90,27% al 85,67% bajo corrupción homoglífica total; en producción debe mantenerse el pipeline por defecto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset KabSentiment y de Tatoeba, de los que derivan las etiquetas.
- Código personalizado: requiere `trust_remote_code=True`, lo que implica auditar el código del repositorio antes de desplegarlo en entornos sensibles.
- Madurez: 38 descargas y 0 likes en el momento de la consulta; los resultados son declarados por el autor y no están verificados de forma independiente.
- No apto para tareas generativas, de razonamiento multi-paso, tool calling ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/agbalu/Masinissa-Sentiment
- Modelo base: https://huggingface.co/agbalu/Masinissa-31M
- Dataset KabSentiment: https://huggingface.co/datasets/agbalu/KabSentiment
- Promediado de pesos (Wortsman et al., ICML 2022): https://arxiv.org/abs/2203.05482
- Referencia arXiv 2202.03829: https://arxiv.org/abs/2202.03829
- Referencia arXiv 1905.09788: https://arxiv.org/abs/1905.09788
