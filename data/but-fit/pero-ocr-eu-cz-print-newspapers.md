# BUT-FIT/pero-ocr-eu-cz-print-newspapers

## Resumen

PERO OCR es un modelo de reconocimiento optico de caracteres (OCR) especializado en lineas de texto de documentos impresos, desarrollado por el grupo BUT-FIT (Brno University of Technology, Faculty of Information Technology). Esta variante concreta, `pero-ocr-eu-cz-print-newspapers`, corresponde al modelo publico de la release `pero_eu_cz_print_newspapers_2022-09-26` del proyecto PERO OCR y esta afinado para periodicos checos de baja calidad digitalizados desde microfilm. A diferencia de los modelos OCR multimodales de gran tamano, este es un modelo compacto de vision a texto que procesa una unica linea de texto por inferencia y devuelve su transcripcion.

La relevancia del modelo reside en su especializacion: el OCR generico suele degradarse con documentos historicos impresos, ruido de digitalizacion y tipografias antiguas. Este modelo, con unos 17 millones de parametros y una salida de 511 clases (latin con diacriticos europeos, cirilico, griego, puntuacion y digitos), esta pensado para digitalizacion masiva de fondos documentales. Su licencia BSD 3-Clause y su naturaleza compacta lo hacen viable en entornos de produccion con recursos limitados.

Esta version del repositorio no altera los pesos originales de la release, sino unicamente la forma de almacenar la red: los ficheros TorchScript originales tenian fijado el dispositivo de exportacion (`cuda:0` o `cpu`), lo que impedia usar el fichero GPU en cualquier GPU distinta de la primera. Aqui el dispositivo se infiere de la entrada, de modo que un unico fichero funciona tanto en CPU como en cualquier GPU, con salidas (logits) identicas bit a bit a las de la release original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone convolucional VGG (inicializado con ImageNet) + LSTM bidireccional multi-escala, entrenado con CTC |
| Parametros totales | Aproximadamente 17 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa una linea de texto por inferencia; altura de linea 40 px, escala 1.25) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Checo (`cs`) como idioma declarado; segun el autor, lee bien la mayoria de documentos impresos en escritura latina y la mayoria de lenguas europeas |
| Licencia | BSD 3-Clause |
| Formato de pesos | TorchScript (`model.pt`, con alias `model.pt.cpu`), mas `ocr_engine.json` y `config.ini` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de PERO OCR para reconocimiento de lineas: un backbone convolucional de tipo VGG inicializado con pesos de ImageNet, seguido de una capa LSTM bidireccional multi-escala y una cabeza de salida con 511 clases entrenada con la funcion de perdida CTC (Connectionist Temporal Classification). Esta combinacion permite alinear secuencias de caracteres sin segmentacion previa a nivel de caracter, lo que es adecuado para lineas de texto de longitud variable.

El entrenamiento se realizo sobre documentos impresos europeos, con especial enfasis en periodicos checos de baja calidad digitalizados desde microfilm. No se dispone en la informacion proporcionada del numero exacto de tokens, de la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO (no aplicables en un modelo OCR de este tipo). La innovacion destacable de este repositorio no es arquitectonica sino de empaquetado: la eliminacion del dispositivo fijado en los ficheros TorchScript exportados, permitiendo portabilidad entre CPU y GPU sin cambios en los pesos ni en los logits.

## Capacidades

- Reconocimiento de texto impreso a nivel de linea: recibe una imagen de linea de texto y devuelve su transcripcion.
- Cobertura de 511 clases de salida: latin con diacriticos europeos, cirilico, griego, puntuacion y digitos.
- Lectura de documentos historicos impresos, incluidos periodicos de baja calidad digitalizados desde microfilm.
- Lectura de la mayoria de documentos impresos en escritura latina y de la mayoria de lenguas europeas, segun el autor.
- Salida sin normalizacion: transcribe lo que ve, incluyendo caracteres historicos y ligaduras.
- Integracion con el ecosistema pero-ocr y con MetaKat para lectura de lineas ya localizadas.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de imagen a texto.

## Casos de uso

