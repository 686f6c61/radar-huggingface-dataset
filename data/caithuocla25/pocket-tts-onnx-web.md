# CaiThuocLa25/pocket-tts-onnx-web

## Resumen

Pocket TTS ONNX int8 for the browser es una conversión no oficial del modelo de síntesis de voz Kyutai Pocket TTS (`kyutai/pocket-tts`) al formato ONNX con cuantización dinámica a int8, preparada por el usuario CaiThuocLa25 para ejecutarse en el navegador mediante `onnxruntime-web` y WebAssembly. El objetivo es permitir inferencia de texto a voz completamente local en el cliente, sin servidor ni GPU, dentro de una página web gratuita (Mienify). No está producido ni respaldado por Kyutai.

El repositorio ocupa 0,8 GB e incluye tres paquetes de idioma (inglés con corte `english_2026-04`, español e italiano), cada uno con cinco grafos ONNX (`text_conditioner`, `flow_lm_main`, `flow_lm_flow`, `mimi_decoder`, `mimi_encoder`), tokenizador SentencePiece (`tokenizer.model`), estados de voz empaquetados en ficheros `voices/*.bin` y manifiestos `bundle.json` con esquema v2. La conversión parte de los pesos PyTorch originales de `kyutai/pocket-tts` en el commit `64d365c78d353ddeadadf12dd2a2baaeeb7ae602`.

