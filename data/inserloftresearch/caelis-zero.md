# InserloftResearch/Caelis-Zero

## Resumen

Caelis-Zero es un modelo de lenguaje de proteínas causal (autorregresivo) de 131 millones de parámetros desarrollado por Inserloft Research. Se trata del primer lanzamiento público de la familia Caelis, concebido como un baseline pequeño, transparente y auditable que puede entrenarse y ejecutarse en hardware modesto: de hecho, fue entrenado desde cero en una única GPU NVIDIA Tesla T4 de 15 GB.

El modelo emplea una arquitectura Transformer decoder con normalización previa de 18 capas, dimensión oculta de 768, 12 cabezas de atención y un MLP de 3.072 unidades con activación GELU. Opera a nivel de residuo, con un vocabulario activo de 25 tokens (20 aminoácidos estándar más tokens especiales) y una longitud de contexto de 512 tokens. Se entrenó sobre la partición de entrenamiento de UniRef90 del conjunto `nvidia/esm2_uniref_pretraining_data`, consumiendo aproximadamente 3.000 millones de tokens.

Su relevancia radica en que ofrece un punto de partida reproducible y completamente auditable para investigación en generación de proteínas, con licencia permisiva (MIT-0 para código, pesos y tokenizador) y documentación detallada del proceso de entrenamiento. No obstante, el propio autor lo califica como un baseline experimental de investigación, no como una herramienta de diseño de proteínas lista para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal con pre-norm (18 capas, d=768, 12 cabezas, MLP 3.072 GELU) |
| Parámetros totales | 131.048.448 exactos (293 tensores; 3.033.600 sin uso en 1.975 filas de vocabulario inactivas) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (pesos publicados en safetensors, fp16/bf16 según carga) |
| Idiomas soportados | Inglés (etiqueta del Hub); el dominio real es secuencias de aminoácidos, no texto natural |
| Licencia | MIT-0 para código, pesos y tokenizador; CC BY 4.0 para los datos de entrenamiento UniRef |
| Formato de pesos | safetensors (model.safetensors, 524 MB; repositorio de 1,0 GB) |

Especificaciones adicionales: vocabulario activo de 25 IDs (`[UNK]=0`, `[PAD]=1`, `[CLS]=2`, `[SEP]=3`, `[MASK]=4` y 20 aminoácidos en 5-24); embeddings posicionales absolutos aprendidos (`max_position_embeddings=512`); cabeza LM lineal no atada (`768 -> 2.000`, sin sesgo); LayerNorm con `eps=1e-05` y sin dropout. Clases de auto-mapeo: `ProtZeroConfig` / `ProtZeroForCausalLM` con `trust_remote_code=True`.

## Arquitectura y entrenamiento

Caelis-Zero es un Transformer decoder autorregresivo estándar con normalización previa, sin innovaciones arquitectónicas destacables más allá de su tokenización a nivel de residuo (un aminoácido por token). La proyección de salida no está atada a la tabla de embeddings de entrada, un detalle crítico que debe respetarse en la carga (`tie_word_embeddings=False`) para no sobrescribir la matriz entrenada. El modelo incluye una discrepancia conocida en `modeling_protzero.py`, donde `SDPA=False` fuerza una máscara causal explícita: matemáticamente equivalente a la atención usada en entrenamiento, pero más lenta en inferencia por lotes.

El entrenamiento consumió 3.000.041.472 tokens en 45.777 pasos durante 58 horas y 23 minutos en una Tesla T4 con precisión fp16, lo que supone aproximadamente un 4,6 % de una pasada completa sobre la partición de entrenamiento de UniRef90 (187.382.018 secuencias representativas, 64.822.869.453 residuos, longitud media 345,94). Las secuencias se empaquetan con `[SEP]`, se concatenan en un flujo continuo y se cortan en bloques fijos de 512 tokens, sin máscara de aislamiento entre proteínas. El optimizador fue AdamW (beta1=0,9, beta2=0,95, eps=1e-8, weight decay 0,1 solo en matrices) con una tasa de aprendizaje máxima de 4e-4. No se documenta en la información disponible el uso de RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generación autorregresiva de secuencias de proteínas a nivel de residuo, condicionada o incondicional (el quickstart parte del token `[SEP]`).
- Modelado de lenguaje causal sobre secuencias de aminoácidos: útil para puntuación de probabilidad y perplejidad.
- Generación incondicional con muestreo configurable (temperatura, top-k).
- Soporte de tokens especiales para tareas enmascaradas (`[CLS]`, `[SEP]`, `[MASK]`), aunque el modelo está entrenado como LM causal.
- No dispone de capacidades de texto natural genuinas, visión, audio, tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del etiquetado genérico del Hub.

## Casos de uso

