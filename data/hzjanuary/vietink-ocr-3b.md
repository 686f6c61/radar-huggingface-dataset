# hzjanuary/VietInk-OCR-3B

## Resumen
VietInk-OCR-3B es un adaptador LoRA de codigo abierto para reconocimiento optico de caracteres (OCR) en vietnamita, desarrollado por el usuario hzjanuary y publicado en Hugging Face el 23 de diciembre de 2026. No es un modelo independiente de 3.000 millones de parametros: se trata de un conjunto de pesos PEFT que debe cargarse sobre el checkpoint base fijado `unsloth/DeepSeek-OCR-2` en la revision `5a79b7d84e82a025160ee8d4ebf200c251fcd85c`.

El proyecto aborda la extraccion de texto en vietnamita, un idioma con diacriticos y composicion Unicode que degrada de forma notable el rendimiento de los OCR genericos. El adaptador se entrena con LoRA de rango y alpha 16 sobre 192 paginas sinteticas originales, en una receta de 48 pasos con una perdida final de 0,075809 y 521,2 segundos de tiempo de ejecucion.

Su relevancia es principalmente metodologica y experimental: el autor documenta de forma inusualmente transparente la procedencia del entrenamiento, los hashes SHA-256 y las metricas de una prueba de humo. El estado del modelo es experimental y de solo investigacion, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo base de arquitectura OCR multimodal no detallada en la informacion disponible |
| Parametros totales | No disponible (el adaptador ocupa 345.908.528 bytes; el modelo base se identifica como "DeepSeek-OCR-2" sin cifra de parametros desglosada) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA; requiere el checkpoint base fijado) |

Datos adicionales de la ficha: SHA-256 del checkpoint `2a37ea9ddc5898398434ae1818f2c08c6d6f2b481c974069d784a64c76e89d39`; tamanio del repositorio 0,3 GB; 24 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango y alpha 16 montado sobre el checkpoint `unsloth/DeepSeek-OCR-2`. La model card no describe la arquitectura interna del modelo base (tipos de atencion, capas, codificador visual ni mecanismo de fusion imagen-texto), por lo que estos detalles se consideran no disponibles en la informacion proporcionada. El adaptador se infiere con la libreria PEFT y requiere las rutinas de inferencia y el collator OCR documentados en el notebook del autor.

El entrenamiento consiste en una recarga de la misma receta original: 192 paginas sinteticas y 48 pasos de optimizacion, con una perdida medida de 0,075809, un tiempo de ejecucion de 521,2 segundos y un pico de VRAM CUDA reservada de 9.399.435.264 bytes (aproximadamente 9,4 GB). El autor aclara que este checkpoint corresponde a una ejecucion de reentrenamiento: el checkpoint piloto inicial no se transfirio desde su entorno temporal de GPU, de modo que las mediciones previas publicadas en el repositorio de investigacion describen la ejecucion inicial y no exactamente esta. Los conjuntos sinteticos de desarrollo y prueba separan frases de origen y fuentes tipograficas, pero reutilizan familias de disenio. No se documenta el uso de RLHF, DPO ni otros metodos de alineacion.

## Capacidades
- Reconocimiento optico de caracteres en vietnamita sobre imagenes de documentos, orientado a texto impreso y paginas digitalizadas.
- Transcripcion de paginas completas con un unico adaptador LoRA de rango 16 sobre el modelo base OCR.
- Inferencia mediante PEFT con el checkpoint base fijado y los ajustes documentados en el notebook del autor.
- Evaluacion reproducible: el autor proporciona hash SHA-256, tamanio exacto del checkpoint y una prueba de humo sobre un subconjunto fijo de cuatro paginas.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agente, vision general, audio ni modo de pensamiento en la informacion disponible.
- No se documenta soporte multilingue mas alla del vietnamita.

## Casos de uso
- Prototipado de extraccion de texto en vietnamita: el adaptador permite levantar rapidamente un experimento de OCR sobre paginas sinteticas o escaneos controlados, cargando el LoRA sobre el checkpoint base fijado y reutilizando la rutina de inferencia del notebook.
- Investigacion academica sobre adaptacion de bajo rango para OCR en idiomas con diacriticos: la receta de 48 pasos y 192 paginas sinteticas sirve como referencia reproducible para medir el coste minimo de un ajuste LoRA en este dominio.
- Comparacion de metodologias de evaluacion OCR: el par de metricas CER y WER en micro y macro, junto con los archivos JSON de prueba, facilita contrastar protocolos de evaluacion entre grupos de investigacion.
- Deteccion de regresiones en pipelines propios: el hash SHA-256 y el tamanio exacto permiten verificar la integridad del adaptador descargado antes de desplegarlo en un entorno de pruebas.
- Generacion de datos de entrenamiento para otros modelos: las transcripciones obtenidas sobre paginas sinteticas pueden servir como pseudoetiquetas para construir corpus de ajuste de OCR vietnamita, siempre que se valide la calidad manualmente.
- Docencia y demostraciones tecnicas: el modelo ilustra el ciclo completo de un adaptador PEFT, desde el entrenamiento hasta la recarga en una sesion nueva, con metricas antes y despues del ajuste.

