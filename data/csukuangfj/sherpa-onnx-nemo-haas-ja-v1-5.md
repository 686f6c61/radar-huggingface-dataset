# csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5

## Resumen

`csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5` es un paquete de inferencia en formato ONNX para reconocimiento automático del habla (ASR) en japones, exportado desde el checkpoint `third-intelligence/Haas-ja-v1.5` por el autor csukuangfj para su uso con la libreria ligerapara runtime sherpa-onnx. El modelo sigue la arquitectura NeMo Transducer (TDT, Token-and-Duration Transducer) y esta pensado para reconocimiento offline de voz en japones sin necesidad de GPU. Se publica bajo licencia Apache-2.0 y ocupa aproximadamente 5,0 GB en el repositorio, incluyendo tres paquetes de precision (FP32, INT8 e INT4 para el encoder).

La relevancia de este paquete radica en que expone una innovacion particular del modelo base: el decoder acepta un identificador de modo en cada paso de prediccion (`0` = `verbatim`, `1` = `intended`), lo que permite elegir entre transcripcion literal y transcripcion intencionada por stream, seleccionable en runtime mediante opciones del stream. Ademas, incluye cuantizacion INT8 e INT4 del encoder basada en el esquema Ternary-4bit de Studio Yebisu (Apache-2.0), con 264 matrices cuantizadas a 4 bits (grupos de 64 pesos, codigos en `[-8, 7]`, dos codigos por byte). Todo ello lo posiciona como una opcion practica para despliegue embebido y edge de ASR en japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo Transducer (TDT, Token-and-Duration Transducer); encoder con 24 capas |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 (baseline), INT8 (encoder parcial + decoder y joiner completos), INT4/Q4 (encoder) con decoder y joiner en INT8 |
| Idiomas soportados | japones (`ja`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos `encoder*.onnx`, `decoder*.onnx`, `joiner*.onnx`) con datos externos (`encoder*.weights`) |

## Arquitectura y entrenamiento

El modelo es un exponente de la familia NeMo Transducer en su variante TDT (Token-and-Duration Transducer), que predice conjuntamente el token emitido y su duracion en cada paso. El encoder consta de 24 capas con matrices feed-forward, de atencion y convoluciones pointwise en cada una de ellas. El exportador ONNX aplica tres niveles de cuantizacion: en Q4 se cuantizan 264 matrices seleccionadas del encoder (cuatro matrices de feed-forward, cinco de atencion y dos convoluciones pointwise por capa, agrupadas en bloques de 64 pesos con tres rondas de ajuste de escalas y codigos en el rango `[-8, 7]`); en INT8 se cubren todos los pesos de decoder y joiner mas la proyeccion de salida de subsampling del encoder (`encoder.pre_encode.out.weight`); y el resto de pesos del encoder, activaciones y estados del decoder permanecen en FP32. Las escalas se redondean a FP16 y se almacenan como FP32 para los operadores ONNX, y las convoluciones pointwise elegibles se convierten en transposiciones con `MatMulNBits` a 4 bits. Se trata de decisiones de almacenamiento de pesos, no de una garantia de calculo completamente entero.

No se dispone de informacion en la model card sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF o DPO en el modelo original `third-intelligence/Haas-ja-v1.5`. La innovacion tecnica mas distintiva en el paquete es el soporte de dos modos de transcripcion por stream: el decoder ONNX recibe una entrada `mode` en cada paso de prediccion, con `0` para `verbatim` y `1` para `intended`; cualquier otro valor registra un aviso y cae a `verbatim`, y los grafos NeMo antiguos sin entrada `mode` ignoran la opcion. La seleccion del modo se hace a nivel de stream, antes de llamar a `Decode()`, mediante `stream.SetOption("mode", "intended")` en la API C++ o su equivalente en la API C y los bindings que exponen opciones de stream offline.

## Capacidades

- Reconocimiento automatico del habla en japones de forma offline.
- Transduccion en modo `verbatim` (transcripcion literal, por defecto) y modo `intended` (transcripcion intencionada), seleccionable por stream.
- Paquetes de precision multiples: FP32, INT8 e INT4 en el encoder para ajustar coste y fidelidad.
- Ejecucion mediante sherpa-onnx (`sherpa-onnx-offline` y APIs C/C++ y bindings) y ONNX Runtime.
- Soporte de opciones por stream (`SetOption("mode", ...)`) para controlar el comportamiento del decoder.
- Conjunto de ficheros de test WAV en japones incluidos para validacion.

## Casos de uso

