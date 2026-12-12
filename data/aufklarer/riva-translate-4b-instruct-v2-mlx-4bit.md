# aufklarer/Riva-Translate-4B-Instruct-v2-MLX-4bit

## Resumen

Riva-Translate-4B-Instruct-v2-MLX-4bit es una cuantizacion en 4 bits del modelo de traduccion automatica NVIDIA Riva-Translate-4B-Instruct-v2, realizada por el usuario aufklarer para su ejecucion en Apple Silicon mediante el framework MLX. El modelo original de NVIDIA se presenta como un sistema de traduccion neuronal especializado que cubre pares de idiomas entre el ingles y 36 localizaciones no inglesas, y esta construido sobre una arquitectura Mistral de aproximadamente 4.180 millones de parametros.

Esta exportacion concreta permite ejecutar el modelo en equipos Mac con chip de la serie M mediante MLX-LM, reduciendo el peso de los pesos a 2,35 GB gracias a una cuantizacion afin de 4 bits con tamano de grupo 64. Mantiene la plantilla de chat original de NVIDIA basada en pares de idiomas (por ejemplo, "en-de" como mensaje de sistema) y el tokenizador original, de modo que el comportamiento de traduccion deberia ser equivalente al del modelo BF16 de referencia, con la perdida de precision propia de la cuantizacion.

