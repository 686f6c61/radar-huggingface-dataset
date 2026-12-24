# cyttic/exp42-crnn-p3augft-aug-k12p-seed44

## Resumen

`exp42-crnn-p3augft-aug-k12p-seed44` es un modelo de reconocimiento optico de caracteres (OCR) basado en una red neuronal convolucional recurrente (CRNN) con decodificacion CTC, desarrollado por el usuario `cyttic`. Forma parte del proyecto piloto "Pinkas" (experimento exp42) y esta especializado en la lectura de lineas de texto manuscrito procedentes del dataset Pinkas, un corpus de manuscritos historicos en hebreo publicado por Rabaev, Kurar Barakat y El-Sana en Zenodo (2019).

El modelo es un ajuste fino (finetune) del checkpoint `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, entrenado con 326 lineas reales del dataset Pinkas procedentes de 12 paginas adaptadas, con aumento de datos activado durante el entrenamiento. Su relevancia es acotada: se trata de un modelo de investigacion muy especializado, con 5,3 millones de parametros, orientado a un dominio concreto de transcripcion de manuscritos y no a tareas generales de lenguaje.

En las paginas de validacion (3 paginas, 108 lineas) obtiene un CER de 0,1086 y un WER de 0,3675 en decodificacion greedy, lo que da una idea de su precision en transcripcion de linea completa dentro de su dominio. No se dispone de informacion sobre arquitectura detallada mas alla de la descripcion CRNN+CTC, ni sobre idiomas, contexto o cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de OCR por linea, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre manuscritos del dataset Pinkas, texto en hebreo) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el patron clasico de CRNN para OCR: una etapa convolucional que extrae caracteristicas visuales de la imagen de linea, seguida de una etapa recurrente que modela la secuencia y una cabeza de salida entrenada con perdida CTC, que permite alinear secuencias de caracteres sin segmentacion previa. El checkpoint es un ajuste fino del modelo `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k`, con semilla 44, sobre 326 lineas reales de 12 paginas adaptadas del dataset Pinkas.

Durante el entrenamiento se aplico aumento de datos mediante el script `exp42_pinkas/pinkas_augment.py`. El dataset Pinkas procede de Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset* (Zenodo, 2019), publicado bajo licencia CC-BY-4.0. No se dispone de informacion sobre el numero de tokens, composicion completa del dataset, ni sobre tecnicas de RLHF o DPO (poco habituales en OCR).

## Capacidades

- Reconocimiento de texto manuscrito por linea sobre imagenes procedentes del dataset Pinkas.
- Decodificacion CTC greedy para obtener la transcripcion de cada linea.
- Especializacion en glifos y estilo de escritura del corpus Pinkas (manuscritos historicos en hebreo).
- Aumento de datos aplicado en entrenamiento para mejorar la robustez frente a variaciones de contraste y trazado.
- No se documentan capacidades de generacion de texto libre, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni modo de pensamiento.

## Casos de uso

- Transcripcion de manuscritos historicos del corpus Pinkas: el modelo convierte imagenes de lineas en texto para proyectos de humanidades digitales que trabajan con este corpus.
- Investigacion en OCR de escritura historica: sirve como punto de partida (checkpoint intermedio) para experimentos de fine-tuning sobre otros corpus manuscritos.
- Evaluacion comparativa de pipelines CRNN+CTC: permite reproducir el baseline del experimento exp42 con una semilla y configuracion concretas.
- Generacion de transcripciones preliminares para revision humana: con un CER de 0,1086 en validacion, puede acelerar la anotacion manual de lineas nuevas del mismo dominio.
- Estudio de tecnicas de aumento de datos para OCR: el script `pinkas_augment.py` y el checkpoint permiten analizar el impacto del data augmentation en la precision.
- Reproducibilidad de experimentos academicos: los ficheros `results.json`, `dev_predictions.tsv` y el log de entrenamiento incluidos en el repo facilitan la verificacion de resultados por terceros.
- Integracion en herramientas de transcripcion asistida para archivos con documentos del mismo estilo grafico que Pinkas.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre el conjunto de validacion (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Metrica | Valor |
|---|---|
| CER (Character Error Rate) | 0,1086 |
| WER (Word Error Rate) | 0,3675 |
| Conjunto de evaluacion | 3 paginas, 108 lineas, contraste estirado, decodificacion greedy |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, inferior a 1 GB en precision completa, dado que el modelo tiene 5,3 millones de parametros y procesa imagenes de linea.
- GPU recomendadas: cualquier GPU moderna (incluso integradas o GPUs de gama baja) es suficiente; tambien puede ejecutarse en CPU.
- Cabe en cualquier GPU consumer, incluidas GTX/RTX de gama de entrada, e incluso en dispositivos embebidos.
- Opciones de despliegue: al ser un modelo CRNN+CTC, requiere un runtime de inferencia especifico (por ejemplo, PyTorch o ONNX Runtime); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3augft-aug-k12p-seed44 | 5,3 M | no aplica | CER 0,1086 / WER 0,3675 (validacion) | cc-by-nc-sa-4.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente sobre el dataset Pinkas, por lo que su comportamiento fuera de ese dominio (otros corpus, otras lenguas, impresos, letra moderna) no esta garantizado.
- Riesgo de alucinacion: en OCR el riesgo se manifiesta como sustituciones y omisiones de caracteres; el WER de 0,3675 en validacion indica que aproximadamente una de cada tres palabras contiene errores, lo que exige revision humana.
- Limitaciones de contexto o idioma: no hay informacion sobre idiomas soportados; el entrenamiento se realizo sobre manuscritos del dataset Pinkas (hebreo historico). No es un modelo de lenguaje y no acepta prompts de texto.
- Restricciones de licencia: `cc-by-nc-sa-4.0` prohibe el uso comercial y exige compartir las obras derivadas bajo la misma licencia; cualquier despliegue en productos comerciales requiere autorizacion del autor.
- Caveat para produccion: el conjunto de validacion es muy pequeno (3 paginas, 108 lineas), por lo que las metricas tienen alta varianza y pueden no representar el rendimiento en produccion.
- El modelo debe usarse junto con el preprocesado adecuado (por ejemplo, contraste estirado, tal como se aplico en la evaluacion) para reproducir los resultados reportados.
- El repo tiene un tamano de 0,0 GB y 0 descargas; la disponibilidad y el mantenimiento a largo plazo no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3augft-aug-k12p-seed44
- Checkpoint base: `cyttic/exp42-crnn-p3pre-aug-pinkasglyph-k12p-llmgen-50k` (referenciado en la model card)
- Dataset Pinkas: Rabaev, Kurar Barakat y El-Sana, *The Pinkas Dataset*, Zenodo 2019 (CC-BY-4.0), referenciado en la model card
- Ficheros incluidos en el repo: `model.safetensors`, `results.json`, `dev_predictions.tsv`, log de entrenamiento
