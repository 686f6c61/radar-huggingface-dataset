# cyttic/trocr-webfonts4

## Resumen

trocr-webfonts4 es un modelo de reconocimiento óptico de caracteres (OCR) basado en la arquitectura TrOCR (Transformer encoder-decoder para imagen a texto), desarrollado por el grupo cyttic. Se trata de un ajuste fino (fine-tuning) del modelo cyttic/exp2-frozen-benyehuda-cont, que a su vez deriva del linaje TrOCR de Microsoft. El modelo resuelve la transcripción de texto presente en imágenes, con un enfoque particular en tipografías web (de ahí el sufijo "webfonts"), lo que sugiere un entrenamiento orientado a fuentes digitales renderizadas y no tanto a documentos escaneados.

Con 299.495.168 parámetros (aproximadamente 300 millones), se sitúa en el rango de los modelos OCR ligeros, lo que permite su despliegue en hardware modesto. El repositorio ocupa 7,2 GB, un tamaño considerable para el número de parámetros, lo que apunta a la presencia de múltiples checkpoints o pesos en distintos formatos. La licencia MIT facilita su uso comercial sin restricciones significativas.

La relevancia de este modelo radica en su especialización: mientras que los TrOCR genéricos se entrenan sobre corpus de documentos históricos o escaneos, este ajuste se orienta a fuentes web, un nicho útil para pipelines de extracción de texto en capturas de pantalla, interfaces de usuario o renderizados digitales. No obstante, la información pública disponible es muy limitada: la model card está generada automáticamente y no documenta el dataset de entrenamiento ni los usos previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-encoder-decoder (TrOCR, transformer encoder-decoder) |
| Parametros totales | 299.495.168 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura TrOCR, un diseño vision-encoder-decoder en el que un codificador visual procesa la imagen de entrada y un decodificador autorregresivo genera la secuencia de texto correspondiente. Esta arquitectura sustituye el enfoque clásico de detección de cajas más reconocimiento por un modelo extremo a extremo, lo que simplifica el pipeline de OCR. El checkpoint base, cyttic/exp2-frozen-benyehuda-cont, sugiere un entrenamiento previo con el componente visual congelado ("frozen") y posiblemente orientado a texto hebreo ("benyehuda" hace referencia al Proyecto Ben-Yehuda de corpus hebreo), aunque esta interpretación no está confirmada en la información disponible.

El ajuste fino se realizó durante 3 épocas con un total de 46.500 pasos, batch total de 16 (batch 8 con acumulación de gradientes de 2), tasa de aprendizaje de 2e-05 con scheduler lineal y 4.650 pasos de calentamiento, usando el optimizador AdamW fused y semilla 42. El dataset de entrenamiento no está especificado ("unknown dataset" según la model card). La progresión de métricas muestra una convergencia sostenida: la pérdida de validación bajó de 1,9763 en el paso 2.000 a 0,3953 en el paso 46.500, con el CER descendiendo de 0,1759 a 0,0197 y el WER de 0,3689 a 0,0562. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text): transcripción de cadenas de texto a partir de imágenes de entrada.
- Especialización en tipografías web: el nombre del modelo indica un entrenamiento orientado a fuentes digitales renderizadas.
- Generación autorregresiva de secuencias de texto a partir de representaciones visuales.
- Métricas de evaluación reportadas: CER de 0,0197 y WER de 0,0562 en el conjunto de evaluación.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- No se documentan modos especiales como thinking mode, visión adicional o audio.

## Casos de uso

- Extracción de texto de capturas de pantalla de interfaces web: el modelo puede transcribir texto renderizado en navegadores, útil para automatizar la verificación de contenido en pruebas de UI o auditorías de accesibilidad, dado su entrenamiento orientado a webfonts.
- Digitalización de documentación renderizada en PDF: conversión de texto embebido en imágenes de documentos generados digitalmente a texto plano editable, aprovechando el bajo CER reportado (0,0197).
- Automatización de pruebas de regresión visual: integración en pipelines de CI/CD para comparar el texto renderizado en distintas versiones de una aplicación y detectar cambios no deseados en etiquetas o mensajes.
- Procesamiento de imágenes en aplicaciones de accesibilidad: transcripción de texto en imágenes para lectores de pantalla, con un modelo de 300 millones de parámetros que cabe en hardware moderado.
- Extracción de datos de formularios digitales: reconocimiento de campos de texto en formularios renderizados, siempre que el texto aparezca como imagen y no como capa de texto seleccionable.
- Moderación de contenido visual: detección y transcripción de texto superpuesto en imágenes subidas por usuarios, para su posterior análisis por filtros de texto.
- Indexación de capturas de dashboards: conversión de gráficos e indicadores renderizados a texto para su búsqueda y almacenamiento en sistemas de monitorización.

## Benchmarks y rendimiento

La model card declara una lista de resultados vacía en el model-index. Los únicos datos numéricos disponibles son las métricas de evaluación del entrenamiento:

| Metrica | Valor |
|---|---|
| Loss (evaluacion) | 0,3953 |
| CER | 0,0197 |
| WER | 0,0562 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB solo para pesos (300 M de parámetros × 4 bytes), más overhead de activaciones y memoria del codificador visual.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB para pesos, con overhead adicional.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente. Para procesamiento por lotes de imágenes de alta resolución, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas modernas con 6 GB o más de VRAM.
- Opciones de despliegue: transformers (librería nativa), vLLM (soporte limitado para arquitecturas encoder-decoder), TGI, y exportación a ONNX para inferencia optimizada. llama.cpp y Ollama no son adecuados para este tipo de arquitectura vision-encoder-decoder.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cyttic/trocr-webfonts4 | 299,5 M | No disponible | MIT | Hugging Face |
| microsoft/trocr-base-printed | ~334 M | No disponible | MIT | Hugging Face |
| microsoft/trocr-large-printed | ~558 M | No disponible | MIT | Hugging Face |

La comparación con los TrOCR de Microsoft es la más directa por linaje arquitectónico. El modelo de cyttic es más pequeño que trocr-large-printed y ligeramente menor que trocr-base-printed, pero está especializado en webfonts en lugar de texto impreso genérico. No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones, lo que dificulta evaluar su robustez fuera del dominio de webfonts.
- El checkpoint base sugiere un posible sesgo hacia texto hebreo (por la referencia a Ben-Yehuda), lo que podría afectar al rendimiento en otros alfabetos; esta hipótesis no está confirmada.
- Riesgo de alucinación: como modelo generativo autorregresivo, puede producir texto plausible pero incorrecto, especialmente en imágenes con ruido, baja resolución o tipografías no vistas durante el entrenamiento.
- El CER de 0,0197 y el WER de 0,0562 corresponden a un conjunto de evaluación no especificado; no hay garantía de que se generalicen a otros dominios.
- No se declaran los idiomas soportados, lo que impide confirmar el soporte multilingüe.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución, sin restricciones adicionales conocidas.
- El tamaño del repositorio (7,2 GB) es desproporcionado respecto a los parámetros del modelo, lo que sugiere la presencia de checkpoints intermedios o artefactos de entrenamiento que conviene revisar antes de descargar.
- Para producción, se recomienda validar el modelo con un conjunto de imágenes representativo del caso de uso real antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/trocr-webfonts4
- Modelo base: https://huggingface.co/cyttic/exp2-frozen-benyehuda-cont
- Paper original de TrOCR (Li et al., 2021): https://arxiv.org/abs/2109.10282
- Repositorio de TrOCR en Hugging Face: https://huggingface.co/microsoft/trocr-base-printed
