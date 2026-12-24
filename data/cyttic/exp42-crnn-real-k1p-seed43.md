# cyttic/exp42-crnn-real-k1p-seed43

## Resumen

`cyttic/exp42-crnn-real-k1p-seed43` es un modelo de reconocimiento óptico de caracteres manuscritos (HTR) basado en una red neuronal convolucional recurrente (CRNN) con cabeza CTC, entrenado en el marco del piloto "Pinkas" (exp42) del autor `cyttic`. El objetivo es la transcripción automática de líneas manuscritas procedentes del dataset Pinkas (documentos históricos hebreos de registros comunitarios), un dominio de especial dificultad por la caligrafía cursiva y la variabilidad de los escribas.

El modelo se ha afinado desde cero sobre un subconjunto reducido de 12 líneas reales (una página del conjunto "adapt" de Pinkas), lo que lo convierte en una prueba de concepto reproducible más que en un sistema listo para producción. Su relevancia radica en documentar un caso de ajuste con muy pocos datos en un dominio de patrimonio documental, con métricas de error abiertas: CER de 0,7448 y WER de 1,0352 sobre el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación voraz).

Cuenta con 5.329.926 parámetros en formato `safetensors`, licencia CC-BY-NC-SA-4.0 (uso no comercial y obligación de compartir igual) y sin información publicada sobre idiomas soportados ni pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza de decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen por línea, no ventana de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el dataset Pinkas es manuscrito hebreo) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una CRNN con decodificación CTC, un diseño estándar en reconocimiento de texto manuscrito a nivel de línea: una pila de capas convolucionales extrae características visuales de la imagen de la línea y una red recurrente modela la secuencia para que la cabeza CTC alinee tokens sin necesidad de segmentación a nivel de carácter. La corrida se identifica como `crnn_real_k1_s43`, con semilla 43, "finetune from scratch" y `k1p`, lo que indica un ajuste sobre una página (o un conjunto adapt de una página) de Pinkas.

El entrenamiento utiliza 12 líneas reales del conjunto de adaptación de una única página. El conjunto de desarrollo contempla 3 páginas y 108 líneas, preprocesadas con estiramiento de contraste y evaluadas mediante decodificación voraz (greedy). No se documentan en la información disponible ni el número total de tokens/pasos de entrenamiento, ni la composición completa del dataset, ni si se emplearon técnicas de refuerzo (RLHF/DPO), algo poco habitual en HTR. Tampoco se describen innovaciones técnicas adicionales más allá del propio esquema CRNN+CTC.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (OCR/HTR offline) sobre imágenes de líneas extraídas de documentos históricos tipo Pinkas.
- Decodificación secuencial mediante CTC con salida de transcripción de caracteres.
- Ajuste eficiente con muy pocos datos (12 líneas) para dominios especializados.
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de soporte de agentes ni razonamiento multi-paso.
- No hay información sobre capacidades multilingües; el dominio de entrenamiento es manuscrito hebreo de Pinkas.
- No se documentan capacidades de visión general, audio ni modo "thinking".

## Casos de uso