- Transcripcion offline de audio en japones en dispositivos edge: el paquete INT8/INT4 reduce el consumo de memoria frente a FP32 y permite ejecutar ASR en CPU sin GPU, usando sherpa-onnx como runtime embebible.
- Subtitulado diferido de contenido audiovisual en japones: con el modo `intended` se obtiene una transcripcion que corrige muletillas o repeticiones del habla coloquial, util en post-produccion.
- Transcripcion literal para actas o verificacion de citas: usando el modo `verbatim` se conserva el texto exacto pronunciado, adecuado para contextos legales o de auditoria.
- Asistentes de voz y comandos por voz en aplicaciones japonesas: la integracion ONNX + sherpa-onnx permite desplegar ASR local sin latencia de red ni coste por API.
- Procesado por lotes de archivos de voz en servidores CPU: los grafos ONNX se pueden cargar con ONNX Runtime y procesar cargas offline sin dependencias de CUDA.
- Pipelines de evaluacion de ASR o benchmarking interno: los tres paquetes de precision y los WAV de test permiten comparar fidelidad y coste entre FP32, INT8 e INT4 en un entorno reproducible.
- Integracion en aplicaciones moviles o embebidas mediante los bindings de sherpa-onnx: la API C y las opciones de stream facilitan el control del modo de transcripcion desde lenguajes anfitriones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible como cifra oficial. El repositorio completo ocupa 5,0 GB; los paquetes INT8 e INT4 reducen el peso del encoder significativamente frente a FP32, y decoder y joiner en INT8 son pequenos en comparacion.
- GPU recomendadas: no se especifican; el modelo esta gestionado por sherpa-onnx y ONNX Runtime, por lo que la inferencia puede ejecutarse en CPU sin requerir GPU.
- Cabida en GPU de consumo: no se confirma para ninguna tarjeta concreta; el paquete FP32 completo (5,0 GB de repo) podria acercarse al limite de GPU de 8 GB o inferiores, mientras que las variantes INT8/INT4 reducen ese requisito.
- Opciones de despliegue: sherpa-onnx (CLI `sherpa-onnx-offline`, APIs C/C++ y bindings), ONNX Runtime en Python y C++, y otros runtimes compatibles con grafos ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5 | NeMo TDT (ONNX) | no disponible | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (paquete ONNX) |
| third-intelligence/Haas-ja-v1.5 | NeMo TDT (checkpoint base) | no disponible | no disponible | sin benchmarks publicados | no disponible en la informacion | Hugging Face (base) |
| StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit | NeMo TDT (cuantizacion ternary 4-bit de referencia) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |

El modelo base `third-intelligence/Haas-ja-v1.5` es el checkpoint original del que deriva este paquete; la version Ternary-4bit de Studio Yebisu sirve como referencia de cuantizacion para el esquema Q4 utilizado aqui. No se conocen otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta japones; no es multilingue.
- El encoder ONNX utiliza datos externos: es obligatorio mantener junto al grafo el fichero `encoder.weights`, `encoder.int8.weights` o `encoder.int4.weights` correspondiente o la carga fallara.
- Speaker enrollment y buffered streaming no estan exportados en este paquete.
- El modo `intended` solo funciona con grafos de decoder que tengan entrada `mode`; otros grafos NeMo ignoran la opcion y mantienen su comportamiento previo, y valores no validos de `mode` caen silenciosamente a `verbatim` con un aviso.
- La cuantizacion Q4 es una eleccion de almacenamiento de pesos; no implica calculo completamente entero, por lo que no debe asumirse equivalencia numerica exacta con FP32.
- El manifiesto `quantization.json` no se incluye en el paquete de runtime; solo es necesario para exportacion.
- Los escalados se redondean a FP16 y se almacenan como FP32 en los operadores ONNX; la proyeccion INT8 del encoder se reescala para computo en coma flotante.
- No hay datos publicos sobre tamano de contexto, sesgos o tasas de alucinacion en la informacion disponible.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales reseñadas en la model card, pero el checkpoint base no tiene licencia especificada en la informacion disponible, lo que conviene verificar antes de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/csukuangfj/sherpa-onnx-nemo-haas-ja-v1.5
- Modelo base: https://huggingface.co/third-intelligence/Haas-ja-v1.5
- Cuantizacion de referencia (Ternary-4bit): https://huggingface.co/StudioYebisu-ship-it/Haas-ja-v1.5-Ternary-4bit/blob/main/packing.py
- WAV de test: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/ja2.wav
