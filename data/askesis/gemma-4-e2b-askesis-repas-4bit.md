# Askesis/gemma-4-e2b-askesis-repas-4bit

## Resumen

Gemma 4 E2B Askesis Repas es un ajuste fino (LoRA) del modelo multimodal google/gemma-4-E2B-it de Google, desarrollado por el usuario Askesis y publicado en Hugging Face. Su tarea concreta es el análisis nutricional de fotografías de comidas: a partir de una imagen de un plato, el modelo lista los alimentos identificados con su peso estimado y sus valores nutricionales por cada 100 g, respondiendo en francés. El ajuste se realizó con Unsloth y el resultado se convirtió al formato MLX de Apple para su ejecución en hardware Apple Silicon.

El modelo parte de la arquitectura multimodal de Gemma 4 en su variante E2B (entrada de imagen más texto, pipeline image-text-to-text) y se ha cuantizado y empaquetado para MLX: capas de lenguaje en 6 bits, tabla por capa en 4 bits y grupos de 64, descartando la parte de audio. El repositorio ocupa 10,6 GB. La relevancia de esta ficha radica en que combina un modelo base reciente con un dominio muy específico (visión por computador aplicada a nutrición), un caso de uso habitual en aplicaciones de salud y alimentación.

La licencia del modelo publicado es CC BY-NC-SA 4.0 (no comercial), aunque el modelo base de Google se distribuye bajo Apache 2.0; además, varios de los conjuntos de datos de entrenamiento tienen licencias no comerciales o sin especificar, lo que condiciona fuertemente cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal imagen-texto basada en google/gemma-4-E2B-it (transformer), ajustada con LoRA y convertida a MLX |
| Parametros totales | No disponible (el recuento de parámetros del repositorio está sin verificar; no se debe inferir el tamaño) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Capas de lenguaje en 6 bits, tabla por capa en 4 bits, grupos de 64 (formato MLX) |
| Idiomas soportados | No disponibles oficialmente; las respuestas del ajuste están en francés |
| Licencia | CC BY-NC-SA 4.0 (modelo publicado); el modelo base es Apache 2.0 |
| Formato de pesos | safetensors para MLX (librería mlx, pipeline mlx-vlm) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Gemma 4 E2B en su variante instruct (it), que procesa entradas de imagen y texto (pipeline image-text-to-text). Sobre ese base se aplicó un ajuste fino con LoRA mediante Unsloth, orientado a una única tarea: dado un fotograma de comida, enumerar ingredientes, estimar gramos y devolver valores nutricionales por 100 g en francés. Posteriormente se convirtió a MLX (formatos de Apple Silicon) con las capas de lenguaje en 6 bits, tabla por capa en 4 bits y grupos de 64, eliminando la parte de audio del modelo original.

Los datos de entrenamiento proceden de varios conjuntos públicos, todos con modificaciones documentadas: Nutrition5k (CVPR 2021, CC BY 4.0) con fotos cenitales, nombres traducidos al francés, eliminación de sal y especias de menos de 3 g y normalización a 100 g, además de vistas laterales de un fotograma por plato; SNAPMe (USDA ARS, CC BY-SA 4.0) con fotos "antes" de alimentos no envasados reducidas a 1024 px; NutritionVerse-Real (CC BY-NC-SA 4.0, no comercial); January Food Benchmark (licencia no especificada); Food Portion Benchmark (ISSAI, CC BY-NC 4.0, usado solo para nombres y gramos, con valores nutricionales ocultos); SimpleFood45 (CC BY-NC-ND 4.0, gramos y calorías medidos, con proteínas, carbohidratos y grasas ocultos); y MyFoodRepo (EPFL, CC BY 4.0, solo nombres de alimentos). No se indica en la model card si hubo RLHF o DPO adicional durante el ajuste.

## Capacidades

- Generación de texto e inferencia sobre imágenes de comidas (image-text-to-text).
- Identificación de alimentos en una fotografía y listado de ingredientes en francés.
- Estimación de pesos en gramos por alimento.
- Devolución de valores nutricionales por 100 g (calorías y, según el conjunto, macronutrientes).
- Conversación y respuesta en formato lista legible (conversational).
- Capacidad multilingüe heredada del modelo base no detallada; el ajuste produce respuestas en francés.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso como agente, razonamiento multi-paso, modo thinking, voz ni audio (la parte de audio fue eliminada en la conversión).

## Casos de uso

- Aplicaciones de registro dietético por fotografía: el usuario sube una foto de su plato y el modelo devuelve una lista de alimentos con gramos y valores por 100 g, aprovechando que su ajuste se ha entrenado precisamente en ese formato de salida.
- Evaluación de ingestas en investigación nutricional: permite obtener estimaciones automáticas de gramos y calorías por plato para estudios observacionales, con la salvedad de las licencias de los datos y del modelo.
- Prototipos en Apple Silicon: al estar convertido a MLX, se puede desplegar en un Mac con Apple Silicon para demos locales de reconocimiento de alimentos sin depender de infraestructura GPU externa.
- Herramientas de comedor o catering: análisis rápido de menús o bandejas fotografiadas para estimar contenido calórico antes de servir o de valorar un menú.
- Asistentes de salud personal en francés: integración en apps conversacionales que pidan al modelo el desglose de una comida y sus nutrientes por 100 g.
- Análisis de conjuntos de imágenes de comidas para validación: procesamiento por lotes de fotografías cenitales o laterales (forma en la que se entrenó) para comparar con anotaciones manuales.
- Educación y divulgación: generación de descripciones nutricionales explicativas en francés a partir de fotos de platos en materiales didácticos.

