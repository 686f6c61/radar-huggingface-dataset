# cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k

## Resumen

`exp42-crnn-p3pre-pinkasglyph-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` dentro del proyecto piloto "Pinkas (exp42)", ejecución `crnn_p3pre`. No es un modelo de lenguaje generativo pese a las siglas "llmgen" del identificador: el repositorio contiene un lector CTC entrenado desde cero sobre un conjunto sintético de glifos denominado `cyttic/heb-pinkasglyph-llmgen-50k`, orientado al reconocimiento de texto manuscrito hebreo de documentos históricos tipo Pinkas.

El modelo tiene 5.329.926 parámetros (unos 5,3 millones), un tamaño de repositorio prácticamente nulo (0,0 GB en los metadatos del Hub) y se distribuye en formato `safetensors` junto con `results.json`, `dev_predictions.tsv` y el log de entrenamiento. Su relevancia actual es limitada y de carácter experimental: los resultados publicados en la model card muestran un CER de 0,4985 y un WER de 0,9975 sobre 3 páginas de desarrollo (108 líneas), lo que indica un rendimiento todavía muy bajo y un modelo en fase temprana de investigación.

El caso de interés es concreto: sirve como línea base reproducible (semilla 42, entrenamiento desde cero, preentrenamiento sobre datos sintéticos) para experimentos de OCR sobre la colección Pinkas, un corpus de manuscritos hebreos históricos publicado en Zenodo en 2019 bajo licencia CC-BY-4.0 por Rabaev, Kurar Barakat y El-Sana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de OCR por imagen/línea, no de texto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponibles (los datos de entrenamiento son glifos hebreos sintéticos) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors (además: results.json, dev_predictions.tsv, log de entrenamiento) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica para OCR: capas convolucionales que extraen características de la imagen de entrada, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida entrenada con pérdida CTC, evaluada con decodificación greedy según indica la model card. El modelo se entrenó desde cero ("pretrain from scratch"), sin inicialización a partir de pesos preexistentes, en la ejecución `crnn_p3pre` del piloto exp42 con semilla 42.

Los datos de entrenamiento proceden del conjunto sintético `cyttic/heb-pinkasglyph-llmgen-50k`, derivado del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). La model card no detalla el número de tokens, la composición exacta del dataset sintético, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables en un modelo CTC de OCR). La evaluación se realizó sobre 3 páginas de desarrollo con 108 líneas, con contraste estirado y decodificación greedy.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en imágenes de documentos históricos tipo Pinkas.
- Decodificación CTC línea a línea con estrategia greedy.
- Entrenamiento y evaluación reproducibles sobre el conjunto sintético `cyttic/heb-pinkasglyph-llmgen-50k`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión general ni capacidades multimodales.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el entrenamiento se limita a glifos hebreos sintéticos.

## Casos de uso

- Línea base de investigación en OCR hebreo histórico: el modelo permite reproducir el experimento `crnn_p3pre` con semilla 42 y comparar futuras variantes (más datos, preentrenamiento transferido, modelos transformer) contra un CER de referencia de 0,4985.
- Validación de pipelines de aumento de datos sintéticos: al entrenarse sobre `cyttic/heb-pinkasglyph-llmgen-50k`, sirve para medir la brecha entre datos sintéticos y las 3 páginas reales de desarrollo del Pinkas Dataset.
- Prototipado de lectores CTC: su tamaño de 5,3 millones de parámetros permite iterar rápidamente en CPU o en GPU consumer para depurar preprocesado de imagen (estirado de contraste, binarización, segmentación de líneas) antes de escalar a modelos mayores.
- Evaluación de métricas CER/WER en manuscritos: el repositorio incluye `dev_predictions.tsv` y `results.json`, útiles para auditar errores de reconocimiento línea a línea en documentos históricos.
- Docencia y experimentación académica: adecuado para prácticas de OCR con CTC por su bajo coste computacional y su licencia no comercial.
- Referencia para alineación con el corpus Pinkas: permite estudiar el impacto del dominio (hebreo manuscrito) frente a modelos OCR genéricos en un subconjunto controlado de 108 líneas.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev pages (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,4985 |
| Dev pages (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,9975 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,3 millones de parámetros en `safetensors` (precisión no especificada), el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con unos pocos GB de VRAM es suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier RTX o equivalente; no se especifican requisitos mínimos.
- Opciones de despliegue: no disponibles; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y estos motores no son aplicables a un CRNN CTC de OCR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento OCR hebreo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k` | 5.329.926 | no aplica | CER 0,4985 / WER 0,9975 en 3 páginas dev | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas OCR CRNN/CTC genéricas | no disponible | no aplica | no disponible | no disponible | no disponible |
| Pinkas Dataset (corpus de referencia) | no aplica (dataset) | no aplica | no aplica | CC-BY-4.0 | Zenodo 2019 |

No se dispone de datos suficientes para comparar con modelos OCR concretos de la misma categoría; la model card no cita líneas base numéricas.

## Limitaciones y advertencias

- Rendimiento muy bajo: CER de 0,4985 y WER de 0,9975 sobre solo 3 páginas (108 líneas), lo que indica que el modelo aún no es utilizable en producción.
- Evaluación insuficiente: la muestra de desarrollo es mínima y no se reportan conjuntos de test independientes.
- Sesgos conocidos: no disponibles; el entrenamiento con datos sintéticos puede no reflejar la variabilidad real de manuscritos hebreos históricos.
- Riesgo de alucinación: propio de modelos CTC en secuencias ambiguas; no cuantificado.
- Limitaciones de idioma: entrenado únicamente sobre glifos hebreos sintéticos; no se documenta soporte para otros alfabetos.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige compartir bajo la misma licencia; los datos Pinkas de origen son CC-BY-4.0.
- Caveat de producción: el repositorio registra 0 descargas y 0 likes, y el tamaño de repo figura como 0,0 GB, lo que sugiere un artefacto experimental sin validación comunitaria.
- No es un modelo de lenguaje: no debe emplearse para generación de texto, razonamiento ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-llmgen-50k
- Dataset sintético citado: `cyttic/heb-pinkasglyph-llmgen-50k` (referencia en la model card, sin URL directa)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) (referencia en la model card, sin URL directa)
