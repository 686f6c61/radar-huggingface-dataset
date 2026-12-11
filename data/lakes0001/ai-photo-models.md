# Lakes0001/ai-photo-models

## Resumen

`Lakes0001/ai-photo-models` no es un modelo de lenguaje, sino una coleccion de cinco artefactos ONNX orientados a tareas de vision por computador: reconocimiento facial (ArcFace), intercambio de caras (inswapper, HyperSwap) y restauracion de rostros (GFPGAN 1.4). El repositorio lo publica el usuario Lakes0001 como dependencia remota de AI Photo, una aplicacion Android de retoque fotografico que descarga estos ficheros en el primer arranque. No hay, por tanto, pesos de un transformer generativo ni una model card con arquitectura o datos de entrenamiento propios: el autor solo documenta el proceso de cuantizacion aplicado a modelos de terceros.

La relevancia tecnica esta en el empaquetado: los modelos originales (procedentes de `facefusion/models-3.0.0`) se han reconvertido a ONNX Runtime con cuantizacion estatica QDQ int8 o cuantizacion solo de pesos, con el objetivo de reducir huella de memoria y hacer viable la inferencia en dispositivos moviles. El repo ocupa 0,7 GB y esta etiquetado con `onnx`, `face-swap`, `face-restoration` e `int8`.

Conviene subrayar que la licencia es mixta y restrictiva: ArcFace e inswapper heredan la licencia de InsightFace, limitada a investigacion no comercial, mientras que GFPGAN mantiene Apache 2.0 y HyperSwap no declara licencia de modelo. El repositorio no incluye informacion sobre idiomas, pipeline ni parametros de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de redes ONNX: ArcFace R50, inswapper, HyperSwap 1c 256, GFPGAN 1.4) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision, no de texto) |
| Tipos de cuantizacion | int8 estatica QDQ (ArcFace), int8 solo pesos (inswapper, HyperSwap, GFPGAN w8), fp16 (GFPGAN fp16) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: InsightFace non-commercial + Apache 2.0; HyperSwap sin licencia declarada |
| Formato de pesos | ONNX (`.onnx`) |
| Tamano del repositorio | 0,7 GB |
| Pipeline declarado | No disponible |

## Arquitectura y entrenamiento

El repositorio agrupa cinco ficheros con funciones distintas. `arcface_w600k_r50_int8.onnx` es una red ResNet-50 de extraccion de embeddings faciales, cuantizada estaticamente con ONNX Runtime 1.31.1 en modo QDQ: pesos int8 por canal y activaciones uint8, con calibracion por percentil. `inswapper_128_int8.onnx` deriva del modelo de intercambio facial de InsightFace en fp16; el autor lo revierte a fp32 y cuantiza solo las convoluciones, dejando la matriz emap como initializer final. `hyperswap_1c_256_w8.onnx` es un modelo de intercambio de 256 px entrenado por FaceFusion Labs, cuantizado solo en pesos (convoluciones, deconvoluciones y capas fully connected por canal de salida, con DequantizeLinear previo y activaciones sin cuantizar); el autor reporta una diferencia superior a 51 dB respecto al original. `gfpgan_1.4_w8.onnx` y `gfpgan_1.4_fp16.onnx` son dos variantes del restaurador GFPGAN 1.4 de TencentARC: la primera cuantiza solo pesos de convoluciones y convoluciones moduladas (Mul), con diferencia superior a 53 dB y un pico de memoria en Android unos 900 MB inferior al fp16; la segunda es simplemente una conversion a media precision con entradas y salidas en float32.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineamiento como RLHF o DPO, porque los modelos subyacentes fueron entrenados por terceros (InsightFace, FaceFusion Labs, TencentARC) y el autor solo documenta el proceso de conversion y cuantizacion. Los scripts de generacion estan publicados en el repositorio `photo2ai/ai-photo` (`quantize_faceswap.py`, `convert_gfpgan_fp16.py`, `quantize_weights.py`).

## Capacidades

- Extraccion de embeddings faciales para reconocimiento e identificacion (ArcFace R50, pesos w600k).
- Intercambio de caras en imagenes a 128 px (inswapper) y a 256 px (HyperSwap).
- Restauracion y mejora de rostros de baja calidad (GFPGAN 1.4, en variante int8 y fp16).
- Inferencia en dispositivos moviles Android mediante ONNX Runtime, con modelos optimizados para reducir pico de memoria.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni funciones de chat.

## Casos de uso

