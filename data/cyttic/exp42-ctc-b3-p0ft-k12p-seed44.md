# cyttic/exp42-ctc-b3-p0ft-k12p-seed44

## Resumen

exp42-ctc-b3-p0ft-k12p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) basado en un codificador Vision Transformer (ViT) y una cabeza CTC (Connectionist Temporal Classification), desarrollado por el usuario cyttic. Forma parte de una serie de experimentos (exp42, ejecución `b3_k12_s44`) orientados al reconocimiento de texto en manuscritos históricos, en este caso sobre el corpus Pinkas (registros comunitarios judíos históricos). El modelo se ha afinado a partir de `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k` con la semilla 44.

El modelo resuelve el problema de transcribir líneas de texto manuscrito a secuencia de caracteres, una tarea clásica en digitalización de patrimonio documental. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para investigación más que para producción a gran escala. Su relevancia radica en su carácter experimental y en su contribución al ecosistema de modelos abiertos para HTR (Handwritten Text Recognition) sobre dominios históricos poco representados.

La información pública disponible es muy limitada: la model card es breve y no detalla arquitectura interna, idiomas ni datos de entrenamiento más allá del corpus citado. Los resultados reportados en el conjunto de desarrollo son modestos (CER 0,3630, WER 0,8656), lo que sugiere un modelo en fase piloto con margen de mejora.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card indica que se trata de un "vit CTC reader", es decir, un codificador basado en Vision Transformer que procesa la imagen de la línea de texto y una cabeza de decodificación CTC que produce la secuencia de caracteres sin necesidad de alineación explícita. El modelo se ha afinado desde el checkpoint `cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k`, lo que implica un entrenamiento en dos fases: una primera fase previa (exp39) sobre datos posiblemente sintéticos o mixtos, y un ajuste fino sobre 326 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si se emplearon técnicas de RLHF o DPO (poco habituales en tareas de OCR). Tampoco se detalla la innovación técnica concreta más allá del uso de decodificación greedy en la evaluación. El corpus Pinkas proviene del dataset publicado por Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

## Capacidades

- Reconocimiento de texto manuscrito (HTR) a nivel de línea sobre imágenes de documentos históricos.
- Decodificación CTC greedy para generar la secuencia de caracteres transcrita.
- Afinado específico sobre el dominio Pinkas (registros comunitarios históricos en escritura hebrea, presumiblemente).
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- No se documentan modos especiales (thinking, visión general, audio).

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas manuscritas de registros tipo Pinkas para indexación y búsqueda posterior, aprovechando su ajuste específico al dominio.
- Investigación en HTR: sirve como punto de partida para experimentos de comparación de arquitecturas ViT+CTC sobre corpus históricos.
- Generación de transcripciones asistidas: puede producir borradores de transcripción que un humanista revise y corrija, reduciendo el esfuerzo manual en documentos de difícil lectura.
- Reproducción de experimentos: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite replicar y auditar el pipeline de evaluación.
- Prototipado de pipelines OCR para patrimonio documental: su tamaño compacto (0,3 GB) facilita el despliegue en entornos con recursos limitados para pruebas de concepto.
- Fine-tuning sobre nuevos corpus: al estar bajo licencia MIT y en safetensors, puede reutilizarse como base para adaptar el reconocimiento a otras colecciones manuscritas.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, con contraste estirado y decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,3630 |
| WER (Word Error Rate) | 0,8656 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 87,3 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,35 GB de pesos, más el espacio para activaciones y el codificador de imagen; en la práctica, menos de 2 GB de VRAM en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para volúmenes pequeños.
- Cabe holgadamente en GPU consumer, incluidas las de gama baja con 4-6 GB de VRAM.
- Opciones de despliegue: no se documentan integraciones específicas con vLLM, llama.cpp u Ollama (no aplicables a un modelo ViT+CTC); el despliegue habitual sería mediante PyTorch/Transformers o un script propio de inferencia.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos directamente comparables en la documentación proporcionada. Se puede señalar que existen otros modelos HTR abiertos (por ejemplo, basados en TrOCR o en arquitecturas seq2seq para manuscritos históricos), pero no se aportan datos de comparación verificables en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-ctc-b3-p0ft-k12p-seed44 | 87,3 M | no disponible | MIT | Hugging Face |
| Alternativas HTR abiertas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El CER de 0,3630 y el WER de 0,8656 en desarrollo indican una tasa de error elevada; no es adecuado para transcripción automática sin revisión humana.
- El ajuste fino se ha realizado sobre solo 326 líneas reales, lo que limita la generalización a otros dominios o estilos de escritura.
- No se documentan los idiomas soportados ni la cobertura de vocabulario; probablemente esté especializado en el dominio Pinkas.
- Riesgo de alucinación y de errores sistemáticos en caracteres ambiguos o de bajo contraste.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus histórico concreto puede heredar sesgos de ese material.
- Licencia MIT permite uso comercial, pero la ausencia de documentación sobre el dataset de entrenamiento (más allá de la referencia al corpus Pinkas CC-BY-4.0) obliga a verificar la procedencia de los datos antes de un uso en producción.
- Es un modelo piloto y experimental; no se recomienda su uso en producción sin una evaluación adicional sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b3-p0ft-k12p-seed44
- Modelo base: https://huggingface.co/cyttic/exp39-ctc-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): referencia citada en la model card; no se proporciona URL directa en la información disponible.
