# nectec/Pathumma-vision-3.1.0

## Resumen

Pathumma-vision-3.1.0 es un modelo de OCR y parsing de documentos tailandeses desarrollado por NECTEC (Centro Nacional de Electronica y Tecnologia de Computadores de Tailandia). Se trata de un fine-tune completo de nvidia/Nemotron-3.5-Parse, un modelo de 0,63B parametros con arquitectura vision encoder + text decoder, adaptado para leer imagenes de paginas (escaneos, fotos o PDF renderizado) y devolver Markdown con tablas en HTML, ademas de bounding boxes y clases de layout por bloque.

El modelo resuelve un problema especifico y poco cubierto: el OCR de documentos tailandeses con estructuras complejas (tablas con celdas combinadas, formularios, texto manuscrito). Su relevancia radica en que mejora al modelo base en la mayoria de los conjuntos de evaluacion tailandeses, manteniendo la misma licencia permisiva OpenMDW-1.1, y en que incluye un script de inferencia (thai_ocr.py) con los ajustes de decodificacion exactos usados en la evaluacion, incluyendo un loop guard para evitar repeticiones.

Con 630,8 millones de parametros y un tamaño de repositorio de 2,5 GB, el modelo esta pensado para despliegue en GPU (probado en A100 en bfloat16), no para inferencia en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision encoder + text decoder (base: Nemotron-3.5-Parse) |
| Parametros totales | 630.800.504 (0,63B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limite de generacion: 8.744 tokens nuevos) |
| Tipos de cuantizacion | No disponible (evaluado en bfloat16) |
| Idiomas soportados | Tailandes (th) con ingles mezclado (en) |
| Licencia | OpenMDW-1.1 (tokenizer: MIT) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/Nemotron-3.5-Parse, con un encoder de vision y un decoder de texto, y se ha sometido a un fine-tune completo durante 2 epocas con learning rate 2e-5 (el encoder de vision a la mitad de esa tasa), sobre 4x A100 de 40 GB durante aproximadamente 6 horas. El prompt de inferencia activa prediccion de bounding boxes y clases de layout: `</s><s><predict_bbox><predict_classes><output_markdown><predict_text_in_pic>`.

Los datos de entrenamiento consisten en 83.547 imagenes de paginas y lineas tailandesas con etiquetas de texto exactas, divididas en tres grupos: 15.749 paginas reales entrenadas con boxes (las etiquetas no traian boxes, por lo que se leyo cada pagina con el modelo base y se emparejaron los boxes a los bloques de la etiqueta por similitud de texto, usando siempre el texto de la etiqueta y nunca el del modelo), 11.457 paginas sinteticas con boxes, y 56.341 muestras entrenadas solo como Markdown (paginas sinteticas, lineas manuscritas y formularios). Los pesos publicados son una media por tensor de 70% pesos fine-tuneados y 30% pesos base, ya que los pesos puramente fine-tuneados obtenian peores resultados en test externos, principalmente por bucles de repeticion.

La innovacion practica mas destacable es el loop guard: un logits processor que detecta cuando la cola de la salida es un ciclo de como maximo 32 tokens repetido al menos 12 veces y bloquea el token que continuaria el ciclo. Actuo en aproximadamente el 1,5% de las paginas del test (36 de 2.409). Ademas, el script incluye normalizacion de caracteres tailandeses: el modelo escribe sara am (ำ) como dos caracteres (nikhahit + sara aa), que se unifican al caracter unico.

## Capacidades

- OCR de documentos tailandeses: lectura de texto corrido en orden de lectura, encabezados y tablas convertidas a HTML con celdas combinadas preservadas.
- Prediccion de layout: devuelve bounding boxes y clase de layout para cada bloque de texto.
- Salida estructurada en Markdown con tablas HTML embebidas.
- Entrada de imagen de pagina: escaneos, fotografias o paginas de PDF renderizadas.
- Manejo de texto tailandes con ingles mezclado.
- Procesamiento de formularios y lineas manuscritas (entrenado con muestras de ambos tipos).
- Modo de decodificacion greedy con repetition penalty 1.1 y loop guard configurable.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo de vision-lenguaje especializado en parsing de documentos.

## Casos de uso

