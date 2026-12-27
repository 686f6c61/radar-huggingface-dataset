# finema-lab/FinemaOCR-V1-pre-release

## Resumen
FinemaOCR-V1-pre-release es la version previa del modelo OCR de Finema (finema-lab), una herramienta ligera para el reconocimiento de texto en documentos tailandeses e ingleses. Dado una imagen de pagina, devuelve el texto en orden de lectura, con una caja (box) y una puntuacion de confianza por linea. Su interes principal es la eficiencia: se compone de dos archivos ONNX (detector y reconocedor) que suman unos 8,4 MB y funcionan en CPU.

La version pre-release contiene el reconocedor original (300.000 actualizaciones); la version FinemaOCR-V1 actual lo sustituye por uno entrenado con 600.000 actualizaciones, con el mismo detector, codificacion y formato de entrada/salida, por lo que es un reemplazo directo. La ficha describe la version pre-release, que se mantiene por referencia y reproducibilidad.

El modelo cubre un nicho poco servido: OCR de alta eficiencia para tailandes, idioma con diacriticos tonales (่ ้ ๊ ๋) que suele penalizar a los modelos multilingues genericos. La liberacion es relevante por su huella minima (apto para dispositivos de borde y pipelines de bajo coste) y por la transparencia en la evaluacion, con CER desglosado por tipo de documento y por escritura manuscrita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR en dos etapas: detector de lineas (PP-OCRv6 tiny, PaddlePaddle) + reconocedor tipo red neuronal convolucional/secuencial con CTC |
| Parametros totales | Reconocedor: 1,64 M parametros (6,6 MB). Detector: no disponible (archivo de 1,8 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de reconocimiento por linea; entrada de hasta 3200 px de ancho y 48 px de alto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Tailandes (th), ingles (en), digitos tailandeses y arabigos, simbolos comunes |
| Licencia | finema-model-license (licencia personalizada, categoria "other") |
| Formato de pesos | ONNX (model.onnx y det.onnx) |

## Arquitectura y entrenamiento
El pipeline consta de dos modelos ONNX. El detector `det.onnx` es el PP-OCRv6 tiny de PaddlePaddle (1,8 MB, sin modificar): predice un mapa de probabilidad de texto; las regiones por encima de 0,3 generan cajas rotadas, las cajas con puntuacion inferior a 0,6 se descartan y el resto se expanden con DB unclip ratio 1,5. Cada caja se recorta mediante warp de perspectiva, y las cajas mas altas que anchas se tratan como texto vertical y se giran. El reconocedor `model.onnx` procesa cada recorte (altura fija 48, ancho redondeado al multiplo de 16) con normalizacion a `[-1, 1]` y decodificacion CTC codiciosa (greedy) sobre 530 clases definidas en `charset.json`. Tras el reconocimiento, las lineas se ordenan de arriba abajo agrupando por filas.

El entrenamiento se realizo exclusivamente con datos sinteticos: no se usaron escaneos reales, fotos ni muestras manuscritas. El reconocedor pre-release se entreno durante 300.000 actualizaciones; la version actual de FernemaOCR-V1 lo hace con 600.000 actualizaciones. La evaluacion se hace sobre conjuntos reservados, incluida una muestra real de 3.108 lineas de documentos legales y gubernamentales tailandeses nunca usados en entrenamiento ni seleccion.

En el preprocesado, el recorte se convierte a escala de grises y se aplana el fondo (estimado por columnas a partir de margenes superior e inferior), de modo que el modelo siempre ve texto oscuro sobre fondo blanco.

## Capacidades
- Generacion de texto a partir de imagen de pagina (page → lineas → texto) en orden de lectura.
- Reconocimiento de lineas sueltas ya recortadas, sin pasar por el detector.
- Deteccion de lineas con caja de cuatro esquinas (en sentido horario desde la esquina superior izquierda) y puntuacion de confianza por linea.
- Soporte de texto vertical (rotacion de cajas mucho mas altas que anchas).
- Reconocimiento de tailandes e ingles, digitos tailandeses y arabigos, y simbolos comunes.
- Decodificacion CTC codiciosa; umbral configurable (`page.min_confidence`) para descartar lineas de baja confianza (sellos, firmas, ruido).
- Lote dinamico y tamano dinamico en formato ONNX; funciona en ONNX Runtime sobre CPU o GPU.
- Capacidad de filtrar ruido mediante umbral de confianza (aviso: confianzas por debajo de ~0,8 suelen indicar recorte malo o texto ilegible).

## Casos de uso
- Digitalizacion de documentos legales y gubernamentales tailandeses: el modelo esta evaluado especificamente en escaneos reales de este dominio (CER del 3,53 % en 3.108 lineas), por lo que es adecuado para extraer texto de sentencias, contratos y expedientes.
- Procesamiento de formularios impresos: el deteccion de lineas + reconocimiento devuelve texto y cajas que permiten reconstruir posiciones en el formulario; el conjunto sintetico incluye formularios impresos, aunque no hay evaluacion separada delimitada por tipo.
- Automatizacion de atencion al cliente con datos en tailandes: lineas de OCR para digitalizar facturas o justificantes enviados por usuarios; al ser ONNX en CPU, se puede integrar en microservicios sin GPU.
- Pipelines de bajo coste en borde o movil: los 8,4 MB totales y la ejecucion en ONNX Runtime en CPU permiten desplegar OCR en dispositivos con recursos limitados.
- Preprocesado para extraccion de informacion (ETS): el resultado (texto por linea + caja + confianza) es un insumo directo para NER o extraccion de campos en facturas y contratos.
- Busqueda y indexacion de archivos escaneados: al devolver orden de lectura y lineas con confianza, se puede construir un indice de texto y filtrar lineas por debajo del umbral de confianza.
- Procesamiento de documentos con marcas tonales tailandesas: el modelo reporta una tasa de error de marcas tonales del 9,45 % en escaneos reales, menor que la version previa (10,8 %).

## Benchmarks y rendimiento
Resultados de evaluacion publicados en la model card (CER = distancia de edicion de caracteres / longitud de referencia, texto normalizado NFC, decodificacion codiciosa, sin modelo de lenguaje).

| Conjunto de prueba | Lineas | CER | Coincidencia exacta de linea | Tasa de error en marcas tonales |
|---|---:|---:|---:|---:|
| Escaneos reales [tailandes legal y gubernamental] (reservado) | 3.108 | 3,53 % | 56,0 % | 9,45 % |
| Sintetico reservado (impreso, formularios, fotos, manuscrito) | 48.039 | 1,44 % | 85,1 % | no disponible |

Subconjunto de 584 recortes reales con etiquetas verificadas a mano (reservado):

| Segmento | Lineas | CER |
|---|---:|---:|
| Impreso (digital, escaneo legal, fotografia, texto en escena) | 353 | 3,6 % |
| Manuscrito tailandes real | 231 | 47,2 % |

Comparativa con la version previa (300k) y la actual (600k):

| Metrica | Previa (300k) | Actual (600k) |
|---|---:|---:|
| CER en escaneos reales (3.108 lineas) | 3,57 % | 3,53 % |
| Coincidencia exacta de linea en escaneos reales | 55,4 % | 56,0 % |
| Tasa de error en marcas tonales | 10,8 % | 9,45 % |
| CER sintetico reservado | 1,64 % | 1,44 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) por la naturaleza de la tarea (OCR). No constan datos de comparacion directa frente a modelos como PaddleOCR en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no aplica para ejecucion en CPU; tamano total de los archivos ONNX: 8,4 MB (reconocedor 6,6 MB + detector 1,8 MB).
- GPU recomendadas: no se especifican; ONNX Runtime permite ejecucion en CPU o GPU (GPU no detallada en la informacion).
- Cabe en GPU de consumo y en CPU: si, por el tamano minimo (8,4 MB) y la ejecucion en ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), con `inference.py` de referencia; llamada directa a `model.onnx` y `det.onnx`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un pipeline OCR ONNX).
- Latencia y throughput: no disponibles en la informacion; la model card indica que "funciona rapido en CPU" sin cifras concretas.
- Escalado de imagen: el lado largo se reduce a 1280 px antes de la deteccion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Rendimiento | Disponibilidad |
|---|---|---:|---|---|---|
| FinemaOCR-V1-pre-release | 1,64 M (reconocedor) + detector 1,8 MB | 48 px de alto, hasta 3200 px de ancho | finema-model-license | CER 3,53 % escaneos reales; 47,2 % manuscrito | ONNX en Hugging Face |
| FinemaOCR-V1 (actual) | Misma arquitectura, reconocedor entrenado a 600k | Igual | finema-model-license | CER 3,53 %; exacta 56,0 %; tono 9,45 % | ONNX en Hugging Face |
| PaddleOCR (PP-OCRv6 tiny, como componente) | No disponible | No disponible | No disponible | No disponible en la informacion | Usado como detector en este pipeline |
| Otros OCR tailandes (p. ej. Tesseract, EasyOCR) | No disponible | No disponible | No disponible | No disponible en la informacion | No disponible en la informacion |