## Benchmarks y rendimiento

La model card no incluye benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), pero sí una evaluación interna sobre 355 platos nunca vistos antes y después del ajuste:

| Metrica | Antes | Despues |
|---|---|---|
| Respuestas legibles | 349/355 | 345/355 |
| Alimentos por comida (reales) | 3,5 | 3,5 |
| Alimentos por comida (Gemma) | 1,7 | 3,1 |
| Alimentos recuperados (%) | 36 | 63 |
| Alimentos correctos (%) | 75 | 72 |
| Error medio (kcal) | 173 | 118 |
| Error mediano (kcal) | 89 | 50 |
| Error medio (%) | 54,1 | 46,8 |
| Error medio (g) | 113 | 77 |

Desglose por fuente de datos (antes → después):

| Fuente | Respuestas legibles (antes) | Error medio (kcal) | Alimentos recuperados (%) |
|---|---|---|---|
| Todas | 349/355 | 173 → 118 | 36 → 63 |
| JFB | 58/60 | 241 → 168 | 25 → 53 |
| MyFoodRepo | 56/60 | no disponible | 39 → 79 |
| Nutrition5k | 120/120 | 99 → 67 | 41 → 64 |
| Nutrition5k (lateral) | 40/40 | 92 → 64 | 40 → 60 |
| NutritionVerse-Real | 30/30 | 452 → 230 | 43 → 85 |
| SNAPMe | 40/40 | 182 → 173 | 29 → 47 |
| SimpleFood45 | 5/5 | 31 → 44 | 100 → 100 |

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio ocupa 10,6 GB en disco en formato MLX; el tamaño de pesos para inferencia no está verificado y no debe inferirse del recuento de parámetros, que aparece sin verificar.
- GPU recomendadas: el formato es MLX, pensado para Apple Silicon (chips M-series); no se documentan GPU NVIDIA concretas.
- Cabe en GPU de consumo: sí en Apple Silicon con memoria unificada suficiente para el paquete MLX de 10,6 GB, sin garantía de que quepa en todas las configuraciones de RAM unificada; no hay datos para GPU de consumo NVIDIA.
- Opciones de despliegue: MLX y mlx-vlm (es la librería declarada). No hay indicios de soporte en vLLM, llama.cpp, Ollama ni TGI, al ser pesos MLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Licencia | Disponibilidad |
|---|---|---|---|
| Askesis/gemma-4-e2b-askesis-repas-4bit | Ajuste LoRA de Gemma 4 E2B para nutrición, MLX | CC BY-NC-SA 4.0 | Hugging Face (63 descargas) |
| google/gemma-4-E2B-it (modelo base) | Multimodal generalista imagen-texto | Apache 2.0 | Hugging Face (oficial de Google) |
| Modelos especializados de reconocimiento de alimentos | No disponible | No disponible | No disponible |

No se dispone de comparativas cuantitativas con otros modelos de visión-nutrición; la referencia más directa es el propio modelo base, frente al que el ajuste mejora la recuperación de alimentos (36 % a 63 %) y reduce el error medio de calorías (173 a 118 kcal).

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0 en el modelo publicado: prohíbe el uso comercial y exige compartir las obras derivadas bajo la misma licencia.
- Varios conjuntos de entrenamiento imponen restricciones adicionales: NutritionVerse-Real (CC BY-NC-SA 4.0, no comercial), Food Portion Benchmark (CC BY-NC 4.0), SimpleFood45 (CC BY-NC-ND 4.0) y January Food Benchmark (licencia no especificada), lo que refuerza la limitación de uso comercial y añade incertidumbre jurídica.
- La model card indica que la parte de audio del modelo base fue eliminada, así que no hay capacidades de voz o audio.
- Salida principalmente en francés: no hay evidencia de calidad en castellano u otros idiomas.
- Riesgo de error en la estimación: el error medio porcentual sobre platos no vistos es del 46,8 % y el error mediano de 50 kcal; en NutritionVerse-Real el error medio baja de 452 a 230 kcal, pero sigue siendo alto.
- Algunos casos no son legibles: 345 de 355 respuestas legibles, es decir, hay salidas no parseables en un pequeño porcentaje.
- Riesgo de alucinación en la identificación de alimentos: solo se recupera el 63 % de los alimentos en media, y el modelo puede omitir ingredientes o identificar incorrectamente un plato.
- Evaluación limitada a fotografías de platos con condiciones similares a los datos de entrenamiento (cenitales, 1024 px, alimentos no envasados); el rendimiento fuera de ese dominio no está documentado.
- Faltan datos de hardware, contexto y rendimiento en producción, lo que dificulta planificar un despliegue real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Askesis/gemma-4-e2b-askesis-repas-4bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Nutrition5k: https://github.com/google-research-datasets/Nutrition5k
- SNAPMe: https://doi.org/10.15482/USDA.ADC/1528346
- NutritionVerse-Real: https://www.kaggle.com/datasets/nutritionverse/nutritionverse-real
- January Food Benchmark: https://github.com/January-ai/food-scan-benchmarks (arXiv:2508.09966)
- Food Portion Benchmark: https://huggingface.co/datasets/issai/Food_Portion_Benchmark
- SimpleFood45: https://huggingface.co/datasets/purdueviperlab/SimpleFood45
- MyFoodRepo / Food Recognition Benchmark: https://www.aicrowd.com/challenges/food-recognition-benchmark-2022
