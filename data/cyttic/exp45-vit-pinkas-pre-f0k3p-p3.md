# cyttic/exp45-vit-pinkas-pre-f0k3p-p3

## Resumen

`exp45-vit-pinkas-pre-f0k3p-p3` es un experimento de reconocimiento óptico de caracteres manuscritos (OCR/HWR) publicado por el usuario `cyttic` en Hugging Face. Se trata de un lector ViT (Vision Transformer) con cabeza CTC entrenado desde cero sobre el conjunto sintético `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, derivado del Pinkas Dataset de documentos históricos en hebreo. El modelo tiene 88.496.664 parámetros y un repositorio de 0,4 GB en formato safetensors.

El problema que aborda es la transcripción automática de líneas manuscritas sobre documentos históricos (manuscritos hebreos del dataset Pinkas), un dominio de baja disponibilidad de datos etiquetados donde el autor emplea generación sintética con un modelo de lenguaje y aumento de datos en tiempo de entrenamiento. La run corresponde a un pilot dentro de la serie experimental `exp42` (rotación A1, fold 0), con seis páginas retenidas como test y tres páginas de desarrollo (108 líneas).

Su relevancia es acotada: se publica como artefacto de investigación reproducible (semilla 42, `results.json`, predicciones de dev y log de entrenamiento), no como modelo listo para producción. Los resultados de desarrollo son modestos (CER 0,4684 y WER 0,9435 en decodificación greedy), lo que indica un sistema en fase exploratoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (dominio de escritura hebrea manuscrita segun el dataset Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue un esquema ViT + CTC: una red ViT procesa la imagen de la línea manuscrita y la cabeza CTC emite la secuencia de caracteres sin necesidad de alineamiento exhaustivo a nivel de carácter. Se entrenó desde cero (`pretrain from scratch`) con la semilla 42 sobre el conjunto sintético `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k`, generado con un modelo de lenguaje a partir de glifos del Pinkas Dataset.

En tiempo de entrenamiento se aplica aumento de datos mediante `exp42_pinkas/pinkas_augment.py`. La configuración divide el corpus con rotación A1 y fold 0, reteniendo seis páginas como held-out (`pinkas:Page 127_1`, `122_2`, `113_2`, `121_1`, `114_2` y `116_1`). No se documentan en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO; para un modelo OCR/CTC estos últimos no son aplicables de forma estándar.

## Capacidades

- Reconocimiento de texto manuscrito en líneas de documentos históricos del Pinkas Dataset (transcripción imagen a secuencia).
- Decodificación CTC greedy (los resultados publicados corresponden a este modo).
- Procesamiento de imágenes de línea contrast-stretched, según la evaluación de dev.
- No se documentan capacidades de generación de texto libre, razonamiento, código, matemáticas, tool calling, agentes, visión general, audio ni modo de razonamiento con etiquetas think.
- Soporte multilingüe: no disponible; el entrenamiento se limita al alfabeto/dominio hebreo presente en Pinkas y en el conjunto sintético asociado.

## Casos de uso

- Digitalización de libros de actas y protocolos comunitarios históricos en hebreo: el modelo se aplicaría línea a línea sobre escaneos contrast-stretched para producir transcripciones preliminares que un revisor humano corrige. Es adecuado como primer paso de un pipeline de HTR (handwritten text recognition) con datos escasos.
- Investigación en reconocimiento de escritura histórica: sirve como línea base reproducible (semilla fija, `results.json`, predicciones de dev) para comparar estrategias de aumento de datos o de generación sintética.
- Generación de datos sintéticos de entrenamiento: dado que el checkpoint proviene de un flujo con `llmgen` y aumento de datos, puede usarse para evaluar la calidad de esos datos sintéticos mediante el CER en dev.
- Etiquetado asistido (pre-anotación): las salidas CTC pueden volcarse a TSV y usarse como propuesta inicial en herramientas de transcripción colaborativa, reduciendo el coste de anotación manual.
- Experimentación académica sobre CTC y ViT en dominios de baja recursos: el modelo permite reproducir la run `pre_f0k3p_P3` y estudiar el efecto de la rotación de folds y del preprocesado de contraste.
- Análisis de errores en HTR: las predicciones de dev incluidas en el repositorio (`dev_predictions.tsv`) permiten construir estudios de confusión de caracteres sobre escritura hebrea histórica.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto | Modo |
|---|---|---|---|
| CER | 0,4684 | Dev (3 páginas, 108 líneas, contrast-stretched) | Greedy |
| WER | 0,9435 | Dev (3 páginas, 108 líneas, contrast-stretched) | Greedy |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 88,5 M de parámetros y pesos safetensors en FP32 (≈354 MB) la inferencia cabría en GPUs de consumo, pero no se documenta el dtype real ni el coste del encoder de imagen.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: previsiblemente sí por tamaño de parámetros, aunque no hay datos publicados de memoria pico ni de resolución de entrada.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo ViT+CTC, el despliegue requeriría inferencia con PyTorch/Transformers o un runtime ONNX exportado por el usuario.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-pre-f0k3p-p3 | 88,5 M | no disponible | CER 0,4684 / WER 0,9435 en dev | MIT | Hugging Face (0 descargas) |
| Alternativas HTR hebreo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos de la misma categoría.

## Limitaciones y advertencias

- Rendimiento bajo en dev: CER 0,4684 y WER 0,9435 indican que la transcripción aún requiere corrección humana sustancial; no es apto para producción sin revisión.
- Evaluación reducida: solo 3 páginas y 108 líneas de dev, con preprocesado específico (contrast-stretched) y decodificación greedy; la generalización fuera de ese régimen no está medida.
- Dominio estrecho: entrenado sobre datos sintéticos derivados de Pinkas (manuscritos hebreos); el comportamiento en otras escrituras, idiomas o caligrafías no está documentado.
- Riesgo de alucinación a nivel de secuencia: como todo modelo CTC, puede insertar, omitir o sustituir caracteres sin señal de confianza calibrada publicada.
- Sesgos: no documentados; dependen del corpus Pinkas y del generador sintético utilizado.
- Licencia MIT en el checkpoint, pero los datos de origen (Pinkas Dataset, Zenodo 2019) son CC-BY-4.0, por lo que su uso derivado debe respetar la atribución a Rabaev, Kurar Barakat y El-Sana.
- Repositorio sin descargas ni likes y creado en diciembre de 2026: es un artefacto experimental sin soporte ni mantenimiento declarado.
- No se documentan requisitos de entrada (resolución, normalización de altura) ni tokenizer/vocabulario, lo que dificulta la reproducción sin inspeccionar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-f0k3p-p3
- Dataset sintético asociado: `cyttic/heb-pinkasglyph-f0k3p-llmgen-50k` (referenciado en la model card; URL completa no disponible)
- Dataset de origen: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0); enlace directo no disponible
- Ficheros del repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