- Investigación de referencia (baseline) en generación de proteínas: proporciona un punto de comparación reproducible y auditable frente a modelos mayores como los de la familia ESM, con un coste de entrenamiento documentado de una sola T4.
- Puntuación de probabilidad de secuencias: puede usarse para calcular verosimilitudes o perplejidad sobre proteínas candidatas en estudios de filtrado computacional.
- Prototipado académico con hardware limitado: su tamaño (131M parámetros, ~524 MB) permite experimentar en GPUs de consumo o incluso CPU, facilitando docencia e investigación exploratoria.
- Generación de candidatos iniciales para pipelines de diseño: las secuencias generadas pueden alimentar herramientas de predicción estructural (AlphaFold, ESMFold) como paso previo de validación computacional.
- Estudio de entrenamiento de modelos biológicos a pequeña escala: el modelo documenta exhaustivamente el pipeline de datos (empaquetado, número de tokens, splits) y sirve como plantilla metodológica.
- Auditoría y reproducibilidad: la licencia MIT-0 y la documentación detallada permiten inspeccionar pesos, tokenizador y dataset para trabajos de seguridad en biología (biosecurity screening) o análisis de sesgos en modelos generativos.
- Experimentos de ajuste fino: por su tamaño reducido, es viable adaptarlo (fine-tuning) a familias de proteínas concretas con recursos modestos, algo inviable con modelos de miles de millones de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que la perplejidad de validación sobre UniRef50 está pendiente de auditoría de deduplicación, pero no se ofrecen cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en fp16 (~131M parámetros) más el overhead de activaciones y la tabla de vocabulario extendida (2.000 filas); cómodo por debajo de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM, incluidas GTX 1650, RTX 3060 o superiores. El propio entrenamiento se realizó en una Tesla T4 de 15 GB, pero la inferencia no requiere nada cercano a esa capacidad.
- Cabe en cualquier GPU de consumo actual e incluso en CPU, con la salvedad de que en CPU la precisión recomendada es fp32.
- Opciones de despliegue: la model card solo documenta el uso con la librería `transformers` y `trust_remote_code=True`, con `PreTrainedTokenizerFast` cargado desde `tokenizer.json`. No hay soporte verificado para vLLM, llama.cpp, Ollama o TGI, dado el código personalizado (`ProtZero`) y el tokenizador a nivel de residuo.
- Latencia y throughput: no disponible. Advertencia de la model card: `SDPA=False` en el código publicado hace la inferencia por lotes más lenta que la atención escalada estándar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Caelis-Zero | 131M | 512 tokens de residuo | LM causal a nivel de residuo | MIT-0 (pesos/código) + CC BY 4.0 (datos) | Hugging Face |
| Modelos de la familia ESM2 (Meta) | 8M a 15B | según variante | Masked LM de proteínas | MIT (según variante publicada) | Hugging Face |
| ProtGPT2 | ~738M | 1.024 tokens | LM autorregresivo de proteínas | No disponible en esta información | Hugging Face |
| ProGen2 | 151M a 6.4B | según variante | LM autorregresivo de proteínas | No disponible en esta información | Hugging Face / GitHub |

Nota: los datos de las alternativas se incluyen como referencia de categoría; no se han contrastado con benchmarks en esta ficha porque la información proporcionada no incluye resultados medidos de Caelis-Zero. Los modelos ESM2 son de enmascaramiento y no directamente comparables en tarea, mientras que ProtGPT2 y ProGen2 comparten el enfoque autorregresivo.

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible; el entrenamiento sobre UniRef90 refleja la composición sesgada de las bases de datos biológicas hacia proteínas bien estudiadas.
- Riesgo de alucinación: alto en sentido biológico: las secuencias generadas no tienen evidencia verificada de plegamiento 3D, estabilidad ni actividad. La model card exige validación computacional y cribado de bioseguridad antes de sintetizar cualquier secuencia.
- Limitaciones de contexto: máximo de 512 tokens por generación, tokenización a nivel de residuo (un aminoácido por token) y un vocabulario activo de solo 25 tokens, lo que excluye letras de ambigüedad, selenocisteína y modificaciones no estándar.
- Entrenamiento parcial: solo se consumió el 4,6 % de una pasada sobre UniRef90, por lo que el modelo no ha visto la totalidad del corpus ni repeticiones múltiples típicas.
- Empaquetado sin máscara de documento: el flujo continuo con `[SEP]` permite que el modelo aprenda dependencias espurias entre proteínas contiguas durante el entrenamiento.
- Licencia: MIT-0 para código, pesos y tokenizador es permisiva para uso comercial; los datos de entrenamiento exigen atribución CC BY 4.0. Debe verificarse el cumplimiento de atribución al redistribuir derivados.
- Caveats de producción: es un baseline experimental de investigación, no apto para producción. La proyección LM no atada exige `tie_word_embeddings=False`; el tokenizador requiere carga manual desde `tokenizer.json`; el código personalizado obliga a `trust_remote_code=True`; y el repositorio tiene un tamaño de 1,0 GB frente a los 524 MB de pesos por artefactos adicionales.
- Perplejidad de validación pendiente de auditoría: no hay métrica de calidad publicada que permita evaluar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/InserloftResearch/Caelis-Zero
- Datos de entrenamiento: https://huggingface.co/datasets/nvidia/esm2_uniref_pretraining_data
- System Card v1.0 (PDF): https://assets.inserloft.com/n69wvkqsw1gw3o5n3u1ojnp0v3bizoyw.pdf
- Sitio de Inserloft Research: https://inserloft.com/research
