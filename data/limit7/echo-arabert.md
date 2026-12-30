# limit7/echo-arabert

## Resumen

`limit7/echo-arabert` es un par de clasificadores de texto en arabe derivados de AraBERT (`aubmindlab/bert-base-arabertv02`), publicados por el usuario `limit7` como parte de Echo (صدى), un entorno de escritura en arabe. El repositorio contiene dos modelos fine-tuned y convertidos a ONNX en int8: uno de tipo de texto con 8 etiquetas (novela, guion y teatro, poesia, articulo, noticia periodistica, blog, biografia y memorias, texto religioso) y otro de genero con 21 etiquetas multimarca.

El problema que resuelve es la clasificacion de textos literarios y editoriales en arabe en local, sin GPU y sin enviar el texto a servidores externos. Su relevancia practica es acotada: se trata de un proyecto pequeno, sin descargas ni likes en el momento de la consulta, con etiquetas generadas por un modelo de IA (Gemini) sin verificacion humana, lo que condiciona seriamente la fiabilidad de las salidas. La arquitectura subyacente es una BERT base (encoder transformer) con vocabulario y preprocesado especificos de AraBERT v02.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base) de AraBERT v02, exportado a ONNX |
| Parametros totales | no disponible (repo de 0,3 GB, pesos en int8) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitacion tipica de BERT base: 512 tokens) |
| Tipos de cuantizacion | int8 (ONNX) |
| Idiomas soportados | arabe (ar) |
| Licencia | arabert-license (licencia de AraBERT, "other") |
| Formato de pesos | ONNX (`type.onnx`, `genre.onnx`) acompanados de `tokenizer.json` y `labels.json` |

## Arquitectura y entrenamiento

El modelo base es AraBERT v02 de la American University of Beirut (aubmindlab), un BERT-base preentrenado sobre corpus en arabe con vocabulario y paso de preprocesado propios (`ArabertPreprocessor`). Sobre esa base se han realizado dos tareas de clasificacion supervisada: tipo de texto (8 etiquetas) y genero (21 etiquetas, potencialmente multietiqueta). Despues del fine-tuning, los pesos se convirtieron a formato ONNX y se redujeron a int8 para ejecucion en CPU sin tarjeta grafica, lo que explica el tamano de 0,3 GB del repositorio.

El modelo de tipo se entreno con 17.308 fragmentos y alcanzo un macro F1 de 0,68 sobre 1.941 fragmentos de validacion, medido antes de la conversion a int8. No hay datos publicados de entrenamiento ni de evaluacion para el modelo de genero. Un detalle critico: las etiquetas de entrenamiento fueron generadas por Gemini y no fueron revisadas por personas, por lo que el ground truth tiene ruido desconocido. No se documenta uso de RLHF/DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion de tipo de texto en arabe en 8 categorias: رواية، سيناريو ومسرح، شعر، مقال، خبر صحفي، مدونة، سيرة ومذكرات، نص ديني.
- Clasificacion de genero en 21 etiquetas, con soporte multietiqueta (un texto puede recibir mas de una).
- Inferencia local en CPU mediante ONNX int8, sin GPU.
- Tokenizacion compartida entre ambos modelos (`tokenizer.json`) y metadatos de etiquetas en `labels.json`.
- No hay capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes, audio ni modo de pensamiento.
- Solo arabe.

## Casos de uso

- Clasificacion editorial automatizada: al enviar un manuscrito a una plataforma de escritura, el modelo predice si se trata de novela, poesia, guion o articulo, en funcion de los 17.308 fragmentos de entrenamiento del modelo de tipo.
- Etiquetado de generos literarios: el modelo de genero asigna varias de las 21 etiquetas a un mismo fragmento, util para recomendar o filtrar obras en catalogo.
- Moderacion de contenido religioso o periodistico: deteccion de noticias frente a textos religiosos para enrutar contenidos a secciones o revisiones adecuadas.
- Procesado de corpus en investigacion: clasificacion previa de fragmentos en corpus arabes antes de un analisis mas fino, siempre que el texto supere 70 letras (40 si tiene tres o mas lineas).
- Aplicaciones de escritura offline que respetan la privacidad: al ejecutarse en ONNX int8 en CPU, el texto nunca abandona el ordenador, adecuado para documentos personales o sensibles.
- Integracion en pipelines de edicion o revision: como paso de enriquecimiento previo al entorno Echo, aplicando antes el `ArabertPreprocessor` de AraBERT obligatoriamente.

## Benchmarks y rendimiento

Datos disponibles en la model card:

| Modelo | Metrica | Valor | Conjunto | Nota |
|---|---|---|---|---|
| `type.onnx` | Macro F1 | 0,68 | 1.941 fragmentos de validacion | Medido antes de la conversion a int8 |
| `genre.onnx` | no disponible | no disponible | no disponible | No se registra puntuacion |

No hay mas datos de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB en GPU; ejecucion en CPU (los pesos son int8 ONNX y el repo pesa 0,3 GB).
- GPU recomendadas: no aplica; cualquier CPU moderna con soporte ONNX Runtime es suficiente.
- Cabe en cualquier GPU consumer con soporte ONNX, pero no la necesita.
- Opciones de despliegue: ONNX Runtime (Python, JS, C++, etc.), con tokenizador `tokenizer.json` y `labels.json`; no se documentan otras integraciones como vLLM, llama.cpp, Ollama o TGI, que no encajan con un modelo encoder de clasificacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `limit7/echo-arabert` | no disponible (base AraBERT v02) | no disponible (tipico 512) | macro F1 0,68 en tipo; sin datos en genero | arabert-license | ONNX int8, local |
| `aubmindlab/bert-base-arabertv02` | base BERT (~110M, dato no presente en la ficha) | 512 (estandar BERT) | no disponible en la ficha | AraBERT (aubmindlab) | HF |
| Clasificador de tipo literario arabe no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo original AraBERT v02 es el encuadre natural para comparar, aunque `echo-arabert` esta especializado en tareas concretas con etiquetas generadas por IA y rendimiento modesto (0,68 F1). No se dispone de otras alternativas dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento fueron generadas por Gemini y no verificadas humanamente: el F1 de 0,68 se mide contra etiquetas ruidosas y no garantiza calidad real.
- Los textos muy cortos se etiquetan mal: no se clasifica nada por debajo de 70 letras, ni por debajo de 40 si hay tres o mas lineas.
- Obligatorio aplicar el preprocesado `ArabertPreprocessor` antes de la inferencia; no hacerlo degrada el resultado.
- F1 de 0,68 es un rendimiento mediocre para produccion; el modelo de genero no tiene datos de rendimiento publicados.
- Licencia AraBERT: Copyright 2020 American University of Beirut, todos los derechos reservados; no es un producto de dicho organismo y no esta respaldado por el. Consultar `LICENSE` antes de uso comercial.
- Solo arabe; no hay soporte para otros idiomas ni capacidades generativas.
- Riesgo de sesgos heredados del corpus de AraBERT y de las etiquetas de Gemini, no evaluado.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin mantenimiento ni comunidad visible.

## Enlaces

- Hugging Face: https://huggingface.co/limit7/echo-arabert
- Modelo base: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Paper de AraBERT: https://aclanthology.org/2020.wanlp-1.2/ (referencia del articulo citado, no verificada en la busqueda)
- Repositorio de AraBERT: https://github.com/aub-mind/arabert (no verificado en la busqueda)
