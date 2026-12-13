# Johnjohnbei/parascenium-voix

## Resumen

Parascenium-voix es un paquete de recursos de sintesis de voz (text-to-speech) en frances distribuido por el desarrollador Johnjohnbei como parte de la aplicacion Parascenium, una herramienta para aprender papeles teatrales. No se trata de un modelo entrenado desde cero: el nucleo es el modelo Pocket TTS frances de 6 capas desarrollado por Kyutai, convertido a formato GGUF con cuantizacion q8_0 y con un tensor renombrado para que sea compatible con el motor de inferencia `ptts`, escrito en Rust y compilable a WebAssembly o nativo. El repositorio anade ademas un conjunto de voces precalculadas (embeddings de hablante) derivadas de grabaciones de referencia.

El modelo resuelve la sintesis de voz en frances con ejecucion local en el dispositivo, sin depender de servidores: la inferencia se calcula en el telefono mediante el motor Rust. Con 109.502.146 parametros y un tamano de repositorio de 0,2 GB, esta pensado para entornos con recursos limitados donde no es viable desplegar un TTS de gran tamano.

Su relevancia radica en tres aspectos: la licencia CC BY 4.0 permite uso comercial con atribucion, el formato GGUF q8_0 facilita el despliegue en hardware modesto, y la inclusion de 24 voces precalculadas con licencias CC0 y CC BY 4.0 simplifica la personalizacion sin necesidad de reentrenar. Es, en la practica, un artefacto de distribucion de un modelo de terceros mas que una contribucion original de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pocket TTS de Kyutai, transformer de 6 capas |
| Parametros totales | 109.502.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (GGUF) |
| Idiomas soportados | frances (fr) |
| Licencia | CC BY 4.0 |
| Formato de pesos | GGUF (`model.q8.gguf`), safetensors (voces `voix-*.safetensors`), `tokenizer.json`, `config.json` |

## Arquitectura y entrenamiento

El modelo base es Pocket TTS de Kyutai, una arquitectura transformer de 6 capas orientada a sintesis de voz. El autor del repositorio no ha reentrenado el modelo: las modificaciones documentadas se limitan a la conversion a GGUF con cuantizacion q8_0 y al renombrado de un tensor (`bos_before_voice` pasa a `…speaker_wavs.sink`) para adaptarlo al motor `ptts`. El `config.json` incluido es una traduccion del `french.yaml` de Kyutai, y el `tokenizer.json` es el decodificador de texto del mismo modelo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las voces precalculadas se generaron a partir de grabaciones de referencia publicadas por Kyutai en `kyutai/tts-voices` y de lectores del corpus CML-TTS (grabaciones LibriVox), lo que constituye el unico dato concreto sobre el proceso de derivacion. La revision del modelo original citada es `3e82814a68665eec246ff649b14c71331f955c06`.

## Capacidades

- Sintesis de voz (text-to-speech) en frances a partir de texto de entrada.
- Ejecucion local en el dispositivo: el motor `ptts` se compila a WebAssembly o nativo, sin calculo en servidor.
- Seleccion de voz entre 24 embeddings de hablante precalculados (Estelle, Erick, Raoul, Claire, Bastien, Ines, Gaspard, Helene, Margot, Leon, Victor, Armand, Octave, Jules, Mathis, Felix, Louise, Camille, Juliette, Agathe, Lucie, Rose, Celeste y Anais).
- Integracion con la aplicacion Parascenium para la practica de papeles teatrales.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada.
- No se documenta modo thinking ni etiquetas think.

## Casos de uso

- Aprendizaje de teatro con la aplicacion Parascenium: el modelo lee el texto de un papel y el usuario practica la interpretacion; las voces multiples permiten asignar personajes distintos y la ejecucion local evita enviar el guion a un servidor.
- Lectura en voz alta de documentos en frances en aplicaciones moviles: con 0,2 GB de repositorio y cuantizacion q8_0, cabe en el almacenamiento de un telefono y se ejecuta sin conexion.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en frances integrada en lectores de pantalla o aplicaciones de asistencia, con la ventaja de que no requiere red.
- Prototipado de interfaces conversacionales en frances: generacion de respuestas habladas en asistentes o chatbots para pruebas de concepto, dado el bajo coste de despliegue.
- Audiolibros y contenido educativo: conversion de material didactico o narrativo en frances a audio con distintas voces, siempre que se respete la atribucion de la licencia CC BY 4.0.
- Aplicaciones web mediante WebAssembly: el motor `ptts` compilado a Wasm permite ofrecer TTS en el navegador sin backend, util para demos o herramientas de aprendizaje de idiomas.
- Generacion de voces para doblaje o contenido multimedia de bajo volumen: las 24 voces precalculadas cubren registros masculinos y femeninos y permiten asignar hablantes a distintos fragmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 109,5 millones de parametros en q8_0, el peso del modelo ronda los 110 MB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no disponible. El modelo esta disenado para ejecucion en CPU movil mediante el motor Rust `ptts`.
- Cabe en GPU de consumo: si, con margen amplio, dado el reducido numero de parametros; no se especifican modelos concretos.
- Opciones de despliegue: motor `ptts` (Rust, compilado a WebAssembly o nativo), integrado en la aplicacion Parascenium. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Parascenium-voix (Pocket TTS fr) | 109,5 M | no disponible | fr | CC BY 4.0 | GGUF q8_0, safetensors |
| Pocket TTS (Kyutai, original) | no disponible | no disponible | fr (segun configuracion) | CC BY 4.0 | safetensors |
| Modelos TTS multilingues de gran tamano | no disponible | no disponible | varios | variable | variable |

La comparacion con alternativas de gran tamano no puede cuantificarse con los datos disponibles; el rasgo diferencial de este paquete es su orientacion a ejecucion local en dispositivos moviles y su conjunto de voces precalculadas.

## Limitaciones y advertencias

- Solo soporta frances; no hay capacidades multilingues documentadas.
- Al ser una conversion de un modelo de terceros, la calidad de sintesis depende integramente de Pocket TTS de Kyutai y de la cuantizacion q8_0 aplicada.
- No se han publicado benchmarks ni evaluaciones objetivas de calidad (MOS, WER) en la informacion disponible, por lo que el rendimiento real no esta cuantificado.
- El repositorio tiene 0 likes y 244 descargas, lo que sugiere una validacion comunitaria muy limitada.
- La licencia CC BY 4.0 permite uso comercial con atribucion, pero exige citar correctamente al autor del modelo base (Kyutai) y a los donantes de voz; las voces CML-TTS estan bajo CC BY 4.0 y las de Kyutai y Unmute bajo CC0, con condiciones distintas que deben respetarse por separado.
- El nombre de tensor renombrado (`bos_before_voice` a `…speaker_wavs.sink`) implica que los pesos no son directamente intercambiables con otras herramientas que esperen el formato original de Kyutai.
- No se documentan sesgos conocidos ni tasas de alucinacion; en TTS el riesgo equivalente es la pronunciacion incorrecta o la prosodia inadecuada, no evaluada aqui.
- La fecha de creacion del repositorio (2026-12-10) es posterior a la fecha actual, lo que conviene verificar antes de usarlo en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Johnjohnbei/parascenium-voix
- Modelo base Pocket TTS de Kyutai: https://huggingface.co/kyutai/pocket-tts
- Repositorio Pocket TTS: https://github.com/kyutai-labs/pocket-tts
- Voces de referencia de Kyutai: https://huggingface.co/kyutai/tts-voices
- Aplicacion Parascenium: https://github.com/Johnjohnbei/Replique
- Corpus CML-TTS: https://www.openslr.org/146/
