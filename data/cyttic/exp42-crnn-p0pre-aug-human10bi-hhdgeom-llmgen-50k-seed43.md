# cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43

## Resumen

`exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal recurrente convolucional (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic` en el marco de un piloto de investigación denominado «Pinkas pilot (exp42)». El modelo está entrenado desde cero (pretrain from scratch) sobre un conjunto sintético de 50.000 muestras generado con el pipeline `cyttic/heb-human10bi-hhdgeom-llmgen-50k`, orientado a la lectura de documentos históricos manuscritos del corpus Pinkas.

El modelo tiene 5.329.926 parámetros totales y se distribuye en formato `safetensors` con licencia `cc-by-nc-sa-4.0`. Su relevancia es acotada y experimental: se trata de un artefacto de investigación con fines de ablación (semilla 43, con aumento de datos activado), no de un modelo de propósito general. Los resultados reportados por el autor en el conjunto de desarrollo son modestos: CER de 0,6286 y WER de 0,9893 sobre 3 páginas (108 líneas) con estirado de contraste y decodificación voraz (greedy).

No se dispone de información sobre idiomas soportados ni sobre el pipeline en los metadatos de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional + recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico CRNN-CTC: un extractor de características convolucional seguido de capas recurrentes y una cabeza de salida con función de pérdida CTC para alinear secuencias sin segmentación a nivel de carácter. El autor indica explícitamente «crnn CTC reader, pretrain from scratch, seed 43», lo que implica que no se parte de pesos preentrenados de ningún otro modelo.

El entrenamiento se realizó sobre el conjunto sintético `cyttic/heb-human10bi-hhdgeom-llmgen-50k` (50.000 muestras) y con aumento de datos activado mediante el módulo `exp42_pinkas/pinkas_augment.py`. Los datos de evaluación proceden del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El autor reporta un CER de 0,6286 y un WER de 0,9893 en el conjunto de desarrollo (3 páginas, 108 líneas, con estirado de contraste y decodificación greedy). No se documenta número total de tokens, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto en imágenes (OCR) mediante transcripción de secuencias a nivel de carácter.
- Decodificación CTC, con resultados reportados en modo greedy.
- Entrenamiento con aumento de datos, lo que sugiere cierta robustez ante variaciones de las imágenes de entrada, aunque no cuantificada.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión general ni audio.
- No se documentan capacidades multilingües.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- **Digitalización de registros manuscritos históricos**: el modelo puede emplearse como primer eslabón en pipelines de transcripción de páginas escaneadas del corpus Pinkas, siempre que se aplique preprocesado de contraste como el descrito por el autor (contrast-stretched) y se acepte una tasa de error elevada.
- **Investigación en ablaciones de OCR**: por su configuración con semilla fija (43), aumento de datos concreto y dataset sintético identificado, sirve para reproducir experimentos y comparar el efecto de cada componente (aumento, dataset sintético, arquitectura CRNN).
- **Generación de líneas base (baselines) en reconocimiento de escritura histórica**: útil como referencia inferior contra la que evaluar modelos posteriores del mismo grupo de investigación.
- **Prototipado de pipelines CTC**: permite validar herramientas de entrenamiento y evaluación (resultados en `results.json`, predicciones en `dev_predictions.tsv`) antes de escalar a modelos mayores.
- **Estudio de degradación con preprocesado**: al haber sido evaluado con estirado de contraste, es adecuado para analizar cómo distintas transformaciones de imagen afectan al CER y al WER.
- **Docencia y experimentación académica**: con 5,3 millones de parámetros, el modelo es manejable en entornos de laboratorio para explicar arquitecturas CRNN-CTC y el impacto del aumento de datos.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los del conjunto de desarrollo del autor:

| Conjunto | Métrica | Valor | Condiciones |
|---|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,6286 | Estirado de contraste, greedy |
| Dev (3 páginas, 108 líneas) | WER | 0,9893 | Estirado de contraste, greedy |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los valores anteriores corresponden exclusivamente a la tarea de OCR sobre el corpus Pinkas y no son comparables con benchmarks de modelos de lenguaje.

## Requisitos de hardware

- **VRAM estimada para inferencia**: no disponible explícitamente; con 5,3 millones de parámetros en `safetensors`, la huella en memoria es del orden de decenas de megabytes en precisión completa, ampliamente por debajo de cualquier GPU moderna.
- **GPU recomendadas**: no disponible; el tamaño del modelo permite ejecutarlo en CPU o en cualquier GPU de gama baja.
- **Cabe en GPU de consumo**: sí, en cualquier GPU de consumo; también en CPU.
- **Opciones de despliegue**: no se documenta soporte de vLLM, llama.cpp, Ollama o TGI (arquitectura CRNN, no pensada para esos runners). El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el registro de entrenamiento.
- **Latencia y throughput estimados**: no disponibles.

## Comparativa con modelos similares

No se dispone de información en la model card sobre modelos comparables del mismo autor, misma arquitectura o misma tarea, ni sobre benchmarks que permitan una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Licencia | Datos de rendimiento |
|---|---|---|---|---|
| exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43 | 5.329.926 | no disponible | cc-by-nc-sa-4.0 | CER 0,6286 / WER 0,9893 (dev) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Rendimiento bajo**: CER de 0,6286 y WER de 0,9893 implican una tasa de error muy elevada; el modelo no es apto para producción sin un postprocesado o rediseño sustancial.
- **Evaluación muy reducida**: las métricas se calculan sobre 3 páginas y 108 líneas, lo que limita la fiabilidad estadística de los resultados.
- **Licencia no comercial**: `cc-by-nc-sa-4.0` impide el uso comercial y obliga a compartir igual bajo la misma licencia las obras derivadas.
- **Restricciones de contexto e idioma**: no se documentan idiomas soportados ni longitud de contexto; el dataset sintético se referencia como «heb» (hebreo) y el corpus es histórico, por lo que se espera un rendimiento deficiente fuera de ese dominio.
- **Riesgo de alucinación en OCR**: una decodificación CTC con tasas de error tan altas puede insertar u omitir caracteres de forma arbitraria, lo que introduce contenido inexistente en la transcripción.
- **Dependencia de preprocesado**: los resultados reportados se obtienen con estirado de contraste; otras condiciones de imagen pueden degradar aún más el rendimiento.
- **Sesgos**: no documentados; al proceder de un dataset sintético y de un corpus histórico concreto, el modelo hereda los sesgos de escritura y grafía de esa fuente.
- **Uso en producción**: no recomendado en su estado actual; es un artefacto de investigación sin garantías.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k-seed43
- Dataset sintético referenciado: `cyttic/heb-human10bi-hhdgeom-llmgen-50k`
- Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo, 2019, CC-BY-4.0), citado en la model card. El enlace directo a Zenodo no figura en la información proporcionada.