- Digitalización de registros comunitarios históricos: transcripción línea a línea de páginas de Pinkas para construir índices de búsqueda de actas de nacimiento, matrimonio y defunción en archivos locales.
- Investigación en paleografía asistida: uso como punto de partida reproducible (semilla 43, 12 líneas de adaptación) para estudiar el efecto del número de muestras en el ajuste de CRNN sobre caligrafía cursiva.
- Línea base de experimentación: referencia de CER/WER (CER 0,7448, WER 1,0352) para comparar variantes de preprocesado (p. ej., estiramiento de contraste) o arquitecturas CRNN en el dataset Pinkas.
- Etiquetado asistido con revisión humana: transcripciones candidatas que un transcriptor experto corrige, únicamente como apoyo exploratorio dado el elevado error actual.
- Prototipos de acceso a patrimonio documental en bibliotecas y archivos: integración en visores de páginas que ofrecen una transcripción aproximada de cada línea.
- Docencia sobre HTR y CTC: ejemplo real de entrenamiento reducido con métricas abiertas y artefactos de evaluación incluidos (`dev_predictions.tsv`, `results.json`, log de entrenamiento).
- Evaluación de robustez con enlaces entre métricas: el repositorio incluye predicciones de desarrollo para reproducir exactamente el cálculo de CER/WER.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev (3 paginas, 108 lineas, contrase-estirado, greedy) | CER | 0,7448 |
| Dev (3 paginas, 108 lineas, contrase-estirado, greedy) | WER | 1,0352 |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible, y no procede compararlos en una tarea de HTR. El WER superior a 1,0 indica que la tasa de errores por palabra supera el número de palabras, coherente con un ajuste de solo 12 líneas: el modelo no es utilizable directamente como transductor fiable.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; con 5,33 millones de parámetros y pesos safetensors, la inferencia cabe holgadamente en cualquier GPU de consumo (por debajo de 1 GB de pesos en fp32) y también en CPU.
- GPU recomendadas: cualquiera de gama consumer; no se justifica el uso de A100/H100 salvo por paralelización de lotes a gran escala.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna y, con toda probabilidad, en CPU para transcripción por líneas.
- Opciones de despliegue: el repo no publica pesos GGUF ni script de inferencia; sería necesario cargar `safetensors` con PyTorch y el código del pipeline CRNN del autor. No se documentan integraciones con vLLM, TGI, llama.cpp u Ollama (no aplicables a CRNN de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento HTR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp42-crnn-real-k1p-seed43` | 5,33 M | Imagen de línea | CER 0,7448 / WER 1,0352 (dev Pinkas) | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| CRNN + CTC de referencia (esquema clásico HTR) | no disponible | Imagen de línea | no disponible | variable | no disponible |
| Modelos HTR de líneas basados en Transformers (p. ej., TrOCR) | no disponible | Imagen de línea | no disponible en esta búsqueda | variable | no disponible |

No se dispone de cifras de benchmark comparables verificadas en la información proporcionada para modelos de la misma categoría sobre Pinkas; la comparación cuantitativa queda pendiente.

## Limitaciones y advertencias

- Calidad de transcripción muy limitada: CER 0,7448 y WER 1,0352 implican que la mayoría de palabras se transcriben con errores; no apto para producción sin revisión humana.
- Entrenamiento con solo 12 líneas de adaptación: alto riesgo de sobreajuste a un escriba o a una página concreta y baja generalización a otras páginas del dataset.
- Sesgos y dominio restringido: el modelo refleja únicamente la caligrafía y la tipología documental de Pinkas; no se documenta comportamiento en otros idiomas ni en otros corpus.
- Riesgo de alucinación en sentido HTR: la decodificación CTC puede emitir caracteres plausibles pero incorrectos en zonas de tinta tenue o solapamientos; no se han medido tasas de falsos positivos por token.
- Restricción de licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y obliga a redistribuir las obras derivadas con la misma licencia; hay que verificar la licencia del dataset Pinkas (CC-BY-4.0, según la model card) al publicar predicciones.
- Dependencia de preprocesado: las métricas se midieron con estiramiento de contraste y decodificación voraz; sin ese preprocesado no se garantiza el mismo rendimiento.
- Ausencia de documentación operativa: no hay pipeline declarado en Hugging Face, ni guía de inferencia ni tipos de cuantización; la reproducibilidad exige localizar el código del autor.
- Repositorio poco validado: 0 descargas, 0 likes y tamaño de repo 0,0 GB, lo que sugiere que los artefactos pueden ser ligeros o incompletos según la herramienta de metadatos.
- Sin información de idiomas: no se puede asumir ni descartar soporte de otros alfabetos.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-real-k1p-seed43
- Dataset Pinkas (referencia citada en la model card): Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); URL directa no disponible en la información proporcionada.
