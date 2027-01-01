# Metiutan/ironveil-mdeberta-v3-ner-v2

## Resumen

El modelo `Metiutan/ironveil-mdeberta-v3-ner-v2` es un modelo de reconocimiento de entidades nombradas (NER) en formato BIO para token classification, desarrollado por Metiutan y afinado a partir de `microsoft/mdeberta-v3-base`. Su tarea concreta es identificar datos personales de tipo `PERSON` y `ADDRESS` en textos en indonesio, inglés y casos de alternancia de códigos (code-switching) entre ambos idiomas.

El modelo se ha creado para el proyecto IronVeil, una herramienta de privacidad y anonimización, y se distribuye principalmente como un grafo ONNX cuantizado dinámicamente en INT8 (`QUInt8`, opset 14), lo que reduce el coste de inferencia en entornos de producción y permite despliegues en local o air-gapped.

La arquitectura subyacente es DeBERTa-v2 (`mdeberta-v3-base`), un transformer encoder con atención desenredada y mecanismo de posición relativa mejorado. El repositorio ocupa 1,3 GB e incluye el modelo ONNX, la configuración con las cinco etiquetas BIO y los ficheros del tokenizador rápido. Por su enfoque en privacidad, sus métricas de validación (Micro Entity F1 de 0,9766) y su licencia MIT, resulta relevante para pipelines de anonimización de datos y cumplimiento normativo en entornos multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (transformer encoder con atención desenredada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica (`QUInt8`, opset 14) en ONNX |
| Idiomas soportados | indonesio (`id`), inglés (`en`) y code-switching id-en |
| Licencia | MIT |
| Formato de pesos | ONNX (`onnx/model.onnx`); repositorio de 1,3 GB |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/mdeberta-v3-base`, un encoder multilingüe basado en DeBERTa-v2 que utiliza atención desenredada (disentangled attention) y codificación relativa de posiciones. Sobre esa base se ha realizado un ajuste fino supervisado para token classification con esquema BIO de cinco etiquetas: `O`, `B-PERSON`, `I-PERSON`, `B-ADDRESS` e `I-ADDRESS`.

La información disponible no detalla el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables habitualmente a un modelo de token classification). El autor sí documenta que el modelo se ha exportado a ONNX con cuantización dinámica INT8 (`QUInt8`, opset 14) y que incluye un tokenizador rápido (`tokenizer.json`, `tokenizer_config.json`, `spm.model`). La versión publicada corresponde a la segunda iteración (`v2`) del modelo NER de IronVeil.

## Capacidades

- Reconocimiento de entidades nombradas en formato BIO para token classification.
- Detección de entidades `PERSON` y `ADDRESS` (datos personales).
- Soporte de textos en indonesio, inglés y alternancia de códigos entre ambos idiomas.
- Inferencia en formato ONNX con cuantización INT8 dinámica (`QUInt8`).
- Integración con el proyecto IronVeil para anonimización y pipelines de privacidad.
- Ejecución en modo air-gapped mediante descarga única del repositorio y uso local.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso ni modalidades de visión o audio.

## Casos de uso

- Anonimización de datos en pipelines de privacidad: el modelo identifica nombres y direcciones en textos en indonesio e inglés para sustituirlos o enmascararlos antes de almacenar o compartir datos, gracias a su F1 de 0,9766 en entidades.
- Cumplimiento normativo y protección de datos: en flujos de tratamiento de documentos de clientes, permite detectar y redactar datos personales antes de exportar registros fuera del perímetro de confianza.
- Procesamiento de conversaciones bilingües: en atención al cliente o foros con mezcla de indonesio e inglés, el modelo reconoce entidades pese al code-switching, escenario donde muchos NER monolingües fallan.
- Redacción de documentos antes de enviarlos a modelos generativos: se puede usar como prefiltro para eliminar `PERSON` y `ADDRESS` de prompts enviados a APIs externas de terceros.
- Despliegue local en entornos air-gapped: el repositorio incluye el modelo ONNX y el tokenizador, lo que permite apuntar `NER_ONNX_MODEL_PATH` a un directorio local sin conexión a internet.
- Sistemas de detección de fugas de información: en auditorías de logs o correos exportados, el modelo ayuda a localizar direcciones y nombres filtrados antes de compartir conjuntos de datos.
- Etiquetado asistido para anotación: puede servir como preanotador en herramientas de etiquetado de entidades para acelerar el etiquetado manual en corpus indonesio-inglés.

## Benchmarks y rendimiento

Métricas de validación en la partición held-out publicadas por el autor:

| Metrica | Valor |
|---|---|
| Micro Entity F1 | 0,9766 |
| Micro Precision | 0,9741 |
| Micro Recall | 0,9791 |
| Recall PERSON | 0,9674 |
| Recall ADDRESS | 1,0000 |

No se han publicado resultados de benchmarks comparativos con otros modelos (por ejemplo MMLU, HumanEval o GSM8K) en la información disponible, lo que es coherente con el alcance de un modelo de token classification.

## Requisitos de hardware

- El repositorio ocupa 1,3 GB y el modelo publicado está cuantizado en INT8 dinámico (`QUInt8`), lo que reduce el consumo de memoria frente al modelo base en fp32.
- Al no estar publicados los parámetros totales, no es posible dar una cifra exacta de VRAM; como referencia, `mdeberta-v3-base` tiene del orden de cientos de millones de parámetros y el modelo ONNX INT8 cabe holgadamente en GPUs de consumo.
- GPUs recomendadas: no disponible; el autor no especifica GPU objetivo ni configuración de referencia.
- Opciones de despliegue: runtime ONNX (según la documentación de IronVeil), con backend `token_classification`; no se documenta vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Metiutan/ironveil-mdeberta-v3-ner-v2` | NER BIO (PERSON, ADDRESS) | id, en, code-switching | ONNX INT8 | MIT | Hugging Face, 113 descargas |
| `microsoft/mdeberta-v3-base` | Encoder base multilingüe | multilingüe | safetensors/PyTorch | MIT (según el repositorio base) | Hugging Face |
| `Babelscape/wikineural-multilingual-ner` | NER multilingüe general | multilingüe | PyTorch | según repositorio | Hugging Face |
| `Davlan/xlm-roberta-base-ner-hrl` | NER multilingüe | multilingüe | PyTorch | según repositorio | Hugging Face |

La comparación con otros NER especializados en anonimización de datos personales para indonesio-inglés queda como no disponible en la información proporcionada.

## Limitaciones y advertencias

- El alcance del modelo se limita a dos tipos de entidad (`PERSON` y `ADDRESS`); otras categorías de datos personales (correo, teléfono, DNI/NIK, direcciones IP) no están cubiertas.
- Solo se han documentado los idiomas indonesio e inglés y su code-switching; el rendimiento en otros idiomas no está validado.
- No se detallan datos de entrenamiento, composición de dataset ni evaluación de sesgos, por lo que el comportamiento ante dominios alejados de la distribución de entrenamiento es incierto.
- El modelo puede cometer errores de etiquetado, especialmente en entidades ambiguas o en contextos atípicos; las métricas de validación (F1 de 0,9766) proceden de una única partición no pública.
- La cuantización INT8 introduce pérdida de precisión frente al modelo fp32 original, si bien el autor no publica el delta frente a la versión sin cuantizar.
- La licencia MIT permite uso comercial con atribución; es necesario cumplir las obligaciones de la licencia del modelo base (`microsoft/mdeberta-v3-base`) según el aviso correspondiente.
- El hecho de realizar NER no implica que el modelo anonimice por sí mismo: la sustitución, enmascarado o redacción final depende de la lógica de IronVeil o del pipeline que lo integre.
- En entornos air-gapped conviene descargar el repositorio completo y fijar `NER_ONNX_MODEL_PATH`, ya que el modelo no realiza descargas en tiempo de ejecución por sí mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Metiutan/ironveil-mdeberta-v3-ner-v2
- Repositorio IronVeil: https://github.com/Mettyoutan/ironveil
- Modelo base: https://huggingface.co/microsoft/mdeberta-v3-base
