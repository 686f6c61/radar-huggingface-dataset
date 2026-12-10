# Johnjohnbei/parascenium-voix

## Resumen

Parascenium voix es un paquete de artefactos de sintesis de voz (TTS) en frances distribuido por el desarrollador Johnjohnbei para su aplicacion de teatro Parascenium. No es un modelo entrenado desde cero: contiene una conversion a GGUF del modelo Pocket TTS de Kyutai (arquitectura de 6 capas, aproximadamente 109,5 millones de parametros), cuantizado en q8_0, junto con el tokenizer, un archivo de configuracion adaptado al motor Rust `ptts` y varias voces precalculadas en formato safetensors.

El modelo resuelve la sintesis de voz en el propio dispositivo (telefono), sin inferencia en servidor: el motor `ptts` se compila a WebAssembly o de forma nativa y consume los pesos GGUF. Su relevancia es acotada y practica: ofrece un TTS frances pequeno, ligero (repositorio de 0,2 GB) y con licencia permisiva, util para aplicaciones moviles o web que necesiten leer texto en frances sin depender de la nube.

La ficha se basa unicamente en la model card y en los metadatos de Hugging Face. No hay datos publicados de benchmarks, composicion del dataset de entrenamiento ni metricas de latencia, por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de Kyutai, red de 6 capas (detalles internos no disponibles) |
| Parametros totales | 109.502.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (unico peso publicado, `model.q8.gguf`) |
| Idiomas soportados | frances (`fr`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (modelo), safetensors (voces precalculadas) |

## Arquitectura y entrenamiento

El modelo base es Pocket TTS de Kyutai, una red de 6 capas segun la model card. El autor no aporta detalles sobre el tipo de bloque (transformer, convolucional u otro), el mecanismo de atencion ni la representacion acustica empleada. La unica modificacion documentada respecto al original es la conversion a GGUF con cuantizacion q8_0 y el renombrado de un tensor (`bos_before_voice` pasa a `…speaker_wavs.sink`) para que encaje en el motor `ptts`. No hubo reentrenamiento.

No se publica informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas del modelo original. Las voces incluidas son embeddings o referencias precalculadas a partir de grabaciones cortas: dos de Kyutai y del proyecto Unmute (CC0) y siete del corpus CML-TTS (grabaciones LibriVox, CC BY 4.0).

## Capacidades

- Sintesis de voz (text-to-speech) en frances a partir de texto.
- Seleccion de voz entre las precalculadas incluidas (`voix-estelle`, `voix-erick`, `voix-cml-10087`, `voix-cml-2114`, `voix-cml-579`, `voix-cml-928`, `voix-cml-3267`, `voix-cml-12080`, `voix-cml-1406`).
- Ejecucion local en el dispositivo mediante el motor Rust `ptts`, compilado a WebAssembly o nativo.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente TTS.
- No tiene capacidades de vision, audio de entrada ni modo de razonamiento.
- Capacidad multilingue limitada al frances.

## Casos de uso

- Lectura de textos teatrales en la app Parascenium: el modelo genera la voz de un rol a partir del guion, con la voz precalculada correspondiente al personaje, sin enviar texto a un servidor.
- Accesibilidad en aplicaciones moviles: lectura en voz alta de contenido en frances en el propio telefono, apropiado por su tamano reducido (0,2 GB) y su inferencia local.
- Aprendizaje de idiomas: reproduccion de frases en frances con varias voces para practicar comprension auditiva y entonacion.
- Prototipado de asistentes de voz offline: integracion del GGUF con `ptts` en un cliente web (WebAssembly) para demos sin backend.
- Audiolibros o podcasts de bajo coste: generacion por lotes de narraciones en frances con una voz consistente, adecuado por la licencia CC BY 4.0 que permite uso comercial con atribucion.
- Sistemas de aviso en kioscos o paneles: sintesis de mensajes cortos en frances en dispositivos sin GPU dedicada, gracias a la cuantizacion q8_0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 109,5 millones de parametros en q8_0, los pesos ocupan aproximadamente 110 MB, por lo que la huella es muy reducida.
- GPU recomendadas: no disponibles; el modelo esta pensado para CPU movil y ejecucion en WebAssembly, no para aceleracion en GPU de datacenter.
- Cabe en cualquier GPU de consumo e incluso en telefonos; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: motor `ptts` (Rust, nativo o WebAssembly) segun la model card; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parascenium voix (este modelo) | 109,5 M | no disponible | fr | CC BY 4.0 | GGUF q8_0 |
| Pocket TTS de Kyutai (original) | no disponible | no disponible | fr (segun la card) | CC BY 4.0 | pesos originales |
| Alternativas TTS genericas (Piper, Coqui XTTS, etc.) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para comparar con alternativas de la misma categoria.

## Limitaciones y advertencias

- Solo sintetiza frances; no admite otros idiomas.
- Es una conversion de pesos sin reentrenamiento: cualquier sesgo o limitacion del Pocket TTS original se hereda.
- Riesgo de pronunciacion incorrecta en nombres propios, siglas o texto fuera de dominio; no hay evaluacion publicada de naturalidad ni de inteligibilidad.
- No hay informacion sobre el dataset de entrenamiento, por lo que no se puede evaluar el sesgo demografico o de acento de las voces.
- La licencia CC BY 4.0 permite uso comercial con atribucion; es obligatorio citar a Kyutai, a los donantes de voces (Unmute, CML-TTS/LibriVox) y al autor de la conversion.
- El nombre de tensor renombrado (`…speaker_wavs.sink`) hace que el GGUF no sea directamente intercambiable con otras herramientas; requiere el motor `ptts`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.
- No hay garantias de mantenimiento ni de soporte por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Johnjohnbei/parascenium-voix
- Repositorio de la aplicacion Parascenium: https://github.com/Johnjohnbei/Replique
- Pocket TTS de Kyutai (codigo): https://github.com/kyutai-labs/pocket-tts
- Pocket TTS en Hugging Face: https://huggingface.co/kyutai/pocket-tts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Corpus CML-TTS: https://www.openslr.org/146/
