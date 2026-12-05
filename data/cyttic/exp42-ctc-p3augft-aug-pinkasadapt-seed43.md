# cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed43

## Resumen

El modelo `cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) manuscrito especializado en texto hebreo histórico, desarrollado por el usuario cyttic en el marco del proyecto experimental "exp42 Pinkas". Se trata de un lector CTC basado en Vision Transformer (ViT) que ha sido afinado a partir de un modelo previo del mismo autor (`cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`) sobre 564 líneas reales del corpus Pinkas, un conjunto de manuscritos hebreos históricos publicados por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019).

El modelo resuelve la transcripción automática de líneas de manuscritos hebreos mediante una cabeza CTC (Connectionist Temporal Classification) sobre representaciones visuales extraídas por un ViT. Con 87,3 millones de parámetros y un tamaño de repositorio de 0,3 GB, es un modelo compacto orientado a investigación en digitalización de patrimonio documental, no a uso general.

Su relevancia es acotada pero específica: demuestra una cadena de entrenamiento (preentrenamiento sintético con glifos generados por LLM, aumento de datos y adaptación a dominio real) para un corpus de bajos recursos como el Pinkas. Los resultados publicados en el conjunto de desarrollo son CER 0,1710 y WER 0,5440 sobre 108 líneas de 3 páginas, con decodificación greedy y contraste estirado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para reconocimiento de texto en línea de imagen |
| Parámetros totales | 87.279.756 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, procesa una línea de imagen por inferencia) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | hebreo histórico (manuscritos Pinkas); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de dos etapas típica en OCR manuscrito: un codificador visual tipo ViT que procesa la imagen de una línea de texto y una cabeza de decodificación CTC que emite la secuencia de caracteres sin necesidad de alineación explícita. El checkpoint es un fine-tuning del modelo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`, que a su vez se habría preentrenado con glifos sintéticos generados por LLM (según el nombre del checkpoint base), una técnica de aumento de datos para corpus de bajos recursos.

El ajuste fino se realizó sobre 564 líneas reales de 18 páginas de adaptación del corpus Pinkas, con semilla 43 y aumento de datos activado mediante el script `exp42_pinkas/pinkas_augment.py`. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset sintético ni si se aplicaron técnicas de RLHF o DPO (poco habituales en OCR). La innovación principal es la combinación de preentrenamiento sintético con glifos generados y adaptación a un dominio real muy pequeño (564 líneas), lo que permite obtener un modelo funcional con recursos limitados.

## Capacidades

- Reconocimiento de texto manuscrito hebreo histórico a nivel de línea de imagen (transcripción a secuencia de caracteres).
- Decodificación CTC greedy (la reportada en la model card) y potencialmente decodificación con beam search, aunque no se documenta.
- Procesamiento de imágenes de línea con contraste estirado (contrast-stretched), condición usada en la evaluación de desarrollo.
- Entrenado con aumento de datos, lo que aporta cierta robustez a variaciones de escritura dentro del dominio Pinkas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales más allá del OCR.
- Capacidad multilingüe: no disponible; el modelo está especializado en hebreo histórico.
- No dispone de modo "thinking" ni etiquetas think; es un modelo puramente perceptivo-secuencial.

## Casos de uso

- Digitalización de manuscritos hebreos históricos: transcripción automática de líneas del corpus Pinkas y colecciones similares, reduciendo el trabajo manual de paleógrafos y archiveros.
- Investigación en OCR de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 43, scripts de aumento) para estudiar el efecto del preentrenamiento sintético con glifos generados por LLM.
- Creación de conjuntos de datos anotados: uso del modelo para preanotar líneas y acelerar la revisión humana en proyectos de transcripción asistida.
- Evaluación comparativa de arquitecturas ViT+CTC: al ser un modelo pequeño (87 M de parámetros), es útil como baseline en experimentos académicos de reconocimiento de escritura histórica.
- Búsqueda y recuperación documental: una vez transcritas las líneas, el texto resultante puede indexarse para búsqueda en archivos históricos digitalizados.
- Preservación del patrimonio cultural: integración en pipelines de digitalización de bibliotecas y archivos que trabajan con fondos hebreos, dado que el modelo cabe en hardware modesto y tiene licencia MIT.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de desarrollo (3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Métrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1710 |
| WER (Word Error Rate) | 0,5440 |
| Conjunto de evaluación | 3 páginas de desarrollo, 108 líneas |
| Decodificación | Greedy |
| Preprocesado | Contraste estirado |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un modelo de OCR y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 87,3 M de parámetros en safetensors (aproximadamente 350 MB en fp32, ~175 MB en fp16), la inferencia cabe holgadamente en cualquier GPU con al menos 2 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna es suficiente; una RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema. Para lotes grandes de imágenes, una GPU con más memoria mejora el throughput.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo con 2 GB o más de VRAM (GTX 1650, RTX 3050, etc.), e incluso en CPU para inferencia por línea con latencia aceptable.
- Opciones de despliegue: al ser un checkpoint ViT+CTC en safetensors, puede cargarse con PyTorch/Hugging Face Transformers si la arquitectura está implementada, o con el código del repositorio del autor. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a modelos de lenguaje, no aplicables directamente a este OCR).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, podría compararse con otros sistemas de OCR manuscrito hebreo (como los basados en TrOCR o en arquitecturas CRNN+CTC), pero no se han publicado métricas comparativas en esta ficha. Por tanto:

| Modelo | Parámetros | Contexto | CER (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3augft-aug-pinkasadapt-seed43 | 87,3 M | no disponible | 0,1710 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: entrenado sobre 564 líneas de 18 páginas del corpus Pinkas; su generalización a otros manuscritos hebreos o a otros estilos caligráficos no está demostrada.
- WER elevado (0,5440) en desarrollo: casi la mitad de las palabras presentan algún error, lo que limita su uso directo en producción sin revisión humana.
- Evaluación sobre solo 3 páginas (108 líneas): la muestra de desarrollo es muy pequeña, por lo que las métricas tienen alta varianza y no deben extrapolarse.
- Dependencia del preprocesado: los resultados reportados usan contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Riesgo de alucinación: en modelos CTC el riesgo es menor que en modelos generativos, pero pueden aparecer caracteres espurios o supresiones en zonas de baja calidad de imagen.
- Sesgos: no documentados, pero el corpus Pinkas tiene una distribución concreta de escritura, época y soporte que puede introducir sesgos hacia ese estilo.
- Licencia MIT: permite uso comercial y modificación, pero el corpus de entrenamiento Pinkas es CC-BY-4.0, por lo que conviene revisar las obligaciones de atribución si se redistribuyen datos derivados.
- Sin soporte documentado de cuantización ni de despliegue en motores estándar de inferencia; requiere el código del autor o una implementación propia de la arquitectura.
- Idiomas: solo hebreo histórico; no debe esperarse funcionamiento en hebreo moderno ni en otras lenguas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed43
- Modelo base: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): referencia citada en la model card; enlace directo no disponible en la información proporcionada.
- Script de aumento de datos: `exp42_pinkas/pinkas_augment.py` (referenciado en la model card; no se proporciona URL).
- Archivos incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, train log.
