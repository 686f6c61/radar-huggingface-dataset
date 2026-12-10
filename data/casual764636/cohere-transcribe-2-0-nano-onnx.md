# Casual764636/cohere-transcribe-2.0-nano-onnx

## Resumen

Cohere Transcribe 2.0 Nano ONNX es una conversión a formato ONNX Runtime del modelo de reconocimiento automático del habla (ASR) CohereLabs/cohere-transcribe-2.0-nano, desarrollado originalmente por Cohere y Cohere Labs. Esta build, publicada por el usuario Casual764636, está pensada para transcripción en dispositivo (on-device) en Android y se distribuye bajo licencia Apache 2.0. No es una release oficial de Cohere.

La diferencia clave frente a otras conversiones ONNX del mismo modelo es que conserva las dos cabezas de marcas temporales a nivel de palabra (la cabeza CTC a 80 ms y la cabeza de límites de palabra a 10 ms) como salidas del encoder, a precisión completa, y además incluye el tokenizador de alineamiento que la cabeza CTC necesita para producir tiempos correctos. Sin ese tokenizador, los tiempos de palabra se desvían varios segundos.

El paquete completo ocupa 626 MB e incluye tres grafos: preprocesador, encoder cuantizado a 8 bits y decoder cuantizado a 8 bits, junto con los tokenizadores de texto y de alineamiento. Soporta 14 idiomas y decodificación voraz con prompt de contexto que permite seleccionar modo (verbatim o clean) e idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer para ASR, con cabezas CTC (80 ms) y de limites de palabra (10 ms); exportada a ONNX |
| Parametros totales | no disponible (el repo pesa 626 MB en cuantizacion 8 bits) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio dependiente de la longitud de entrada; atencion cruzada sobre F = ceil(T/8) frames) |
| Tipos de cuantizacion | 8 bits (MatMulNBits, block 32, simetrico); encoder con accuracy_level 1 (computo float32), decoder con accuracy_level 4 (computo int8) |
| Idiomas soportados | ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh (mas deteccion automatica con `<|unklang|>`) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con datos externos `.onnx.data`) |

## Arquitectura y entrenamiento

El modelo original es un sistema ASR encoder-decoder. El encoder procesa características mel de 128 bandas (ventana de 400 muestras, hop de 160, n_fft 512, normalizacion Slaney) y produce claves y valores de atencion cruzada para cuatro capas, junto con dos salidas auxiliares: `ctc_logits` con 14.965 clases y `boundary_logits` con 2 clases. El decoder opera paso a paso con caché de auto-atencion propia y consume las claves/valores de atencion cruzada del encoder una vez por ventana.

La conversión a ONNX se realizó con el exportador dynamo de PyTorch (opset 23) desde Transformers 5.27.0, torch 2.15.0, onnx 1.23.2 y onnxscript 0.7.2, partiendo de un script basado en el de iguy0/parakeet-rs y extendido con las dos cabezas de marcas temporales y el grafo de preprocesado. El export fp32 coincidió exactamente con Transformers en tokens y tiempos de palabra sobre 28 clips de prueba y 76 ventanas de grabaciones reales en italiano, con una diferencia máxima de características de 4,4·10⁻⁴. La cuantizacion se hizo con ONNX Runtime 1.32.0.

Las marcas temporales se obtienen alineando forzosamente las palabras (codificadas con el tokenizador de alineamiento, no con el de texto) sobre el log-softmax de `ctc_logits`, y refinando despues cada inicio y fin sobre el log-sigmoid de `boundary_logits` con un programacion dinamica de ventana 48 frames, penalizacion 0,05 y minimo de 6 frames por palabra.

## Capacidades

