# cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed43

## Resumen

`cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito especializado en escritura hebrea histórica, concretamente en los registros de la comunidad judía conocidos como Pinkasim. Lo desarrolla el grupo cyttic y se enmarca dentro de una serie experimental (exp42) orientada a la lectura automática de documentos manuscritos sefardíes. El modelo resuelve la transcripción de líneas de texto manuscrito a caracteres, empleando una arquitectura de tipo Vision Transformer (ViT) con cabecera CTC.

Se trata de un ajuste fino (fine-tuning) del modelo base `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43`, entrenado sobre 564 líneas reales de 18 páginas del dataset Pinkas. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto pensado para investigación en humanidades digitales más que para uso general. Su relevancia radica en abordar un dominio muy específico y poco cubierto por los OCR convencionales: manuscritos hebreos cursivos históricos con variabilidad caligráfica considerable.

Los resultados publicados en la model card son modestos pero honestos: sobre tres páginas de desarrollo (108 líneas) reporta un CER de 0,2302 y un WER de 0,6665 en decodificación greedy con contraste realzado. Es, por tanto, un modelo experimental de nicho, no un producto listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera CTC para reconocimiento de texto manuscrito |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible de forma explícita; por el dominio, hebreo manuscrito histórico |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamaño del repositorio | 0,3 GB |
| Decodificación reportada | greedy (sin beam search) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de lectura de líneas basado en un codificador ViT que procesa la imagen de la línea de texto y una cabecera CTC (Connectionist Temporal Classification) que alinea secuencias de caracteres sin necesidad de segmentación explícita. La elección de CTC es habitual en reconocimiento de escritura manuscrita porque evita requerir etiquetas a nivel de carácter y tolera variaciones de longitud en la transcripción.

El entrenamiento parte del checkpoint `cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43` (un modelo previo de la misma serie, presumiblemente preentrenado con datos sintéticos generados) y se ajusta con 564 líneas reales de 18 páginas del dataset Pinkas. La semilla del run es 43 y el identificador interno es `b2_k18_s43`. No se detallan en la información disponible el número de tokens, la composición exacta del dataset de ajuste, ni si se aplicaron técnicas de RLHF/DPO (poco probables en un modelo OCR). Tampoco se especifican innovaciones como decodificación especulativa o atención lineal; el diseño es el estándar de un lector CTC con backbone ViT.

## Capacidades

- Reconocimiento de texto manuscrito (OCR) a nivel de línea sobre imágenes de manuscritos hebreos históricos.
- Transcripción de secuencias de caracteres mediante decodificación CTC greedy (la reportada) y potencialmente beam search.
- Especialización en el dominio Pinkas: registros comunitarios judíos con caligrafía cursiva histórica.
- Adaptación a páginas concretas mediante ajuste fino (el run se describe como "adapt" sobre 18 páginas).
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, visión general, audio ni modo thinking.
- Capacidad multilingüe: no disponible; el modelo está orientado a un único sistema de escritura.

## Casos de uso

- Digitalización de archivos Pinkas: transcripción asistida de registros comunitarios históricos para su catalogación en archivos y bibliotecas, aprovechando el ajuste específico al dominio.
- Investigación en humanidades digitales: generación de transcripciones preliminares que los paleógrafos puedan corregir, reduciendo el tiempo de tecleo manual de líneas manuscritas.
- Búsqueda full-text sobre manuscritos: una vez transcritas las líneas, permitir búsquedas por nombres, fechas o términos dentro de colecciones que antes solo eran consultables por imagen.
- Entrenamiento de pipelines OCR en cadena: usar el modelo como lector de líneas dentro de un sistema mayor (detección de líneas + reconocimiento + post-procesado lingüístico), dado su formato compacto y su salida CTC.
- Evaluación comparativa de enfoques OCR: servir como baseline reproducible (semilla 43, resultados en `results.json` y `dev_predictions.tsv`) para comparar con otros lectores ViT-CTC en el mismo corpus.
- Prototipado académico de bajo coste: al ocupar 0,3 GB y 87 M de parámetros, puede ejecutarse en hardware modesto para experimentos docentes o pruebas de concepto en universidades.
- Análisis de variabilidad caligráfica: estudiar cómo se comporta el modelo entre páginas y autores distintos, usando las predicciones de desarrollo como punto de partida.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de desarrollo del propio autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste realzado, greedy) | CER | 0,2302 |
| Dev (3 páginas, 108 líneas, contraste realzado, greedy) | WER | 0,6665 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks estándar) en la información disponible, lo cual es esperable al tratarse de un modelo OCR de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para 87 M de parámetros; en la práctica, unos 350 MB de pesos más memoria de activaciones para imágenes de línea.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; una RTX 3060, RTX 4090, A100 o H100 funcionan sobradamente, aunque el modelo está claramente sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en CPU para volúmenes pequeños.
- Opciones de despliegue: al ser un ViT-CTC, no es compatible con los runners estándar de LLM (vLLM, TGI, Ollama). Requiere un script de inferencia propio con PyTorch y la librería de transformers o similar; llama.cpp no aplica.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en GPU y aceptable en CPU para lotes pequeños.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed43 | 87,3 M | no disponible | OCR hebreo histórico (Pinkas) | MIT | Hugging Face |
| cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43 (modelo base) | no disponible | no disponible | OCR hebreo histórico (preentrenamiento sintético) | no disponible | Hugging Face |
| OCR genéricos (Tesseract, TrOCR) | variable | no aplica | OCR impreso/manuscrito general | variable | amplia |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. La principal diferencia frente a OCR genéricos es la especialización en escritura hebrea cursiva histórica, a costa de una aplicabilidad mucho más estrecha.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2302 y WER de 0,6665 en desarrollo indican que aproximadamente una de cada cuatro letras y dos de cada tres palabras se transcriben mal; requiere corrección humana.
- Conjunto de evaluación muy pequeño (108 líneas de 3 páginas), por lo que las métricas tienen alta varianza y no garantizan generalización.
- Entrenado sobre solo 564 líneas de 18 páginas: riesgo elevado de sobreajuste a esas páginas y pobre transferencia a otros manuscritos o escribanos.
- Dependencia del preprocesado: los resultados reportados usan contraste realzado; sin ese paso el rendimiento puede degradarse.
- Dominio muy restringido: no es un OCR general ni un modelo de lenguaje; no debe esperarse que transcriba otros idiomas o escrituras.
- Idiomas soportados no documentados explícitamente; asumir hebreo histórico únicamente.
- Licencia MIT permite uso comercial, pero la calidad actual hace desaconsejable su uso en producción sin validación adicional.
- Riesgo de alucinación en el sentido de sustituciones y omisiones de caracteres propias de CTC; no hay mecanismo de confianza calibrado documentado.
- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni soporte comunitario conocido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-b2-p3ft-pinkasadapt-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3-pinkasglyph-llmgen-50k-seed43
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no disponible el enlace directo en la información proporcionada; referencia citada en la model card.
