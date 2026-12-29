# cyttic/exp45-vit-pinkas-ft-k3p-p1-old

## Resumen

`exp45-vit-pinkas-ft-k3p-p1-old` es un modelo de vision para reconocimiento de texto manuscrito (cadena CTC) desarrollado por el usuario cyttic. Se trata de un ajuste fino (finetune) del checkpoint `cyttic/exp45-vit-pinkas-pre-k3p-p1` sobre el dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019), con semilla 42. El modelo está orientado a la transcripción de líneas manuscritas de registros históricos (pinkas), un problema de OCR de manuscritos hebreos de difícil resolución.

El ajuste se realizó con 83 líneas reales del dataset Pinkas procedentes de 3 páginas del adaptador, y con aumento de datos activado (`exp42_pinkas/pinkas_augment.py`). El modelo tiene 88.496.664 parámetros de pesos completos (metadatos del Hub), un tamaño de repo de 0,4 GB y se distribuye en formato `safetensors`. En el conjunto de desarrollo (3 páginas, 108 líneas, con contraste extendido y decodificación greedy) obtiene CER 0,2317 y WER 0,6765, lo que refleja un rendimiento todavía bajo y un margen claro de mejora.

Es relevante como artefacto de investigación para experimentos de OCR de manuscritos históricos y como referencia reproducible (semilla fijada, predicciones de dev y log de entrenamiento incluidos) dentro de la serie exp42/exp45 de este autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC (según model card) |
| Parámetros totales | 88.496.664 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (manuscrito del dataset Pinkas, presumiblemente hebreo; no confirmado en la info) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ViT encoder con decodificación CTC («vit CTC reader») para lectura de líneas de texto manuscrito. Se parte del checkpoint preentrenado/adaptado `cyttic/exp45-vit-pinkas-pre-k3p-p1` y se ajusta finamente en el run `ft_k3p_P1_old_s42` con semilla 42 sobre 83 líneas reales de Pinkas distribuidas en 3 páginas del adaptador. Durante el entrenamiento se activa aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`.

Los datos provienen del *Pinkas Dataset* (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de registros manuscritos históricos. No se especifica la composición completa del dataset de entrenamiento, el número de tokens pasos vistos, ni si hubo fases de RLHF/DPO; para este tipo de modelo de OCR con CTC estos procedimientos no son habituales y no hay evidencia en la información disponible.

## Capacidades

- Reconocimiento de texto manuscrito línea a línea mediante decodificación CTC.
- Inferencia sobre páginas escaneadas tras preprocesado de contraste (el dev set se evaluó con «contrast-stretched»).
- Decodificación greedy para transcripción.
- Entrenamiento robusto con aumento de datos (script de augmentación incluido en el repo).
- Reproducibilidad: semilla fijada (42), predicciones de dev y log de entrenamiento presentes en el repo.
- Soporte de tool calling / function calling: no disponible (no es un LLM).
- Soporte de agentes: no disponible (no es un LLM).
- Capacidades multilingües: no disponibles / limitadas al dominio del dataset Pinkas.

## Casos de uso

- Transcripción de registros históricos (pinkas) para proyectos de archivística digital: el modelo está ajustado específicamente sobre líneas de este corpus, por lo que puede usarse como baseline en pipelines de digitalización de registros manuscritos.
- Investigación reproducible en OCR de manuscritos: la semilla fijada, el log de entrenamiento y las predicciones de dev (`dev_predictions.tsv`) permiten replicar el experimento y servir de punto de partida para comparativas.
- Ajuste de un sistema OCR corporativo para libros de actas manuscritas: la arquitectura CTC permite integrar la salida con sistemas de indexación posterior (búsqueda por línea o por página).
- Laboratorio de comparación de aumentos de datos: el script de aumento incluido permite medir el impacto de augmentations sobre el CER/WER en un conjunto de dev controlado.
- Base para transfer learning a otros corpus manuscritos: el checkpoint preentrenado `exp45-vit-pinkas-pre-k3p-p1` puede reutilizarse como inicialización para nuevos dominios.
- Evaluación de límites de OCR en manuscritos con CER alto: con CER 0,2317 y WER 0,6765, es adecuado para estudios de error (análisis cualitativo de confusiones en decodificación greedy).

## Benchmarks y rendimiento

Datos publicados en la model card (dev set de 3 páginas, 108 líneas, contraste extendido, greedy):

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,2317 |
| Dev (3 páginas, 108 líneas) | WER | 0,6765 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K no aplican a este modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repo ocupa 0,4 GB en `safetensors`, por lo que la inferencia en fp32 de 88,5 M de parámetros requeriría del orden de 0,4 GB solo para pesos (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no disponible.
- ¿Cabe en consumer GPU? Por tamaño de pesos (decenas de millones de parámetros), previsiblemente sí en GPUs consumer y potencialmente en CPU, aunque no hay confirmación en la info.
- Opciones de despliegue: no disponible (no hay referencias a vLLM, llama.cpp, Ollama o TGI; al ser un ViT/CTC, los runners habituales de LLM no son aplicables).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado comparativas con otros modelos de OCR de manuscritos (p. ej. TrOCR, Kraken, Calamari u otros modelos de la serie exp del propio autor), y no se dispone de datos de benchmarks comparables en la información suministrada.

## Limitaciones y advertencias

- Rendimiento bajo en dev: CER 0,2317 y WER 0,6765 con decodificación greedy y contraste extendido; puede degradarse con otros preprocesados.
- Entrenamiento muy reducido: solo 83 líneas reales de 3 páginas del adaptador; riesgo de sobreajuste severo al dominio Pinkas.
- Sin datos sobre idiomas soportados: la tarjeta no declara explícitamente el idioma, aunque el dominio Pinkas es manuscrito histórico; no asumir cobertura multilingüe.
- Alucinación de texto en transcripciones: la decodificación CTC greedy puede producir caracteres erróneos en regiones ambiguas; se recomienda umbral de confianza y revisión humana.
- Licencia MIT del artefacto: permitiría uso comercial del modelo, pero el dataset Pinkas está bajo CC-BY-4.0 y requiere atribución de los autores (Rabaev, Kurar Barakat, El-Sana), condición a verificar en el uso final.
- Estado de repositorio: 0 descargas y 0 likes en el momento de la consulta; artefacto de investigación sin validación externa conocida.
- No es un modelo de lenguaje: no soporta tool calling, agentes, razonamiento multi-paso ni generación condicionada por instrucciones.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-k3p-p1-old
- Checkpoint de partida: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-k3p-p1
- Dataset Pinkas: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — sin URL directa proporcionada en la información.