- Digitalizacion masiva de hemerotecas: el modelo procesa linea a linea los periodicos checos digitalizados desde microfilm, el escenario para el que fue afinado, permitiendo generar texto buscable a partir de imagenes de baja calidad.
- Construccion de corpus historicos: investigadores pueden transcribir colecciones completas de prensa antigua y obtener texto con caracteres y ligaduras historicas preservadas, util para estudios linguisticos y filologicos.
- Pipelines de OCR con pero-ocr: se integra como motor de reconocimiento de lineas dentro de la configuracion `[OCR]` de pero-ocr, combinado con un modelo de layout y el recortador de lineas adecuado.
- Procesamiento de documentos europeos multilingues: aunque declarado para checo, el autor indica buen rendimiento en la mayoria de lenguas europeas con escritura latina, lo que permite usarlo en fondos plurilingues.
- Extraccion de texto en archivos y bibliotecas: catalogacion y generacion de indices de texto completo para fondos impresos historicos.
- Despliegue en entornos con recursos limitados: con unos 17 M de parametros, el modelo cabe holgadamente en CPU y en GPUs de consumo, lo que permite procesar lotes grandes sin infraestructura especializada.
- Integracion con MetaKat: lectura automatica de lineas detectadas previamente por el pipeline de MetaKat en flujos de digitalizacion documental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy reducida, del orden de cientos de MB o menos, dado el tamano de 17 M de parametros y el procesamiento de una linea por inferencia; no se dispone de cifra oficial.
- GPU recomendadas: cualquier GPU moderna es suficiente; el modelo esta pensado para ejecutarse tambien en CPU. No requiere A100 ni H100.
- Cabe en GPU de consumo: si, en cualquier GPU de consumo actual, e incluso en CPU.
- Opciones de despliegue: pero-ocr (libreria oficial, con `METHOD = pytorch_ocr`), TorchScript nativo, y MetaKat como consumidor. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BUT-FIT/pero-ocr-eu-cz-print-newspapers | ~17 M | No disponible (linea a linea) | Checo declarado; latin y lenguas europeas segun autor | BSD 3-Clause | Hugging Face |
| Modelos OCR genericos multimodales (p. ej. familia TrOCR) | No disponible | No disponible | Multiples | Variable | Hugging Face |
| Tesseract (motor OCR clasico) | No aplica (no neuronal en su nucleo) | No aplica | Multiples | Apache 2.0 | Codigo abierto |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Solo texto impreso: no reconoce escritura manuscrita ni fuentes Fraktur (goticas).
- No puede representar las vocales alemanas antiguas con pequena e superpuesta (`aͤ oͤ uͤ`), por lo que el aleman antiguo se lee, como mucho, con ortografia modernizada.
- La salida no esta normalizada: incluye caracteres historicos y ligaduras, lo que puede requerir postprocesado para ciertos usos.
- El modelo solo hace reconocimiento de lineas; no incluye el modelo de layout de la release, que debe aportarse por separado.
- Idioma declarado unicamente checo; el soporte de otras lenguas europeas es una afirmacion cualitativa del autor, no cuantificada.
- Riesgo de errores de transcripcion en documentos muy degradados; no se han publicado tasas de error en la informacion disponible.
- No se dispone de informacion sobre sesgos especificos; al ser un modelo OCR, los sesgos relevantes serian los de los datos de entrenamiento (predominio de prensa checa).
- Licencia BSD 3-Clause: permite uso comercial con atribucion y sin endoso del nombre del autor; conviene revisar el texto completo de la licencia.
- Para produccion, es necesario acompanar el modelo del recortador de lineas con el que fue entrenado (altura 40 px, escala 1.25) y de un modelo de layout.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BUT-FIT/pero-ocr-eu-cz-print-newspapers
- Repositorio pero-ocr: https://github.com/DCGM/pero-ocr
- Descarga de la release original `pero_eu_cz_print_newspapers_2022-09-26`: https://nextcloud.fit.vutbr.cz/s/NtAbHTNkZFpapdJ
- MetaKat: https://github.com/DCGM/MetaKat
- Licencia BSD 3-Clause (fichero LICENSE del repositorio): https://huggingface.co/BUT-FIT/pero-ocr-eu-cz-print-newspapers/blob/main/LICENSE