Su relevancia radica en que permite desplegar un traductor multilingue de calidad en hardware de consumo Apple sin necesidad de GPU dedicada ni de infraestructura en la nube, algo especialmente util para aplicaciones locales, prototipado rapido y escenarios con requisitos de privacidad. La ventana de contexto es de 8.192 tokens y la licencia es la NVIDIA Open Model License, que no es una licencia de codigo abierto plena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Mistral (derivada del checkpoint NVIDIA Riva-Translate-4B-Instruct-v2) |
| Parametros totales | 4.179.704.832 (4,18B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | 4-bit affine, group size 64 (MLX); el modelo base admite otras cuantizaciones no documentadas aqui |
| Idiomas soportados | Ingles y 36 localizaciones: ar, bg, cs, da, de, el, en, es, et, fi, fr, hi, hr, hu, id, it, ja, ko, lt, lv, nl, no, pl, pt, ro, ru, sk, sl, sv, th, tr, uk, vi, zh |
| Licencia | NVIDIA Open Model License (etiquetada como "other" en Hugging Face) |
| Formato de pesos | MLX safetensors (model.safetensors de 2,35 GB + indice) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Mistral, con 4,18 mil millones de parametros, adaptado por NVIDIA para traduccion automatica multilingue mediante instrucciones. La model card de esta exportacion no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esa informacion corresponderia a la model card upstream de NVIDIA, que no se ha incluido en la informacion proporcionada.

La innovacion principal de esta version es la cuantizacion afin de 4 bits con tamano de grupo 64 realizada con MLX, que reduce el peso del checkpoint a 2,35 GB manteniendo el tokenizador y la plantilla de chat por pares de idiomas de NVIDIA. El autor advierte de que el CLI de MLX puede mostrar una advertencia generica sobre la expresion regular de Mistral, pero el tokenizador incluido ya usa la expresion esperada y conviene cargarlo con `fix_mistral_regex=False`.

## Capacidades

- Traduccion automatica entre ingles y 36 localizaciones no inglesas, en ambos sentidos, mediante un mensaje de sistema que indica el par de idiomas (por ejemplo, "en-de" o "de-en").
- Traduccion guiada por instrucciones, ya que el modelo es de la variante Instruct.
- Procesamiento de contexto de hasta 8.192 tokens, adecuado para documentos y parrafos largos.
- Soporte multilingue amplio que cubre lenguas europeas, asiaticas y algunas de Europa del Este y del Sudeste Asiatico.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte especifico de generacion de codigo o matematicas mas alla de lo que pueda traducir como texto.

## Casos de uso

- Traduccion de documentacion tecnica en local: el modelo puede traducir manuales y guias entre ingles y cualquiera de los 36 idiomas soportados ejecutandose integramente en un Mac, sin enviar contenido a servicios externos y con contexto de 8.192 tokens por bloque.
- Atencion al cliente multilingue: permite generar respuestas o traducciones de conversaciones en tiempo real para usuarios de distintos idiomas, con una latencia de primer token de 148 ms de mediana en un M5 Pro, adecuada para interfaces interactivas.
- Localizacion de aplicaciones y sitios web: se puede integrar en pipelines de build para traducir cadenas de recursos y textos de interfaz entre ingles y los idiomas objetivo, aprovechando el throughput de 42,4 tokens/s medido.
- Subtitulado y transcripcion: combinado con herramientas de reconocimiento de voz como Speech Swift, permite traducir transcripciones o subtitulos en local, manteniendo la privacidad del audio.
- Procesamiento por lotes de correos y mensajes: traduccion de bandejas de entrada o mensajes de soporte en equipos de escritorio Mac, con un footprint de proceso de 2,80 GiB que cabe en memoria unificada de 16 GB.
- Prototipado e investigacion en traduccion automatica: sirve como modelo de referencia cuantizado para comparar calidad (por ejemplo, 35,35 sacreBLEU en FLORES-101 en-de) frente a versiones BF16 o a otros sistemas, sin necesidad de GPU.
- Aplicaciones de escritorio y moviles para macOS/iOS: al estar en formato MLX, puede integrarse en apps nativas de Apple que requieran traduccion offline.

## Benchmarks y rendimiento

Los datos publicados en la model card se midieron en un Apple M5 Pro con MLX-LM 0.32.2, decodificacion greedy y batch size 1, sobre 200 peticiones FLEURS de ingles↔aleman e ingles↔frances.

| Evaluacion | Resultado |
|---|---|
| Latencia de primer token FLEURS | 148 ms mediana / 244 ms p95 |
| Throughput de salida FLEURS | 42,4 tokens/s |
| Footprint maximo de proceso FLEURS | 2,80 GiB |
| FLORES-101 ingles→aleman devtest (1.012 frases) | 35,35 sacreBLEU (13a), 60,53 chrF++ |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparativas directas con otros modelos de traduccion.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint ocupa 2,35 GB en disco y el proceso alcanza un footprint maximo de 2,80 GiB durante la inferencia, segun la medicion del autor.
- GPU recomendadas: Apple Silicon (serie M1 en adelante); las mediciones oficiales se hicieron en un M5 Pro. No se documenta soporte para GPU NVIDIA o AMD en esta exportacion MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior; con 16 GB hay margen holgado para contexto largo y otras aplicaciones.
- Opciones de despliegue: MLX-LM (CLI `mlx_lm generate` o API Python `mlx_lm.load`/`generate`), con dependencias `mlx==0.32.4`, `mlx-lm==0.32.2` y `transformers==5.14.0`.
- Latencia y throughput: 148 ms de mediana y 244 ms p95 para el primer token; 42,4 tokens/s de salida en M5 Pro con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Riva-Translate-4B-Instruct-v2-MLX-4bit (este) | 4,18B | 8.192 | MLX safetensors 4-bit | NVIDIA Open Model License | Optimizado para Apple Silicon, 2,35 GB |
| nvidia/Riva-Translate-4B-Instruct-v2 (base) | 4,18B | 8.192 | BF16 safetensors | NVIDIA Open Model License | Referencia de calidad; requiere mas memoria y no esta optimizado para MLX |
| Otros traductores multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de informacion suficiente para comparar con alternativas concretas de la misma categoria en terminos de rendimiento medido.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar ligeramente la calidad de traduccion frente al checkpoint BF16 original; no se publican metricas comparativas entre ambas versiones.
- El modelo esta especializado en traduccion y no es un modelo generalista: su uso para generacion libre, codigo o razonamiento fuera del ambito de traduccion no esta documentado.
- La licencia NVIDIA Open Model License no es una licencia de codigo abierto plena; es necesario revisar sus terminos antes de un uso comercial o de redistribucion.
- Solo cubre pares de idiomas que incluyan el ingles; no se documenta traduccion directa entre dos idiomas no ingleses.
- Riesgo de alucinacion y de omisiones en textos largos o muy tecnicos, comun en modelos de traduccion neuronal; conviene validacion humana en dominios sensibles.
- La plantilla de chat requiere indicar correctamente el par de idiomas en el mensaje de sistema; un formato incorrecto puede producir salidas no deseadas.
- El CLI de MLX puede emitir una advertencia sobre la expresion regular del tokenizador; debe cargarse con `fix_mistral_regex=False` para evitar problemas.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado por NVIDIA pueden heredarse sesgos de los corpus de entrenamiento originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/Riva-Translate-4B-Instruct-v2-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2
- Checkpoint fuente fijado: https://huggingface.co/nvidia/Riva-Translate-4B-Instruct-v2/tree/040d958b128018ff0bed2542a7b51005e9ea563c
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- Datos de evaluacion FLORES-101: https://github.com/facebookresearch/flores/blob/main/previous_releases/flores101/README.md
- Speech Swift: https://github.com/soniqo/speech-swift
- Documentacion: https://soniqo.audio/getting-started
- Soniqo: https://soniqo.audio
- Blog: https://soniqo.audio/blog
