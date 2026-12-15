# cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43

## Resumen

`cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43` es un modelo OCR de reconocimiento de texto manuscrito basado en una red neuronal convolucional recurrente (CRNN) con cabeza CTC, desarrollado por el usuario `cyttic` en el marco de su proyecto "exp42" (denominado "Pinkas pilot"). El modelo se ha obtenido mediante fine-tuning del checkpoint `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, usando 12 líneas reales del dataset Pinkas y aumento de datos activado en tiempo de entrenamiento.

Su relevancia es acotada y experimental: se trata de un lector CTC especializado en transcripción de manuscritos históricos del dataset Pinkas (Rabaev et al., Zenodo 2019), no un modelo de lenguaje generativo. Con 5.329.926 parámetros, licencia MIT y formato safetensors, está pensado como pieza de un pipeline OCR, no como modelo de propósito general.

Los resultados reportados por el autor son modestos: CER 0.3811 y WER 0.8807 sobre 3 páginas de desarrollo (108 líneas, con contraste estirado y decodificación greedy). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB en los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + RNN) con cabeza CTC para reconocimiento de texto |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR, no secuencial de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema CRNN con decodificación CTC, una arquitectura clásica para reconocimiento de texto en imagen: un extractor convolucional procesa la imagen de la línea de texto y una capa recurrente modela la secuencia antes de la cabeza CTC, que permite alinear secuencia de imagen y transcripción sin segmentación explícita por carácter. El checkpoint es un fine-tuning de `cyttic/optionb-crnn-hhdonly-aug-s42` con semilla 43, entrenado sobre 12 líneas reales del dataset Pinkas correspondientes a 1 página adaptada.

El entrenamiento incorpora aumento de datos en tiempo de entrenamiento mediante el script `exp42_pinkas/pinkas_augment.py`. Los datos provienen del Pinkas Dataset (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, licencia CC-BY-4.0). No se detallan en la información disponible el número total de tokens/pasos, la composición completa del dataset ni si se empleó algún esquema de optimización adicional (RLHF, DPO u otros, que en un modelo OCR no serían de aplicación estándar).

## Capacidades

- Reconocimiento óptico de caracteres (OCR) sobre líneas de texto manuscrito histórico del dominio Pinkas.
- Decodificación CTC greedy (según los resultados reportados en dev).
- Procesamiento de imágenes con contraste estirado (preprocesado indicado en la model card).
- Fine-tuning específico de dominio sobre un checkpoint previo (`optionb-crnn-hhdonly-aug-s42`).
- Aumento de datos durante el entrenamiento (script `pinkas_augment.py`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Digitalización de manuscritos históricos: el modelo transcribe líneas de texto de documentos del dominio Pinkas, útil en proyectos de archivo y humanidades digitales que ya trabajen con ese corpus.
- Pipeline OCR de dos etapas: como lector de líneas tras un detector de líneas, el CRNN CTC convierte cada recorte en una transcripción, integrándose en un flujo clásico de reconocimiento documental.
- Investigación en reconocimiento de escritura histórica: sirve como checkpoint base para experimentos de fine-tuning con semillas y configuraciones de aumento de datos, dado el esquema reproducible (seed 43, script de augmentación).
- Evaluación comparativa de aumentación de datos: al derivar de `optionb-crnn-hhdonly-aug-s42`, permite medir el efecto de añadir 12 líneas reales y aumentar datos en el CER/WER de validación.
- Prototipado académico de OCR con presupuesto de cómputo bajo: con ~5,3 M de parámetros, puede ejecutarse en CPU o GPU modesta para pruebas de concepto.
- Extracción de texto en corpus patrimoniales con licencia abierta: al usar datos CC-BY-4.0 y publicar pesos bajo MIT, encaja en proyectos con requisitos de licencia permisiva.
- No es adecuado para OCR generalista ni para documentos fuera del dominio Pinkas sin reentrenamiento, dado su CER elevado (0.3811).

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (conjunto de desarrollo: 3 páginas, 108 líneas, contraste estirado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.3811 |
| WER (dev) | 0.8807 |
| Lineas de evaluacion | 108 |
| Paginas de evaluacion | 3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un modelo OCR y no de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 5.329.926 parámetros en safetensors, el peso en precisión completa ocuparía del orden de decenas de MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer (incluidas integradas o RTX de gama baja) debería ser suficiente.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: no se documentan frameworks concretos (vLLM, llama.cpp, Ollama, TGI no son aplicables a un CRNN CTC); el despliegue requeriría cargar los pesos safetensors con PyTorch y el código de inferencia del proyecto `exp42_pinkas`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el propio checkpoint base `cyttic/optionb-crnn-hhdonly-aug-s42` sería el comparable más directo (mismo autor, misma arquitectura CRNN CTC), pero no se han facilitado sus métricas en esta ficha.

| Modelo | Parametros | Contexto | CER dev | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-hhdaugft-aug-k1p-seed43 | 5.329.926 | no aplica (OCR) | 0.3811 | MIT | Hugging Face (0 descargas) |
| cyttic/optionb-crnn-hhdonly-aug-s42 | no disponible | no aplica (OCR) | no disponible | no disponible | Hugging Face |
| Otros lectores CRNN CTC para manuscritos | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento bajo en el conjunto de desarrollo: CER 0.3811 y WER 0.8807 indican que más de un tercio de los caracteres se reconocen incorrectamente, lo que limita su uso en producción sin postprocesado o reentrenamiento.
- Entrenamiento con muy pocos datos: solo 12 líneas reales de 1 página adaptada, lo que aumenta el riesgo de sobreajuste y de generalización pobre fuera del dominio Pinkas.
- Evaluación reducida: 3 páginas y 108 líneas de desarrollo, insuficiente para estimar el rendimiento real con fiabilidad estadística.
- Dependencia de preprocesado: los resultados reportados asumen contraste estirado; sin ese preprocesado el rendimiento puede degradarse.
- Sesgos conocidos: no disponibles, pero al entrenarse sobre un corpus histórico concreto puede heredar sesgos de estilo de escritura, época y autores del dataset Pinkas.
- Riesgo de alucinación: no aplica en el sentido de generación de lenguaje, pero sí existe riesgo de transcripciones incorrectas o caracteres espurios propios de la decodificación CTC greedy.
- Restricciones de licencia: los pesos son MIT, pero los datos de entrenamiento (Pinkas Dataset) son CC-BY-4.0, por lo que su uso debe respetar la atribución correspondiente.
- Caveat para producción: repositorio con 0 descargas y 0 likes, sin pipeline declarado ni idiomas especificados; se recomienda validar el checkpoint y el código de inferencia antes de integrarlo en cualquier flujo.
- No se documentan cuantizaciones ni formatos alternativos a safetensors, lo que puede complicar el despliegue en entornos sin PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-hhdaugft-aug-k1p-seed43
- Checkpoint base: https://huggingface.co/cyttic/optionb-crnn-hhdonly-aug-s42
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la información disponible.
