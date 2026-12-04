# cyttic/exp42-crnn-p0ft-k1p-seed44

## Resumen

exp42-crnn-p0ft-k1p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por el usuario cyttic dentro de una serie de experimentos denominada "Pinkas pilot (exp42)". Se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, especializada en la lectura de líneas de texto manuscrito del corpus Pinkas, un conjunto de documentos históricos hebreos. El modelo parte de un ajuste fino (*fine-tuning*) sobre el checkpoint previo `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`, con semilla 44.

El modelo es de tamaño muy reducido: 5.329.926 parámetros totales en formato safetensors, lo que lo sitúa en la categoría de modelos ligeros aptos para inferencia en CPU o GPU de consumo. No es un modelo de lenguaje generativo, sino un sistema de visión por computador orientado a la transcripción de imágenes de líneas manuscritas, por lo que sus capacidades se limitan al reconocimiento de caracteres y palabras sobre el dominio específico del corpus Pinkas.

Su relevancia es acotada y experimental: los resultados reportados en la propia model card son modestos (CER 0,6232 y WER 0,9981 sobre 3 páginas de desarrollo con 108 líneas), lo que indica que el modelo se encuentra en una fase temprana de entrenamiento y no está listo para producción. Resulta de interés para investigadores que trabajen en HWR histórico, en particular sobre documentos hebreos manuscritos, y como punto de partida reproducible dentro de la serie exp42.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificación CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a escritura manuscrita hebrea del corpus Pinkas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con salida CTC, el esquema clásico para reconocimiento de texto en imágenes: una pila de capas convolucionales extrae características visuales de la imagen de la línea manuscrita, una capa recurrente modela la secuencia de rasgos y una cabeza de clasificación con pérdida CTC produce la transcripción alineada sin necesidad de segmentación explícita a nivel de carácter. El nombre del run (`crnn_p0ft_k1_s44`) indica que se trata de un *fine-tuning* de fase 0 con semilla 44.

El entrenamiento se realizó a partir del checkpoint `cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y utilizó 12 líneas reales del corpus Pinkas procedentes de 1 página de adaptación. Los datos provienen del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0). El conjunto de desarrollo empleado para evaluar consta de 3 páginas y 108 líneas, con contraste estirado y decodificación voraz (*greedy*). No se detalla en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si se aplicaron técnicas de aumento de datos más allá del estiramiento de contraste.

## Capacidades

- Reconocimiento de líneas de texto manuscrito hebreo del corpus Pinkas mediante decodificación CTC.
- Transcripción de imágenes de líneas manuscritas a secuencia de caracteres.
- Ajuste fino sobre un modelo base previo de la misma serie experimental.
- No dispone de generación de texto libre, razonamiento, código ni matemáticas.
- No soporta *tool calling* ni *function calling*.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- Capacidades multilingües no documentadas; el dominio declarado es el corpus Pinkas.
- No incorpora modo de razonamiento (*thinking*), visión general, audio ni otras modalidades.

## Casos de uso

- Investigación en HWR histórico: servir como punto de partida reproducible para experimentos de reconocimiento de escritura manuscrita hebrea sobre el corpus Pinkas, dado que el autor publica resultados, predicciones de desarrollo y log de entrenamiento.
- Reproducción de experimentos: el modelo incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, lo que permite replicar la evaluación con decodificación voraz sobre las 3 páginas de desarrollo.
- Análisis de líneas manuscritas en archivos históricos: uso experimental para transcribir líneas de documentos tipo Pinkas, siempre con revisión humana dado el elevado CER.
- Línea base para comparativas: al ser un modelo de 5,3 M de parámetros, sirve como referencia ligera frente a modelos CRNN mayores o enfoques transformer en tareas de reconocimiento de texto manuscrito.
- Docencia y prototipado: su reducido tamaño permite ejecutarlo en equipos modestos para demostrar el funcionamiento de una pipeline CRNN + CTC en clases o talleres.
- Preentrenamiento para ajuste posterior: puede emplearse como inicialización para *fine-tuning* sobre otros subconjuntos del corpus Pinkas o documentos manuscritos similares.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de desarrollo del propio autor:

| Conjunto | Métrica | Valor |
|---|---|---|
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | CER | 0,6232 |
| Dev (3 páginas, 108 líneas, contraste estirado, greedy) | WER | 0,9981 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para 5,3 M de parámetros; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU moderna (RTX 3060, RTX 4090, A100, H100) es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en todas las GPU actuales e incluso en sistemas integrados.
- Opciones de despliegue: no se documentan frameworks específicos; al ser un CRNN con pesos safetensors, requeriría cargar la arquitectura correspondiente en PyTorch u otro framework compatible. No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo pertenece a una serie experimental privada del autor (`cyttic/exp42-*`) y no se han publicado comparativas con otros sistemas de HWR del corpus Pinkas en la información disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0ft-k1p-seed44 | 5.329.926 | no aplica | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en desarrollo: CER de 0,6232 y WER de 0,9981 indican que la transcripción es en gran medida incorrecta a nivel de palabra; no es apto para producción sin un entrenamiento adicional sustancial.
- Entrenamiento con solo 12 líneas reales de 1 página de adaptación: riesgo alto de sobreajuste y escasa generalización.
- Dominio muy restringido: manuscrito hebreo del corpus Pinkas; no se documenta su comportamiento en otros idiomas, tipografías o documentos.
- Sesgos conocidos: no documentados, pero al entrenarse sobre un corpus histórico concreto puede heredar sesgos de ese material.
- Riesgo de alucinación: en el contexto de HWR, se traduce en sustituciones, omisiones e inserciones de caracteres, especialmente con el CER reportado.
- Restricciones de licencia: MIT para el modelo; los datos Pinkas subyacentes son CC-BY-4.0, por lo que debe respetarse la atribución correspondiente.
- Caveat para producción: no se han publicado métricas en conjuntos de test independientes, ni latencias, ni guías de despliegue; el modelo debe considerarse experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k1p-seed44
- Checkpoint base del ajuste fino: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible; referencia bibliográfica citada en la model card.
