# cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-seed43

## Resumen

`exp45-vit-pinkas-ft-f0k3p-p3-old-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) de documentos manuscritos históricos desarrollado por el usuario `cyttic`. Se trata de un modelo basado en Vision Transformer con cabeza CTC (Connectionist Temporal Classification) para lectura de líneas de texto en manuscritos del corpus Pinkas, un conjunto de registros comunitarios judíos históricos publicado en Zenodo (Rabaev, Kurar Barakat y El-Sana, 2019).

El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp45-vit-pinkas-pre-f0k3p-p3` con semilla 43, entrenado sobre 108 líneas reales del corpus Pinkas repartidas en 3 páginas de adaptación. El nombre del run (`ft_f0k3p_P3_old_s43`) indica que forma parte de una serie de experimentos (exp42/exp45) orientados a evaluar la adaptación de lectores ViT+CTC a manuscritos históricos con aumento de datos.

Su relevancia es acotada: se trata de un modelo de investigación con métricas de desarrollo modestas (CER 0,3130 y WER 0,8122 sobre 3 páginas de dev) y sin descargas ni likes en el Hub. Es útil como referencia reproducible de un experimento concreto de adaptación de dominio OCR, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para lectura de líneas manuscritas |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa imágenes de línea) |
| Tipos de cuantizacion | no disponible (repo en safetensors de precisión original) |
| Idiomas soportados | no disponible en metadatos; el corpus Pinkas contiene texto manuscrito histórico de registros comunitarios judíos |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el patrón ViT + CTC: un Vision Transformer procesa la imagen de una línea manuscrita y una cabeza CTC decodifica la secuencia de caracteres sin necesidad de segmentación a nivel de carácter. La model card lo describe explícitamente como "vit CTC reader".

El entrenamiento consistió en un ajuste fino sobre 108 líneas reales del corpus Pinkas correspondientes a 3 páginas de adaptación, heredando las inicializaciones del checkpoint previo `cyttic/exp45-vit-pinkas-pre-f0k3p-p3`. Se empleó aumento de datos en tiempo de entrenamiento (script `exp42_pinkas/pinkas_augment.py`), con pliegue 0 de la rotación A1, y semilla 43. Las páginas retenidas (held-out) fueron pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2 y 116_1. El run forma parte de la serie experimental exp42/exp45 y el identificador `f0k3p` sugiere una configuración de congelación parcial del backbone, aunque la model card no detalla la estrategia de congelación ni el número de épocas, la tasa de aprendizaje o los datos de preentrenamiento del checkpoint base.

## Capacidades

- Reconocimiento de líneas de texto manuscrito mediante OCR basado en ViT+CTC.
- Decodificación greedy de secuencias de caracteres a partir de imágenes de línea.
- Adaptación a dominio sobre manuscritos históricos del corpus Pinkas.
- Manejo de imágenes con contraste estirado (contrast-stretched), según la configuración de evaluación descrita.
- No dispone de soporte documentado de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües declaradas.
- No se documentan capacidades de visión general (VQA, grounding, detección) más allá del OCR de líneas.

## Casos de uso

- Reconocimiento de líneas manuscritas en registros históricos: el modelo lee imágenes de línea de manuscritos Pinkas y devuelve transcripciones mediante decodificación CTC, adecuado para digitalización asistida de archivos comunitarios.
- Digitalización de archivos judíos históricos: permite transcribir páginas de los registros Pinkas del corpus de Rabaev et al. (2019) para su posterior indexación y búsqueda.
- Línea base de investigación para OCR manuscrito: sirve como punto de referencia reproducible (semilla 43, pliegue 0 de la rotación A1) frente al que comparar nuevas estrategias de aumento de datos o adaptación de dominio.
- Componente de un pipeline de transcripción con corrección posterior: dado su CER de 0,3130, su salida puede alimentar un corrector léxico o un modelo de lenguaje para reducir errores en la transcripción final.
- Estudio de transferencia de dominio con pocas páginas: el experimento con 108 líneas y 3 páginas de adaptación permite analizar cuánto contexto de dominio necesita un ViT+CTC para ajustarse a una nueva caligrafía.
- Evaluación de aumento de datos: el script `exp42_pinkas/pinkas_augment.py` y la rotación A1 permiten reproducir y comparar el efecto del aumento sobre el CER/WER en dev pages.

## Benchmarks y rendimiento

Resultados sobre las 3 páginas de desarrollo (108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER | 0.3130 |
| WER | 0.8122 |
| Paginas de dev | 3 (108 lineas) |
| Decodificacion | greedy |
| Preprocesado | contrast-stretched |

No se han publicado resultados comparativos con otros modelos de OCR manuscrito en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88,5 M de parámetros en precisión estándar (FP32 ~0,35 GB, FP16 ~0,18 GB) más memoria de activaciones para el procesamiento de imágenes de línea, es esperable un uso inferior a 1-2 GB en GPU, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU consumer reciente debería ser suficiente, pero no hay datos oficiales de latencia ni throughput.
- Cabe en GPU consumer: previsiblemente sí (tamaño de pesos ~0,4 GB según el repo), aunque no se especifican modelos concretos.
- Opciones de despliegue: no disponible; el repo solo incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento, sin scripts de inferencia documentados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-seed43` | 88,5 M | no disponible (OCR de líneas) | CER 0,3130; WER 0,8122 (dev, 3 páginas) | MIT | Hugging Face, 0 descargas |
| `cyttic/exp45-vit-pinkas-pre-f0k3p-p3` (checkpoint base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos OCR manuscrito (TrOCR, Kraken, HTR de archivo) | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos de benchmarking ni de comparativas con alternativas publicadas en la información proporcionada, más allá del propio checkpoint preentrenado del que deriva.

## Limitaciones y advertencias

- El rendimiento en desarrollo es bajo: WER de 0,8122 implica que la mayoría de palabras de salida son incorrectas en decodificación greedy, por lo que no es apto como transcripción final sin corrección posterior.
- El ajuste fino se realizó con solo 108 líneas y 3 páginas de adaptación, por lo que la generalización a otras caligrafías, autores o épocas no está validada.
- La evaluación se limita a 3 páginas de dev; los resultados tienen alta varianza y no constituyen una estimación robusta de desempeño global.
- No hay datos de sesgos, composición del preentrenamiento del checkpoint base ni del corpus ampliado.
- Riesgo de alucinación de caracteres: en decodificación CTC con CER alto, el modelo puede generar secuencias plausibles pero incorrectas en regiones degradadas.
- Licencia MIT: permite uso comercial sin restricciones, pero el corpus subyacente (Pinkas Dataset) está bajo CC-BY-4.0, por lo que su uso debe cumplir las condiciones de atribución de dicho conjunto.
- El repositorio no incluye pipeline declarado ni scripts de inferencia, lo que dificulta su integración directa en producción.
- No se documenta el idioma de salida ni el alfabeto manejado en los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-f0k3p-p3-old-seed43
- Checkpoint base: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3
- Dataset Pinkas (Zenodo 2019, Rabaev, Kurar Barakat y El-Sana): referencia citada en la model card, sin URL directa en la información proporcionada.
