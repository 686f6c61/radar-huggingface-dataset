# cyttic/exp45-vit-pinkas-pre-k3p-p1

## Resumen

`exp45-vit-pinkas-pre-k3p-p1` es un modelo de reconocimiento óptico de caracteres (OCR) para escritura hebrea histórica, desarrollado por el usuario cyttic y publicado en Hugging Face. Se trata de un modelo Vision Transformer (ViT) con cabeza CTC, entrenado desde cero sobre un conjunto sintético de glifos hebreos manuscritos generados con LLM, denominado `cyttic/heb-pinkasglyph-k3p-llmgen-50k`.

El modelo pertenece a la experimentación "Pinkas pilot" (exp42, run `pre_k3p_P1`, semilla 42) y está orientado a la lectura automática de documentos históricos del corpus Pinkas (libros de registro comunitarios judíos). Con 88,5 millones de parámetros y un repositorio de 0,4 GB que incluye pesos safetensors, predicciones de desarrollo, resultados y log de entrenamiento, es un ejemplo de modelo pequeño especializado en una tarea muy concreta y de nicho. Su relevancia actual radica en la aplicación de ViT + CTC a lenguas y escrituras con pocos recursos digitales, y en el uso de datos sintéticos para paliar la escasez de transcripciones etiquetadas.

El rendimiento reportado en el conjunto de desarrollo es modélico pero modesto: CER de 0,4064 y WER de 0,9152 sobre 3 páginas (108 líneas). Es, por tanto, un modelo de investigación preliminar y no un sistema de producción listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC |
| Parametros totales | 88.496.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, procesa imágenes de línea/página; sin ventana de contexto textual definida) |
| Tipos de cuantizacion | no disponible (pesos safetensors; no se documentan cuantizaciones GGUF/AWQ) |
| Idiomas soportados | escritura hebrea manuscrita histórica (no se listan idiomas en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura ViT (Vision Transformer) con decodificación CTC para reconocimiento de texto en imágenes. El modelo se ha entrenado desde cero ("pretrain from scratch") en el run `pre_k3p_P1` con semilla 42, sobre el conjunto sintético `cyttic/heb-pinkasglyph-k3p-llmgen-50k`, generado mediante LLM. Durante el entrenamiento se aplicó aumento de datos activado, según la implementación `exp42_pinkas/pinkas_augment.py`. No se documentan en la información disponible detalles sobre número de tokens de texto, composición del dataset ni etapas de RLHF o DPO (no aplicables a un modelo OCR).

La decodificación reportada es greedy sobre 3 páginas de desarrollo (108 líneas), con contraste estirado ("contrast-stretched"), lo que sugiere que las imágenes de entrada pasan por un preprocesado de normalización de contraste antes de la inferencia. Los datos de referencia son del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo 2019, CC-BY-4.0), lo que enlaza el entrenamiento/evaluación con manuscritos reales de libros de registro comunitarios.

No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa, attention linear o componentes SSM.

## Capacidades

- Reconocimiento de texto manuscrito hebreo (OCR) en imágenes de líneas o páginas, con salida directa vía CTC.
- Procesamiento de documentos históricos con contraste estirado (según el protocolo de desarrollo reportado).
- Entrenamiento y evaluación alineados con el *Pinkas Dataset* (escritura rabínica manuscrita histórica).
- No dispone de capacidades generativas de texto, razonamiento conversacional, matemáticas, código, tool calling, agentes o multimodalidad audio/visión más allá de la tarea OCR.
- Multi-step reasoning: no disponible.
- Capacidades multilingües: no disponible; solo se documenta escritura hebrea en la model card.

## Casos de uso

