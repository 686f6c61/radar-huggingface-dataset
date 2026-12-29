# cyttic/exp46-vit-pre-hhd-k3p

## Resumen

`exp46-vit-pre-hhd-k3p` es un modelo de vision transformer (ViT) especializado en reconocimiento de texto manuscrito (lectura CTC, Connectionist Temporal Classification) entrenado por el usuario cyttic. Forma parte de una serie experimental denominada "Pinkas pilot (exp42)", concretamente la ejecución `pre_HL`, y se inicializa a partir del checkpoint previo `cyttic/exp46-vit-pre-hhd` con semilla 42 sobre el conjunto de preentrenamiento `cyttic/heb-pinkasglyph-k3p-llmgen-50k`.

El modelo resuelve la transcripción automática de páginas manuscritas del dataset Pinkas (libros de actas históricos de la comunidad judía), utilizando una arquitectura ViT con decodificación CTC. Su relevancia radica en que documenta resultados experimentales concretos de reconocimiento de escritura histórica en un dominio muy especializado (páginas de Pinkas con grafía hebrea), aunque con métricas de error todavía altas (CER 0,3714, WER 0,8894 en el conjunto de desarrollo).

El repositorio tiene 0,4 GB, contiene los pesos en `model.safetensors`, el fichero `results.json`, `dev_predictions.tsv` y el log de entrenamiento. La licencia declarada es MIT y el número de parámetros según metadatos del Hub es 88.496.664.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabecera de decodificacion CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (datos del conjunto Pinkas en escritura hebrea) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB con model.safetensors, results.json, dev_predictions.tsv y log de entrenamiento) |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC: la imagen de la página manuscrita se procesa con un transformer de visión cuyas salidas se decodifican secuencialmente mediante pérdida CTC, lo que evita la necesidad de segmentación a nivel de carácter. El checkpoint se inicializa desde `cyttic/exp46-vit-pre-hhd`, con semilla 42, y se preentrena sobre el corpus sintético-etiquetado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`.

Durante el entrenamiento se aplicó aumentación de datos activada (código de referencia `exp42_pinkas/pinkas_augment.py`), presumiblemente del tipo documentado en ese script. No se indica en la información disponible el número de tokens, la composición detallada del dataset ni si se utilizó RLHF o DPO (no disponible). El conjunto de evaluación de desarrollo comprende 3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy, obteniendo CER 0,3714 y WER 0,8894.

## Capacidades

- Reconocimiento óptico de escritura manuscrita (HTR) a nivel de línea o página mediante ViT y CTC.
- Transcripción de documentos históricos del dominio Pinkas (escritura hebrea).
- Procesamiento de imagen como entrada con salida en forma de secuencia de caracteres.
- Aumentación aplicada en entrenamiento que según el script está orientada a robustez frente a variaciones de página.
- Soporte de tool calling: no disponible.
- Soporte de agentes: no disponible.
- Multilingüismo: no disponible (los datos declarados del corpus Pinkas son de escritura hebrea).
- Capacidad especial: no disponible más allá del lector CTC ViT.

## Casos de uso

- Digitalización de libros de actas comunitarias (Pinkas): el modelo permite transcribir páginas escaneadas a texto plano, adecuado porque está entrenado específicamente sobre muestras del dataset Pinkas y su decodificación CTC no requiere segmentación previa.
- Extracción de registros históricos para investigación genealógica: transcripción automática de líneas manuscritas en escritura hebrea, aprovechando que la salida por línea facilita el cruce con bases de datos.
- Generación de transcripciones iniciales para corrección humana asistida: gracias al formato `dev_predictions.tsv` del repositorio, los revisores pueden partir de predicciones en lugar de teclear desde cero.
- Indexación de archivos históricos por búsqueda textual: al convertir imágenes en texto, se habilitan búsquedas por contenido sobre los documentos originales.
- Evaluación de modelos HTR en el dominio Pinkas: el repositorio incluye `results.json` y `dev_predictions.tsv` como referencia reproducida para comparar nuevos modelos o estrategias de aumento.
- Prototipos de OCR histórico para patrimonios documentales: sirve como base experimental (semilla configurable, checkpoint previo en `cyttic/exp46-vit-pre-hhd`) para iterar sobre el pipeline ViT+CTC en colecciones similares.
- Análisis de calidad de digitalización: al comparar CER y WER sobre diferentes versiones de páginas (p. ej. con contraste estirado), permite medir el impacto de ajustes de imagen en la transcripción.

## Benchmarks y rendimiento

| Conjunto / Metrica | Resultado | Configuracion |
|---|---|---|
| Dev pages (3 paginas, 108 lineas) - CER | 0,3714 | Contraste estirado, decodificacion greedy |
| Dev pages (3 paginas, 108 lineas) - WER | 0,8894 | Contraste estirado, decodificacion greedy |

No se han publicado más resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada (los pesos en `model.safetensors` ocupan aproximadamente 0,4 GB en precisión de almacenamiento, lo que sitúa el mínimo en un rango de baja VRAM, pero no se especifica precisión ni cuantización).
- GPU recomendadas: no disponible.
- Si cabe en consumer GPU: no disponible de forma explícita; por tamaño de checkpoint (0,4 GB en el repo) es plausible en GPUs consumer con VRAM moderada, aunque no se confirma en la información.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser un ViT+CTC, los frameworks habituales para LLM no son directamente aplicables).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Metrica dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp46-vit-pre-hhd-k3p | 88.496.664 | no disponible | CER 0,3714 / WER 0,8894 | MIT | Hub (cyttic/exp46-vit-pre-hhd-k3p) |
| exp46-vit-pre-hhd | no disponible | no disponible | no disponible | no disponible | Hub (cyttic/exp46-vit-pre-hhd) |
| Otros modelos HTR competitivos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Resultados en desarrollo con errors altos: CER 0,3714 y WER 0,8894 sobre 3 páginas y 108 líneas, lo que implica transcripciones con un tercio escapado de caracteres incorrectos de media.
- Tamaño de evaluación reducido (3 páginas), por lo que la varianza estadística de las métricas es alta.
- Sesgo de dominio: entrenado sobre escritura del corpus Pinkas y sobre un conjunto sintético generado (`heb-pinkasglyph-k3p-llmgen-50k`), por lo que la generalización fuera de ese dominio (otras manos, otros idiomas, imprenta) no está verificada.
- Riesgo de alucinación: siendo un modelo CTC sobre escritura histórica, puede generar caracteres o secuencias espurias ante ruido de fondo o trazos degradados.
- Limitaciones de idioma: no se declaran idiomas soportados; el corpus asociado es de escritura hebrea, por lo que no hay evidencia de capacidades en otras escrituras.
- Restricciones de licencia: el modelo declara MIT, pero el dataset Pinkas se distribuye bajo CC-BY-4.0 (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), por lo que hay que mantener la atribución si se usa el corpus derivado.
- Caveat de producción: el modelo es experimental (serie "Pinkas pilot", exp42/pre_HL, semilla 42) y no se documentan métricas en test independiente ni en producción.
- El repositorio no incluye pesos alternativos (GGUF u otros) ni templates de despliegue, y la tubería (`pipeline`) no está informada, lo que dificulta su integración directa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp46-vit-pre-hhd-k3p
- Checkpoint anterior (pretrain): https://huggingface.co/cyttic/exp46-vit-pre-hhd
- Dataset de preentrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k3p-llmgen-50k
- Referencia del dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
