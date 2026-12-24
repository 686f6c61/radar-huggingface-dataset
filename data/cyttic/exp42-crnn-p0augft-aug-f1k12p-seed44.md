# cyttic/exp42-crnn-p0augft-aug-f1k12p-seed44

## Resumen

El modelo `exp42-crnn-p0augft-aug-f1k12p-seed44`, publicado por el usuario `cyttic` en Hugging Face, es un lector OCR basado en una red neuronal recurrente convolucional (CRNN) con decodificacion CTC, especializado en el reconocimiento de lineas de texto manuscrito del dataset Pinkas. Forma parte de una serie de experimentos (exp42) orientados al reconocimiento de escritura historica manuscrita, en este caso concreto mediante un ajuste fino (finetune) sobre el checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 44 y 374 lineas reales del dataset Pinkas procedentes de 12 paginas adaptadas.

El modelo tiene 5.329.926 parametros y se distribuye en formato safetensors bajo licencia CC-BY-NC-SA-4.0. Su relevancia es acotada: se trata de un checkpoint de investigacion de un pipeline experimental de OCR manuscrito, no de un modelo de proposito general. La model card reporta metricas de desarrollo (CER 0.1189 y WER 0.3964 sobre 3 paginas y 108 lineas) y documenta el uso de aumento de datos durante el entrenamiento (rotacion, fold 1) y un conjunto de paginas retenidas para evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de OCR por lineas, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (orientado a manuscrito del dataset Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con decodificacion CTC, un diseno clasico para reconocimiento de texto en imagen: una parte convolucional extrae caracteristicas de la imagen de la linea manuscrita y una parte recurrente modela la secuencia antes de la capa CTC que produce la transcripcion. El modelo se obtiene por ajuste fino del checkpoint `cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` con semilla 44, utilizando 374 lineas reales de Pinkas procedentes de 12 paginas adaptadas.

Durante el entrenamiento se aplica aumento de datos implementado en `exp42_pinkas/pinkas_augment.py`, con rotacion (fold 1). Las paginas retenidas para evaluacion son `pinkas:Page 130_2`, `pinkas:Page 115_1`, `pinkas:Page 121_2`, `pinkas:Page 130_1`, `pinkas:Page 107_1` y `pinkas:Page 122_1`. No se detalla en la informacion disponible el numero total de tokens de entrenamiento, la composicion completa del dataset ni si se emplearon tecnicas de optimizacion adicionales (RLHF, DPO u otras), que en cualquier caso no son habituales en un modelo de OCR.

## Capacidades

- Reconocimiento de texto manuscrito en lineas de imagen (OCR de lineas), con salida de transcripcion mediante decodificacion CTC.
- Especializacion en el dataset Pinkas (documentos manuscritos historicos), con ajuste fino sobre 374 lineas reales de 12 paginas.
- Aumento de datos durante el entrenamiento (rotacion, fold 1) para mejorar la robustez frente a variaciones geometricas.
- Evaluacion con metricas CER y WER sobre paginas de desarrollo.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No se documenta modo thinking, vision general, audio ni otras capacidades mas alla del OCR de lineas.

## Casos de uso

- Digitalizacion de manuscritos historicos: el modelo transcribe lineas de documentos del tipo Pinkas, un caso de uso directo dado su ajuste fino sobre ese dataset y su evaluacion con CER/WER sobre paginas retenidas.
- Investigacion en OCR de escritura manuscrita: sirve como checkpoint experimental para comparar variantes de aumento de datos (rotacion, fold) y semillas en la serie exp42.
- Pipelines de transcripcion asistida de archivos: puede integrarse como componente de reconocimiento de lineas dentro de un sistema mayor que segmenta paginas y ensambla lineas transcritas.
- Evaluacion reproducible de modelos CRNN-CTC: al incluir `results.json`, `dev_predictions.tsv` y el log de entrenamiento, permite reproducir y comparar metricas CER/WER frente a otros checkpoints de la misma serie.
- Estudio de robustez geometrica: el aumento de datos con rotacion y fold 1 permite analizar el impacto de perturbaciones geometricas en la precision de transcripcion.
- Base para ajuste fino adicional: al ser un checkpoint pequeno (5,3 M de parametros) y en safetensors, puede reentrenarse sobre lineas adicionales de un archivo concreto para adaptarlo a una coleccion documental especifica.

## Benchmarks y rendimiento

La model card reporta metricas de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (dev) | 0.1189 |
| WER (dev) | 0.3964 |
| Paginas dev | 3 |
| Lineas dev | 108 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 5,3 M de parametros el modelo es muy pequeno y cabe con holgura en cualquier GPU consumer, pero no se documenta un valor concreto.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) es sobrada para el modelo, aunque no se especifica en la documentacion.
- Cabe en consumer GPU: si, dado el tamano de 5,3 M de parametros; no se detalla una GPU concreta minima.
- Opciones de despliegue: no disponible; al ser un CRNN-CTC con pesos safetensors, requeriria un runtime compatible con la arquitectura del autor, no documentado en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. El checkpoint pertenece a la serie experimental exp42 del mismo autor (`cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k` es el checkpoint base del que deriva), pero no se documentan comparativas formales con alternativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| exp42-crnn-p0augft-aug-f1k12p-seed44 | 5.329.926 | no disponible | CC-BY-NC-SA-4.0 | Hugging Face |
| Modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia CC-BY-NC-SA-4.0: restringe el uso comercial (NC) y exige compartir bajo la misma licencia (SA); no es apta para productos comerciales sin autorizacion.
- Modelo experimental de investigacion: se trata de un checkpoint de una serie de experimentos (exp42) con 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion externa.
- Especializacion estrecha: esta ajustado a lineas manuscritas del dataset Pinkas; su rendimiento fuera de ese dominio no esta documentado.
- Riesgo de alucinacion en OCR: como todo modelo generativo secuencial con CTC, puede producir transcripciones incorrectas; el WER de 0.3964 en dev indica una tasa de error de palabra considerable.
- Metricas limitadas: la evaluacion se realiza sobre solo 3 paginas y 108 lineas, por lo que la varianza de las metricas puede ser alta.
- Idiomas no documentados: la model card no especifica idiomas soportados.
- Contexto y cuantizacion no disponibles: no se documentan opciones de cuantizacion ni una ventana de contexto aplicable, al no ser un modelo de lenguaje.
- Datos de entrenamiento parcialmente documentados: no se detalla el numero total de tokens ni la composicion completa del dataset.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p0augft-aug-f1k12p-seed44
- Checkpoint base: https://huggingface.co/cyttic/exp42-crnn-p0pre-aug-human10bi-hhdgeom-llmgen-50k
- Dataset Pinkas (Rabaev, Kurar Barakat, El-Sana, Zenodo 2019, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
