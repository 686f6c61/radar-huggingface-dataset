# cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed44

## Resumen

`exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed44` es un checkpoint experimental del autor `cyttic` para reconocimiento de texto manuscrito (HTR) mediante un lector CTC basado en Vision Transformer (ViT). El modelo se ha afinado (finetune) a partir del checkpoint previo `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` con semilla 44, usando 108 lineas reales del corpus Pinkas repartidas en tres paginas fuente.

El checkpoint se enmarca en la serie de experimentos "Pinkas pilot (exp42)" del mismo autor, orientada a evaluar arquitecturas tipo ViT-CTC con un pipeline de aumento de datos en tiempo de entrenamiento (`exp42_pinkas/pinkas_augment.py`). Su relevancia es limitada: es un artefacto de investigacion con 0 descargas y 0 likes, sin model card completa, pensado para reproducir un experimento concreto sobre el dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019) bajo licencia MIT del checkpoint.

Los pesos ocupan unos 0,4 GB en formato `safetensors` y el Hub reporta 88.496.664 parametros totales. No se han publicado benchmarks comparativos ni especificaciones de contexto o idiomas, por lo que la informacion disponible es limitada y se detalla a continuacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con decodificacion CTC para reconocimiento de lineas manuscritas |
| Parametros totales | 88.496.664 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de reconocimiento por linea, no generativo textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (corpus manuscrito Pinkas; idioma no declarado) |
| Licencia | MIT |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento

El modelo es un lector CTC basado en ViT, entrenado para transcribir lineas manuscritas procedentes del dataset Pinkas. El checkpoint es un finetune de `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` con semilla 44, ejecutado con 108 lineas reales de tres paginas fuente y con el aumento de datos del script `exp42_pinkas/pinkas_augment.py` activado (configuracion `A1`, fold de rotacion 0).

Las paginas retenidas (`pinkas:Page 127_1`, `pinkas:Page 122_2`, `pinkas:Page 113_2`, `pinkas:Page 121_1`, `pinkas:Page 114_2`, `pinkas:Page 116_1`) quedan excluidas del entrenamiento. El conjunto de desarrollo consta de 3 paginas y 108 lineas, evaluadas con estirado de contraste y decodificacion greedy. El dataset fuente es *The Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019), publicado bajo CC-BY-4.0. No se indica en la informacion disponible si hubo post-entrenamiento con RLHF o DPO, ni el numero de tokens o imagenes totales vistas.

## Capacidades

- Reconocimiento de texto manuscrito (HTR) por linea mediante decoder CTC.
- Lectura de imagenes de paginas del corpus Pinkas con preprocesado de contraste y aumento por rotacion.
- Evaluacion con metricas CER y WER sobre el conjunto de desarrollo.
- No se documenta soporte de tool calling, function calling, agentes, modo razonamiento, vision general (fuera de OCR/HTR de lineas) ni capacidades multilingues.
- No se documenta generacion de texto libre, codigo ni matematicas.

## Casos de uso

- Investigacion en HTR historico: reproducir el experimento `ft_unlab-f0k3p_P3_old_s44` sobre el corpus Pinkas para comparar semillas y configuraciones de aumento de datos.
- Linea base para ablaciones: usar el checkpoint como referencia de CER (0,1648) y WER (0,5440) en el split de desarrollo de 108 lineas.
- Transcribir lineas de paginas Pinkas no vistas en entrenamiento, aplicando primero estirado de contraste y decodificacion greedy, tal como se describe en la model card.
- Validacion cruzada de checkpoints previos: comparar frente a `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` para medir el efecto del finetune con 108 lineas reales.
- Integracion en pipelines de OCR historico como componente de reconocimiento por linea, una vez segmentadas las lineas de la pagina.
- Auditoria de reproducibilidad: inspeccionar `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repositorio para verificar las metricas reportadas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0,1648 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0,5440 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con modelos de HTR alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 88,5 M de parametros y pesos en `safetensors` de ~0,4 GB, la inferencia en precision completa o media deberia caber holgadamente en GPUs de consumo, aunque no se especifica la precision de los pesos.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, una RTX 3060/4060 o superior es suficiente para inferencia puntual.
- Cabe en GPU de consumo: si, segun el tamano del checkpoint (0,4 GB), siempre que el preprocesado de imagen no exija resoluciones muy altas.
- Opciones de despliegue: no documentadas; el formato `safetensors` es compatible con PyTorch/Hugging Face `transformers` si la arquitectura ViT-CTC esta definida en el codigo del autor, no incluido en los metadatos. No se proporcionan pesos GGUF ni recetas para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tipo | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed44 | 88,5 M | HTR por linea (ViT + CTC) | CER 0,1648 / WER 0,5440 en dev | MIT | Hugging Face (0 descargas) |
| cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3 | No disponible | HTR por linea (checkpoint previo) | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos HTR de la literatura (p. ej. Kraken, Calamari) | No disponible | HTR por linea | No disponible en la informacion | Variable | Repositorios propios |

No se dispone de datos suficientes para una comparativa cuantitativa fiable con alternativas de la misma categoria; la tabla refleja unicamente lo encontrado en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenamiento con solo 108 lineas reales de tres paginas: riesgo alto de sobreajuste y de generalizacion limitada fuera del conjunto Pinkas.
- El WER de 0,5440 en desarrollo indica una tasa de error por palabra elevada, pese al CER relativamente contenido (0,1648).
- Las metricas reportadas se han obtenido con estirado de contraste y decodificacion greedy; otros preprocesados pueden degradar el rendimiento.
- No se documentan idiomas soportados ni composicion del dataset de preentrenamiento; no se garantiza el comportamiento fuera del dominio Pinkas.
- No hay informacion sobre sesgos, comportamiento en textos degradados ni robustez frente a variaciones de escritura.
- La licencia del checkpoint es MIT, pero el dataset fuente Pinkas es CC-BY-4.0: es necesario atribuir correctamente el corpus en cualquier uso derivado.
- No se incluye el codigo de la arquitectura ni del preprocesado en la informacion disponible; sera necesario localizar el repositorio del autor para ejecutar el modelo.
- Es un artefacto experimental de un autor individual con 0 descargas y 0 likes; no se recomienda su uso en produccion sin validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp45-vit-pinkas-ft-unlab-f0k3p-p3-old-seed44
- Checkpoint previo mencionado: `cyttic/exp45-vit-pinkas-pre-unlab-f0k3p-p3` (enlace directo no disponible en la informacion)
- Dataset: Rabaev, Kurar Barakat, El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), referencia textual en la model card; enlace directo no disponible en la informacion.