- Aplicacion movil de retoque fotografico: AI Photo descarga estos ONNX en el primer arranque y los ejecuta en el dispositivo para ofrecer "cambio de cara en alta definicion" sin enviar fotos a un servidor, lo que reduce latencia y coste de infraestructura.
- Prototipado de pipelines de face swap en local: un desarrollador puede encadenar `inswapper_128_int8.onnx` o `hyperswap_1c_256_w8.onnx` con `arcface_w600k_r50_int8.onnx` para deteccion y alineamiento, y cerrar con `gfpgan_1.4_w8.onnx` para restaurar detalle.
- Restauracion de fotos antiguas o de baja resolucion: GFPGAN 1.4 en su variante fp16 o w8 recupera rasgos faciales en retratos degradados, util en aplicaciones de escaneo y digitalizacion domestica.
- Investigacion academica en reconocimiento facial: ArcFace w600k R50 es una referencia habitual para extraer embeddings y evaluar metricas de verificacion en entornos no comerciales.
- Integracion en apps de edicion con requisitos estrictos de memoria: la variante w8 de GFPGAN reduce el pico de memoria en Android en torno a 900 MB frente al fp16, lo que permite ejecutarla en telefonos de gama media.
- Pruebas de concepto de cuantizacion ONNX: los scripts publicados sirven como ejemplo reproducible de cuantizacion QDQ estatica y de cuantizacion solo de pesos con DequantizeLinear, aplicable a otros modelos de vision.
- Demos educativas de etica y consentimiento en sintesis facial: el propio autor restringe el uso a fotos propias o de personas que hayan dado su consentimiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente aporta metricas de fidelidad de la cuantizacion (diferencia superior a 51 dB para HyperSwap w8 y superior a 53 dB para GFPGAN w8 respecto a los originales), no resultados de MMLU, HumanEval, GSM8K ni metricas de verificacion facial como LFW o IJB-C.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio esta pensado para ejecucion en CPU/GPU movil mediante ONNX Runtime, no para servidores de gran escala.
- GPU recomendadas: no disponibles; el destino principal son SoCs Android con aceleracion NNAPI o GPU integrada.
- Cabe en GPU de consumo: si, los ficheros individuales van de aproximadamente 100 MB a 400 MB, por lo que caben en cualquier GPU consumer con unos pocos GB de VRAM.
- Opciones de despliegue: ONNX Runtime (version de referencia 1.31.1 para la cuantizacion), con posibles backends de ejecucion en Android; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|
| `Lakes0001/ai-photo-models` | Coleccion ONNX cuantizada (face swap + restauracion) | 0,7 GB repo | Mixta: InsightFace no comercial + Apache 2.0 | Hugging Face, 0 descargas |
| `facefusion/models-3.0.0` | Modelos originales sin cuantizar | Mayor que la version cuantizada | Segun cada modelo original | Hugging Face |
| InsightFace (ArcFace, inswapper) | Modelos de reconocimiento e intercambio facial | ~174 MB y ~277 MB en fp16 | Solo investigacion no comercial | Repositorio oficial de InsightFace |
| TencentARC/GFPGAN 1.4 | Restaurador de rostros | ~340 MB | Apache 2.0 | GitHub y Hugging Face |

La comparativa con modelos de lenguaje no aplica: este repositorio no contiene ningun LLM y no compite en la categoria de modelos generativos de texto.

## Limitaciones y advertencias

- Licencia restrictiva: ArcFace e inswapper solo permiten uso no comercial; cualquier despliegue comercial con estos ficheros infringe la licencia de InsightFace.
- HyperSwap no declara licencia de modelo; el autor recomienda verificar antes de usarlo, aunque el codigo de FaceFusion sea OpenRAIL-AS.
- Riesgo de uso malintencionado: la propia model card prohibe el intercambio de caras sin consentimiento y el uso para suplantacion o creacion de contenido enganoso.
- Sesgos: no documentados; al tratarse de modelos de terceros, heredan los sesgos de sus datasets de entrenamiento (no disponibles en esta informacion).
- Alucinacion: no aplica en el sentido de LLM, pero la restauracion GFPGAN puede inventar detalle facial plausible en zonas degradadas.
- Limitaciones de resolucion: inswapper trabaja a 128 px e HyperSwap a 256 px, insuficiente para produccion de alta resolucion sin postproceso.
- Sin soporte de texto ni multilingue: no es un modelo conversacional ni puede usarse para tareas de NLP.
- Repositorio con 0 descargas y 1 like: trazabilidad y mantenimiento inciertos.
- Los ficheros `inswapper_128_int8.onnx` y `gfpgan_1.4_fp16.onnx` se conservan solo por compatibilidad con versiones antiguas de la app (1.0.10-1.0.11 y 1.0.11-1.0.12 respectivamente).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Lakes0001/ai-photo-models
- Modelos originales de FaceFusion: https://huggingface.co/facefusion/models-3.0.0
- Repositorio AI Photo (app Android): https://github.com/photo2ai/ai-photo
- Script de cuantizacion de face swap: https://github.com/photo2ai/ai-photo/blob/main/scripts/quantize_faceswap.py
- Script de conversion GFPGAN fp16: https://github.com/photo2ai/ai-photo/blob/main/scripts/convert_gfpgan_fp16.py
- Script de cuantizacion de pesos: https://github.com/photo2ai/ai-photo/blob/main/scripts/quantize_weights.py
- Licencia de InsightFace: https://github.com/deepinsight/insightface#license
- GFPGAN (TencentARC): https://github.com/TencentARC/GFPGAN
