# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres (OCR/HTR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic`. No es un modelo de lenguaje generativo pese a su nombre y a su formato de pesos en safetensors: se trata de un lector de líneas de texto manuscrito entrenado específicamente sobre el conjunto sintético `cyttic/heb-pinkasglyph-k12p-llmgen-50k`, derivado de glifos hebreos del Pinkas Dataset.

El modelo corresponde a la ejecución experimental `crnn_p3pre_aug_k12` dentro del piloto `exp42`, con entrenamiento desde cero («pretrain from scratch»), semilla 42 y aumentación de datos activada en tiempo de entrenamiento. Cuenta con 5.329.926 parámetros y su único propósito documentado es la transcripción de líneas manuscritas, tarea en la que reporta un CER de 0,2797 y un WER de 0,7959 sobre 3 páginas de validación (108 líneas) tras aplicar estirado de contraste y decodificación greedy.

Su relevancia es acotada y de nicho: sirve como línea base reproducible de un pipeline de HTR sobre documentos históricos hebreos (libros de cuentas de comunidades judías), no como un modelo de propósito general. El repositorio no ocupa espacio apreciable (0,0 GB según el Hub) y no registra descargas ni «likes», lo que sugiere un artefacto de investigación sin adopción pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + capa recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 (metadatos del Hub) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión/línea de texto, sin ventana de contexto) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible oficialmente; el conjunto de entrenamiento es de glifos hebreos (Pinkas) |
| Licencia | cc-by-nc-sa-4.0 (Creative Commons Attribution-NonCommercial-ShareAlike 4.0) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN clásica: un extractor convolucional de características seguido de una capa recurrente y una cabeza de clasificación por carácter orientada a la pérdida CTC (Connectionist Temporal Classification), lo que permite alinear secuencias de imagen y texto sin segmentación previa por carácter. El modelo se entrenó desde cero en la ejecución `crnn_p3pre_aug_k12` (pilot exp42, semilla 42) sobre el conjunto sintético `cyttic/heb-pinkasglyph-k12p-llmgen-50k`, generado a partir de glifos del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0).

El entrenamiento emplea aumentación de datos activada mediante el módulo `exp42_pinkas/pinkas_augment.py`. El proceso de evaluación descrito en la model card aplica estirado de contraste a las páginas de desarrollo antes de la inferencia y usa decodificación greedy, obteniendo un CER de 0,2797 y un WER de 0,7959 sobre 3 páginas (108 líneas). No se documentan número de tokens, composición detallada del dataset, ni fases de RLHF o DPO, lo que es coherente con un modelo de OCR supervisado por CTC.

## Capacidades

- Reconocimiento de texto manuscrito por línea (transcripción imagen → secuencia de caracteres) mediante decodificación CTC.
- Procesamiento de glifos hebreos procedentes del dominio Pinkas, con vocabulario derivado del conjunto sintético utilizado en el entrenamiento.
- Inferencia con estirado de contraste como preprocesado documentado en la evaluación.
- Decodificación greedy reportada en la model card.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingües, de visión general (descripción de imágenes), audio ni modo «thinking».
- No se documentan capacidades de generación de texto libre, código ni matemáticas.

## Casos de uso

- Digitalización asistida de libros de cuentas históricos hebreos (Pinkas): el modelo transcribe líneas manuscritas directamente a secuencia de caracteres, lo que permite acelerar la catalogación de manuscritos comunitarios sin transcripción manual línea por línea.
- Línea base de investigación en HTR hebreo: al ser un CRNN entrenado desde cero con semilla fija (42), sirve como referencia reproducible para comparar métodos de aumentación o preentrenamiento en el mismo dominio.
- Generación de anotaciones preliminares para revisión humana: sus predicciones pueden volcarse a un TSV (como el `dev_predictions.tsv` incluido) y usarse como borrador que un corrector humano valida, reduciendo el esfuerzo inicial de transcripción.
- Evaluación de conjuntos de datos sintéticos: permite validar la calidad del dataset `cyttic/heb-pinkasglyph-k12p-llmgen-50k` midiendo cuánto transfiere el entrenamiento sintético al conjunto de desarrollo real del Pinkas.
- Experimentación con preprocesado de imagen: el pipeline con estirado de contraste puede reutilizarse para medir el impacto de mejoras de realce en el CER sobre documentos degradados.
- Prototipos de lectura de formularios o registros manuscritos en hebreo: en los que la salida por línea mediante CTC evita la necesidad de segmentación carácter a carácter.
- Componente de benchmark en estudios de OCR histórico: sus métricas CER/WER publicadas permiten incluirlo como comparador frente a modelos comerciales o de mayor tamaño en tareas de transcripción hebrea.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son las métricas del conjunto de desarrollo (3 páginas, 108 líneas, estirado de contraste y decodificación greedy):

