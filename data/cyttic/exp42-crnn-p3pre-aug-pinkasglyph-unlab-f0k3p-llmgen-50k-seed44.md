# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44

## Resumen

`exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44` es un modelo de reconocimiento óptico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, publicado por el usuario `cyttic` en Hugging Face. No es un modelo de lenguaje generativo pese a las etiquetas del repositorio: se trata de un lector de líneas de texto entrenado sobre glifos manuscritos hebreos del dataset Pinkas, orientado al reconocimiento de escritura histórica.

El modelo se entrena desde cero con el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k` y aumento de datos activado (`pinikas_augment.py`), en la variante experimental `letters_f0_pre_s44` con semilla 44. El checkpoint corresponde al experimento 42 del "Pinkas pilot", con validación sobre tres páginas de desarrollo (108 líneas) donde obtiene un CER de 0,3024 y un WER de 0,8411 en decodificación greedy.

Es relevante ahora por su nicho muy específico: la transcripción automática de manuscritos hebreos históricos del corpus Pinkas, un problema de OCR de bajo recurso donde los modelos generalistas de visión-lenguaje rinden mal. Con 5,3 millones de parámetros, el modelo es extremadamente ligero y puede ejecutarse en CPU, lo que facilita su integración en pipelines de digitalización de archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR, no de lenguaje; procesa lineas de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre texto manuscrito hebreo de Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,0 GB segun metadatos del Hub) |

## Arquitectura y entrenamiento

La arquitectura es una CRNN: un extractor de características convolucional seguido de capas recurrentes y una cabeza CTC que permite alinear secuencias de caracteres sin segmentación previa. El entrenamiento parte de cero ("pretrain from scratch") para el experimento `letters_f0_pre_s44`, con la variante de aumento A1 (fold de rotación 0) definida en `pinikas_augment.py`.

Los datos proceden de dos fuentes: el conjunto sintético `cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k` como corpus principal de entrenamiento y el dataset Pinkas (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0) para dividir en tres páginas de desarrollo y páginas held-out (Page 127_1, 122_2, 113_2, 121_1, 114_2, 116_1). No se dispone de información sobre número de tokens, composición exacta del dataset ni si hubo fases de RLHF o DPO, algo esperable en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito hebreo en líneas de imagen mediante decodificación CTC.
- Salida de transcripción secuencial (caracteres o etiquetas) a partir de una imagen de entrada.
- Entrenado con aumento de datos (rotación y otras transformaciones A1), por lo que presenta cierta robustez a variaciones geométricas.
- Capacidad de ajuste fino sobre nuevas páginas del corpus Pinkas.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión general: es un lector especializado.

## Casos de uso

- Digitalización de archivos históricos: el modelo puede transcribir líneas de manuscritos hebreos de los siglos XVII-XIX del corpus Pinkas para construir bases de datos consultables, aprovechando su entrenamiento específico sobre glifos de ese dominio.
- Ajuste fino por institución: con solo 5,3 millones de parámetros, es viable reentrenar sobre lotes de páginas propias en una GPU de consumo o incluso en CPU para adaptar el lector a un escriba concreto.
- Etiquetado asistido de corpus: integrar el modelo como proponente de transcripciones para que un paleógrafo corrija en lugar de transcribir desde cero, con el CER de ~0,30 como punto de partida en datos de desarrollo.
- Investigación en OCR histórico: servir de línea base reproducible (semilla 44 fija) para comparar arquitecturas CRNN frente a modelos de visión-lenguaje en el benchmark Pinkas.
- Pipelines de bajo recurso: al ser un modelo de 5,3 millones de parámetros y formato safetensors, puede desplegarse en entornos sin GPU para procesar grandes volúmenes de imágenes por lotes.
- Componente dentro de un sistema mayor: usar la salida CTC como entrada para un modelo de lenguaje que corrija y normalice la transcripción, reduciendo el WER de partida (0,8411 en desarrollo).

## Benchmarks y rendimiento

| Modelo | Split | Metrica | Valor |
|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy | CER | 0.3024 |
| exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44 | 3 paginas de desarrollo, 108 lineas, contraste estirado, greedy | WER | 0.8411 |

No se han publicado resultados de benchmarks comparativos adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en fp32 dado el tamaño de 5,3 millones de parámetros; no requiere GPU.
- GPU recomendadas: cualquier GPU moderna (RTX 3090, RTX 4090, A100, H100) si se desea acelerar el procesamiento por lotes, pero el modelo está pensado para ejecutarse en CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en entornos sin GPU.
- Opciones de despliegue: al ser safetensors de una CRNN, la inferencia normalmente se implementa con PyTorch o ONNX Runtime; no se ha confirmado soporte de vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje y no encajan con este formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44 | 5,33 M | no disponible (OCR por lineas) | CER 0,3024 / WER 0,8411 en dev | MIT | Hugging Face (cyttic) |
| Otros runs exp42 del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Modelos OCR generalistas (p. ej. TrOCR) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no verificado |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas. Los modelos comparables más cercanos serían otras arquitecturas OCR entrenadas sobre el dataset Pinkas, que no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en términos absolutos: CER de 0,3024 y WER de 0,8411 sobre las tres páginas de desarrollo indican que la transcripción aún requiere corrección humana para uso productivo.
- Métrica obtenida sobre un conjunto de desarrollo muy pequeño (108 líneas), lo que limita la generalización estadística de las cifras.
- Dominio restringido: entrenado sobre glifos sintéticos y manuscritos hebreos del corpus Pinkas; no se espera buen rendimiento en otros idiomas, escrituras o impresos.
- Riesgo de alucinación/corrupción en decodificación CTC: puede insertar caracteres o etiquetas espurias en zonas de bajo contraste o ruido.
- Licencia MIT del checkpoint, pero los datos de evaluación (Pinkas) están bajo CC-BY-4.0, por lo que su uso debe atribuirse correctamente.
- Las páginas held-out del trained son parte del experimento; no se debe asumir que la evaluación cubra esos ficheros.
- No se documentan sesgos (modelo no generativo), pero la calidad depende fuertemente del tipo de escriba y del proceso de contraste aplicado a las imágenes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-unlab-f0k3p-llmgen-50k-seed44
- Dataset sintético de entrenamiento: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-unlab-f0k3p-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019): https://zenodo.org/ (referencia Zenodo 2019, CC-BY-4.0)
- Repositorio del autor en Hugging Face: https://huggingface.co/cyttic
