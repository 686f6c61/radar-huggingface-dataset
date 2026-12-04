# cyttic/exp42-ctc-b2-p3ft-k6p-seed44

## Resumen

exp42-ctc-b2-p3ft-k6p-seed44 es un modelo de reconocimiento óptico de caracteres (OCR) especializado en escritura manuscrita hebrea histórica, concretamente en el corpus Pinkas (registros comunitarios judíos de la Edad Moderna). Lo desarrolla el usuario cyttic como parte de una serie de experimentos denominada exp42, y se trata de un ajuste fino (finetune) del checkpoint previo `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`, entrenado con 136 líneas reales procedentes de 6 páginas del dataset Pinkas.

El modelo emplea una arquitectura de tipo Vision Transformer (ViT) con cabecera CTC (Connectionist Temporal Classification) para la lectura de líneas de texto manuscrito, una elección habitual en OCR de manuscritos históricos donde la segmentación a nivel de carácter no está disponible. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a investigación más que a despliegue comercial a gran escala.

Su relevancia es acotada pero específica: demuestra la viabilidad de ajustar modelos CTC de lectura de glifos sobre muy pocas líneas anotadas (136) de un dominio histórico concreto, con métricas de error reportadas (CER 0,3253 y WER 0,8436 en validación). No es un modelo de propósito general ni un LLM conversacional; es una herramienta de transcripción especializada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de líneas de texto |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (dominio: hebreo manuscrito histórico, corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lector CTC sobre un backbone ViT: la imagen de la línea de texto se procesa con un transformer de visión y la salida se decodifica mediante CTC, lo que permite alinear secuencias de caracteres sin segmentación explícita. El nombre del checkpoint (`ctc-b2-p3ft-k6p-seed44`) indica un ajuste fino de la etapa `p3` del pipeline exp42, con semilla 44 y una configuración de glifos `k6p`.

El entrenamiento se realizó sobre 136 líneas reales del corpus Pinkas distribuidas en 6 páginas con adaptación, partiendo del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k`. Los datos provienen del Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El autor reporta evaluación en 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy) con CER 0,3253 y WER 0,8436. No se especifican el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo histórico del corpus Pinkas.
- Transcripción a nivel de línea mediante decodificación CTC (greedy reportada).
- Adaptación a dominios con pocas muestras: ajuste fino sobre 136 líneas reales.
- Procesamiento de imágenes de páginas con contraste estirado (preprocesado reportado).
- No dispone de tool calling, function calling ni capacidades de agente.
- No es un modelo generativo de texto ni multimodal de propósito general.
- Capacidades multilingües: no disponibles; el dominio es específicamente hebreo manuscrito histórico.

## Casos de uso

- Digitalización de archivos comunitarios judíos: transcripción asistida de registros Pinkas para proyectos de humanidades digitales, aprovechando el ajuste específico al dominio y la licencia MIT.
- Investigación en OCR de manuscritos históricos: servir como punto de partida o baseline para experimentos de ajuste fino con pocos datos en escrituras cursivas.
- Pipeline de anotación asistida: generar transcripciones preliminares que revisores humanos corrigen, reduciendo el coste de transcripción manual de líneas.
- Evaluación comparativa de arquitecturas CTC-ViT: usar el checkpoint y sus métricas reportadas (CER/WER) como referencia reproducible con semilla fija (seed 44).
- Prototipado de lectores de glifos: reutilizar el backbone para adaptarlo a otros corpus manuscritos mediante finetune con pocas líneas anotadas.
- Docencia y formación: ejemplo práctico de ajuste fino de un modelo CTC sobre un dataset histórico con licencia abierta (CC-BY-4.0).

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,3253 | 3 páginas de desarrollo (108 líneas, contraste estirado, greedy) |
| WER | 0,8436 | 3 páginas de desarrollo (108 líneas, contraste estirado, greedy) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de OCR.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 87,3 M de parámetros; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3060, RTX 4090); también CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: PyTorch nativo con safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo CTC de visión).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-b2-p3ft-k6p-seed44 | 87,3 M | no disponible | OCR CTC hebreo histórico | MIT | Hugging Face |
| Checkpoint base `exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k` | no disponible | no disponible | OCR CTC hebreo histórico | no disponible | Hugging Face |
| TrOCR (Microsoft) | ~334 M (base) | no aplica | OCR de texto impreso/manuscrito | MIT | Hugging Face |
| Modelos OCR genéricos (Tesseract, EasyOCR) | no disponible | no aplica | OCR multilingüe | Apache 2.0 / MIT | Repositorios públicos |

La comparación con TrOCR y OCR genéricos es orientativa por categoría de tarea; no se dispone de métricas cruzadas en la información proporcionada.

## Limitaciones y advertencias

- Métricas de error elevadas: CER 0,3253 y WER 0,8436 indican que aproximadamente un tercio de los caracteres y la mayoría de las palabras se transcriben incorrectamente en validación.
- Entrenamiento con muy pocos datos (136 líneas), lo que limita la generalización fuera del corpus Pinkas y del preprocesado empleado (contraste estirado).
- Sesgos potenciales derivados de un único corpus histórico y de un número reducido de páginas; no se documentan análisis de sesgo.
- Riesgo de alucinación de caracteres o secuencias plausibles pero incorrectas, inherente a la decodificación CTC con modelos poco entrenados.
- Licencia MIT para el modelo, pero los datos de entrenamiento (Pinkas Dataset) están bajo CC-BY-4.0, lo que exige atribución en usos derivados.
- No apto para producción sin revisión humana: la tasa de error reportada hace imprescindible la corrección manual.
- Sin información sobre cuantización, idiomas soportados ni contexto; no debe asumirse compatibilidad con pipelines de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-k6p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-k6p-llmgen-50k
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/records/ (referencia del autor; URL exacta no disponible en la información proporcionada)