| Métrica | Valor | Conjunto |
|---|---|---|
| CER | 0,2797 | Dev (3 páginas, 108 líneas) |
| WER | 0,7959 | Dev (3 páginas, 108 líneas) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo que es esperable en un modelo de OCR de dominio específico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5,33 millones de parámetros, el peso en precisión completa ocupa aproximadamente 21 MB, por lo que el cuello de botella es la memoria de las activaciones de imagen, no los pesos.
- GPU recomendadas: no documentadas. Por tamaño, cualquier GPU consumer reciente es suficiente para la inferencia.
- Compatibilidad con GPU consumer: alta; el modelo cabe con holgura en tarjetas de gama baja y también podría ejecutarse en CPU para volúmenes reducidos, aunque esto no está verificado en la documentación.
- Opciones de despliegue: no se documenta ninguna (ni vLLM, ni llama.cpp, ni Ollama, ni TGI). Los artefactos publicados son `model.safetensors`, `results.json`, `dev_predictions.tsv` y el «train log», lo que sugiere carga mediante código propio de PyTorch.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado datos comparativos en la información disponible. Como orientación de categoría, el único punto de referencia dentro de la documentación es el propio modelo frente a sí mismo en distintos preprocesados; no se citan alternativas de OCR/HTR hebreo ni CRNN de código abierto con métricas comparables.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k | 5.329.926 | no aplica | CER 0,2797 / WER 0,7959 (dev, 108 líneas) | CC-BY-NC-SA-4.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El nombre del repositorio incluye «llmgen», pero el modelo es un CRNN con CTC, no un modelo de lenguaje; no debe usarse para generación de texto, código o razonamiento.
- El rendimiento reportado se mide sobre solo 3 páginas y 108 líneas, sin partición de test independiente; la generalización fuera del conjunto Pinkas no está demostrada.
- El WER de 0,7959 es muy alto, lo que indica que a nivel de palabra la transcripción requiere revisión humana sistemática.
- El entrenamiento se realizó sobre datos sintéticos (`heb-pinkasglyph-k12p-llmgen-50k`); existe riesgo de sobreajuste a las características de los glifos sintéticos frente a manuscritos reales con degradaciones distintas.
- La evaluación depende de un preprocesado concreto (estirado de contraste) y de decodificación greedy; el rendimiento puede degradarse con otras configuraciones.
- No se documentan sesgos, idiomas soportados ni límites de contexto porque la arquitectura no los expone de forma convencional; la idoneidad lingüística del modelo se limita al dominio hebreo del dataset fuente.
- Licencia CC-BY-NC-SA-4.0: prohíbe el uso comercial, exige atribución y obliga a aplicar la misma licencia a derivados. No es apta para productos comerciales sin licenciamiento aparte.
- El dataset fuente Pinkas (Zenodo 2019) es CC-BY-4.0; el modelo combinado hereda la licencia no comercial del repositorio, lo que puede limitar su aplicación industrial.
- El repositorio no registra descargas ni apoyo público y no incluye pipeline declarado en el Hub, por lo que no hay garantías de mantenimiento ni soporte.
- No se documenta el vocabulario exacto ni la longitud máxima de línea que el modelo puede procesar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k
- Conjunto de datos sintético: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-k12p-llmgen-50k (referenciado en la model card)
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): sin URL directa en la información disponible; buscar «The Pinkas Dataset Zenodo 2019».
- Archivos incluidos en el repositorio: `model.safetensors`, `results.json`, `dev_predictions.tsv`, «train log».
- Paper, blog, demo o repositorio adicionales: no disponible en la información proporcionada.
