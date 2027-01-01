# cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed43

## Resumen

El modelo `cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed43` es una red neuronal recurrente convolucional (CRNN) con cabeza CTC, especializada en reconocimiento óptico de texto manuscrito (lectura de líneas) sobre documentos históricos del conjunto de datos Pinkas. Lo desarrolla el usuario `cyttic` como parte de su serie experimental "exp42" y corresponde al run `read_f0_ft_s43`, ya que se trata de un ajuste fino (finetune) del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43` con semilla 43.

Resuelve el problema de transcripción de líneas manuscritas en páginas de los libros de la comunidad judía (Pinkas), un caso de OCR histórico con escritura cursiva compleja. Es relevante porque demuestra un flujo de entrenamiento reproducible con aumento de datos específico del dominio, validación cruzada por páginas y unas métricas concretas de error de carácter (CER) y de palabra (WER) sobre un conjunto de desarrollo pequeño pero documentado.

El modelo cuenta con 5.329.926 parámetros (unos 5,3 millones), se distribuye en formato safetensors con licencia MIT y no dispone de información pública sobre longitud de contexto ni idiomas soportados más allá del propio conjunto de datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de líneas, sin ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC: una combinación de capas convolucionales para extraer características de la imagen de cada línea manuscrita y capas recurrentes que modelan la secuencia de caracteres, entrenada con la función de pérdida CTC para alinear imagen y transcripción sin segmentación previa. El modelo parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43` y se ajusta con 108 líneas reales de Pinkas procedentes de 3 páginas de adaptación.

El entrenamiento incluye aumentos de datos definidos en `exp42_pinkas/pinkas_augment.py` (activados en tiempo de entrenamiento), con una rotación A1 en el pliegue 0 y un esquema de validación cruzada por páginas: las páginas retenidas (held-out) son `pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2` y `pinkas:Page 116_1`. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, licencia CC-BY-4.0). No se informa sobre número de tokens, composición detallada del dataset ni aplicación de RLHF o DPO.

## Capacidades

- Reconocimiento y transcripción de texto manuscrito por líneas sobre documentos históricos (Pinkas).
- Decodificación CTC codiciosa (greedy) en inferencia, indicada en la evaluación de desarrollo.
- Robustez mediante aumento de datos con rotaciones (A1 rotación, pliegue 0).
- Entrenamiento y evaluación con validación cruzada por páginas (no por líneas), lo que reduce la fuga de información entre particiones.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No se documenta soporte multilingüe más allá del corpus Pinkas.

## Casos de uso

- Digitalización de archivos históricos de Pinkas: el modelo transcribe líneas manuscritas de registros comunitarios, facilitando la indexación y búsqueda posterior de los contenidos.
- Investigación genealógica y de historia local: permite pasar de imágenes de páginas a texto buscable en un corpus de miles de registros, con métricas de error documentadas (CER 0.1321 sobre las páginas de desarrollo).
- Bancos de pruebas de OCR histórico: el modelo sirve como referencia reproducible (semilla 43, run `read_f0_ft_s43`) para comparar métodos de aumento de datos o de ajuste fino sobre Pinkas.
- Pipelines de preprocesado documental: la salida CTC por líneas se puede encadenar con utilidades de alineación y corrección ortográfica para reducir el WER (0.4353 en desarrollo).
- Prototipado en entornos con recursos limitados: con 5,3 millones de parámetros y pesos en safetensors de tamaño reducido, es viable ejecutarlo en CPU o GPU modesta sin infraestructura específica.
- Análisis académico de técnicas de validación por páginas: el diseño del experimento (páginas retenidas explícitas) es directamente reutilizable para evaluar la generalización a páginas no vistas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas de desarrollo del propio autor:

| Conjunto | Decodificacion | CER | WER |
|---|---|---|---|
| Dev (3 páginas, 108 líneas, contraste realzado) | Greedy | 0.1321 | 0.4353 |

No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Con 5,3 millones de parámetros, la inferencia en precisión completa sería del orden de decenas de MB de pesos, muy por debajo de cualquier GPU convencional, aunque el modelo card no lo cuantifica.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4060, RTX 4090) sería suficiente, e incluso CPU sería viable.
- ¿Cabe en GPU consumer? Sí, dado el tamaño de parámetros; no hay requisitos declarados.
- Opciones de despliegue: no se documentan en la ficha (no se mencionan vLLM, llama.cpp, Ollama ni TGI). El formato de pesos es safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas ni modelos directamente comparables en la información proporcionada; los datos de benchmark y de despliegue no están disponibles.

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed43 | 5.329.926 | No disponible | CER 0.1321 / WER 0.4353 (dev) | MIT | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Métricas obtenidas sobre un conjunto de desarrollo muy pequeño (3 páginas, 108 líneas), por lo que la varianza de CER y WER puede ser alta.
- WER elevado (0.4353) en decodificación greedy: el modelo transcribe caracteres razonablemente pero falla en palabras completas con frecuencia; se recomienda revisión humana.
- Sesgos y errores dependientes del dominio: el modelo está ajustado a las páginas de Pinkas y a su estilo de escritura; no hay evidencia de generalización fuera de ese corpus.
- Riesgo de alucinación: como modelo CTC sobre imágenes, puede producir transcripciones incorrectas sin señal de confianza explícita en la ficha.
- Idiomas: no se documentan; se asume escritura del corpus Pinkas, sin garantía para otros alfabetos o idiomas.
- Licencia MIT para el modelo, pero los datos de Pinkas están bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019); en producción conviene revisar la atribución y condiciones de los datos.
- No se documentan restricciones de despliegue, ni latencias, ni compatibilidad con runtimes concretos.
- El entrenamiento se hizo con aumentos de datos (rotación A1) activados; se desconoce el impacto de esas transformaciones en inferencia real sobre documentos sin ese tipo de distorsión.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanread-f0k3p-seed43
- Modelo base (finetune): `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanread-f0k3p-llmgen-50k-seed43`
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible en la información proporcionada.
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, registro de entrenamiento (train log).