- Digitalización de archivos comunitarios hebreos (Pinkas): el modelo puede procesar imágenes escaneadas de libros de registro para obtener transcripciones automáticas, aunque el CER actual (0,40) requiere revisión humana posterior.
- Investigación en humanidades digitales: servir de base para pipelines de transcripción de manuscritos históricos y para medir la viabilidad de OCR específico para escrituras de bajo recurso.
- Generación de datos sintéticos y validación de pipelines: al estar entrenado con glifos sintéticos generados por LLM, es útil como banco de pruebas para evaluar el dominio de datos sintéticos a datos reales.
- Prototipado de OCR para hebreo manuscrito en entornos con pocos datos etiquetados, donde un ViT+CTC pequeño (88 M parámetros) puede desplegarse en una sola GPU consumer.
- Evaluación comparativa de arquitecturas OCR (ViT+CTC) frente a modelos encoder-decoder para la misma tarea.
- Análisis de robustez a aumentos de datos: al documentar el entrenamiento con `pinakas_augment.py`, puede usarse para reproducir y comparar estrategias de aumento en OCR histórico.
- Extracción de líneas y transcripción aproximada para indexación y búsqueda en archivos, como primera pasada que luego se corrige manualmente.

## Benchmarks y rendimiento

Datos reportados en la model card sobre el conjunto de desarrollo (3 páginas, 108 líneas, greedy, contraste estirado):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0.4064 |
| WER (Word Error Rate) | 0.9152 |

No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (por ejemplo, MMLU, HumanEval, GSM8K, no aplicables a un modelo OCR).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88,5 M parámetros en safetensors, el modelo en precisión completa ocupa aproximadamente 0,35 GB, por lo que cabe en GPUs consumer con margen amplio (estimación orientativa).
- GPU recomendadas: al ser un ViT pequeño, es viable en RTX 3090, RTX 4090, A100 o superiores; también podría correr en GPUs de menor VRAM si se convierte a cuantización (no documentada) o se usa en fp16/bf16.
- Cabe en GPU consumer: sí, con toda probabilidad; no se han publicado requisitos mínimos.
- Opciones de despliegue: no disponibles; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI. al ser un modelo de visión safetensors, requeriría un runner de PyTorch/Transformers o framework OCR compatible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-pre-k3p-p1 (este modelo) | 88,5 M | no disponible (visión) | CER 0.4064 / WER 0.9152 en dev (3 páginas) | MIT | Hugging Face |
| Modelos comparables de OCR hebreo histórico | no disponible | no disponible | no disponible | no disponible | no disponible |

No disponible: no se conocen en la información proporcionada modelos comparables de la misma categoría (OCR ViT/CTC para hebreo histórico) con métricas verificables.

## Limitaciones y advertencias

- CER de 0,4064 y WER de 0,9152 en un conjunto de desarrollo muy pequeño (3 páginas, 108 líneas): el rendimiento es insuficiente para producción sin revisión humana.
- Entrenado sobre datos sintéticos (`heb-pinkasglyph-k3p-llmgen-50k`) y evaluado en 3 páginas reales: existe una brecha de dominio sintético-real no cuantificada.
- Solo cubre escritura hebrea manuscrita histórica; no es un modelo multilingüe ni de texto impreso.
- Modelo experimental de investigación (exp42, "Pinkas pilot"), sin pipeline declarado ni descargas ni likes en el Hub: no hay garantía de mantenimiento.
- Sesgos conocidos: no documentados; no obstante, el sesgo de un modelo entrenado con datos sintéticos puede manifestarse en glifos ausentes del corpus sintético.
- Riesgo de alucinación: en OCR, el riesgo se traduce en sustituciones e inserciones de caracteres, reflejado en el CER reportado.
- Licencia MIT: permite uso comercial con atribución, pero los datos de referencia (Pinkas Dataset) están bajo CC-BY-4.0, con requisitos de atribución propios.
- Caveats para producción: falta de soporte documentado de despliegue, ausencia de cuantizaciones y de métricas en conjuntos de test amplios.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p1
- Dataset sintético referenciado: `cyttic/heb-pinkasglyph-k3p-llmgen-50k` (no se dispone de URL directa en la información proporcionada)
- Pinkas Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — no se dispone de URL directa en la información proporcionada
- No se han encontrado en la información disponible papers, blogs, repositorios de código ni demos adicionales.
