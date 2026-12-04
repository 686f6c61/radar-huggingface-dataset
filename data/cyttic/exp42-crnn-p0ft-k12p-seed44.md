# cyttic/exp42-crnn-p0ft-k12p-seed44

## Resumen

exp42-crnn-p0ft-k12p-seed44 es un modelo de reconocimiento óptico de escritura manuscrita (OCR/HWR) desarrollado por cyttic dentro del proyecto experimental exp42, orientado a la transcripción de texto en hebreo manuscrito sobre el corpus histórico Pinkas. No es un modelo de lenguaje generativo: se trata de una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenada específicamente para leer líneas de texto de documentos manuscritos digitalizados. El modelo parte de un checkpoint previo del mismo autor (`cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k`) y se ha ajustado con 326 líneas reales del corpus Pinkas correspondientes a 12 páginas adaptadas, con semilla 44.

El modelo es relevante para la comunidad de humanidades digitales y preservación documental porque aborda una tarea de nicho con muy pocos recursos: la lectura automática de manuscritos hebreos históricos. Con 5,3 millones de parámetros, es un modelo muy ligero que puede ejecutarse en CPU o en GPU de consumo, lo que lo hace accesible para proyectos de digitalización de archivos. Su licencia MIT permite uso comercial sin restricciones.

Los resultados reportados por el autor en el conjunto de desarrollo son modestos: CER de 0,2157 y WER de 0,6363 sobre 3 páginas y 108 líneas con contraste realzado y decodificación greedy. Esto indica que el modelo es un prototipo de investigación más que una herramienta de producción lista para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de lineas, no de contexto textual) |
| Tipos de cuantizacion | no disponible; pesos en safetensors (fp32/fp16 presumiblemente) |
| Idiomas soportados | hebreo manuscrito historico (corpus Pinkas); no se declaran otros idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificación CTC, el esquema clásico para reconocimiento de texto en imágenes: capas convolucionales que extraen características visuales de la línea de texto, seguidas de capas recurrentes que modelan la secuencia temporal y una cabeza de salida CTC que produce la transcripción sin necesidad de alineación carácter a carácter. El modelo se inicializa desde el checkpoint `exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k` y se ajusta con 326 líneas reales del corpus Pinkas de 12 páginas adaptadas.

El conjunto de datos de ajuste fino es el Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, licencia CC-BY-4.0), un corpus de manuscritos hebreos históricos. El entrenamiento se realizó con semilla 44. No se especifican en la información disponible el número de tokens, la composición detallada del dataset, ni si hubo técnicas de aumento de datos adicionales más allá del realce de contraste aplicado en la evaluación. El repositorio incluye `results.json`, `dev_predictions.tsv` y el log de entrenamiento, que permiten reproducir y auditar el proceso.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo histórico: transcribe líneas de documentos del corpus Pinkas a texto digital.
- Decodificación CTC greedy: produce secuencias de caracteres alineadas con la imagen de entrada.
- Ajuste fino sobre dominio específico: especializado en el estilo caligráfico y las condiciones de digitalización del corpus Pinkas.
- Ejecución ligera: 5,3 M de parámetros permiten inferencia en CPU o GPU de consumo.
- No soporta tool calling ni function calling: no es un modelo de lenguaje generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles; el modelo está entrenado exclusivamente para hebreo manuscrito del corpus indicado.
- No dispone de modo thinking, visión general, audio ni otras capacidades multimodales más allá del reconocimiento de imagen de texto.

## Casos de uso

- Digitalización de archivos históricos hebreos: el modelo puede transcribir líneas de manuscritos del corpus Pinkas para proyectos de preservación documental, aprovechando su ajuste específico al estilo caligráfico de ese corpus.
- Investigación en humanidades digitales: permite generar transcripciones preliminares de documentos históricos que investigadores pueden revisar y corregir manualmente, reduciendo el esfuerzo de transcripción manual.
- Prototipado de pipelines OCR para escrituras no latinas: sirve como punto de partida para experimentos de reconocimiento de escritura manuscrita en hebreo, dado su tamaño reducido y licencia permisiva.
- Evaluación comparativa de arquitecturas CRNN-CTC: el repositorio incluye predicciones de desarrollo y log de entrenamiento, lo que facilita la comparación con otras variantes del proyecto exp42.
- Despliegue en entornos con recursos limitados: con 5,3 M de parámetros, puede ejecutarse en CPU o en GPU de consumo para procesar lotes de imágenes de líneas de texto.
- Reproducción de experimentos: la semilla 44 y los artefactos incluidos permiten reproducir el ajuste fino y verificar los resultados reportados.
- Generación de datos de entrenamiento: las transcripciones automáticas pueden servir como pseudoetiquetas para ampliar corpus de entrenamiento tras revisión humana.

## Benchmarks y rendimiento

Los únicos datos disponibles son los reportados por el autor en el conjunto de desarrollo (3 páginas, 108 líneas, contraste realzado, decodificación greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,2157 |
| WER (Word Error Rate) | 0,6363 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste realzado |
| Decodificacion | greedy |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB con pesos en fp32 (5,3 M de parámetros equivalen a unos 21 MB en fp32); en la práctica, el cuello de botella es la imagen de entrada, no el modelo.
- GPU recomendadas: cualquier GPU moderna sirve; no se requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 1 GB de VRAM; también funciona en CPU.
- Opciones de despliegue: al ser un modelo CRNN con pesos safetensors, requiere un script de inferencia propio (PyTorch) o un wrapper específico; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por línea en GPU y decenas de milisegundos en CPU, aunque no hay datos confirmados.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (CRNN-CTC para hebreo manuscrito histórico) con los que establecer una comparación rigurosa de parámetros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Rendimiento limitado: CER de 0,2157 y WER de 0,6363 sobre el conjunto de desarrollo indican que aproximadamente una de cada cinco letras y dos de cada tres palabras se transcriben incorrectamente; no es apto para producción sin revisión humana.
- Especialización estrecha: entrenado únicamente con 326 líneas de 12 páginas del corpus Pinkas; probablemente no generaliza bien a otros manuscritos, estilos caligráficos o condiciones de digitalización distintas.
- Evaluación sobre conjunto de desarrollo: los resultados reportados corresponden a 3 páginas de desarrollo, no a un conjunto de test independiente, por lo que pueden estar optimistas.
- Dependencia del preprocesado: la evaluación se realizó con contraste realzado; el rendimiento puede degradarse con imágenes sin ese preprocesado.
- Sin datos sobre sesgos: no se ha publicado información sobre sesgos en la información disponible, aunque al ser un modelo OCR los sesgos se manifiestan como errores sistemáticos en determinados estilos de escritura.
- Riesgo de alucinación: en modelos CTC el riesgo se traduce en sustituciones, inserciones y omisiones de caracteres, no en texto inventado libremente, pero igualmente requiere validación.
- Licencia MIT: permite uso comercial sin restricciones, pero el corpus de entrenamiento (Pinkas Dataset) tiene licencia CC-BY-4.0, lo que puede requerir atribución en productos derivados.
- Sin soporte de la comunidad: 0 descargas y 0 likes en el momento de la consulta; no hay garantía de mantenimiento ni soporte.
- No es un modelo de lenguaje: no debe esperarse generación de texto libre, razonamiento ni conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0ft-k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-human10bi-hhdgeom-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat, El-Sana): no se dispone de URL directa en la información proporcionada; referencia bibliográfica citada en la model card.