No se dispone de datos comparativos directos con otros sistemas OCR en la informacion proporcionada.

## Limitaciones y advertencias
- Manuscrito: el CER en manuscrito tailandes real es del 47,2 % en el subconjunto verificado, por lo que no es adecuado para lectura de escritura a mano sin revision humana.
- Marcas tonales: tasa de error del 9,45 % en escaneos reales; en tareas sensibles al significado del tailandes conviene verificar.
- Confianza baja: puntuaciones por debajo de ~0,8 suelen indicar recorte defectuoso o texto ilegible; deben filtrarse o revisarse.
- Alucinacion: es un modelo OCR discriminatorio con decodificacion CTC, sin generacion libre; el riesgo principal es confusion de caracteres, no invencion de texto. No obstante, el umbral de confianza puede filtrar lineas erroneas.
- Sesgo de dominio: entrenado solo con datos sinteticos; el rendimiento en fotografias, ruido, rotaciones o fondos complejos puede degradarse respecto a escaneos limpios.
- Preprocesado estricto: el reconocedor debe recibir el recorte exactamente como se describe (altura 48, ancho multiplo de 16, gris con fondo aplanado, normalizacion `(pixel/255 - 0.5)/0.5`, layout CHW); desviaciones reducen la precision.
- Licencia: "finema-model-license" (categoria "other"), distinta de las licencias open source estandar. Las condiciones de uso comercial no se detallan en la informacion; es necesario consultar el texto completo antes de usos comerciales.
- Cobertura idiomatica: solo tailandes e ingles; no se reporta soporte de otros idiomas.
- Version pre-release: la model card recomienda usar FinemaOCR-V1 para trabajo nuevo; esta version se conserva solo por referencia y reproducibilidad.
- Repo en fecha de consulta: 0 descargas y 0 likes, sin datos de comunidad ni mantenimiento posterior.

## Enlaces
- Página del modelo en Hugging Face: https://huggingface.co/finema-lab/FinemaOCR-V1-pre-release
- Version actual (recomendada): https://huggingface.co/finema-lab/FinemaOCR-V1
- Web del autor (Finema): https://finema.co
- Resultado de busqueda web sin relacion (descartado por irrelevante): no se incluye contenido adulto ni util para la ficha.