- Transcripcion de voz a texto en 14 idiomas: arabe, aleman, griego, ingles, espanol, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Deteccion automatica de idioma mediante el token `<|unklang|>` (id 21).
- Marcas temporales a nivel de palabra con dos granularidades: cabeza CTC a 80 ms y cabeza de limites de palabra a 10 ms.
- Alineamiento forzado de transcripciones existentes sobre el audio.
- Dos modos de salida seleccionables mediante prompt: `verbatim` (id 221) y `clean` (id 222).
- Decodificacion voraz con parada en `<|endoftext|>`.
- Ejecucion on-device en Android mediante ONNX Runtime, sin dependencia de servidor.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion offline en Android: el paquete de 626 MB y la cuantizacion 8 bits permiten integrar el modelo en una app movil que transcribe notas de voz sin conexion, usando los tres grafos ONNX con ONNX Runtime Mobile.
- Subtitulado con marcas temporales: las dos cabezas permiten generar subtitulos SRT/VTT con tiempos de palabra precisos, utiles para edicion de video o accesibilidad, refinando los limites con la cabeza de 10 ms.
- Alineamiento forzado de transcripciones: dado un texto ya transcrito y su audio, el modelo puede calcular cuando se pronuncio cada palabra, util para sincronizar guiones, audiolibros o podcasts.
- Busqueda y recuperacion sobre audio: transcribir archivos con marcas temporales para indexar fragmentos y permitir busqueda por palabra con salto al instante exacto del audio.
- Dictado multilingue en aplicaciones: con 14 idiomas y deteccion automatica, se puede ofrecer dictado en apps de notas o mensajeria sin que el usuario configure el idioma.
- Analisis de reuniones y llamadas: transcripcion con tiempos por palabra para generar actas, atribuir intervenciones por marca temporal y extraer citas textuales.
- Preprocesado en pipelines de datos: convertir grandes volumenes de audio a texto con tiempos alineados antes de tareas de NLP posteriores (resumen, clasificacion, traduccion).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada es la coincidencia exacta del export fp32 con Transformers en tokens y tiempos de palabra sobre 28 clips de prueba y 76 ventanas de grabaciones reales en italiano, con diferencia maxima de caracteristicas de 4,4·10⁻⁴.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el paquete completo son 626 MB; el encoder cuantizado ocupa unos 469 MB y el decoder unos 152 MB, por lo que en movil se necesita al menos ese espacio en almacenamiento y una fraccion en memoria durante la ejecucion.
- GPU recomendadas: no disponible; el modelo esta orientado a CPU y aceleradores moviles via ONNX Runtime, no a GPU de datacenter.
- Cabe en GPU consumer: si, en cualquier GPU con mas de 1 GB de memoria, aunque el objetivo declarado es on-device en Android.
- Opciones de despliegue: ONNX Runtime (incluida la variante Mobile para Android), con los grafos `preprocessor.onnx`, `encoder.q8f.onnx` y `decoder.q8.onnx`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Cohere Transcribe 2.0 Nano ONNX (esta ficha) | no disponible (626 MB en 8 bits) | no disponible | Apache 2.0 | ONNX | Marcas temporales de palabra, on-device Android, 14 idiomas |
| CohereLabs/cohere-transcribe-2.0-nano (original) | no disponible | no disponible | no disponible en la informacion | PyTorch/safetensors (presumible) | Modelo base oficial de Cohere Labs; referencia de calidad |
| Otras conversiones ONNX del mismo modelo | no disponible | no disponible | no disponible | ONNX | Segun la model card, no conservan ambas cabezas de marcas temporales ni el tokenizador de alineamiento |

No se dispone de datos de benchmarks que permitan comparar rendimiento numerico con alternativas.

## Limitaciones y advertencias

- No es una release oficial de Cohere; la conversion la mantiene un tercero (Casual764636) y puede no recibir actualizaciones.
- Es imprescindible usar el tokenizador de alineamiento (`alignment_tokenizer/`) para las marcas temporales; usar el tokenizador de texto produce desviaciones de segundos.
- La decodificacion es voraz y de un solo paso por token, sin beam search, lo que puede limitar la calidad frente a configuraciones mas costosas.
- El modelo solo hace ASR: no soporta tool calling, agentes, vision ni otras modalidades.
- Riesgo de alucinacion y errores en audio con ruido, acentos marcados o vocabulario tecnico, comun en sistemas ASR; no se documentan sesgos especificos en la informacion disponible.
- La deteccion automatica de idioma puede fallar en clips muy cortos o con cambio de idioma; conviene fijar el codigo de idioma en produccion.
- La cuantizacion 8 bits del encoder usa computo float32 para preservar los tiempos, pero el decoder usa computo int8, lo que puede introducir pequenas diferencias frente al original.
- Licencia Apache 2.0 permite uso comercial, pero al derivar del modelo de Cohere Labs conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- El rendimiento en dispositivos Android concretos no esta documentado; la latencia dependera del hardware y de la longitud del audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Casual764636/cohere-transcribe-2.0-nano-onnx
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Cohere: https://cohere.com
- Cohere Labs: https://cohere.com/research
- Script de exportacion de referencia (parakeet-rs): https://github.com/iguy0/parakeet-rs
