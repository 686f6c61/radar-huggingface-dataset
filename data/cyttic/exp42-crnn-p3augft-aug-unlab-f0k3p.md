# cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p

## Resumen

`cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR, *handwritten text recognition*) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` como parte de su proyecto experimental exp42 ("Pinkas pilot"). El modelo se ha obtenido mediante *fine-tuning* del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k` con semilla 42 sobre 108 líneas reales del dataset Pinkas extraídas de tres páginas de adaptación.

Con apenas 5,3 millones de parámetros, el modelo está pensado para transcribir líneas de manuscritos históricos en escritura hebrea de los documentos Pinkas (protocolos comunitarios judíos). Su relevancia radica en que muestra un flujo de trabajo reproducible de ajuste fino con aumento de datos (*augmentation*) activado en tiempo de entrenamiento y evaluación estricta sobre páginas mantenidas fuera (*held-out*), ofreciendo métricas transparentes (CER 0,1312 y WER 0,4403 en el conjunto de validación).

La ficha se basa únicamente en los metadatos y la model card publicados en Hugging Face; la información técnica sobre arquitectura interna, datos de entrenamiento o benchmarks comparativos más allá de las métricas declaradas no está disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento de lineas, no de lenguaje) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible (entrenado sobre manuscritos del dataset Pinkas, escritura hebrea historica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de tipo CRNN, el esquema clasico para reconocimiento de texto en imagen: una pila de capas convolucionales extrae caracteristicas visuales, una etapa recurrente modela la secuencia de caracteristicas y una cabeza con decodificacion CTC produce la transcripcion final. Se trata de un *fine-tuning* del checkpoint previo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k`, ejecutado en la ejecucion `letters_f0_ft_s42` con semilla 42 sobre 108 lineas reales del dataset Pinkas correspondientes a tres paginas de adaptacion.

El entrenamiento emplea aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`, con la configuracion "A1 rotation fold 0". Se reservaron como paginas de validacion `Page 127_1`, `Page 122_2`, `Page 113_2`, `Page 121_1`, `Page 114_2` y `Page 116_1` del corpus Pinkas. Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0), y el repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento para auditoria.

## Capacidades

- Transcripcion automatica de lineas manuscritas del dataset Pinkas (escritura hebrea historica) mediante decodificacion CTC.
- Decodificacion greedy declarada en la evaluacion del conjunto de validacion.
- Aumento de datos integrado en el flujo de entrenamiento (rotacion, segun la configuracion "A1 rotation fold 0").
- Salida de predicciones por linea en formato TSV para analisis de errores.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo think, vision general, audio): no disponibles.

## Casos de uso

- Digitalizacion de archivos comunitarios judios historicos: transcripcion linea a linea de manuscritos Pinkas para facilitar su indexacion y busqueda, aprovechando el fine-tuning especifico sobre este corpus.
- Reconstruccion de documentos danados o con baja calidad de escaneo: el aumento por rotacion del flujo de entrenamiento ayuda a tolerar variabilidad en el angulo de digitalizacion.
- Investigacion en HTR hebreo historico: como punto de partida reproducible para comparar estrategias de fine-tuning y aumento de datos sobre el dataset Pinkas.
- Evaluacion de pipelines OCR/HTR: el repositorio incluye `dev_predictions.tsv` y `results.json`, que permiten auditar el comportamiento del modelo frente a referencias mediante CER y WER.
- Docencia y formacion en procesamiento de manuscritos: modelo ligero (5,3 M parametros) que puede ejecutarse en entornos modestos para ilustrar arquitecturas CRNN con CTC.
- Generacion de transcripciones preliminares para transcripcion asistida: usar la salida del modelo como borrador que un paleografo revisa manualmente, reduciendo el esfuerzo frente a la transcripcion manual completa.

## Benchmarks y rendimiento

Metricas declaradas por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, contraste extendido, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (character error rate) | 0,1312 |
| WER (word error rate) | 0,4403 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros no son aplicables a este tipo de modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 5,33 millones de parametros en safetensors (aproximadamente 21 MB en fp32) el modelo es extremadamente ligero y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: no disponible; por tamano, cualquier RTX 30/40/50 o inferiores son suficientes, y probablemente tambien CPU.
- Cabe en GPU consumer: si, previsiblemente en modelos basicos o integradas, aunque no se ha documentado explicitamente.
- Opciones de despliegue: no disponibles; no se especifica integracion con vLLM, llama.cpp, Ollama o TGI (no es un LLM).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p` | 5,33 M | N/A (HTR) | MIT | Checkpoint de este analisis |
| `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k` | No disponible | N/A (HTR) | No disponible en esta ficha | Modelo base del fine-tuning |
| Otros modelos CRNN HTR publicos | No disponible | N/A (HTR) | No disponible | No se dispone de datos comparativos en la informacion proporcionada |

Para modelos comparables de la categoria HTR no hay datos disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Dataset muy restringido: solo 108 lineas reales en el fine-tuning y 3 paginas en el conjunto de desarrollo; la generalizacion a otros documentos o escrituras no esta demostrada.
- Dominio especifico: orientado al dataset Pinkas y a escritura hebrea historica en formato de linea; no se documentan capacidades para otros idiomas o layouts.
- Riesgo de sobreajuste al estilo caligrafico de las paginas de adaptacion; el WER de 0,4403 indica que la transcripcion a nivel de palabra todavia contiene errores frecuentes.
- Dependencia del preprocesado: la evaluacion se hace con contraste extendido y decodificacion greedy; el rendimiento fuera de ese flujo no esta documentado.
- Licencia MIT en el repositorio, pero los datos Pinkas empleados estan bajo CC-BY-4.0: el uso comercial debe verificar el cumplimiento de las condiciones de atribucion del dataset original.
- Sin informacion publicada sobre sesgos, sobre idiomas adicionales o sobre cuantizaciones; no asumir capacidades generativas.
- Modelo sin descargas ni likes publicos en el momento de la consulta (0 descargas, 0 likes): sin validacion externa por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-unlab-f0k3p
- Modelo base referenciado en la model card: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
