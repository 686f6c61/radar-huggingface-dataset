# cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed44

## Resumen
`exp42-ctc-p3augft-aug-pinkasadapt-seed44` es un modelo de reconocimiento de texto manuscrito (HWR/HTR) basado en una arquitectura ViT con cabeza CTC, desarrollado por `cyttic` en el contexto experimental del proyecto Pinkas. El modelo parte de un ajuste fino previo (`exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`) y se entrena con 564 líneas reales del dataset Pinkas (18 páginas de adaptación), aplicando aumentación de datos en tiempo de entrenamiento. Con 87,3 millones de parámetros, es un modelo compacto, orientado a un único dominio (manuscritos sefardíes del corpus Pinkas).

Se trata de una ejecución con semilla 44 cuyo objetivo es mejorar el reconocimiento de caracteres en un conjunto de dominio muy concreto, con métricas de validación limitadas (3 páginas, 108 líneas): CER 0,1690 y WER 0,5276 en decodificación voraz. Es relevante por su valor como pieza reutilizable dentro de una cadena de experimentos de adaptación a dominio, no como solución general. El repositorio ocupa 0,3 GB e incluye el fichero `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

La licencia CC-BY-NC-SA 4.0 restringe el uso comercial, y la model card no documenta idiomas soportados, datos de preentrenamiento exhaustivos ni benchmarks públicos más allá de las métricas de validación citadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT con cabeza CTC (reader de texto manuscrito) |
| Parametros totales | 87.279.756 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC-BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un reconocedor CTC (`vit CTC reader`) que combina un Vision Transformer como codificador de imagen con una cabeza de Connectionist Temporal Classification para transcripción secuencia-variable a secuencia. No se especifica en la documentación la profundidad, dimensión oculta ni resolución de entrada del ViT, pero el número de parámetros (87,3 M) sitúa al codificador en el rango de un ViT pequeño o base.

El entrenamiento parte de un checkpoint previo (`cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k`) y se realiza un ajuste fino con 564 líneas reales del dataset Pinkas procedentes de 18 páginas de adaptación, con aumentación activada mediante `exp42_pinkas/pinkas_augment.py`. La evaluación se realiza sobre 3 páginas de desarrollo (108 líneas) con estirado de contraste y decodificación voraz, obteniendo CER 0,1690 y WER 0,5276. No se documenta el uso de RLHF, DPO ni datos sintéticos adicionales en este run concreto.

## Capacidades
- Reconocimiento de texto manuscrito en imágenes de página completa y de líneas, emitido como secuencia de caracteres mediante CTC.
- Adaptación específica al dominio de manuscritos sefardíes del dataset Pinkas (18 páginas de adaptación).
- Aumentación de datos robusta aplicada durante el entrenamiento (según `exp42_pinkas/pinkas_augment.py`).
- Decodificación voraz documentada en los resultados de desarrollo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo de pensamiento.
- Capacidades multilingües: no disponibles (la model card no declara idiomas).

## Casos de uso
- Digitalización de manuscritos históricos sefardíes: el modelo transcribe líneas de los cuadernos Pinkas con una CER de 0,1690 en el conjunto de desarrollo, lo que permite un primer paso de transcripción asistida para fondos archivísticos con revisión humana posterior.
- Reconstrucción de corpus para humanidades digitales: puede integrarse en un pipeline de OCR histórico para producir borradores alineados a página, dado que el modelo consume imágenes de página y devuelve cadenas de caracteres vía CTC.
- Componente base para experimentos de adaptación a dominio: al ser un ViT compacto de 87 M de parámetros, sirve como punto de partida para ajustes finos con pocas páginas anotadas (en este run, 18), reduciendo el coste frente a modelos HTR de mayor tamaño.
- Evaluación comparativa de estrategias de aumentación: el nombre del run (`p3augft_aug`) y la semilla fija (44) permiten reproducir experimentos frente a variantes sin aumentación o con otras semillas.
- Generación de predicciones para revisión manual: los artefactos `dev_predictions.tsv` y `results.json` permiten auditar los aciertos y errores línea a línea antes de desplegar el modelo sobre un lote nuevo.
- Prototipado de herramientas de consulta documental: sobre un corpus transcrito, este modelo puede alimentar buscadores o índices de texto que requieran transcripción previa, siempre que el uso no sea comercial por la licencia.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Decodificacion |
|---|---|---|---|
| CER | 0,1690 | Dev Pinkas (3 paginas, 108 lineas, contraste estirado) | voraz |
| WER | 0,5276 | Dev Pinkas (3 paginas, 108 lineas, contraste estirado) | voraz |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K) en la informacion disponible, ya que se trata de un modelo de transcripcion y no de generacion de texto general.

## Requisitos de hardware
- VRAM estimada para inferencia en precisión completa (fp32): alrededor de 0,35 GB solo para pesos (87,3 M × 4 bytes), más activaciones del ViT; en fp16/bf16, aproximadamente 0,17 GB de pesos.
- Cabe en cualquier GPU de consumo moderna (RTX 3060, RTX 4060, RTX 4090) e incluso en GPU integradas o CPU, dado el tamaño reducido del modelo.
- Tarjetas recomendadas para producción a gran volumen: A10, L4, A100 o H100 en caso de procesar muchos lotes de páginas en paralelo; no requieren VRAM de gama alta.
- Opciones de despliegue: carga directa con `safetensors` en PyTorch/Transformers (se desconoce si el modelo tiene configuración compatible con `AutoModel`); no se documentan ficheros GGUF ni integración directa en llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se han documentado en la información disponible comparativas con otros modelos HTR (como los autores del dataset Pinkas o reconocedores CTC genéricos). Los únicos puntos de referencia implícitos son el checkpoint previo `cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k` y la propia model card.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-ctc-p3augft-aug-pinkasadapt-seed44 | 87,3 M | no disponible | CER 0,1690 / WER 0,5276 (dev Pinkas) | CC-BY-NC-SA 4.0 | Hugging Face (cyttic) |
| exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k | no disponible | no disponible | no disponible | no indicada en la informacion | Hugging Face (cyttic), citado como base |
| Otros modelos HTR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Sesgos y dominio: el modelo está entrenado sobre un corpus muy específico (manuscritos Pinkas, 564 líneas de 18 páginas), por lo que su generalización a otras manos, idiomas o tipos documentales no está demostrada.
- Alucinación y errores: el WER de 0,5276 es elevado porque mide errores a nivel de palabra en escritura continua sin separación clara; la CER de 0,1690 implica aproximadamente un 17 % de errores por carácter en el conjunto de desarrollo, insuficiente para transcripción sin revisión.
- Evaluación reducida: las métricas proceden de solo 3 páginas (108 líneas) con contraste estirado, lo que limita la fiabilidad estadística de la estimación.
- Licencia restrictiva: CC-BY-NC-SA 4.0 impide el uso comercial y obliga a compartir derivados bajo la misma licencia, algo crítico si el modelo se integra en productos o servicios.
- Idiomas: no se declaran idiomas soportados; el corpus Pinkas está en judeoespañol aljamiado, por lo que no debe asumirse soporte de español, latín u otras escrituras.
- Artefactos incompletos: no se documentan cuantizaciones, contexto, ni pipeline declarado en el Hub; el despliegue y la integración requieren inspeccionar el repositorio (`results.json`, `dev_predictions.tsv`, log de entrenamiento).
- Reproducibilidad: la semilla fija (44) ayuda, pero la ausencia de detalles de hiperparámetros y configuración del ViT en la model card dificulta replicar el ajuste.

## Enlaces
- Hugging Face: https://huggingface.co/cyttic/exp42-ctc-p3augft-aug-pinkasadapt-seed44
- Checkpoint base citado en la model card: https://huggingface.co/cyttic/exp42-ctc-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://doi.org/10.5281/zenodo.3381726 (referencia indicada como "Zenodo 2019" en la model card)
- Script de aumentación mencionado (`exp42_pinkas/pinkas_augment.py`): no disponible como URL en la información proporcionada.