Su relevancia radica en que demuestra que un TTS neuronal de calidad puede desplegarse íntegramente en el navegador con cuantización int8, manteniendo una tasa de error de palabras equivalente a la del paquete oficial según la verificación del autor (transcripción con Whisper de audio generado en un navegador real).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neuronal basado en flow matching con códec Mimi (grafos: text_conditioner, flow_lm_main, flow_lm_flow, mimi_decoder, mimi_encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinámica (onnxruntime); grafos fp32 de referencia para verificación |
| Idiomas soportados | inglés (bundle `english_2026-04`), español, italiano |
| Licencia | CC BY 4.0 (heredada de Kyutai) |
| Formato de pesos | ONNX (`*_int8.onnx`), tokenizador SentencePiece (`tokenizer.model`), estados de voz `voices/*.bin`, `bos_before_voice.npy` |

## Arquitectura y entrenamiento

La conversión exporta los módulos PyTorch de Pocket TTS (versión 4.0.1 del paquete `pocket-tts`) a cinco grafos ONNX con un layout de estado en streaming, lo que permite síntesis incremental por fragmentos. Los grafos son: `text_conditioner` (procesado del texto de entrada), `flow_lm_main` y `flow_lm_flow` (modelo de lenguaje de flujo que genera las representaciones latentes), `mimi_decoder` (decodificación de latentes a audio mediante el códec Mimi) y `mimi_encoder` (codificación de audio, usado para clonación de voz). Posteriormente los pesos se cuantizan dinámicamente a int8 con onnxruntime.

No se ha realizado ningún entrenamiento adicional: la model card indica explícitamente que "nothing else changed" respecto a los pesos originales, salvo la exportación a ONNX, la cuantización y el empaquetado de estados de voz. La verificación incluida (`verify.json`) reporta que los grafos fp32 coinciden con los módulos oficiales con un error relativo de ~1e-6. Los datos de entrenamiento originales (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés, español e italiano.
- Ejecución íntegra en el navegador mediante `onnxruntime-web` y WebAssembly, sin backend ni GPU.
- Inferencia en streaming gracias al layout de estado de los grafos ONNX.
- Voces integradas limitadas a aquellas con licencia compatible: grabaciones CC BY 4.0 (VCTK, alba-mackenna) o CC0 (voice-zero, voice-donations, unmute) según `kyutai/tts-voices`. Se excluyen `cosette` y `jean` (CC BY-NC) y voces no verificadas.
- Soporte de clonación de voz mediante el grafo `mimi_encoder` y ficheros `voices/*.bin` (sujeto a consentimiento explícito del hablante según la licencia).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada más allá de la codificación de voz para clonación.

## Casos de uso

- Lectura por voz de artículos y contenidos web en el cliente: el modelo se ejecuta en el navegador del visitante vía WASM, de modo que el texto nunca sale del dispositivo, lo que resulta adecuado para páginas de accesibilidad o lectura sin dependencia de servicios externos.
- Subtitulado y doblaje de vídeo en tiempo real en aplicaciones web: los grafos en streaming permiten sintetizar fragmentos a medida que llega el texto, con latencia controlada localmente y sin coste de servidor.
- Asistentes conversacionales embebidos en aplicaciones web: al no requerir backend, se puede integrar en demos, prototipos o productos con requisitos de privacidad estrictos donde el audio no debe abandonar el navegador.
- Generación de avisos y notificaciones accesibles en inglés, español e italiano: el soporte multilingüe de los tres bundles permite cubrir interfaces localizadas sin descargar modelos adicionales por idioma.
- Narración de documentos en herramientas ofimáticas web: el tamaño del repositorio (0,8 GB) y la cuantización int8 hacen viable la descarga bajo demanda de un solo bundle de idioma y una voz concreta.
- Clonación de voz con consentimiento para creadores de contenido: el grafo `mimi_encoder` y los ficheros `voices/*.bin` permiten empaquetar una voz propia y reutilizarla en el navegador; debe etiquetarse el audio como generado por IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es cualitativa: los grafos fp32 coinciden con los módulos oficiales con ~1e-6 de error relativo, y el audio generado por el bundle int8 en un navegador real, transcrito con Whisper, presenta la misma tasa de error de palabras que el paquete oficial (`e2e/`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (la inferencia se ejecuta en CPU del cliente mediante WebAssembly; no requiere GPU).
- GPU recomendadas: no aplica para el caso de uso previsto (navegador). Para ejecución ONNX fuera del navegador no se proporcionan datos.
- Cabe en cualquier dispositivo capaz de ejecutar un navegador moderno con WebAssembly; el repositorio completo ocupa 0,8 GB, aunque el diseño carga un fichero de voz cada vez.
- Opciones de despliegue: `onnxruntime-web` (runtime previsto), `onnxruntime` en otros entornos; el worker de navegador que consume este layout es el worker Apache-2.0 del Space `KevinAHM/pocket-tts-web`, parcheado para cargar una voz cada vez.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CaiThuocLa25/pocket-tts-onnx-web | Conversión ONNX int8 de Pocket TTS para navegador | en, es, it | ONNX int8 + tokenizer + voices/*.bin | CC BY 4.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| kyutai/pocket-tts | Modelo original en PyTorch | no disponible | safetensors | CC BY 4.0 | Hugging Face |
| KevinAHM/pocket-tts-web (Space) | Worker de navegador Apache-2.0 que consume este layout | no disponible | código | Apache 2.0 | Hugging Face Space |

No se dispone de datos de parámetros ni de benchmarks para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Es una conversión no oficial: no está producida ni respaldada por Kyutai, y cualquier problema debe atribuirse al conversor, no al modelo original.
- Riesgo de alucinación y artefactos de audio: la model card no documenta métricas de calidad subjetiva (MOS) ni evaluación perceptiva; la verificación se limita a WER tras transcripción con Whisper.
- Restricciones de licencia: CC BY 4.0 exige atribución a Kyutai. Las voces con licencia CC BY-NC (`cosette`, `jean`) quedan excluidas, por lo que el conjunto de voces disponibles es reducido.
- Usos prohibidos heredados de la model card de Kyutai: suplantación o clonación de voz sin consentimiento explícito y lícito, desinformación, llamadas fraudulentas, presentación de audio generado como grabación real, y contenido ilegal, difamatorio, abusivo, discriminatorio o invasivo de la privacidad. Solo debe clonarse una voz con consentimiento explícito del hablante y el audio generado debe etiquetarse como IA.
- Cobertura lingüística limitada a inglés, español e italiano; no se documenta soporte para otras lenguas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente.
- El tamaño del repositorio (0,8 GB) puede ser elevado para descarga bajo demanda en conexiones lentas, aunque el diseño permite cargar un único bundle de idioma y una única voz.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/CaiThuocLa25/pocket-tts-onnx-web
- Modelo base: https://huggingface.co/kyutai/pocket-tts
- Voces de Kyutai: https://huggingface.co/kyutai/tts-voices
- Space con el worker de navegador: https://huggingface.co/spaces/KevinAHM/pocket-tts-web
