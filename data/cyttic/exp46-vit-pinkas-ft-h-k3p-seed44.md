# cyttic/exp46-vit-pinkas-ft-h-k3p-seed44

## Resumen

`cyttic/exp46-vit-pinkas-ft-h-k3p-seed44` es un modelo de visión por computador afinado para reconocimiento de texto manuscrito (OCR/handwriting recognition) sobre el dataset Pinkas, desarrollado por el usuario `cyttic`. Se trata de un ViT (*Vision Transformer*) con cabeza CTC (Connectionist Temporal Classification) que actúa como "lector" de líneas manuscritas, según indica la model card. El checkpoint es un ajuste fino (*finetune*) del modelo base `cyttic/exp46-vit-pre-hhd` con semilla 44.

El modelo se entrenó con 83 líneas reales del dataset Pinkas (documentos históricos manuscritos en hebreo, según la fuente citada: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019, CC-BY-4.0) procedentes de 3 páginas de adaptación, aplicando aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). En el conjunto de desarrollo (3 páginas, 108 líneas, con estiramiento de contraste y decodificación greedy) obtiene un CER de 0,2321 y un WER de 0,6690.

Es relevante como ejemplo de experimento reproducible de OCR histórico con muy pocos datos (83 líneas de entrenamiento) y como checkpoint intermedio dentro de una serie de experimentos (`exp42`, `exp46`) del mismo autor. No hay información sobre arquitectura exacta, idiomas soportados ni benchmarks comparativos más allá de las métricas de desarrollo reportadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con cabeza CTC para lectura de líneas manuscritas (según model card) |
| Parametros totales | 88.496.664 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (dataset Pinkas: manuscrito histórico, presumiblemente hebreo según la fuente citada; no confirmado en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,4 GB; incluye además `results.json`, `dev_predictions.tsv` y log de entrenamiento) |

## Arquitectura y entrenamiento

La model card describe el modelo como un "vit CTC reader", es decir, un Vision Transformer que procesa imágenes de líneas de texto manuscrito y emite secuencias mediante una cabeza CTC. Los detalles concretos de la arquitectura (número de capas, dimensión de embeddings, resolución de entrada, tamaño de parches) no están disponibles en la información proporcionada.

El entrenamiento parte del checkpoint `cyttic/exp46-vit-pre-hhd` (run `ft_H_s44`, semilla 44) y se realiza sobre 83 líneas reales del dataset Pinkas extraídas de 3 páginas de adaptación. Se aplica aumento de datos en tiempo de entrenamiento mediante `exp42_pinkas/pinkas_augment.py`. No se reporta número de tokens, composición completa del dataset, ni si hubo RLHF/DPO (no aplica a una tarea OCR supervisada con CTC). La evaluación se hace sobre 3 páginas de desarrollo (108 líneas) con estiramiento de contraste y decodificación greedy, obteniendo CER 0,2321 y WER 0,6690.

## Capacidades

- Reconocimiento de texto manuscrito a nivel de línea (lectura de líneas completas, no detección).
- Salida de secuencias mediante decodificación CTC (greedy reportada en la evaluación).
- Tolerancia a variaciones mediante aumento de datos en entrenamiento (estiramiento de contraste, según la evaluación de dev).
- Capacidad multilingüe: no disponible; orientado al dominio Pinkas.
- Tool calling / function calling: no disponible (modelo de visión, no conversacional).
- Soporte de agentes / multi-step reasoning: no disponible.
- Capacidades especiales: no disponibles más allá de OCR con CTC.

## Casos de uso

- Digitalización de documentos históricos manuscritos: el modelo está entrenado y evaluado específicamente sobre líneas del dataset Pinkas, por lo que es adecuado para transcribir líneas de manuscritos de ese corpus (CER 0,2321 en dev).
- Investigación en OCR de bajo recurso: sirve como punto de partida reproducible (seed 44, 83 líneas) para experimentos de *fine-tuning* con pocos datos en colecciones manuscritas.
- Pipeline de anotación asistida: las predicciones de dev (`dev_predictions.tsv`) pueden usarse para preetiquetar líneas y reducir el coste de transcripción humana, con revisión posterior dado el WER de 0,6690.
- Benchmark interno de experimentos: como checkpoint de la serie `exp42`/`exp46` del autor, permite comparar configuraciones de aumento de datos y semillas sobre la misma métrica (CER/WER).
- Extracción de texto para búsqueda en archivos: transcripción preliminar de líneas para indexación aproximada, aceptando un CER alto y aplicando corrección humana o postprocesado.
- Transferencia a otros corpus manuscritos: partir de `exp46-vit-pre-hhd` o de este checkpoint para afinar con un pequeño conjunto de líneas etiquetadas de otra colección.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor | Notas |
|---|---|---|---|
| Dev (3 páginas, 108 líneas) | CER | 0,2321 | contraste estirado, decodificación greedy |
| Dev (3 páginas, 108 líneas) | WER | 0,6690 | contraste estirado, decodificación greedy |

No se han publicado resultados de benchmarks en la información disponible más allá de las métricas de desarrollo anteriores. No hay comparación con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 88,5 M de parámetros, en fp32 serían ~0,35 GB de pesos, en fp16 ~0,18 GB, más activaciones de imágenes (no cuantificado en la información disponible).
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con al menos unos pocos GB de VRAM debería poder ejecutarlo, pero no se confirma en la model card.
- Cabe en GPU de consumo: previsiblemente sí por el tamaño del checkpoint (0,4 GB de repo), aunque no se reporta hardware de entrenamiento ni de evaluación.
- Opciones de despliegue: no disponibles; el formato es safetensors, por lo que requiere un framework compatible (no se indica si hay GGUF u otras conversiones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de OCR manuscrito (por ejemplo, TrOCR, Kraken u otros), ni se conocen alternativas equivalentes dentro del mismo repositorio del autor más allá del checkpoint base `cyttic/exp46-vit-pre-hhd`.

## Limitaciones y advertencias

- Entrenado con muy pocos datos (83 líneas reales, 3 páginas de adaptación): alto riesgo de sobreajuste y de generalización limitada fuera del dominio Pinkas.
- Métricas de dev pobres en WER (0,6690): la transcripción a nivel de palabra es poco fiable; requiere revisión humana.
- CER de 0,2321 indica un error significativo a nivel de carácter; no apto para transcripción automática sin supervisión.
- Evaluación realizada con decodificación greedy y contraste estirado; el comportamiento con otras configuraciones de decodificación o preprocesado no se reporta.
- Idiomas soportados no disponibles explícitamente; la model card no confirma el alfabeto o idioma cubierto.
- Sin información sobre sesgos, alucinación o comportamiento fuera de distribución.
- Licencia MIT para los pesos, pero el dataset Pinkas citado es CC-BY-4.0: revisar las condiciones de atribución del corpus antes de uso derivado.
- Es un experimento nombrado `exp46` con seed 44: probablemente un checkpoint de investigación, no un modelo de producción, y no se indica pipeline de la librería de Hugging Face para inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp46-vit-pinkas-ft-h-k3p-seed44
- Modelo base citado: `cyttic/exp46-vit-pre-hhd` (no se proporciona URL directa, pero sigue el patrón `https://huggingface.co/cyttic/exp46-vit-pre-hhd`)
- Dataset citado: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0) — no se incluye URL en la información disponible
- Script de aumento de datos citado: `exp42_pinkas/pinkas_augment.py` (referencia interna de la model card, sin URL)
