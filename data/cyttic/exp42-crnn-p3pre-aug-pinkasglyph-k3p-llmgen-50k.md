# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k` es un modelo de reconocimiento óptico de caracteres manuscritos (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, desarrollado por el usuario `cyttic`. Forma parte del "Pinkas pilot" (experimento 42, ejecución `crnn_p3pre_aug_k3`) y está entrenado para transcribir texto manuscrito hebreo del corpus Pinkas.

El modelo se ha entrenado desde cero (pretrain from scratch) con semilla 42 sobre un conjunto sintético propio, `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, con aumento de datos activado durante el entrenamiento. Cuenta con 5.329.926 parámetros y un tamaño de repositorio inferior a 0,1 GB.

Su relevancia es limitada y experimental: se trata de un modelo de nicho para transcripción de manuscritos históricos en hebreo, con métricas de error todavía altas (CER 0.3432, WER 0.8549 en validación) y distribuido bajo licencia no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parámetros totales | 5.329.926 |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors) |
| Idiomas soportados | No disponible (el corpus de entrenamiento es hebreo manuscrito) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imagen: una parte convolucional extrae características de la imagen de la línea de texto y una parte recurrente modela la secuencia antes de la decodificación CTC. Se ha inicializado desde cero ("pretrain from scratch") con semilla 42 y sin adaptación desde un modelo preentrenado.

El entrenamiento se ha realizado sobre el conjunto sintético `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (50.000 muestras generadas) con aumento de datos activado, implementado en `exp42_pinkas/pinkas_augment.py`. El conjunto de datos de fondo es el Pinkas Dataset de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0). No se documentan detalles sobre número de épocas, composición exacta del dataset ni uso de RLHF o DPO (no aplicables a una tarea de OCR supervisada).

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a nivel de línea de página, mediante decodificación CTC (modo greedy en la validación reportada).
- Procesamiento de páginas con contraste estirado (contrast-stretched), según la configuración del conjunto de evaluación.
- Capacidad multilingüe: no disponible; el entrenamiento se limita a hebreo manuscrito.
- Soporte de tool calling, agentes, razonamiento multi-paso: no aplicable ni documentado.
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Digitalización de registros históricos (Pinkas, libros de comunidad judía): el modelo está diseñado específicamente para transcribir líneas manuscritas hebreas y puede integrarse en un pipeline de OCR de archivos digitalizados.
- Investigación en reconocimiento de escritura hebrea histórica: sirve como punto de partida reproducible (semilla fija, datos sintéticos públicos) para experimentar con CRNN y aumento de datos.
- Evaluación comparativa de conjuntos sintéticos de OCR: permite medir el impacto del dataset `hel-pinkasglyph-llmgen-50k` frente a datos reales del Pinkas Dataset.
- Extracción de texto para búsqueda en archivos: una vez transcritas las líneas, el texto puede indexarse para búsqueda documental en fondos históricos.
- Prototipado de sistemas de transcripción asistida (human-in-the-loop): con CER del 34 %, el modelo puede usarse para preanotación que un revisor humano corrige.
- Experimentación con aumento de datos en OCR: el script `pinkas_augment.py` documentado hace útil el modelo como caso de estudio reproducible de aumento de datos sobre manuscritos.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto |
|---|---|---|
| CER (greedy) | 0.3432 | Dev: 3 páginas, 108 líneas, contraste estirado |
| WER (greedy) | 0.8549 | Dev: 3 páginas, 108 líneas, contraste estirado |

No se han publicado resultados de benchmarks en la información disponible más allá de estas métricas de desarrollo. El tamaño muestral (3 páginas, 108 líneas) es muy reducido, por lo que los valores tienen alta varianza y no deben extrapolarse a producción.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, por el tamaño del modelo (5,3 M de parámetros). En FP32 ocupa aproximadamente 21 MB de pesos; en FP16, unos 11 MB. Con activaciones y soporte de inferencia, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: no requiere GPU dedicada; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es más que suficiente. La inferencia en CPU es viable.
- Cabe en consumer GPU: sí, en prácticamente cualquier GPU consumer o incluso en CPU.
- Opciones de despliegue: al ser un CRNN con pesos safetensors, el despliegue depende del código del autor; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI (no son herramientas orientadas a OCR).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia de categoría, el modelo pertenece al grupo de sistemas OCR de líneas manuscritas como los derivados de CRNN-CTC clásicos y los modelos basados en transformer (por ejemplo, TrOCR), pero no hay benchmarks comunes ni métricas comparables disponibles en la información. Se indica, por tanto: no disponible.

## Limitaciones y advertencias

- Rendimiento bajo: CER de 0.3432 y WER de 0.8549 en validación, lo que implica que aproximadamente un tercio de los caracteres se transcriben mal con decodificación greedy. No es adecuado para producción sin revisión humana.
- Evaluación muy limitada: solo 3 páginas y 108 líneas de desarrollo, lo que reduce la fiabilidad de las métricas.
- Entrenamiento mayoritariamente sintético: el conjunto principal es `heb-pinkasglyph-k3p-llmgen-50k`; el dominio real puede diferir y degradar el rendimiento.
- Sesgos: no hay análisis de sesgos documentado; el modelo está restringido a un corpus histórico concreto (Pinkas) y puede no generalizar a otras tipografías o épocas.
- Riesgo de alucinación: en OCR con CTC, el riesgo se manifiesta como sustituciones, inserciones y omisiones de caracteres, especialmente en líneas de baja calidad o contraste.
- Licencia: CC-BY-NC-SA-4.0 prohíbe el uso comercial y exige atribución y compartir igual; esto limita su adopción en productos comerciales.
- Idiomas: solo hebreo (según el corpus), aunque no se documenta el rango exacto de idiomas soportados.
- Idiomas y contexto: no se indica longitud de contexto; el modelo opera sobre imágenes de línea, no sobre texto de longitud variable.
- Repositorio con 0 descargas y 0 likes; disponibilidad y mantenimiento no garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k3p-llmgen-50k
- Dataset de entrenamiento: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (referenciado en la model card)
- Conjunto de datos original: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0)
