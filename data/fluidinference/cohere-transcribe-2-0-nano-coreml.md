# FluidInference/cohere-transcribe-2.0-nano-coreml

## Resumen

Cohere Transcribe 2.0 Nano es un modelo de reconocimiento automatico del habla (ASR) de 450 millones de parametros publicado por Cohere bajo licencia Apache 2.0. Esta ficha concreta es la conversion a Core ML realizada por FluidInference para su framework FluidAudio, pensada para ejecutar transcripcion en dispositivos Apple (iPhone, iPad y Mac) aprovechando la Neural Engine y la GPU integrada. El modelo base combina un encoder FastConformer con un decoder autorregresivo de 4 capas con atencion agrupada (GQA) y una cache KV estatica de 256 posiciones.

La relevancia de esta version radica en que permite transcripcion multilingue en 14 idiomas completamente en local, sin conexion a red ni envio de audio a servidores externos, con pesos cuantizados a INT8 que reducen el encoder a 345 MB. Incluye deteccion automatica de idioma, modo de transcripcion literal o limpia, y cabeceras adicionales de alineacion temporal a nivel de palabra (CTC a 80 ms y deteccion de limites a 10 ms). El procesamiento se realiza en ventanas de 35 segundos.

La conversion mantiene los pesos originales de Cohere sin cambios mas alla de la precision, y expone un contrato de entrada/salida documentado que permite cargar los modelos directamente o a traves del pipeline `CoherePipeline` de FluidAudio con la opcion `model: .transcribe2Nano`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder FastConformer + decoder autorregresivo de 4 capas con GQA (atencion agrupada) |
| Parametros totales | 450 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 35 segundos (3500 frames mel) |
| Tipos de cuantizacion | INT8 por canal (encoder q8) y FP16 (encoder f16); decoder FP16; cabeceras de alineacion FP32 |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (14 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core ML (`.mlmodelc` y `.mlpackage`), vocab.json, tokenizer.json |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura encoder-decoder. El encoder es un FastConformer que procesa log-mel de 128 bins (ventana de 25 ms, salto de 10 ms, preenfasis 0.97, normalizacion media/varianza por caracteristica) y proyecta la salida a la anchura del decoder (1024 dimensiones tras tres reducciones de longitud). El decoder es autorregresivo, de 4 capas con atencion agrupada, y utiliza una cache KV estatica de 256 posiciones. La version Core ML anade cabeceras de alineacion: una CTC de 14.965 clases sobre los estados del bloque 8 del encoder (resolucion de 80 ms) y una cabecera de limites de palabra sobre los estados del bloque 18 (resolucion de 10 ms). El vocabulario del decoder tiene 16.384 entradas SentencePiece con fallback de bytes.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La conversion a Core ML aplica cuantizacion INT8 por canal en el encoder y mantiene el decoder en FP16. Una innovacion destacable es la separacion del calculo de las claves y valores de atencion cruzada (`cohere_cross_kv.mlmodelc`), que se calculan una vez por ventana, lo que acelera cada paso de decodificacion. Tambien se documenta una correccion para la Neural Engine: las versiones `v3` y `v4` sustituyen la operacion `pow` por `mul` en el calculo de RMSNorm, porque `pow` en FP16 devuelve 1.0 para entradas pequenas en algunas ANE (reportado en un M2 Pro con macOS 15.6), lo que producia decodificacion erronea.

## Capacidades

- Reconocimiento automatico del habla multilingue en 14 idiomas.
- Deteccion automatica de idioma dentro del audio.
- Transcripcion literal (verbatim) o limpia (clean), seleccionable.
- Alineacion temporal a nivel de palabra con resolucion de 80 ms (CTC) y limites de palabra a 10 ms.
- Procesamiento por ventanas de 35 segundos.
- Ejecucion local en dispositivo con aceleracion por Neural Engine y GPU.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (modelo ASR).
- Capacidades de vision o audio mas alla de ASR: no disponible.

## Casos de uso

- Transcripcion de reuniones en local: la app puede procesar el audio en ventanas de 35 segundos, detectar el idioma de cada participante y generar transcripciones con marcas temporales por palabra sin enviar datos a la nube, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico en dispositivos Apple: las cabeceras de alineacion permiten generar subtitulos sincronizados a nivel de palabra con resolucion de 80 ms, integrables en reproductores de iOS o macOS.
- Dictado por voz en aplicaciones moviles: el encoder INT8 de 345 MB cabe en el almacenamiento de un iPhone y se ejecuta en la Neural Engine, permitiendo dictado offline en 14 idiomas.
- Indexacion y busqueda de archivos de audio: la transcripcion con marcas temporales permite generar indices buscables de podcasts o grabaciones de clase, ejecutando el modelo en un Mac de sobremesa.
- Transcripcion de reuniones clinicas o legales: el modo literal (verbatim) preserva muletillas y repeticiones, relevante cuando se requiere fidelidad textual; el procesamiento local evita la exposicion de datos sensibles.
- Atencion al cliente con grabaciones de llamadas: el modelo puede transcribir y alinear llamadas en varios idiomas para su analisis posterior, ejecutandose en lote sobre Macs con GPU integrada.
- Aplicaciones de accesibilidad: transcripcion en tiempo real de conversaciones presenciales en el dispositivo, sin dependencia de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/almacenamiento: encoder INT8 345 MB, decoder 160 MB, cabeceras de alineacion 51 MB, cross-KV 17 MB; el encoder FP16 ocupa 685 MB.
- Dispositivos recomendados: iPhone e iPad con Neural Engine (iOS 17 o superior) y Macs con macOS 14 o superior; probado en un M2 Pro.
- Cabe en hardware de consumo: si, en dispositivos Apple con Neural Engine y GPU integrada; no aplica a GPU NVIDIA/AMD por el formato Core ML.
- Opciones de despliegue: Core ML a traves de FluidAudio (`CoherePipeline` con `model: .transcribe2Nano`) o carga directa de los `.mlmodelc` con el contrato documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada; se documenta que la variante `v5` del decoder (con cross-KV precalculado) es mas rapida por paso que la `v4`, con los mismos tokens de salida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano (Core ML) | 450 M | 35 s por ventana | 14 | Apache 2.0 | Core ML |
| Cohere Transcribe 2.0 Nano (original) | 450 M | 35 s por ventana | 14 | Apache 2.0 | safetensors (no confirmado) |
| cohere-transcribe-03-2026-coreml | no disponible | no disponible | no disponible | no disponible | Core ML |

La model card indica que los nombres de fichero coinciden con el repositorio `cohere-transcribe-03-2026-coreml` para que un mismo host cargue ambos checkpoints. No se dispone de datos de benchmarks ni de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado en ASR: no genera texto libre, codigo ni razonamiento; no soporta tool calling.
- Procesamiento limitado a ventanas de 35 segundos; audios mas largos requieren segmentacion por parte del host.
- La cuantizacion INT8 del encoder puede degradar ligeramente la precision frente a FP16; la model card no cuantifica esa perdida.
- Problema conocido en Neural Engine: las versiones antiguas del encoder y decoder (con `pow` en FP16) producen decodificacion erronea en algunas ANE; deben usarse las variantes `v3` y `v4`, que FluidAudio carga por defecto.
- La alineacion temporal requiere ejecutar las cabeceras en FP32 porque los logits CTC exceden el rango de FP16.
- Riesgo de alucinacion en segmentos de audio con ruido o silencio; no se documentan mitigaciones.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda verificar los terminos del modelo base de Cohere.
- Dependencia del ecosistema Apple: el formato Core ML no es portable a otras plataformas.

## Enlaces

- Hugging Face (esta version): https://huggingface.co/FluidInference/cohere-transcribe-2.0-nano-coreml
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Repositorio FluidAudio: https://github.com/FluidInference/FluidAudio
- Repositorio relacionado: https://huggingface.co/FluidInference/cohere-transcribe-03-2026-coreml
