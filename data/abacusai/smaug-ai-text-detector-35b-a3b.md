# abacusai/Smaug-AI-Text-Detector-35B-A3B

## Resumen

Smaug-AI-Text-Detector-35B-A3B es un detector de texto generado por IA de pesos abiertos desarrollado por Abacus.AI. A diferencia de los clasificadores binarios convencionales, etiqueta cada frase de un texto como humana, generada por IA o asistida por IA (escrita por una persona y luego editada por un modelo), y emite además un veredicto global para el documento completo. El modelo se construye mediante un ajuste fino sobre Qwen/Qwen3.6-35B-A3B, un transformer de tipo Mixture of Experts con 34.152.088.210 parametros totales.

La propuesta resulta relevante porque aborda el problema de la atribucion granular: no solo indica si un texto es sospechoso, sino que localiza que fragmentos concretos presentan cada patron. Esto habilita casos de uso en verificacion editorial, integridad academica y moderacion de contenido donde la trazabilidad por segmento es tan importante como la etiqueta final.

El modelo se distribuye bajo licencia Apache 2.0, esta orientado exclusivamente al idioma ingles y procesa hasta 12.000 tokens de entrada. Abacus.AI publica tambien una variante mas pequena y rapida, Smaug-AI-Text-Detector-E4B, para escenarios con menores requisitos de computo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (base Qwen/Qwen3.6-35B-A3B) |
| Parametros totales | 34.152.088.210 |
| Parametros activos | no disponible |
| Longitud de contexto | 12.000 tokens (limite de lectura del detector) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 68,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer de tipo Mixture of Experts, y se ajusta como tarea de token-classification con pipeline `token-classification` y feature-extraction. La cabeza de clasificacion opera a nivel de frase: el modelo segmenta el texto y asigna una de tres etiquetas (humano, generado por IA, asistido por IA) a cada segmento, agregando despues un veredicto global segun umbrales fijos (humano si al menos el 90% del texto es humano; IA si al menos el 80% es generado; en otro caso, mixto).

El preprocesado normaliza saltos de linea, espacios repetidos, comillas tipograficas y guiones largos antes de puntuar. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion figura como no disponible. El modelo requiere `trust_remote_code=True` y la dependencia `flash-linear-attention`, que compila kernels de GPU en el primer uso, lo que sugiere el uso de atencion lineal en parte de la arquitectura heredada del modelo base.

## Capacidades

- Deteccion de texto generado por IA a nivel de frase, con etiquetas humano, generado por IA y asistido por IA.
- Veredicto global del documento con umbrales explicitos (90% humano, 80% IA, mixto en el resto).
- Localizacion de segmentos mediante indices de caracteres (`start` y `end`) sobre el texto normalizado.
- Calculo de la proporcion de texto bajo cada etiqueta (`share`: human, ai_assisted, ai_generated).
- Procesamiento de textos de hasta 12.000 tokens.
- Marca de fiabilidad reducida (`result["short"] = true`) en entradas de menos de 50 palabras.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Verificacion editorial: un medio puede pasar articulos por el modelo y revisar unicamente las frases etiquetadas como generadas por IA, reduciendo el trabajo manual de revision frente a un clasificador binario.
- Integridad academica: las instituciones pueden analizar ensayos y localizar parrafos concretos sospechosos de generacion automatica, con la salvedad de que el modelo esta entrenado para ingles y requiere validacion en otros idiomas.
- Moderacion de plataformas de contenido: clasificacion por segmentos de publicaciones y comentarios para priorizar revisiones humanas donde la proporcion de texto IA supera un umbral configurable.
- Deteccion de asistencia en documentacion tecnica: identificar secciones de manuales o informes escritas por humanos y luego editadas por un modelo, gracias a la etiqueta especifica ai_assisted.
- Analisis forense de corpus: procesar lotes de documentos (hasta 12.000 tokens cada uno) y generar estadisticas de proporcion de texto IA por documento para estudios de tendencia.
- Auditoria de pipelines de generacion: validar que contenidos etiquetados como humanos en un CMS no contienen segmentos generados, integrando el modelo en un paso de control de calidad previo a publicacion.

## Benchmarks y rendimiento

La model card publica tasas de falsos positivos (FPR, menor es mejor) sobre textos humanos, comparando con Pangram 4/4.1:

| Benchmark | Textos | Smaug-AI-Text-Detector-35B-A3B (FPR %) | Pangram 4/4.1 (FPR %) |
|:---|---:|---:|---:|
| FineWeb (paginas web 2015-2021) | 132.617 | 0,004 | 0,009 |
| PERSUADE (ensayos de estudiantes) | 25.994 | 0,000 | 0,00 |
| PELIC (ensayos de aprendices de ingles) | 15.000 | 0,08 | 0,01 |
| ELLIPSE (ensayos escolares de aprendices) | 3.909 | 0,00 | 0,00 |
| Liang et al., TOEFL (no nativos) | 91 | 0,00 | 0,00 |
| UChicago (Jabarian e Imas) | 1.992 | 0,00 | 0,00 |
| Epoch AI Style Imitation (prosa humana experta) | 495 | 0,00 | 0,00 |

La informacion disponible no incluye resultados de tasa de verdaderos positivos, MMLU, HumanEval ni GSM8K, por lo que no se presentan.

## Requisitos de hardware

- VRAM estimada: con 34.152 millones de parametros en safetensors, la inferencia en BF16 requiere aproximadamente 68 GB de VRAM; en cuantizacion de 8 bits, en torno a 34 GB; en 4 bits, alrededor de 17-20 GB (estimaciones, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; A100 40 GB o L40S para cuantizacion 8 bits; RTX 4090 (24 GB) solo con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, con margen justo para el contexto de 12.000 tokens.
- Despliegue: transformers con `trust_remote_code=True` y `flash-linear-attention`; no se documentan integraciones con vLLM, TGI, llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Smaug-AI-Text-Detector-35B-A3B | 34.152 millones (MoE) | 12.000 tokens | Apache 2.0 | Deteccion por frase y global |
| Smaug-AI-Text-Detector-E4B | no disponible | no disponible | no disponible | Version mas pequena y rapida del mismo detector |
| Pangram 4/4.1 | no disponible (propietario) | no disponible | propietario | Deteccion de texto IA, referencia en benchmarks de FPR |

No se dispone de datos de otros detectores abiertos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta garantizado.
- Entradas de menos de 50 palabras producen etiquetas poco fiables, marcadas con `result["short"]`.
- El modelo lee como maximo los primeros 12.000 tokens; el texto posterior no se evalua.
- Los umbrales globales (90% humano, 80% IA) son fijos y pueden no ajustarse a todos los dominios.
- Riesgo de falsos positivos en textos de aprendices de ingles (FPR de 0,08% en PELIC, superior al de Pangram), con implicaciones eticas en contextos academicos.
- No se documentan sesgos especificos ni el dataset de entrenamiento, lo que dificulta la auditoria.
- La licencia Apache 2.0 permite uso comercial, pero no se ofrecen garantias de precision en produccion; conviene validar con datos propios.
- Requiere `trust_remote_code=True` y compilacion de kernels de GPU, lo que anade complejidad de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/abacusai/Smaug-AI-Text-Detector-35B-A3B
- Demo: https://huggingface.co/spaces/abacusai/Smaug-AI-Text-Detector-35B-A3B
- Blog tecnico: https://blog.abacus.ai/blog/2026/11/24/smaug-ai-text-detector
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Variante E4B: https://huggingface.co/abacusai/Smaug-AI-Text-Detector-E4B
- Pagina de Abacus.AI: https://abacus.ai
