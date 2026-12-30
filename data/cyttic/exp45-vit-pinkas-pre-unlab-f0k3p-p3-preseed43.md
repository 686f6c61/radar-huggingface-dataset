# cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43

## Resumen

`exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43` es un modelo de vision transformer (ViT) con cabecera CTC para reconocimiento optico de texto manuscrito (lector CTC). Lo publica el autor `cyttic` en el marco de su linea de experimentos "Pinkas pilot" (exp42), concretamente la ejecucion `pre_unlab-f0k3p_P3_ps43` con semilla 43 y entrenamiento desde cero sobre un conjunto sintetico de 50.000 muestras de glifos hebreos (`cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`).

El modelo esta orientado a la lectura de lineas de texto manuscrito hebreo del dataset Pinkas (documentos historicos de registro comunitario, en escritura hebrea cursiva). Cuenta con 88.496.664 parametros en el checkpoint publicado (tamano de repo 0,4 GB en safetensors) y no incorpora un tokenizador de texto generativo: la salida es una secuencia de caracteres decodificada a partir de la cabecera CTC.

Es relevante principalmente como pieza de investigacion reproducible sobre preentrenamiento con datos sinteticos para HTR (handwriting text recognition) en hebreo, un idioma y una escritura con escasez de datos etiquetados. En la particion de desarrollo indicada (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) reporta CER 0,3317 y WER 0,8788, cifras que reflejan un rendimiento preliminar de "pilot" y no un estado listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (ViT) con cabecera CTC para reconocimiento de lineas manuscritas (HTR) |
| Parametros totales | 88.496.664 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision por lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors) |
| Idiomas soportados | hebreo (escritura manuscrita del corpus Pinkas); no se declara lista formal de idiomas en el Hub |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un "vit CTC reader": un backbone de tipo vision transformer que procesa la imagen de una linea de texto y una cabecera de Connectionist Temporal Classification que emite la transcripcion a nivel de caracter, sin necesidad de alineacion previa entre imagen y texto. El entrenamiento se hace *from scratch* (sin inicializar desde un checkpoint preexistente), con semejanza de configuracion en el experimento exp42 y semilla 43.

Los datos de partida son una coleccion sintetica generada por un modelo de lenguaje (`cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k`, 50.000 muestras) sobre glifos hebreos del dominio Pinkas. El entrenamiento usa aumentos de datos activados en tiempo de ejecucion (`exp42_pinkas/pinkas_augment.py`), concretamente el "A1 rotation fold 0". Las paginas reservadas para evaluacion (held-out) son: pinkas:Page 127_1, pinkas:Page 122_2, pinkas:Page 113_2, pinkas:Page 121_1, pinkas:Page 114_2 y pinkas:Page 116_1. La particion de desarrollo consta de 3 paginas y 108 lineas. No se informa del numero exacto de tokens/imagenes de entrenamiento ni de la composicion detallada del dataset, ni de fases de RLHF o DPO (no aplican a un lector CTC). Tampoco se indican innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en lineas recortadas de documentos historicos (dominio Pinkas).
- Transcripcion a nivel de caracter mediante decodificacion CTC (greedy en la evaluacion reportada).
- Aprendizaje representacional de glifos hebreos generados sinteticamente (entrenamiento from scratch sobre datos sinteticos).
- Prepocesamiento de imagen sensible al contraste: la evaluacion de desarrollo aplica "contrast-stretched" antes de la inferencia.
- No se declara soporte de generacion de texto libre, codigo, matematicas, tool calling, agentes, visión generalizada, audio ni modo "thinking".
- Capacidades multilingues: no disponibles; el modelo esta especializado en hebreo manuscrito.

## Casos de uso

