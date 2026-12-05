# cyttic/exp42-ctc-p3augft-aug-pinkasadapt

## Resumen

exp42-ctc-p3augft-aug-pinkasadapt es un modelo de reconocimiento óptico de escritura manuscrita (HTR, *Handwritten Text Recognition*) basado en un transformer de visión (ViT) con cabecera CTC, desarrollado por el grupo cyttic. El modelo se ha afinado a partir del checkpoint `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` sobre 564 líneas reales del manuscrito histórico *Pinkas* procedentes de 18 páginas adaptadas, con aumento de datos activado durante el entrenamiento. Forma parte de la serie experimental exp42 del autor, centrada en la lectura automática de manuscritos hebreos históricos.

El modelo resuelve la transcripción de líneas de texto manuscrito en documentos del corpus Pinkas (registros comunitarios judíos históricos). Su relevancia es acotada: se trata de un artefacto de investigación con cero descargas y cero likes en el momento de la consulta, orientado a experimentación interna del grupo y no a un uso general. Con 87,3 millones de parámetros y un repositorio de 0,3 GB, es un modelo compacto pensado para inferencia sobre imágenes de líneas de texto.

La información pública disponible es muy limitada: la model card no detalla arquitectura exacta, idiomas, ni resultados de benchmarks más allá de las métricas de validación internas (CER 0,1725 y WER 0,5383 sobre 3 páginas de desarrollo con 108 líneas). La licencia es MIT, lo que permite reutilización comercial, aunque la ausencia de documentación técnica completa limita su adopción fuera del contexto de investigación para el que fue creado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de visión (ViT) con cabecera CTC para HTR |
| Parametros totales | 87.279.756 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no de contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el corpus Pinkas es manuscrito hebreo histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC: un codificador de visión transformer procesa la imagen de la línea manuscrita y una cabecera de clasificación Connectionist Temporal Classification (CTC) produce la secuencia de caracteres sin necesidad de alineación explícita. El checkpoint se obtiene por *fine-tuning* del modelo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`, identificado en la model card como run `vit_p3augft_aug_k18_s42` con semilla 42.

El conjunto de entrenamiento consta de 564 líneas reales del corpus Pinkas distribuidas en 18 páginas adaptadas. Se aplicó aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`, cuyo detalle no se especifica. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset más allá del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0), ni si hubo etapas de RLHF o DPO (no aplicables en un modelo HTR). No se describen innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) sobre imágenes de líneas de documentos históricos del corpus Pinkas.
- Decodificación CTC codiciosa (*greedy*) documentada en la evaluación de validación.
- Entrenamiento con aumento de datos, lo que debería aportar cierta robustez frente a variaciones de contraste y estilo de escritura.
- No se documenta soporte de *tool calling* ni de *function calling*.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el corpus de referencia es manuscrito hebreo histórico.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos históricos judíos: transcripción automática de líneas de *Pinkas* (registros comunitarios) para su incorporación a bases de datos consultables, aprovechando el ajuste específico sobre 564 líneas reales del corpus.
- Investigación en HTR histórica: uso como punto de partida o *baseline* para experimentos de reconocimiento de escritura hebrea manuscrita, dado que el autor publica el log de entrenamiento y las predicciones de desarrollo.
- Anotación asistida: generación de transcripciones preliminares que un paleógrafo revisa y corrige, reduciendo el coste de transcripción manual de fondos documentales.
- Evaluación comparativa de pipelines CTC: el modelo sirve como referencia para medir el efecto del aumento de datos y del *fine-tuning* sobre un checkpoint previo de la misma serie exp42.
- Extracción de texto para motores de búsqueda documental: integración en un pipeline OCR/HTR que alimente índices de búsqueda sobre colecciones digitalizadas.
- Reproducción de experimentos: al incluirse `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite replicar y auditar la evaluación CER/WER reportada.
- Docencia y formación: ejemplo didáctico de un pipeline ViT+CTC aplicado a manuscritos históricos con métricas de validación explícitas.

## Benchmarks y rendimiento

La model card solo reporta métricas de validación internas sobre 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación codiciosa):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1725 | 3 páginas dev (108 líneas) |
| WER | 0,5383 | 3 páginas dev (108 líneas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 87,3 M de parámetros en safetensors (0,3 GB de repo) el modelo es muy ligero y debería caber en cualquier GPU consumer con varios GB de VRAM, incluso en FP32.
- GPU recomendadas: no documentadas por el autor; por tamaño, una GTX 1660, RTX 3060 o superior serían suficientes para inferencia por lotes de imágenes de línea.
- Cabe en GPU consumer: sí, previsiblemente en la práctica totalidad de GPU dedicadas modernas, dado el reducido número de parámetros.
- Opciones de despliegue: no documentadas; al ser un ViT+CTC con pesos safetensors, requeriría un *wrapper* propio (por ejemplo, PyTorch + Transformers o código del autor) y no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (estos están orientados a LLM y no a HTR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos HTR ni con alternativas de la misma categoría (por ejemplo, TrOCR, Kraken o modelos específicos de manuscritos hebreos). El único punto de referencia interno es el checkpoint previo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`, del que este modelo es un *fine-tuning*, pero no se aportan sus métricas para comparar.

## Limitaciones y advertencias

- Corpus de entrenamiento muy reducido: 564 líneas de 18 páginas, lo que limita la generalización fuera del dominio Pinkas.
- Métricas de validación sobre solo 108 líneas de 3 páginas: alta varianza y escasa representatividad estadística.
- WER de 0,5383 indica una tasa de error por palabra elevada; el CER de 0,1725 sigue siendo alto para producción sin revisión humana.
- No se documentan sesgos; al tratarse de un modelo HTR, el riesgo principal es el sesgo hacia el estilo de escritura y las condiciones de digitalización del corpus de entrenamiento.
- Riesgo de alucinación: en HTR se manifiesta como sustituciones, omisiones e inserciones de caracteres, especialmente en zonas de bajo contraste o escritura degradada.
- Idiomas y cobertura lingüística no documentados; no debe asumirse soporte para otras lenguas o sistemas de escritura.
- Licencia MIT permite uso comercial, pero la falta de documentación técnica y de pruebas fuera de dominio desaconseja su despliegue en producción sin validación propia.
- El modelo pertenece a una serie experimental (exp42) con nomenclatura interna; puede no recibir mantenimiento ni soporte.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-pinkasadapt
- Checkpoint previo (referenciado en la model card): https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/3235201 (referencia citada en la model card; URL canónica no verificada en la información proporcionada)