- Digitalizacion de archivos tailandeses: conversion de escaneos de documentos historicos o administrativos a Markdown buscable, con tablas preservadas como HTML y boxes de layout para reconstruir la estructura de la pagina.
- Extraccion de tablas financieras o contables: el modelo devuelve tablas HTML con celdas combinadas, adecuado para pipelines de extraccion de datos de informes en tailandes (TEDS de 83,9 en Pathumma TableBench).
- Procesamiento de formularios: entrenado con paginas de formulario y lineas manuscritas, puede leer campos rellenados y devolver el texto en orden de lectura.
- Indexacion y busqueda documental: la salida Markdown con texto normalizado (sara am unificado) permite alimentar motores de busqueda o RAG sobre corpus tailandeses.
- Automatizacion de back-office: lectura de facturas, recibos y documentos administrativos tailandeses en lotes mediante el CLI (un .md por pagina) con salida JSON opcional.
- Analisis de layout documental: los bounding boxes y clases por bloque permiten reconstruir la maquetacion de la pagina para tareas de clasificacion o segmentacion posterior.
- Pipelines de digitalizacion de PDF: renderizando primero las paginas a imagen, el modelo procesa cada pagina a 7-9 segundos en A100, apto para volumenes medios en produccion.

## Benchmarks y rendimiento

Resultados publicados por el autor (mayor es mejor). Text score: 100 x (1 - distancia de edicion total / caracteres de referencia totales), tablas eliminadas de ambos lados. Table score: TEDS (implementacion de ThaiOCRBench).

| Test set | Metrica | Tamano | Pathumma-vision-3.1.0 | Nemotron-3.5-Parse (base) | OpenThai2.2-OCR-Markdown |
|---|---|---|---|---|---|
| SEA-DocBench (Thai) | texto | 1.405 paginas | **89,6** | 89,1 | 88,7 |
| ThaiOCRBench, document parsing | texto | 211 paginas | **91,3** | 85,2 | 88,8 |
| Pathumma DocBench | texto | 299 paginas | **95,4** | 94,8 | 95,0 |
| ThaiOCRBench, document parsing | tabla | 144 tablas | **78,2** | 78,0 | 73,9 |
| ThaiOCRBench, tables | tabla | 217 tablas | 74,3 | **75,5** | 70,8 |
| Pathumma TableBench | tabla | 360 tablas | **83,9** | 78,9 | 79,4 |

Antes de puntuar se normalizan de forma identica para todos los modelos y referencias: unificacion de sara am, colapso de rellenos de formulario (puntos o guiones bajos) a `...` y unificacion de simbolos de casilla.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 0,63B parametros en bfloat16 los pesos ocupan aproximadamente 1,3 GB, mas el encoder de vision y las activaciones.
- GPU recomendadas: NVIDIA A100 (configuracion de referencia del autor, 40 GB); el modelo se ejecuta en bfloat16.
- GPU de consumo: no se indica compatibilidad con GPU de consumo; el autor afirma que se necesita GPU.
- Opciones de despliegue: transformers 5.19 (probado), con el script thai_ocr.py incluido en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 7 a 9 segundos por pagina en A100 sobre una muestra pequena de paginas de texto denso.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento (texto / tabla) | Disponibilidad |
|---|---|---|---|---|---|
| Pathumma-vision-3.1.0 | 0,63B | No disponible | OpenMDW-1.1 | 89,6-95,4 texto; 74,3-83,9 tabla | Hugging Face (nectec) |
| Nemotron-3.5-Parse (base) | 0,63B | No disponible | OpenMDW-1.1 | 85,2-94,8 texto; 75,5-78,9 tabla | Hugging Face (nvidia) |
| OpenThai2.2-OCR-Markdown | No disponible | No disponible | No disponible | 88,7-95,0 texto; 70,8-79,4 tabla | No disponible en esta ficha |

Pathumma-vision-3.1.0 supera al base en 4 de los 6 conjuntos evaluados y a OpenThai2.2-OCR-Markdown en 5 de 6.

## Limitaciones y advertencias

- Especializado exclusivamente en tailandes (con ingles mezclado); no soporta otros idiomas.
- El autor advierte que cargar los pesos con otro codigo y ajustes de generacion por defecto da peor calidad; hay que usar las opciones de decodificacion de thai_ocr.py.
- Riesgo de bucles de repeticion: el loop guard actua en aproximadamente el 1,5% de las paginas; con el desactivado el riesgo aumenta.
- Las paginas que alcanzan el limite de 8.744 tokens nuevos se marcan como truncadas (`truncated: True`) y deben revisarse manualmente.
- El modelo escribe sara am como dos caracteres; si se usa fuera de thai_ocr.py hay que aplicar `text.replace("\u0e4d\u0e32", "\u0e33")`, o la busqueda y el scoring contaran cada sara am como error.
- Requiere GPU; no hay confirmacion de ejecucion en CPU.
- Los PDFs deben renderizarse a imagenes de pagina antes de la inferencia.
- Licencia OpenMDW-1.1: las condiciones de uso comercial no se detallan en la informacion disponible; consultar el archivo LICENSE del repositorio.
- El tokenizer tiene licencia MIT (ver TOKENIZER_ATTRIBUTION.md).
- No se han publicado datos de sesgos ni de tasas de alucinacion especificas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nectec/Pathumma-vision-3.1.0
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Parse
