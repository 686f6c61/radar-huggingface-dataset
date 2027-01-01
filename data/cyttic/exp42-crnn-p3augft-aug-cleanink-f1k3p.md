# cyttic/exp42-crnn-p3augft-aug-cleanink-f1k3p

## Resumen

`exp42-crnn-p3augft-aug-cleanink-f1k3p` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado por el usuario `cyttic` para la lectura de líneas de texto manuscrito histórico en hebreo del dataset Pinkas. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k`, con semilla 42 y 83 líneas reales de Pinkas procedentes de 3 páginas de adaptación. El modelo tiene 5.329.926 parámetros y se distribuye exclusivamente en formato safetensors bajo licencia MIT.

El modelo resuelve el problema concreto de la transcripción automática de líneas manuscritas en textos hebraicos históricos, un dominio de alta dificultad por la variabilidad caligráfica y la degradación del soporte. Es relevante para proyectos de humanidades digitales y preservación documental que necesiten pipelines OCR sobre el corpus Pinkas. Su rendimiento en el conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación voraz) es de CER 0,1493 y WER 0,4893, lo que permite evaluar su viabilidad en producción documental con supervisión humana.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (entrenado sobre texto manuscrito hebreo del dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN clásica para OCR de líneas: extracción de características convolucionales, modelado secuencial recurrente y decodificación CTC para mapear la secuencia de características a caracteres sin necesidad de alineamiento explícito. El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k` y realiza un ajuste fino con semilla 42 sobre 83 líneas reales de Pinkas extraídas de 3 páginas de adaptación.

Se aplicó aumento de datos en tiempo de entrenamiento mediante el módulo `exp42_pinkas/pinkas_augment.py`, con plegado de rotación A1 (fold 1). Las páginas excluidas del entrenamiento (held-out) fueron `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. El conjunto de desarrollo empleado para las métricas consta de 3 páginas y 108 líneas con contraste estirado y decodificación voraz. No se dispone de información sobre el número total de tokens de entrenamiento, la composición completa del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito hebreo a nivel de línea (OCR de línea).
- Transcripción de documentos históricos del corpus Pinkas.
- Decodificación CTC con alineamiento implícito entre imagen y secuencia de caracteres.
- Robustez frente a variaciones de rotación y contraste gracias al aumento de datos y al preprocesado de contraste estirado.
- Capacidad de ajuste fino adicional sobre nuevas páginas o estilos caligráficos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling ni agentes.
- No se ha documentado soporte multilingüe distinto del hebreo manuscrito del dominio de entrenamiento.

## Casos de uso

- Digitalización de registros históricos Pinkas: el modelo transcribe líneas manuscritas hebreas de libros de actas comunitarios, permitiendo indexar y buscar contenido en archivos históricos con revisión humana posterior dada la tasa de error actual.
- Pipelines de humanidades digitales: integración del modelo en flujos de procesamiento por lotes que segmentan páginas en líneas y aplican OCR CRNN, con CER de referencia de 0,1493 en desarrollo para calibrar umbrales de confianza.
- Ayuda a la transcripción archivística: presentación de hipótesis OCR al paleógrafo para reducir el tiempo de transcripción manual de documentos hebreos manuscritos.
- Investigación sobre reconocimiento de escritura histórica: uso del checkpoint como punto de partida para experimentos de aumento de datos y ajuste fino con nuevas páginas anotadas.
- Extracción de entidades en corpus hebraicos históricos: alimentar etapas posteriores de NER sobre las transcripciones generadas, asumiendo un WER de 0,4893 que exige corrección posterior.
- Evaluación comparativa de arquitecturas CRNN: referencia reproducible (semilla 42, páginas held-out documentadas) para comparar variantes de aumento de datos y preprocesado en OCR manuscrito.
- Prototipado de lectura automática de documentos con contraste pobre: el entrenamiento con contraste estirado y aumento de rotación lo hace adecuado para escaneos degradados que requieran normalización previa.

## Benchmarks y rendimiento

| Conjunto | Métrica | Valor |
|---|---|---|
| Desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,1493 |
| Desarrollo (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,4893 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros el modelo es muy ligero y cabe con holgura en cualquier GPU consumer, incluso en CPU para inferencia por lotes pequeños.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU consumer (por ejemplo RTX 3060 o superior) es sobrada, y también es viable en CPU.
- Cabe en GPU consumer: sí, con gran margen dado el tamaño de 5,33 M de parámetros.
- Opciones de despliegue: no se documentan; al distribuirse en safetensors, requiere cargar los pesos con PyTorch u otro framework compatible. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI, que no están orientados a modelos CRNN de OCR.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-cleanink-f1k3p | 5.329.926 | No disponible | CER 0,1493 / WER 0,4893 en dev | MIT | Hugging Face (cyttic) |
| Modelos CRNN OCR genéricos (por ejemplo, CRNN con CTC para texto impreso) | No disponible | No disponible | No disponible | Variable | Repositorios públicos |
| Alternativas de OCR manuscrito basadas en transformer (por ejemplo, TrOCR) | No disponible | No disponible | No disponible | Variable | Hugging Face / repositorios |

No se dispone de datos comparativos verificados en la información proporcionada para establecer una comparativa numérica con alternativas concretas.

## Limitaciones y advertencias

- El modelo está especializado en líneas manuscritas hebreas del corpus Pinkas; su uso fuera de ese dominio no está validado.
- El WER de 0,4893 en desarrollo indica que aproximadamente la mitad de las palabras contienen errores, por lo que no es apto para transcripción sin revisión humana.
- Las métricas proceden de solo 3 páginas y 108 líneas de desarrollo, por lo que la varianza estadística es alta.
- No se han documentado sesgos específicos, pero al entrenarse con un corpus histórico concreto puede degradarse ante caligrafías, épocas o soportes distintos.
- Riesgo de alucinación en el sentido de sustituciones, omisiones e inserciones de caracteres propio de los modelos CTC; no genera texto libre, pero puede producir transcripciones incorrectas con aparente fluidez.
- Limitaciones de idioma: no hay evidencia de soporte para otros idiomas o alfabetos distintos del hebreo manuscrito.
- Licencia MIT: permite uso comercial y modificación con atribución, pero el dataset Pinkas subyacente se distribuye bajo CC-BY-4.0, por lo que conviene revisar obligaciones de atribución si se redistribuyen datos derivados.
- El repositorio figura con 0 descargas y 0 likes y tamaño de repo 0,0 GB en los metadatos, lo que sugiere que el artefacto podría no estar completamente publicado o verificado.
- No se documentan requisitos de preprocesado más allá del contraste estirado y la segmentación en líneas; desviarse de ese pipeline puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-cleanink-f1k3p
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-cleanink-f1k3p-llmgen-50k
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0). No se proporciona URL directa en la información disponible.
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.
