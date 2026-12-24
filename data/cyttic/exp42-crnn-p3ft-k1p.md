# cyttic/exp42-crnn-p3ft-k1p

## Resumen
`exp42-crnn-p3ft-k1p` es un modelo de reconocimiento óptico de caracteres manuscritos (HOCR/HTR) basado en una red convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el autor `cyttic` dentro de su serie de experimentos "Pinkas pilot" (exp42). El modelo se obtiene por ajuste fino (*fine-tuning*) del checkpoint `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` sobre 12 líneas reales del dataset Pinkas, un corpus de manuscritos históricos en hebreo, con semilla 42.

Su relevancia es fundamentalmente experimental y de nicho: se trata de un modelo pequeño (5.329.926 parámetros) especializado en la transcripción de líneas manuscritas del conjunto Pinkas, con resultados modestos en desarrollo (CER 0,6020 y WER 0,9849 sobre 108 líneas de 3 páginas) y sin pipeline declarado en Hugging Face. No está pensado para uso general, sino como pieza de una línea de investigación reproducible sobre reconocimiento de escritura histórica.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, pesa aproximadamente 0 GB (solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento) y se publica bajo licencia Creative Commons BY-NC-SA 4.0, lo que restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (reconocimiento de lineas de imagen, no modelo de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el dataset Pinkas contiene manuscritos en hebreo, pero la model card no declara idiomas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura CRNN clásica para reconocimiento de texto en imagen: capas convolucionales que extraen características visuales de la línea manuscrita, seguidas de capas recurrentes que modelan la secuencia y una cabeza de salida entrenada con CTC (*Connectionist Temporal Classification*) para alinear las predicciones con la transcripción sin segmentación explícita de caracteres. La decodificación empleada en la evaluación es *greedy* (voraz).

El entrenamiento consiste en un ajuste fino desde `cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k` con 12 líneas reales del dataset Pinkas, sobre 1 página de adaptación, con semilla 42. El autor incluye el registro de entrenamiento y las predicciones de desarrollo en el repositorio para facilitar la reproducibilidad. No se documentan detalles sobre el número total de tokens, la composición del dataset de preentrenamiento ni si se aplicaron técnicas de refinamiento como RLHF o DPO, que en cualquier caso no son habituales en modelos HTR de este tipo.

## Capacidades
- Reconocimiento de texto manuscrito en líneas de imagen (HTR/HOCR) mediante transcripción secuencial.
- Decodificación CTC voraz sobre las salidas del modelo.
- Procesamiento de páginas manuscritas con contraste estirado (*contrast-stretched*), según la configuración de evaluación descrita.
- Capacidad multilingüe no documentada; el corpus de referencia es Pinkas (manuscritos históricos en hebreo).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión general ni capacidades de audio.
- No es un modelo de lenguaje: no genera texto libre ni responde instrucciones.

## Casos de uso
- Transcripción de líneas manuscritas históricas: el modelo puede procesar imágenes de líneas del corpus Pinkas y producir transcripciones secuenciales mediante CTC, lo que permite digitalizar documentos de archivo con intervención humana posterior para corregir errores.
- Investigación reproducible en HTR: al incluir `results.json`, `dev_predictions.tsv` y el registro de entrenamiento, sirve como punto de partida para replicar y comparar experimentos de ajuste fino con 12 líneas reales.
- Punto de partida para ajuste fino con datos propios: su tamaño reducido (5,3 M de parámetros) permite reentrenarlo en recursos modestos y adaptarlo a nuevas colecciones de manuscritos.
- Evaluación comparativa de estrategias de adaptación de dominio: útil para medir el efecto de un ajuste fino pequeño sobre un modelo previamente entrenado (`exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k`).
- Integración en pipelines de visión por computador para OCR histórico: puede actuar como lector CTC de línea dentro de un sistema mayor que detecte líneas y las pase al CRNN.
- Docencia y formación: por su tamaño y simplicidad arquitectónica, es adecuado para ilustrar el funcionamiento de CRNN + CTC en tareas de secuencia visual.
- Análisis de errores en manuscritos: las predicciones de desarrollo incluidas permiten estudiar confusiones de caracteres y ajustar estrategias de preprocesamiento (por ejemplo, el contraste estirado).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card informa de métricas de desarrollo propias del autor sobre 3 páginas y 108 líneas (contraste estirado, decodificación voraz):

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,6020 | Dev (3 paginas, 108 lineas) |
| WER | 0,9849 | Dev (3 paginas, 108 lineas) |

No hay comparación con modelos similares en la información proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; con 5,3 millones de parámetros el modelo es muy pequeño y previsiblemente cabe en cualquier GPU, pero no se documenta el consumo.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluso integrada) sería suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, por tamaño de parámetros (5,3 M); no se especifican modelos concretos.
- Opciones de despliegue: no disponible. El repositorio solo contiene `model.safetensors`, sin documentación de servicios como vLLM, llama.cpp, Ollama o TGI (no son aplicables a un CRNN CTC).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni resultados de benchmarks frente a alternativas.

## Limitaciones y advertencias
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial y exige atribución y compartir bajo la misma licencia las obras derivadas.
- Rendimiento limitado: CER de 0,6020 y WER de 0,9849 en desarrollo indican una precisión baja, insuficiente para producción sin corrección manual.
- Evaluación muy reducida: solo 3 páginas y 108 líneas de desarrollo, insuficiente para estimar el comportamiento general.
- Riesgo de sobreajuste: el ajuste fino usa 12 líneas reales sobre 1 página de adaptación, lo que puede provocar sesgos hacia las condiciones de ese material.
- Idiomas no declarados: aunque el corpus Pinkas es en hebreo, la model card no especifica los idiomas soportados ni la cobertura del vocabulario.
- Sensibilidad al preprocesamiento: la evaluación emplea contraste estirado; no se documenta el comportamiento con otras condiciones de imagen.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero el decodificador CTC puede producir caracteres espurios en zonas de imagen ambiguas.
- Sin pipeline declarado en el Hub y sin documentación de uso en producción.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3ft-k1p
- Modelo base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p3pre-pinkasglyph-k1p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); no se proporciona URL directa en la información disponible.
