# cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k

## Resumen

El modelo `exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k`, publicado por el usuario cyttic, no es un modelo de lenguaje generativo pese a lo que pueda sugerir su identificador: se trata de un lector OCR basado en una red neuronal convolucional recurrente (CRNN) con decodificación CTC, entrenado para reconocimiento de texto manuscrito en documentos históricos hebreos del tipo *pinkas* (registros comunitarios judíos). El modelo se entrena desde cero (sin inicialización a partir de pesos preentrenados) sobre un conjunto sintético de 50.000 muestras denominado `cyttic/heb-pinkasglyph-llmgen-50k`.

La relevancia de esta ficha es acotada y muy específica: el modelo tiene 5.329.926 parámetros (aproximadamente 5,3 millones), un tamaño propio de un sistema OCR ligero, no de un LLM. Su pipeline no está declarado en Hugging Face y el repositorio ocupa 0.0 GB según la plataforma. La model card reporta métricas de validación sobre 3 páginas (108 líneas) con estiramiento de contraste y decodificación greedy: CER 0.2717 y WER 0.7927.

Se trata, por tanto, de un artefacto de investigación experimental (run `exp42`, semilla 42) orientado a digitalización de patrimonio documental, no de un modelo de propósito general. Los datos de entrenamiento derivan del *Pinkas Dataset* de Rabaev, Kurar Barakat y El-Sana (Zenodo, 2019, licencia CC-BY-4.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (convolucional + recurrente) con decodificacion CTC |
| Parametros totales | 5.329.926 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo OCR por lineas, no secuencial generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (por el dataset de origen, orientado a hebreo manuscrito historico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es una CRNN con cabecera CTC, el esquema clasico para reconocimiento de texto en imagen: capas convolucionales que extraen rasgos visuales de la linea de texto, seguidas de capas recurrentes que modelan la secuencia y una capa de salida CTC que evita la necesidad de alineacion caracter a caracter. El entrenamiento parte de cero (`pretrain from scratch`), sin transferencia desde otros pesos, con semilla 42 y sobre el conjunto sintetico `cyttic/heb-pinkasglyph-llmgen-50k` de 50.000 muestras.

Se aplico aumento de datos en tiempo de entrenamiento mediante el modulo `exp42_pinkas/pinkas_augment.py`. Los datos reales de referencia proceden del *Pinkas Dataset* (Rabaev, Kurar Barakat y El-Sana, Zenodo 2019, CC-BY-4.0). El repositorio incluye, ademas de los pesos, `results.json`, `dev_predictions.tsv` y el log de entrenamiento.

## Capacidades

- Reconocimiento optico de caracteres (OCR) sobre lineas de texto manuscrito historico en hebreo.
- Decodificacion CTC greedy sobre imagenes de lineas, con preprocesado de estiramiento de contraste.
- Salida a nivel de caracter y de palabra, evaluable mediante CER y WER.
- No dispone de generacion de texto libre, razonamiento, codigo ni matematicas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Sin capacidades multilingues declaradas.
- Sin modo thinking, vision general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalizacion de registros comunitarios judios (*pinkas*): el modelo transcribe lineas manuscritas de estos documentos historicos, un nicho con poco material anotado donde un OCR generico falla por la caligrafia y el deterioro del papel.
- Creacion de corpus de investigacion en estudios judaicos: permite generar transcripciones preliminares que un paleografo revisa, reduciendo el coste de transcripcion manual de archivos.
- Preetiquetado para anotacion supervisada: las predicciones del modelo sirven como borrador inicial que acelera el etiquetado humano de nuevas paginas, dado su caracter de modelo ligero y experimental.
- Evaluacion de pipelines de aumento de datos: al estar entrenado con `pinkas_augment.py`, sirve como referencia para comparar estrategias de augmentation en OCR de manuscritos (el run se denomina `p3pre_aug`).
- Baseline en experimentos de OCR historico: sus 5,3 millones de parametros y sus metricas reportadas (CER 0.2717, WER 0.7927) lo convierten en una linea base reproducible para comparar arquitecturas CRNN frente a modelos mayores.
- Procesado en entornos con recursos limitados: por su tamano reducido, puede ejecutarse en CPU o en GPU de gama baja para lotes pequenos de imagenes de lineas, sin necesidad de infraestructura de inferencia de LLM.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| CER | 0.2717 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |
| WER | 0.7927 | Dev: 3 paginas, 108 lineas, contraste estirado, greedy |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 5,3 millones de parametros, los pesos en precision completa ocupan del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se requiere GPU dedicada; una GTX 1650, RTX 3060 o incluso CPU son suficientes para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual.
- Opciones de despliegue: al ser un CRNN con pesos safetensors y no un transformer generativo, no es compatible con vLLM, TGI u Ollama de forma directa; requiere cargar los pesos con PyTorch y el codigo de inferencia del autor (no incluido en la informacion disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de OCR de manuscritos hebreos ni resultados de otros sistemas sobre el mismo conjunto de validacion.

## Limitaciones y advertencias

- El WER de 0.7927 es muy alto: mas de tres cuartas partes de las palabras de validacion no se reconocen correctamente, lo que limita su uso sin revision humana.
- El CER de 0.2717 implica que aproximadamente uno de cada cuatro caracteres es erroneo en el conjunto de validacion.
- La validacion es muy reducida (3 paginas, 108 lineas), por lo que las metricas tienen alta varianza y no garantizan generalizacion.
- El modelo se entrena desde cero sobre datos sinteticos; puede no transferir bien a manuscritos reales con estilos, tintas o deterioros distintos a los del generador.
- No hay informacion sobre sesgos, idiomas soportados ni composicion del dataset sintetico mas alla de su nombre.
- La licencia MIT permite uso comercial de los pesos, pero los datos de origen (*Pinkas Dataset*) estan bajo CC-BY-4.0 y requieren atribucion.
- El pipeline no esta declarado en Hugging Face y el repositorio figura con 0.0 GB, por lo que la disponibilidad real de los ficheros debe verificarse antes de integrarlo en produccion.
- No es un modelo de lenguaje: no debe emplearse para generacion de texto, agentes ni tareas conversacionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyttic/exp42-crnn-p3pre-aug-pinkasglyph-llmgen-50k
- Dataset sintetico de referencia: https://huggingface.co/datasets/cyttic/heb-pinkasglyph-llmgen-50k (referenciado en la model card)
- *The Pinkas Dataset*, Rabaev, Kurar Barakat y El-Sana, Zenodo 2019 (CC-BY-4.0): referencia citada en la model card; URL exacta no disponible en la informacion proporcionada.
