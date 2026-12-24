# cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43

## Resumen

`optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43` es un modelo de reconocimiento óptico de escritura manuscrita (HTR) publicado por el usuario `cyttic` en Hugging Face. Se trata de un CRNN con decodificación CTC (bloques convolucionales seguidos de una BiLSTM de 3 capas, al estilo PyLaia) entrenado para leer líneas de texto manuscrito sobre el split HHD Option-B. El modelo forma parte de un barrido experimental de curvas de aprendizaje (`run lc_wgsaug_n100_s43`) en el que se afina un punto de partida preentrenado con solo 100 líneas de entrenamiento procedentes de 11 escritores.

Con 5.329.926 parámetros, es un modelo compacto orientado a investigación sobre eficiencia en datos y no a despliegue generalista. Su relevancia actual reside en que documenta un resultado reproducible —CER 0,1193 y WER 0,4888 sobre 955 líneas de test con decodificación greedy y entrada con contraste estirado— en un escenario de muy pocos datos, con aumento de datos activo y sin segunda fase de entrenamiento. No tiene pipeline declarado, cuenta con cero descargas y cero likes, por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN CTC (5 bloques convolucionales + BiLSTM de 3 capas, estilo PyLaia) |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de secuencia para líneas de imagen, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un CRNN de reconocimiento de líneas: cinco bloques convolucionales que extraen características de la imagen de entrada seguidos de una BiLSTM de tres capas que modela la secuencia y una cabeza CTC para la transcripción. El modelo deriva del preentrenamiento `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, sobre el que se ejecuta el experimento `lc_wgsaug_n100_s43` con semilla 43. El conjunto de entrenamiento para esta curva de aprendizaje se limita a 100 líneas procedentes de 11 escritores, seleccionados mediante subconjuntos anidados de escritores con `SUBSET_SEED 42`.

El mejor checkpoint se obtiene en la época 23 sobre un 20 % fijo de escritores de desarrollo, sin fase 2. El aumento de datos está activo durante el entrenamiento (`exp42_pinkas/pinkas_augment.py`). El split de datos utilizado es `cyttic/hhd-optionb-split`. El autor reporta la evaluación sobre 955 líneas de test con decodificación greedy y entrada con contraste estirado.

## Capacidades

- Reconocimiento de líneas de texto manuscrito mediante salida CTC.
- Transcripción a nivel de carácter (CER) y de palabra (WER) medible y reportada.
- Funcionamiento con muy pocos datos de entrenamiento (100 líneas, 11 escritores) gracias al preentrenamiento previo y al aumento de datos.
- Evaluación reproducible con artefactos incluidos (resultados y predicciones de test).
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modalidades de visión o audio más allá de la imagen de línea manuscrita.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en curvas de aprendizaje para HTR: el modelo sirve como punto de medida para estudiar cómo evoluciona el CER con 100 líneas y 11 escritores, permitiendo comparar estrategias de submuestreo de escritores con `SUBSET_SEED` fijo.
- Reproducción de experimentos de aumento de datos: al incluir los scripts de aumento (`pinkas_augment.py`) y los registros de entrenamiento, se puede replicar el efecto del augmentation sobre el CER en un conjunto de líneas manuscritas.
- Línea base para evaluación en el split HHD Option-B: con 955 líneas de test y predicciones publicadas (`test_predictions.tsv`), se usa como referencia contra la que medir modelos nuevos en el mismo reparto.
- Estudio de compactación de modelos HTR: con 5,3 millones de parámetros, es un candidato para analizar cuánto rendimiento se pierde al reducir la red a un tamaño desplegable en CPU.
- Validación de pipelines de preprocesado: el uso de entrada con contraste estirado y decodificación greedy permite probar variantes de normalización de imagen y medir su efecto directo en CER y WER.
- Análisis de sensibilidad a semilla y partición de escritores: la nomenclatura y los parámetros (`n100`, `s43`, `SUBSET_SEED 42`) permiten trazar comparaciones entre ejecuciones del mismo barrido.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| CER | 0,1193 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |
| WER | 0,4888 | Test de 955 líneas, decodificación greedy, entrada con contraste estirado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K y similares) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 5,3 millones de parámetros en safetensors, el modelo es muy pequeño, pero no se indican pesos por cuantización ni requisitos de memoria.
- GPU recomendadas: no disponibles; por tamaño, la inferencia cabría en cualquier GPU de consumo, aunque el autor no lo documenta.
- Cabe en GPU de consumo: previsiblemente sí, pero no se confirma en la información disponible.
- Opciones de despliegue: no se detallan en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43 | 5.329.926 | no disponible | CER 0,1193 / WER 0,4888 (955 líneas) | CC BY-NC-SA 4.0 | Hugging Face, 0 descargas |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k | no disponible | no disponible | no disponible | no disponible | Referenciado como preentrenamiento |
| Otros modelos HTR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada otros modelos de la misma categoría con datos verificables para una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial, exige atribución y obliga a compartir derivados con la misma licencia.
- Modelo de investigación con 0 descargas y 0 likes: sin validación comunitaria ni soporte declarado.
- El WER de 0,4888 es alto; el modelo está lejos de una precisión de producción en transcripción de palabras.
- Entrenado con solo 100 líneas de 11 escritores: probable sobreajuste al dominio y baja generalización a otros escritores o estilos.
- Resultados medidos únicamente con decodificación greedy y entrada con contraste estirado; no se documenta el comportamiento con otras condiciones de inferencia.
- No hay datos de sesgos, cobertura de idiomas, cuantización ni requisitos de hardware en la información disponible.
- Riesgo de alucinación no cuantificado; el pipeline no está declarado en el Hub.
- Los metadatos indican tamaño de repo 0,0 GB, lo que puede reflejar un problema de medición o una publicación incompleta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/optionb-crnn-lc-augpre-hhdft-aug-human10bi-llmgen-50k-n100-s43
- Split de datos referenciado: https://huggingface.co/cyttic/hhd-optionb-split
- Modelo preentrenado referenciado: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
