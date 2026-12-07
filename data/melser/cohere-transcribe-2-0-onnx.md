# melser/cohere-transcribe-2.0-onnx

## Resumen

Cohere Transcribe 2.0 ONNX es una conversión al formato ONNX del modelo de reconocimiento automático del habla `CohereLabs/cohere-transcribe-2.0`, desarrollado originalmente por Cohere / Cohere Labs. Esta republicación la firma el usuario `melser` a partir de la conversión previa de `whisperian`, y su objetivo es ofrecer un paquete ONNX ya desempaquetado (formato external-data directo) listo para consumir sin el paso de desempaquetado byte-shuffle-gzip que exigen otras distribuciones.

El modelo resuelve la transcripción de audio a texto en 14 idiomas (arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino). La arquitectura subyacente es de tipo encoder-decoder con decoder autorregresivo con cache, dividida en tres grafos ONNX separados: encoder acustico, inicializador de cache de atencion cruzada y decoder de texto.

Es relevante para desarrolladores que necesitan desplegar transcripcion en entornos donde PyTorch no es viable o resulta pesado, ya que permite ejecutar el modelo con ONNX Runtime en CPU. El paquete ocupa unos 3,5 GB y aplica cuantizacion simetrica de 8 bits a los pesos MatMul del encoder y del inicializador de cache, manteniendo el decoder en FP32.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder (encoder acustico + decoder autorregresivo con cache) exportado a tres grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; se procesa audio mono a 16 kHz) |
| Tipos de cuantizacion | MatMul de 8 bits simetrico (block size 32, accuracy_level=1) en encoder y cache de atencion cruzada; decoder en FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con external data (`.onnx` + `.onnx.data`), mas `frontend.f32`, `tokenizer.json`, `manifest.json`, `model_io.json` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original ni su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la estructura de la exportacion ONNX, compuesta por tres grafos: `encoder/model.onnx` (encoder acustico), `cache_init/model.onnx` (inicializacion de la cache de atencion cruzada) y `decoder/model.onnx` (decoder de texto autorregresivo con cache). El paquete incluye ademas un frontend de features (`frontend.f32`) y el tokenizador.

La innovacion tecnica destacable de esta distribucion es el formato de publicacion: se reparte el modelo en ONNX external-data desempaquetado directamente, con checksums en `manifest.json`, evitando el paso de desempaquetado byte-shuffle-gzip de la conversion original. La cuantizacion se aplica de forma selectiva (encoder y cache en 8 bits, decoder en FP32) para reducir tamano sin degradar en exceso la calidad del decoder. El modelo requiere audio mono a 16 kHz y funciona con batch size 1.

## Capacidades

- Transcripcion de voz a texto (automatic speech recognition) en 14 idiomas.
- Procesamiento de audio mono a 16 kHz como entrada.
- Decodificacion greedy autorregresiva con cache de atencion cruzada.
- Generacion de transcripciones de audio de duracion corta a media (validado con un clip de 10 segundos).
- Ejecucion en CPU mediante ONNX Runtime (requiere soporte del operador `com.microsoft::MatMulNBits`).
- No incluye cabeceras de timestamps ni de alineacion (solo texto).
- No implementa internamente el chunking de audio largo ni el post-procesado de hablantes/alineacion.

## Casos de uso

- Transcripcion por lotes en servidores sin GPU: al ejecutarse en ONNX Runtime CPU, permite procesar ficheros de audio en infraestructura estandar sin dependencias de CUDA ni PyTorch.
- Subtitulado de contenido audiovisual multilingue: con soporte para 14 idiomas, se puede usar para generar subtitulos de videos en ingles, espanol, frances, aleman, japones, etc., segmentando el audio en fragmentos antes de la inferencia.
- Integracion en pipelines de datos en Python: los ficheros `tokenizer.json`, `model_io.json` y `validate_onnx.py` permiten montar un flujo de preprocesado + inferencia reproducible dentro de un ETL.
- Prototipado rapido de aplicaciones de dictado o notas de voz: el paquete desempaquetado se carga directamente sin pasos de conversion, lo que acelera la puesta en marcha.
- Despliegue en entornos con restricciones de tamano o sin soporte de PyTorch: el formato ONNX external-data es consumible por runtimes ligeros y portables.
- Sistemas de transcripcion on-premise para cumplimiento de privacidad: al no requerir servicios en la nube, el audio se procesa localmente.
- Base para conversiones adicionales: al estar en ONNX, sirve como punto de partida para optimizaciones o despliegues en otros runtimes compatibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion documentada es cualitativa: un clip de prueba en ingles de FLEURS de 10 segundos se transcribio de extremo a extremo (encoder, inicializacion de cache y decoder greedy con cache) con una salida que coincide con la transcripcion de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso validado (ejecucion en CPU); el paquete restaurado ocupa aproximadamente 3,46 GB en disco.
- GPU recomendadas: no disponibles en la informacion proporcionada; la validacion documentada se realizo con ONNX Runtime en CPU.
- Compatibilidad con GPU de consumo: no confirmada; el modelo esta pensado para ejecucion en CPU segun la model card.
- Opciones de despliegue: ONNX Runtime (requiere soporte de `com.microsoft::MatMulNBits`); se incluye `validate_onnx.py` como script de referencia de inferencia.
- Latencia y throughput: no disponibles.
- Restricciones de ejecucion: audio mono a 16 kHz, batch size 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 ONNX (este) | no disponible | no disponible | 14 | Apache 2.0 | ONNX external-data |
| CohereLabs/cohere-transcribe-2.0 (original) | no disponible | no disponible | 14 | Apache 2.0 | PyTorch (no confirmado) |
| whispererian/cohere-transcribe-2.0-onnx (conversion origen) | no disponible | no disponible | 14 | Apache 2.0 | ONNX empaquetado (byte-shuffle-gzip) |

No se dispone de datos de rendimiento comparado con alternativas como Whisper u otros modelos ASR en la informacion proporcionada.

## Limitaciones y advertencias

- Solo produce texto: no incluye cabeceras de timestamps ni de alineacion.
- La cuantizacion de 8 bits puede alterar los resultados de transcripcion respecto al checkpoint original en PyTorch.
- No implementa chunking de audio largo ni post-procesado de hablantes o alineacion dentro de los grafos; hay que gestionarlo externamente segun `FORMAT.md` y la documentacion del modelo original.
- Requiere un runtime ONNX con soporte del operador `com.microsoft::MatMulNBits`; runtimes sin ese operador no podran cargar el modelo.
- Solo admite batch size 1 y audio mono a 16 kHz.
- Los ficheros `.onnx.data` deben permanecer junto a sus `.onnx` correspondientes; moverlos por separado rompe la carga.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; aplican los del modelo base original.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de atribucion a Cohere / Cohere Labs y a los autores de la conversion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/melser/cohere-transcribe-2.0-onnx
- Modelo base original: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- Conversion ONNX de origen: https://huggingface.co/whisperian/cohere-transcribe-2.0-onnx
