# cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed44

## Resumen

El modelo `exp42-crnn-p0augft-aug-pinkasadapt-seed44`, publicado por el usuario cyttic, es un lector CRNN (red neuronal convolucional recurrente) con decodificacion CTC orientado al reconocimiento de texto manuscrito historico en el conjunto de datos Pinkas. Se trata de un ajuste fino (finetune) a partir de la variante `exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, entrenado con semilla 44 y con un regimen de aumento de datos (data augmentation) activo.

El modelo se ha entrenado sobre 564 lineas reales del conjunto Pinkas procedentes de 18 paginas adaptadas, y alcanza sobre el conjunto de desarrollo (3 paginas, 108 lineas, con estirado de contraste y decodificacion greedy) un CER de 0,1011 y un WER de 0,3423. Con 5.329.926 parametros de pesos completos, es un modelo compacto pensado para tareas concretas de transcripcion de manuscritos, no para proposito general.

Su relevancia radica en que este tipo de modelos de reconocimiento de texto manuscrito (HTR) permite digitalizar documentos historicos a bajo coste, sin depender de modelos OCR genericos. La licencia CC-BY-NC-SA-4.0 restringe su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red neuronal convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de linea de texto de entrada de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (manuscrito historico; el conjunto Pinkas es de texto en hebreo manuscrito) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un lector CRNN con decodificacion CTC, una arquitectura habitual en reconocimiento de texto manuscrito: capas convolucionales extraen caracteristicas visuales de la imagen de linea y capas recurrentes modelan la secuencia antes de la capa de clasificacion con CTC, que permite alinear la secuencia de caracteres sin segmentacion previa.

El entrenamiento parte del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` y se afina con 564 lineas reales de Pinkas correspondientes a 18 paginas adaptadas. Durante el entrenamiento se aplica aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. La semilla utilizada es 44. El conjunto de datos Pinkas proviene de Rabaev, Kurar Barakat y El-Sana, publicado en Zenodo en 2019 bajo licencia CC-BY-4.0. No se dispone de informacion sobre el numero total de tokens, la composicion completa del conjunto de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Reconocimiento de texto manuscrito a partir de imagenes de linea (HTR / ICR).
- Decodificacion CTC para alinear secuencias de caracteres sin segmentacion.
- Entrenamiento con datos especificos del corpus Pinkas (manuscrito historico).
- Aumento de datos aplicado en entrenamiento para mejorar la generalizacion.
- No hay evidencia en la informacion disponible de capacidad de generacion de texto libre, razonamiento, codigo o matematicas.

## Casos de uso

- Digitalizacion de manuscritos historicos del corpus Pinkas: el modelo esta afinado sobre lineas reales de esas paginas, por lo que se usa directamente para transcribir imagenes de linea procedentes de documentos del mismo tipo y dominio.
- Investigacion paleografica y linguistica: genera transcripciones de lineas manuscritas con un CER medido de 0,1011, utiles como punto de partida para anotacion humana o analisis filologico.
- Archivistica y bibliotecas digitales: integracion en un pipeline de escaneo y segmentacion de lineas para producir transcripciones automaticas revisables por humanos.
- Evaluacion de tecnicas de data augmentation: el modelo documenta el efecto de un regimen de aumento de datos concreto, sirviendo como referencia experimental reproducible (semilla 44, 18 paginas adaptadas).
- Baseline para adaptacion a dominios (domain adaptation): al ser un finetune sobre un checkpoint previo, sirve como punto de comparacion frente a otros run de la misma serie exp42.
- Generacion de conjuntos de datos etiquetados: las predicciones sobre paginas de desarrollo pueden usarse para preetiquetar y acelerar la anotacion manual.
- Prototipado educativo de arquitecturas CRNN+CTC sobre datos de acceso publico bajo CC-BY-4.0.

## Benchmarks y rendimiento

Datos de evaluacion reportados en la model card sobre el conjunto de desarrollo (3 paginas, 108 lineas, estirado de contraste, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER | 0,1011 |
| WER | 0,3423 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 5,3 millones de parametros, el modelo es lo suficientemente pequeño para ejecutarse en CPU y en GPU de gama de entrada; no obstante, esta observacion no aparece en la fuente y se indica unicamente como orientacion general.
- GPU recomendadas: no disponibles; no se especifican en la model card.
- GPU de consumo: no se especifica; por tamano del modelo es probable que quepa en cualquier GPU, pero el dato no esta confirmado en la fuente.
- Opciones de despliegue: no disponibles. El repositorio incluye `model.safetensors`, `results.json`, `dev_predictions.tsv` y el log de entrenamiento; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia de la serie, el checkpoint base es `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k`, pero no se han publicado sus metricas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0augft-aug-pinkasadapt-seed44 | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | Hugging Face (0 descargas) |
| cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k (base) | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos HTR comparables | no disponibles | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: no permite uso comercial y obliga a compartir las obras derivadas bajo la misma licencia.
- El ajuste fino se ha realizado con un numero reducido de lineas reales (564 lineas, 18 paginas) y semilla unica (44); la variabilidad entre semillas no esta documentada.
- Las metricas se han obtenido sobre 3 paginas de desarrollo con estirado de contraste y decodificacion greedy, por lo que pueden no reflejar el rendimiento con otros preprocesados o decodificaciones (beam search, por ejemplo).
- WER elevado en relacion con el CER (0,3423 frente a 0,1011), lo que indica sensibilidad en la segmentacion de palabras.
- El modelo esta especializado en lineas manuscritas del corpus Pinkas; no hay evidencia de generalizacion a otros corpus o idiomas.
- No se dispone de informacion sobre sesgos, tipos de cuantizacion ni datos de entrenamiento detallados.
- Riesgo de alucinacion y errores de transcripcion en caracteres poco frecuentes; en produccion se recomienda validacion humana.
- No se han publicado datos de latencia, throughput ni requisitos de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-pinkasadapt-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): https://zenodo.org/ (referencia publicada en la model card; no se aporta URL directa)
