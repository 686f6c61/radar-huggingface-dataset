# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k

## Resumen

exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k es un modelo CRNN (red neuronal convolucional-recurrente) con cabecera CTC para reconocimiento de texto manuscrito, desarrollado por el usuario cyttic en el marco de sus experimentos "Pinkas pilot" (exp42). El run concreto, `crnn_p3pre_aug`, se ha entrenado desde cero con semilla 42 sobre el conjunto sintetico `cyttic/heb-pinkasglyph-llmgen-50k`, que genera glifos de escritura hebrea, y con aumento de datos activado en tiempo de entrenamiento. El objetivo es la lectura automatica de documentos historicos del dominio Pinkas (registros comunitarios manuscritos en hebreo).

El modelo es muy pequeno: los metadatos del Hub indican 5.329.926 parametros, lo que lo situa en la categoria de modelos ligeros entrenables y desplegables en CPU. No es un modelo de lenguaje generativo pese a la etiqueta "llmgen" en el identificador: la etiqueta hace referencia a la procedencia del conjunto sintetico. Su relevancia radica en documentar una linea experimental reproducible de OCR manuscrito sobre un alfabeto poco cubierto por los sistemas comerciales.

Los resultados publicados en la model card son modestos: en un conjunto de desarrollo de 3 paginas y 108 lineas, con contraste estirado y decodificacion greedy, obtiene CER 0,2717 y WER 0,7927. Esto lo convierte en una linea base experimental, no en un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (CNN + recurrente) con cabecera CTC, lectura linea a linea |
| Parametros totales | 5.329.926 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/OCR, no de texto) |
| Tipos de cuantizacion | No disponible (solo se distribuye `model.safetensors`) |
| Idiomas soportados | No disponibles en metadatos; la tarea apunta a hebreo manuscrito (dominio Pinkas) |
| Licencia | CC-BY-NC-SA-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Arquitectura CRNN con decodificacion CTC, orientada al reconocimiento de lineas de texto manuscrito: un extractor convolucional procesa la imagen de la linea y una capa recurrente modela la secuencia antes de la salida CTC. El entrenamiento parte de cero ("pretrain from scratch"), con semilla 42, sobre el conjunto sintetico `cyttic/heb-pinkasglyph-llmgen-50k` y con el pipeline de aumento `exp42_pinkas/pinkas_augment.py` activado. No hay informacion sobre numero de tokens o imagenes, composicion del dataset ni uso de RLHF/DPO (no aplica en un modelo discriminativo de OCR).

Los datos reales de referencia son los del Pinkas Dataset (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). La evaluacion se realiza sobre 3 paginas de desarrollo (108 lineas) preprocesadas con contraste estirado y decodificacion greedy, obteniendo CER 0,2717 y WER 0,7927.

## Capacidades

- Reconocimiento optico de caracteres (OCR) de texto manuscrito linea a linea en el dominio Pinkas.
- Salida a nivel de secuencia mediante CTC, sin modelo de lenguaje externo (decodificacion greedy en la evaluacion publicada).
- Entrenamiento sintetico con aumentos de datos, orientado a generalizar desde glifos generados a paginas reales.
- No dispone de generacion de texto libre, razonamiento, codigo, matematicas, tool calling, funciones de agente ni vision general mas alla de la lectura de lineas.
- Capacidades multilingues: no disponibles en la documentacion; el dominio del conjunto sintetico es hebreo.

## Casos de uso

- Digitalizacion de registros comunitarios historicos: lectura automatica linea a linea de paginas del Pinkas Dataset para acelerar la transcripcion manual de archivos comunitarios, aprovechando que el modelo se ha entrenado especificamente en ese dominio.
- Linea base de investigacion en OCR manuscrito: sirve como referencia reproducible (semilla fija, dataset sintetico publicado) para comparar futuras variantes de arquitectura o de aumento de datos en el mismo corpus.
- Prototipado de pipelines de transcripcion asistida: el modelo puede proponer una transcripcion inicial que un revisor humano corrige, ya que los errores publicados (CER 0,2717) hacen inviable la transcripcion sin supervision.
- Generacion de datos de entrenamiento en bucle: sus predicciones sobre paginas reales (`dev_predictions.tsv` se distribuye en el repo) pueden usarse para analizar errores y disenar nuevas estrategias de aumento sintetico.
- Investigacion sobre preprocesado de imagenes: la evaluacion con contraste estirado permite comparar el impacto del preprocesado en el CER/WER para este tipo de manuscritos.
- Despliegue en entornos sin GPU: con 5,33 millones de parametros es viable ejecutar inferencia en CPU para experimentos de laboratorio o demostraciones academicas.

## Benchmarks y rendimiento

Resultados publicados por el autor en el conjunto de desarrollo (3 paginas, 108 lineas, contraste estirado, decodificacion greedy):

| Conjunto | Metrica | Valor |
|---|---|---|
| Dev, 3 paginas / 108 lineas | CER | 0,2717 |
| Dev, 3 paginas / 108 lineas | WER | 0,7927 |

No se han publicado resultados comparativos frente a otros modelos OCR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; 5,33 millones de parametros en safetensors ocupan del orden de decenas de MB en FP32, sin datos exactos publicados.
- GPU recomendadas: no disponible; por tamano, cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU es suficiente.
- Cabe en GPU consumer: si, con holgura; tambien en CPU.
- Opciones de despliegue: `safetensors` con la implementacion del autor (no publicada en la informacion disponible); no hay confirmacion de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k | 5,33 M | No aplica | CER 0,2717 / WER 0,7927 (dev) | CC-BY-NC-SA-4.0 | Hugging Face, 0 descargas |
| Otros modelos OCR manuscrito (p. ej. TrOCR, CRNN clasico) | No disponible | No aplica | No disponible | Variable | No disponible |

No se han encontrado comparaciones publicadas con modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Rendimiento bajo en el conjunto de desarrollo: CER 0,2717 y WER 0,7927 con decodificacion greedy, lo que implica que cerca de 8 de cada 10 palabras evaluadas contienen al menos un error.
- Evaluacion muy limitada: solo 3 paginas y 108 lineas de desarrollo; no hay datos de test ni de validacion cruzada.
- Sesgos conocidos: no disponibles; al entrenar sobre datos sinteticos generados a partir de glifos, puede sobreajustar al estilo sintetico del conjunto `heb-pinkasglyph-llmgen-50k`.
- Riesgo de alucinacion de caracteres: en OCR, los errores de decodificacion CTC pueden producir inserciones y sustituciones sin aviso de confianza.
- Limitaciones de idioma: el dominio apuntado es hebreo manuscrito; no hay soporte documentado para otros idiomas.
- Licencia CC-BY-NC-SA-4.0: prohibido el uso comercial y obligatoria la comparticion bajo la misma licencia de las obras derivadas.
- Caveat de produccion: no existe pipeline declarado en el Hub ni documentacion de integracion; no esta listo para despliegue productivo.
- El repositorio ocupa 0,0 GB en la ficha del Hub (metadato redondeado) y no tiene descargas ni likes, lo que indica un lanzamiento experimental sin comunidad de uso.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Conjunto sintetico: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-llmgen-50k
- Pinkas Dataset (Zenodo 2019, Rabaev, Kurar Barakat y El-Sana, CC-BY-4.0): no se proporciona URL directa en la informacion disponible.
- Paper y repositorio de codigo del autor: no disponibles en la informacion proporcionada.
