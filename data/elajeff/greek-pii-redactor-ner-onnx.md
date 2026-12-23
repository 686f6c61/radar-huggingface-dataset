# elajeff/greek-pii-redactor-ner-onnx

## Resumen

`elajeff/greek-pii-redactor-ner-onnx` es la versión cuantizada y exportada a ONNX del modelo de reconocimiento de entidades nombradas (NER) `elajeff/greek-pii-redactor-ner`, orientado a la detección y redacción de información personal identificable (PII) en textos en griego. El modelo base es un XLM-RoBERTa afinado para etiquetado de tokens (token classification), y esta variante lo empaqueta en un único fichero ONNX de 561 MB pensado para ejecutarse en CPU sin necesidad de PyTorch.

El problema que resuelve es concreto: identificar nombres de persona en documentos griegos para poder anonimizarlos antes de compartirlos, procesarlos o enviarlos a servicios externos. La relevancia de esta variante radica en el despliegue: al eliminar la dependencia de PyTorch y reducir el peso de 2,1 GB a 561 MB, permite integrar la redacción de PII en pipelines ligeros, contenedores pequeños o entornos sin GPU, con una velocidad aproximadamente seis veces mayor que la versión PyTorch en el mismo hardware.

El modelo forma parte del proyecto `greek-pii-redactor` (versión 0.3.0 o superior) y se distribuye bajo licencia MIT. Su alcance es acotado: etiquetado de entidades de tipo nombre de persona en griego, no un sistema completo de anonimización genérica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) para token classification, exportado a ONNX |
| Parámetros totales | No disponible (el modelo base es XLM-RoBERTa; el fichero ONNX ocupa 561 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Cuantización dinámica de ONNX Runtime con `reduce_range=True` (pesos de 7 bits) |
| Idiomas soportados | Griego (el) |
| Licencia | MIT |
| Formato de pesos | ONNX (fichero único de 561 MB); repo de 1,1 GB |

## Arquitectura y entrenamiento

El modelo base es un XLM-RoBERTa afinado para etiquetado de tokens con el objetivo de detectar nombres de persona en griego. La variante ONNX se genera mediante el script `eval/onnx_tagger.py` del repositorio `greek-pii-redactor`, que exporta los pesos PyTorch a ONNX y aplica cuantización dinámica de ONNX Runtime con `reduce_range=True`, lo que reduce los pesos a 7 bits efectivos. El autor justifica esta decisión: sin `reduce_range`, los pesos de 8 bits pueden saturarse en CPUs x86 sin VNNI y perder precisión. La evaluación se realizó únicamente en una CPU con VNNI.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. El autor remite a la página del modelo PyTorch para los datos de entrenamiento, límites y nota de licencia.

## Capacidades

- Reconocimiento de entidades nombradas de tipo nombre de persona en textos en griego.
- Etiquetado de tokens (token classification) a nivel de span exacto.
- Detección de PII orientada a redacción/anonimización de nombres.
- Ejecución en CPU sin PyTorch mediante ONNX Runtime.
- Integración con la herramienta `greek-pii-redactor` (versión 0.3.0 o superior) mediante el comando `greek-pii-redactor redact`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; el modelo es exclusivamente un etiquetador.

## Casos de uso

- Redacción de documentos administrativos griegos: el modelo identifica nombres de persona en decisiones gubernamentales (el autor lo probó con 50 decisiones de Diavgeia) para ocultarlos antes de publicar o compartir el texto.
- Anonimización previa a envío a servicios externos: en pipelines que envían texto griego a APIs de terceros, el modelo permite sustituir nombres por marcadores antes de la salida, reduciendo la exposición de datos personales.
- Procesamiento por lotes en servidores sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar 561 MB, es adecuado para entornos con recursos limitados donde no se quiere desplegar PyTorch.
- Integración en contenedores ligeros: el fichero único ONNX y la ausencia de dependencia de PyTorch simplifican la construcción de imágenes Docker pequeñas para tareas de redacción.
- Cumplimiento normativo en tratamiento de datos: como paso previo en flujos de cumplimiento de protección de datos (RGPD) sobre corpus en griego, para localizar nombres antes de la revisión humana.
- Evaluación y auditoría de privacidad: para medir la exposición de nombres en conjuntos de documentos griegos, comparando con la versión PyTorch cuando se requiera mayor recall.

## Benchmarks y rendimiento

Precisión y recall de span exacto para nombres de persona, en CPU, evaluados con `greek-pii-redactor` 0.4.0:

| Conjunto de test | Este modelo (ONNX) | Modelo PyTorch (2,1 GB) |
|---|---|---|
| WikiANN `el` test, 2000 frases, 894 nombres | 0,920 / 0,936 | 0,913 / 0,931 |
| elNER4 test, 2000 frases, 1012 nombres | 0,959 / 0,964 | 0,955 / 0,964 |
| Universal NER Greek, 2521 frases, 509 nombres | 0,912 / 0,898 | 0,917 / 0,917 |
| Universal NER, mismo conjunto en minúsculas | 0,907 / 0,898 | 0,897 / 0,912 |

Rendimiento: en una CPU de 12 hilos, aproximadamente 6 veces más rápido que PyTorch: 32,1 s frente a 191,8 s para las frases de WikiANN (una ejecución cada uno).

En 50 decisiones gubernamentales griegas de Diavgeia etiquetadas a mano (342 nombres), oculta todas las letras de 306 nombres frente a 311 del modelo PyTorch, y 36 palabras que no son nombres frente a 34. Ninguno de los dos conjuntos estaba en los datos de entrenamiento.

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- GPU: no se documenta uso de GPU; el autor solo evaluó en CPU con VNNI.
- Cabe en cualquier CPU moderna; el rendimiento depende de hilos y de la presencia de VNNI (se recomienda VNNI por la cuantización de 7 bits).
- Despliegue: ONNX Runtime mediante la herramienta `greek-pii-redactor[onnx]` (versión 0.3.0 o superior); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 32,1 s para 2000 frases de WikiANN en una CPU de 12 hilos (una ejecución).

## Comparativa con modelos similares

| Modelo | Formato / tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| `elajeff/greek-pii-redactor-ner-onnx` (este) | ONNX, 561 MB | Griego | MIT | Cuantizado 7 bits, CPU, ~6x más rápido |
| `elajeff/greek-pii-redactor-ner` | PyTorch, 2,1 GB | Griego | MIT | Modelo base; mayor recall en Universal NER |
| Otros NER multilingües (p. ej. XLM-R base) | No disponible | Multilingüe | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de benchmarks de terceros en la información proporcionada para comparar con modelos NER alternativos.

## Limitaciones y advertencias

- El modelo solo detecta nombres de persona en griego; no cubre otras categorías de PII (direcciones, teléfonos, identificadores) ni otros idiomas.
- En Universal NER encuentra menos nombres que la versión PyTorch (457 frente a 467 tal cual, y 457 frente a 464 en minúsculas), lo que implica mayor riesgo de falsos negativos en ese dominio.
- La cuantización a 7 bits puede degradar ligeramente la precisión; el autor solo la evaluó en CPU con VNNI y advierte de saturación en CPUs x86 sin VNNI si no se usa `reduce_range`.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de errores de etiquetado (falsos positivos y negativos) que pueden dejar nombres sin redactar o redactar palabras que no son nombres.
- No se documentan sesgos específicos en la información disponible.
- Licencia MIT: permite uso comercial, pero el autor remite a la nota de licencia del modelo PyTorch para detalles adicionales.
- Requiere `greek-pii-redactor` 0.3.0 o superior; no es un modelo autónomo sin esa herramienta.

## Enlaces

- Hugging Face: https://huggingface.co/elajeff/greek-pii-redactor-ner-onnx
- Modelo base (PyTorch): https://huggingface.co/elajeff/greek-pii-redactor-ner
- Repositorio GitHub: https://github.com/elajeff/greek-pii-redactor