- Digitalizacion de archivos historicos comunitarios (Pinkas): segmentar paginas en lineas y pasar cada linea por el lector CTC para obtener transcripciones iniciales que luego un revisor corrige; adecuado porque el modelo se entreno precisamente sobre glifos del dominio Pinkas.
- Generacion de pseudo-etiquetas para datos no etiquetados: usar el modelo para inferir transcripciones aproximadas sobre el conjunto de paginas "unlab" y realimentar un ciclo de entrenamiento semiautomatico.
- Investigacion reproducible en HTR: sirve de linea base (CER 0,3317 / WER 0,8788 en dev) para comparar variantes de arquitectura, aumentos (A1 rotation fold 0) o conjuntos sinteticos.
- Evaluacion de tecnicas de aumentacion de datos: el script `pinkas_augment.py` y el fold 0 permiten medir el impacto de la rotacion y del estirado de contraste en el CER.
- Prototipado de lectura de glifos hebreos en herramientas academicas de transcripcion, como paso previo a un reentrenamiento con datos reales etiquetados.
- Analisis de errores documental: el repo incluye `dev_predictions.tsv` y `results.json`, utiles para construir estudios de confusion de caracteres y guiar mejoras del dataset sintetico.

## Benchmarks y rendimiento

| Metrica | Particion | Valor |
|---|---|---|
| CER | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | 0,3317 |
| WER | Dev (3 paginas, 108 lineas, contrast-stretched, greedy) | 0,8788 |

No se han publicado resultados de benchmarks comparativos con otros modelos HTR en la informacion disponible. El unico rendimiento reportado es el de desarrollo anterior; no hay evaluacion en la particion held-out (pinkas:Page 127_1, 122_2, 113_2, 121_1, 114_2, 116_1) en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35-0,4 GB en FP32 por los 88,5 M de parametros; en FP16/BF16 en torno a 0,2 GB. El checkpoint en safetensors ocupa ~0,4 GB.
- GPU recomendadas: cualquier GPU con >1 GB de VRAM es suficiente, dado el tamano del modelo (GTX 1650, RTX 3060, T4, L4, A10, A100 o H100).
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; tambien podria ejecutarse en CPU con latencia mayor.
- Opciones de despliegue: al ser un ViT con safetensors, es desplegable con PyTorch/Transformers si el autor expone la arquitectura, o con inferencia directa via `safetensors`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican al no ser un modelo generativo autoregresivo).
- Latencia y throughput estimados: no disponibles; no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / dominio | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43 | 88,5 M | vision por lineas, dominio Pinkas (hebreo) | CER 0,3317 / WER 0,8788 (dev) | MIT | Hugging Face |
| Otros HTR sobre Pinkas (Rabaev et al., 2019) | no disponible | mismo corpus | no disponible en la informacion | dataset CC-BY-4.0 | Zenodo |
| Modelos ViT-CRNN/CTC genericos para HTR | no disponible | multi-dominio | no disponible | variable | variable |

No se dispone de datos numericos de comparativa directa en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento preliminar: CER 0,3317 y WER 0,8788 en desarrollo indican un modelo experimental ("pilot"), no apto para transcripcion automatica sin revision humana.
- Evaluacion limitada: solo 3 paginas y 108 lineas de desarrollo; no hay resultados en el conjunto held-out declarado.
- Sesgo de dominio: entrenado sobre glifos sinteticos generados por LLM y un fold de aumentacion concreto (A1 rotation fold 0); puede degradarse con variaciones de estilo, tinta, papel o calidad no representadas.
- Dependencia del preprocesamiento: la evaluacion usa estirado de contraste; el rendimiento fuera de ese pipeline no esta garantizado.
- Alcance restringido a hebreo manuscrito en lineas recortadas; no hay segmentacion de paginas ni lectura multi-columna documentada.
- Riesgo de confusion tipica de CTC (inserciones, borrados, repeticiones) en escritura cursiva hebrea; el WER alto sugiere errores a nivel de palabra relevantes.
- Licencia MIT: uso comercial permitido, pero el dataset de origen (Pinkas, Zenodo 2019) es CC-BY-4.0 y exige atribucion.
- Sin informacion sobre cuantizaciones, latencias ni pruebas de robustez; ademas, el modelo tiene 0 descargas y 0 likes en el Hub, lo que refleja ausencia de validacion externa.
- No se describe un tokenizador ni plantilla de chat: no debe tratarse como modelo generativo general.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3-preseed43
- Dataset sintetico referenciado: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k (mencionado en la model card)
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (sin DOI especifico en la model card)