## Benchmarks y rendimiento
Los unicos datos publicados corresponden a una prueba de humo sobre un subconjunto fijo de cuatro paginas sinteticas, no al conjunto completo ni a documentos reales.

| Metrica | Antes del adaptador | Despues del adaptador |
|---|---|---|
| CER micro | 77,15 % | 3,41 % |
| WER micro | 97,46 % | 4,66 % |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros estandares, ni comparativas con modelos similares. Las mediciones en documentos reales del piloto inicial no son validas para este checkpoint: segun el autor, dos paginas gubernamentales completadas presentaban CER alto (un escaneo firmado de chinhphu.vn y un PDF digital de Hanoi renderizado a 200 dpi), y la inferencia sobre una tercera pagina de Hanoi se interrumpio.

## Requisitos de hardware
- VRAM para inferencia: no disponible como cifra directa; el pico de VRAM CUDA reservada durante el entrenamiento fue de 9.399.435.264 bytes (aproximadamente 9,4 GB), por lo que la inferencia con el LoRA cargado mas el modelo base deberia situarse en un orden de magnitud similar, sin que el autor publique el dato exacto.
- GPU recomendadas: no disponibles en la informacion proporcionada. El requisito de facto es disponer de al menos los 9,4 GB de VRAM observados en entrenamiento.
- Encaje en GPU de consumo: no confirmado; los 9,4 GB medidos durante el entrenamiento estan por debajo de los 16 GB de una RTX 4090 y de los 24 GB de una RTX 3090, pero no se documenta una prueba de inferencia en hardware de consumo.
- Opciones de despliegue: PEFT con el checkpoint base fijado `unsloth/DeepSeek-OCR-2` (revision `5a79b7d84e82a025160ee8d4ebf200c251fcd85c`) y el collator OCR de upstream de Unsloth. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el unico dato temporal publicado es el tiempo de entrenamiento (521,2 segundos para 48 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VietInk-OCR-3B | Adaptador LoRA de 345.908.528 bytes sobre base no desglosada | No disponible | Apache-2.0 | Hugging Face (24 descargas) | Experimental, solo vietnamita |
| unsloth/DeepSeek-OCR-2 | No disponible | No disponible | Apache-2.0 | Hugging Face | Modelo base sobre el que se monta el adaptador |
| Alternativas OCR para vietnamita | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparables en la informacion proporcionada |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria con cifras verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias
- No es un modelo independiente: requiere obligatoriamente el checkpoint base fijado `unsloth/DeepSeek-OCR-2` en la revision `5a79b7d84e82a025160ee8d4ebf200c251fcd85c`. Cargarlo sobre otra revision o variante no esta respaldado.
- Uso exclusivamente de investigacion: el autor lo descarta para calificacion no supervisada, registros oficiales o cualquier extraccion de alto riesgo.
- Precision en documentos reales no establecida: los datos sinteticos de desarrollo y prueba separan frases de origen y fuentes, pero reutilizan familias de disenio, lo que puede inflar las metricas respecto a documentos reales.
- Las metricas de la prueba de humo (CER 3,41 %, WER 4,66 %) proceden de cuatro paginas sinteticas y no deben extrapolarse al conjunto completo ni a escaneos reales.
- Las mediciones del piloto inicial no describen este checkpoint, que es fruto de una ejecucion de reentrenamiento distinta.
- Riesgo de alucinacion y sesgos: no se documentan analisis especificos en la informacion proporcionada, aunque se trata de un modelo generativo de OCR con corpus sintetico que puede producir transcripciones plausibles pero incorrectas.
- Licencias combinadas: el modelo base es Apache-2.0, pero el notebook de entrenamiento original se publica bajo LGPL-3.0 y el collator OCR procede del notebook de Unsloth en el commit `721738b629b5d21611784e593df3d7350a33a536`. Deben revisarse los terminos de cada componente antes de su reutilizacion.
- Codigo remoto: el autor recomienda revisar el codigo remoto del modelo antes de habilitarlo.
- Comportamiento no verificado en produccion: no hay datos de latencia, throughput ni estabilidad a largo plazo en entornos de servicio.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hzjanuary/VietInk-OCR-3B
- Modelo base: https://huggingface.co/unsloth/DeepSeek-OCR-2
- Repositorio de investigacion: https://github.com/hzjanuary/vietink-ocr
- Notebook fijado: https://github.com/hzjanuary/vietink-ocr/blob/22c757912d57220eabdb4e3e8aedec9f60d67f95/notebooks/vietink_ocr_3b_pilot.ipynb
- Procedencia de documentos upstream: https://github.com/nrl-ai/nom-vn/blob/2c99458ff55d7aa6b8c97398e2f0b1282efbcb73/benchmarks/data/vn_documents_ocr_v2/README.md#why-image-only-pdfs
- Notebook upstream del collator OCR: https://github.com/unslothai/unsloth (commit 721738b629b5d21611784e593df3d7350a33a536, ruta no especificada en la informacion disponible)
