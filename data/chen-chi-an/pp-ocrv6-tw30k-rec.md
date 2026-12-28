# Chen-Chi-An/PP-OCRv6-TW30K-Rec

## Resumen

PP-OCRv6-TW30K-Rec es un modelo de reconocimiento de texto (OCR) en formato ONNX, publicado por el usuario Chen-Chi-An, especializado en texto en chino tradicional. Se trata de un ajuste fino (finetune) del modelo base PaddlePaddle/PP-OCRv6_medium_rec del ecosistema PaddleOCR, orientado a la tarea image-to-text del pipeline de Hugging Face. El repo ocupa 0,1 GB y el acceso está restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.

El modelo resuelve la transcripcion de recortes de linea de texto en imagen a cadenas de caracteres, con foco en el dominio del chino tradicional (TW30K sugiere un conjunto de unos 30.000 caracteres taiwaneses). Su relevancia radica en que el reconocedor base de PP-OCRv6 esta optimizado para chino simplificado, y este finetune cubre la demanda de reconocimiento de caracteres tradicionales que aparecen en documentos, libros y formularios de Taiwan y Hong Kong.

No se dispone de informacion sobre el numero de parametros, la longitud de contexto ni el regimen de entrenamiento; la ficha se completa con los datos disponibles y marca como "no disponible" el resto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de reconocimiento de texto de PP-OCRv6 (basada en PaddleOCR), exportada a ONNX; arquitectura interna exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de linea, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ONNX; cuantizaciones especificas no documentadas) |
| Idiomas soportados | zh (chino tradicional) |
| Licencia | other / all-rights-reserved-for-original-contributions (acceso restringido) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo deriva de PaddlePaddle/PP-OCRv6_medium_rec, el reconocedor medio de la familia PP-OCRv6 de PaddleOCR. La arquitectura base de los reconocedores PP-OCR combina un extractor de caracteristicas convolucional y una cabeza de decodificacion de secuencia (reconocimiento tipo CTC o attention, segun la variante); en esta ficha no se detalla cual de ellas emplea la variante medium_rec. El artefacto publicado esta en formato ONNX, lo que permite inferencia via ONNX Runtime sin dependencia del framework Paddle original.

El ajuste fino se ha realizado presumiblemente sobre un conjunto de datos de texto en chino tradicional (la etiqueta TW30K indica un corpus de unos 30.000 caracteres), pero no se documenta el numero de tokens, la composicion del dataset, ni si hubo fases de RLHF o DPO, que en un modelo discriminativo de OCR no son aplicables. No se reportan innovaciones tecnicas especificas adicionales al modelo base.

## Capacidades

- Reconocimiento de texto en imagen (image-to-text) a nivel de linea, con salida de cadena de caracteres en chino tradicional.
- Optimizado para caracteres del chino tradicional (Taiwan, Hong Kong), frente al sesgo hacia simplificado del modelo base.
- Inferencia en ONNX Runtime, con despliegue multiplataforma (CPU y GPU) sin requerir Paddle.
- Integrable en pipelines de OCR de dos etapas (deteccion de cajas + reconocimiento de linea).
- No dispone de tool calling, function calling, modo agente, vision generativa, audio ni razonamiento multi-paso: es un modelo discriminativo de reconocimiento.
- Capacidades multilingues limitadas: la etiqueta de idioma es unicamente `zh`.

## Casos de uso

- Digitalizacion de documentos historicos y libros en chino tradicional: el modelo transcribe lineas de texto con caracteres tradicionales que los reconocedores genericos tienden a confundir con simplificados.
- Extraccion de datos de formularios y comprobantes de Taiwan: tras detectar los campos, el reconocedor convierte cada recorte en texto utilizable para sistemas contables.
- Procesamiento de correspondencia administrativa: transcripcion de cartas y notificaciones oficiales en chino tradicional para su indexacion en bases de datos.
- Archivado de prensa escrita: OCR de recortes de periodicos y revistas de Hong Kong y Taiwan para su busqueda full-text.
- Pipelines de RAG sobre PDF escaneados: el modelo alimenta el reconocimiento de linea dentro de un pipeline de extraccion que despues indexa el texto para recuperacion aumentada.
- Control de calidad de OCR generico: uso como reconocedor especializado para corregir o validar salidas de modelos orientados a simplificado en corpus tradicionales.
- Integracion en aplicaciones moviles o de escritorio: al estar en ONNX, puede desplegarse en inferencia local sin Paddle, util en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo pesa 0,1 GB, por lo que los pesos caben con holgura en cualquier GPU consumer y en CPU, pero no se documenta el consumo de memoria de inferencia.
- GPU recomendadas: no disponible; por el tamano del artefacto es razonable esperar ejecucion en GPUs consumer (por ejemplo, series RTX) o incluso en CPU via ONNX Runtime, aunque no hay datos confirmados.
- Cabe en GPU consumer: si, segun el tamano del repo (0,1 GB), aunque no se especifica el modelo exacto de GPU.
- Opciones de despliegue: ONNX Runtime (formato publicado), PaddleOCR (por compatibilidad con el modelo base), y frameworks que carguen ONNX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma foco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chen-Chi-An/PP-OCRv6-TW30K-Rec | no disponible | no disponible (linea) | chino tradicional | all-rights-reserved-for-original-contributions | Gated en Hugging Face |
| PaddlePaddle/PP-OCRv6_medium_rec | no disponible | no disponible (linea) | chino (base) | no disponible | Publico |
| Otros reconocedores PaddleOCR (v3/v4) | no disponible | no disponible (linea) | chino simplificado principalmente | Apache 2.0 en la familia PaddleOCR (no confirmado para v6) | Publico |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el modelo es gated y requiere aceptar condiciones en Hugging Face; no es descargable libremente sin ese paso.
- Licencia restrictiva: "all-rights-reserved-for-original-contributions" impide o limita el uso comercial y la redistribucion; revisar los terminos antes de integrarlo en produccion.
- Sesgo de dominio: el finetune esta orientado a chino tradicional; su rendimiento en simplificado o en otros idiomas no esta documentado y podria degradarse.
- Sin datos de evaluacion: no hay benchmarks publicados, por lo que no se puede estimar la tasa de acierto (CER/WER) frente al modelo base.
- Riesgo de alucinacion: como modelo OCR, puede producir transcripciones plausibles pero erroneas en caracteres ambiguos o imagenes de baja calidad; no hay medida de ese riesgo.
- No se documenta el conjunto de entrenamiento ni el preprocesado, lo que dificulta reproducir o auditar el ajuste.
- El nombre TW30K sugiere un vocabulario de ~30.000 caracteres, pero no se confirma; caracteres fuera de ese rango pueden no reconocerse correctamente.

## Enlaces

- Hugging Face: https://huggingface.co/Chen-Chi-An/PP-OCRv6-TW30K-Rec
- Modelo base: https://huggingface.co/PaddlePaddle/PP-OCRv6_medium_rec
