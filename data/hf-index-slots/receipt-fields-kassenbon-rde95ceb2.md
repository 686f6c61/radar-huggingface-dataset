# hf-index-slots/receipt-fields-kassenbon-rde95ceb2

## Resumen

`receipt-fields-kassenbon-rde95ceb2` es un artefacto publicado bajo el espacio `hf-index-slots` que, segun su model card, extrae ocho campos estructurados (comercio, fecha, hora, numero de recibo, total, impuesto, metodo de pago y numero de articulos) a partir de fotografias de tickets alemanes (Kassenbons). El autor del perfil no esta identificado y el repositorio no declara una empresa o institucion responsable.

Su interes tecnico radica en que no es un modelo neuronal generativo convencional: el pipeline descrito combina OCR con Tesseract (modelo de ingles) y un analizador basado en reglas escrito en Python (`receipt_parser.py`), mas un diccionario de nombres de comercios (`data/merchant_names.txt`) aprendido de las etiquetas de entrenamiento para corregir la transcripcion del nombre de la tienda. El autor afirma que funciona sin conexion en 2 nucleos de CPU y sin dependencias extra salvo Pillow, lo que lo convierte en un caso de estudio mas que en un modelo de lenguajes.

La relevancia es limitada por su estado: 0 descargas, 0 likes, sin licencia declarada, sin idiomas declarados y sin resultados de benchmark. Cualquier evaluacion seria debe tratar el repositorio como no verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplicable / no disponible (pipeline de OCR con Tesseract y analizador de reglas en Python, no red neuronal) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (el OCR utiliza el modelo de ingles de Tesseract aunque el dominio es de tickets alemanes) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio incluye scripts Python y datos auxiliares, no pesos) |

## Arquitectura y entrenamiento

Segun la model card, el sistema no se apoya en un transformer sino en una tuberia determinista: OCR con Tesseract (modelo en ingles), parsing de reglas alemanas sobre el texto reconocido y normalizacion del nombre del comercio contra un listado de nombres conocidos aprendido de las etiquetas de entrenamiento. La salida es un JSON por linea con las claves `id`, `merchant`, `date`, `time`, `receipt_no`, `total`, `tax`, `payment` e `item_count`.

No se documenta el conjunto de entrenamiento (numero de imagenes, origen o reparto), ni si hubo entrenamiento supervisado de algun componente, ni procesos de ajuste por RLHF o DPO, que no aplican a este tipo de sistema. No se menciona ninguna innovacion como decodificacion especulativa o atencion lineal.

## Capacidades

- Extraccion de 8 campos estructurados de fotos de tickets alemanes: `merchant`, `date`, `time`, `receipt_no`, `total`, `tax`, `payment` e `item_count`.
- Ejecucion offline en 2 nucleos de CPU, sin conexion a red.
- Normalizacion del nombre del comercio contra un diccionario extraido de las etiquetas del conjunto de entrenamiento.
- Entrada por directorio de imagenes y salida en JSONL via `python predict.py --input <dir> --output <predictions.jsonl>`.
- Preprocesado opcional de imagenes con Pillow.
- Tool calling, agentes, razonamiento multietapa, matematicas y vision: no disponibles / no soportados explicitamente.

## Casos de uso

- Digitalizacion de gastos para contabilidad: procesar por lotes un directorio de fotos de tickets y generar un JSONL con fecha, total e impuesto listo para volcar a una hoja de calculo o ERP, con la ventaja de no requerir GPU ni red.
- Automatizacion en punto de venta o back-office: integracion en un script periodico que escanee una carpeta de imagenes y consolide los campos `receipt_no`, `total` y `payment` en una base de datos de caja.
- Conciliacion de pagos: usar los campos `payment` y `total` para cruzar tickets con extractos bancarios o cierres de TPV, aunque la fiabilidad del OCR en originales degradados no esta documentada.
- Clasificacion y control de articulos: el campo `item_count` permite validar que el numero de lineas detectadas coincide con el esperado en cada ticket, como filtro de calidad en un flujo de verificacion manual.
- Prototipado en entornos sin infraestructura: al ejecutarse en 2 CPU sin dependencias adicionales, sirve para pruebas de concepto de extraccion documental en portatiles o contenedores modestos.
- Normalizacion de nombres de comercio: `data/merchant_names.txt` puede reutilizarse para corregir variantes de OCR de comercios conocidos en otras tuberias de digitalizacion de tickets.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: el autor indica que funciona offline en 2 nucleos de CPU; no se requieren GPU ni VRAM.
- GPU recomendadas: no aplica ni se documenta; el sistema no tiene pesos neuronales propios.
- GPU de consumo: irrelevante para esta arquitectura; ejecutable en cualquier equipo con Python y Tesseract instalado.
- Despliegue: script de linea de comandos (`predict.py`), sin soporte documentado en vLLM, llama.cpp, Ollama ni TGI, al no existir un modelo de pesos.
- Latencia y throughput: no disponibles; no se publican tiempos por imagen.

## Comparativa con modelos similares

| Criterio | receipt-fields-kassenbon-rde95ceb2 | Modelos de extraccion documental basados en LLM (genericos) | Herramientas OCR clasicas con reglas (p. ej. Tesseract + plantillas) |
|---|---|---|---|
| Parametros | No disponible (sin pesos propios) | Cientos de millones a decenas de miles de millones | No aplica |
| Contexto | No disponible | Decenas de miles de tokens segun modelo | No aplica |
| Rendimiento en tickets alemanes | No documentado | No documentado en esta ficha | Depende de la plantilla |
| Licencia | No disponible | Variables segun modelo | Habitualmente licencias permisivas |
| Disponibilidad | Repositorio con 0 descargas y 0 likes | Amplia | Amplia |

No se dispone de datos suficientes para una comparativa cuantitativa fiable; las alternativas mostradas son categorias, no modelos concretos verificados en la informacion proporcionada.

## Limitaciones y advertencias

- Repositorio sin licencia declarada: no hay autorizacion explicita para uso comercial, redistribucion ni modificacion. Tratarlo como no apto para produccion hasta obtener aclaracion del autor.
- Sin datos de idiomas declarados; el OCR usa el modelo de ingles de Tesseract aunque los tickets sean alemanes, lo que puede degradar el reconocimiento de caracteres y de importes con formato aleman.
- Riesgo de error en la extracion de importes, fechas y numeros de recibo por dependencia de OCR y reglas; no hay metricas que cuantifiquen la tasa de acierto.
- El diccionario de comercios proviene de las etiquetas de entrenamiento, por lo que puede fallar o forzar nombres incorrectos ante comercios no vistos.
- Cero descargas y cero likes; el identificador `hf-index-slots` sugiere un artefacto de indice o plantilla, no un modelo validado.
- No se documentan sesgos ni riesgos de alucinacion en sentido generativo, pero si el riesgo de extraccion silenciosamente incorrecta con apariencia de campo valido.
- No hay informacion sobre tamanos o calidad de imagen soportados ni sobre preprocesado, mas alla de un fallback opcional con Pillow.

## Enlaces

- Hugging Face: https://huggingface.co/hf-index-slots/receipt-fields-kassenbon-rde95ceb2
- Paper, blog, demo o repositorio adicionales: no disponibles en la informacion proporcionada.
