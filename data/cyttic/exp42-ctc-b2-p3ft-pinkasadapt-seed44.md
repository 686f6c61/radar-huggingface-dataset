# cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed44

## Resumen

`cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed44` es un modelo de reconocimiento de texto manuscrito (lectura CTC) publicado por el autor `cyttic` en Hugging Face, orientado al corpus histórico **Pinkas**. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44` con semilla 44, entrenado sobre 564 líneas reales del Pinkas procedentes de 18 páginas de adaptación.

El modelo pertenece a la familia de lectores CTC basados en Vision Transformer (ViT) para transcripción de líneas manuscritas, y su propósito es la lectura automática (OCR/HTR) de documentos manuscritos del corpus Pinkas. Con 87,3 millones de parámetros y un repositorio de 0,3 GB, es un modelo ligero pensable para despliegue en GPU de consumo.

Su relevancia radica en que aporta métricas explícitas de evaluación en páginas de desarrollo (CER 0,2372 y WER 0,6815 en decodificación greedy sobre 3 páginas y 108 líneas con contraste estirado), lo que permite evaluar de forma directa su viabilidad para proyectos de transcripción histórica. La licencia CC-BY-NC-SA-4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para lectura de líneas manuscritas |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de lectura de líneas, no de contexto textual) |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan variantes GGUF/quantizadas) |
| Idiomas soportados | no disponible (corpus manuscrito histórico Pinkas) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de lector CTC basado en ViT, es decir, un codificador de visión que procesa imágenes de líneas de texto manuscrito y una cabeza de clasificación con pérdida Connectionist Temporal Classification (CTC) para secuencias de caracteres, sin necesidad de segmentación previa a nivel de carácter. No es un modelo autorregresivo de lenguaje, sino un reconocedor de secuencia imagen-a-texto.

El entrenamiento parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44` (ejecución previa de la serie exp42, generada con 50k de datos sintéticos tipo LLM de glifos Pinkas). Sobre esa base se realiza un ajuste fino con 564 líneas reales del Pinkas provenientes de 18 páginas de adaptación, con semilla 44, en la ejecución `b2_k18_s44`. Los datos proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, CC-BY-4.0). No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto manuscrito (HTR/OCR) a nivel de línea mediante decodificación CTC.
- Transcripción sobre imágenes de líneas con contraste estirado (evaluado en esa condición en el conjunto de desarrollo).
- Operación con decodificación greedy documentada (CER 0,2372; WER 0,6815 en dev).
- Lectura de documentos históricos del corpus Pinkas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general, audio ni modo "thinking".
- Capacidades multilingües: no disponible (orientado a un corpus manuscrito concreto).

## Casos de uso

- Digitalización de archivos históricos: transcripción automática de líneas manuscritas del corpus Pinkas para proyectos de preservación documental, aprovechando su ajuste específico a ese tipo de escritura.
- Investigación en HTR: punto de partida reproducible (semilla 44, 18 páginas de adaptación) para experimentos de adaptación de dominio con pocos datos reales.
- Construcción de corpus anotados: generación de transcripciones preliminares que luego se corrigen manualmente, reduciendo el coste de etiquetado en proyectos de humanidades digitales.
- Línea base en benchmarks académicos: comparación frente a otros lectores CTC al reportar CER/WER en el mismo conjunto de desarrollo.
- Pipeline de preprocesado documental: integración como etapa de OCR en flujos que segmentan páginas en líneas y aplican contraste estirado antes de la inferencia.
- Prototipado en GPU de consumo: al tener 87,3 M de parámetros y 0,3 GB de pesos, permite experimentar localmente sin infraestructura de gran escala.

## Benchmarks y rendimiento

| Conjunto | Metricas | Condiciones |
|---|---|---|
| Dev Pinkas (3 paginas, 108 lineas) | CER 0,2372 / WER 0,6815 | Contraste estirado, decodificacion greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de propósito general sino un lector CTC específico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (87,3 M de parámetros) y menos de 0,2 GB en fp16; cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; no requiere A100 ni H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4090 o incluso GPUs integradas con suficiente memoria; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: carga directa con `safetensors` y PyTorch/Transformers (según arquitectura ViT-CTC); no se documentan conversiones a GGUF, Ollama ni despliegue con vLLM/TGI.
- Latencia y throughput: no disponible (no se publican mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed44 | 87,3 M | HTR linea (CTC ViT) | no disponible | CC-BY-NC-SA-4.0 | Hugging Face |
| cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44 | no disponible | HTR linea (CTC ViT, base) | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otros lectores CTC ViT para HTR historico | no disponible | HTR linea | no disponible | variable | no disponible |

No se dispone de datos comparativos de rendimiento frente a terceros en la información proporcionada; el único punto de comparación directo es el checkpoint base del que deriva este ajuste.

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligación de compartir bajo la misma licencia las obras derivadas.
- El conjunto de evaluación es muy pequeño (3 páginas, 108 líneas), por lo que las métricas tienen alta varianza y no garantizan generalización.
- Rendimiento dependiente del preprocesado: las métricas se obtuvieron con contraste estirado; otros dominios de imagen pueden degradar el CER/WER.
- WER elevado (0,6815) en dev: la salida requiere corrección humana en la mayoría de casos.
- Riesgo de errores de transcripción en glifos poco representados, dado que solo se usaron 18 páginas de adaptación.
- Modelo de dominio específico (Pinkas): no es un OCR general y no debe esperarse buen rendimiento fuera de ese corpus.
- No se documentan idiomas soportados ni sesgos conocidos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed44
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
