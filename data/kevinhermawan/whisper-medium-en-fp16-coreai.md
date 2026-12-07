# kevinhermawan/whisper-medium.en-fp16-CoreAI

## Resumen

Whisper medium.en es un modelo de reconocimiento automatico del habla (ASR) desarrollado originalmente por OpenAI y publicado en el articulo "Robust Speech Recognition via Large-Scale Weak Supervision" (Radford et al., 2022). Esta ficha concreta corresponde a una conversion del modelo original al formato Core AI de Apple, realizada por Kevin Hermawan, orientada a la inferencia en dispositivo (on-device) en el ecosistema Apple. No se trata de un modelo nuevo, sino de una cuantizacion a float16 del checkpoint `openai/whisper-medium.en` empaquetada en artefactos `.aimodel`.

El modelo resuelve la transcripcion de audio en ingles a texto. La version `.en` esta especializada exclusivamente en ingles, lo que suele traducirse en una ligera mejora de precision frente a la variante multilingue de mismo tamano. El repositorio ocupa 1,5 GB e incluye los componentes de extraccion de caracteristicas, encoder y decoder por separado, junto con el vocabulario de tokens y un manifiesto con las constantes de decodificacion.

Su relevancia actual radica en que permite ejecutar un modelo ASR de tamano medio en hardware Apple sin depender de la nube, con pesos en float16 y una interfaz de inferencia nativa de Core AI. La licencia MIT del modelo original se mantiene en la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), conversion a Core AI |
| Parametros totales | no disponible (el modelo base Whisper medium.en tiene 769 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (16 kHz mono) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de caracteristicas |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), `tokens.json`, `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper: un transformer encoder-decoder entrenado con supervision debil a gran escala sobre pares audio-transcripcion. El audio de entrada se convierte en caracteristicas log-mel, que el encoder procesa para producir las claves y valores de atencion cruzada de cada capa del decoder; el decoder genera tokens autoregresivamente y devuelve logits junto con las puntuaciones de atencion cruzada de las cabezas de alineacion.

En esta conversion, el pipeline se divide en tres artefactos: `features.aimodel` (30 s de audio mono a 16 kHz de entrada, log-mel de salida en float16, computo interno en float32), `encoder.aimodel` (log-mel a claves y valores de atencion cruzada) y `decoder.aimodel` (tokens a logits y puntuaciones de alineacion). El autor indica que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers. No se proporcionan en la informacion disponible detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo etapas de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en ingles a partir de audio de 30 s por ventana, con caracteristicas log-mel calculadas internamente.
- Decodificacion greedy con alineacion temporal mediante las cabezas de atencion cruzada del decoder.
- Ejecucion on-device en el ecosistema Apple mediante el formato Core AI.
- Gestion de tokens especiales y constantes de decodificacion a traves de `manifest.json`.
- No se documentan en la informacion disponible capacidades de traduccion, deteccion de idioma, tool calling, agentes, vision ni audio mas alla de la transcripcion ASR en ingles.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa segmentos de 30 s de audio en ingles y permite generar actas sin enviar el audio a un servidor, lo que resulta adecuado por su ejecucion on-device y su licencia permisiva.
- Subtitulado de video en ingles: la salida incluye puntuaciones de alineacion de las cabezas de atencion cruzada, utiles para sincronizar subtitulos con el audio transcrito.
- Dictado por voz en aplicaciones Apple: al estar empaquetado en formato Core AI con pesos float16, puede integrarse en apps nativas que requieran transcripcion offline y baja dependencia de red.
- Procesamiento por lotes de archivos de audio en ingles: el modelo acepta entradas de 30 s y puede encadenarse para transcribir grabaciones largas segmento a segmento.
- Accesibilidad: generacion de transcripciones en tiempo casi real para personas con dificultades auditivas en contenido hablado en ingles, ejecutando el modelo en el propio dispositivo.
- Analisis de llamadas o entrevistas: transcripcion local de conversaciones en ingles para posterior indexacion o busqueda, evitando el envio de datos sensibles a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente menciona que, sobre `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers, lo que valida la fidelidad de la conversion pero no constituye una metrica de calidad ASR (WER) ni de velocidad.

## Requisitos de hardware

- VRAM: no aplica directamente; el modelo esta pensado para ejecucion on-device en hardware Apple con Core AI. El repositorio ocupa 1,5 GB, por lo que se requiere espacio equivalente para los pesos float16.
- GPU recomendadas: hardware Apple compatible con Core AI (no se especifican modelos concretos en la informacion disponible).
- Cabe en consumer GPU: no disponible; el formato `.aimodel` es especifico de Core AI y no esta pensado para GPUs NVIDIA o AMD convencionales.
- Opciones de despliegue: Core AI de Apple con los artefactos `features.aimodel`, `encoder.aimodel` y `decoder.aimodel`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-medium.en-fp16-CoreAI | no disponible | 30 s por segmento | en | MIT | Core AI (`.aimodel`) |
| openai/whisper-medium.en | no disponible (modelo base) | 30 s por segmento | en | MIT | PyTorch / safetensors |
| openai/whisper-medium | no disponible | 30 s por segmento | multilingue | MIT | PyTorch / safetensors |

La comparacion con otros modelos ASR de tamano similar (por ejemplo, variantes de Wav2Vec2 o Conformer) no esta disponible en la informacion proporcionada. La diferencia principal frente al modelo base es el formato de despliegue (Core AI frente a PyTorch) y la cuantizacion a float16.

## Limitaciones y advertencias

- Solo soporta ingles; no realiza traduccion ni deteccion de idioma.
- Ventana de audio fija de 30 s por segmento, lo que obliga a segmentar grabaciones largas.
- Al ser una cuantizacion float16, puede existir una degradacion minima frente al modelo original en float32, aunque el autor no reporta metricas de WER comparativas.
- Riesgo de alucinacion en audio con ruido, silencios largos o habla solapada, comportamiento conocido de la familia Whisper; no se documenta mitigacion especifica en esta conversion.
- Sesgos heredados del entrenamiento original de OpenAI, no evaluados en la informacion disponible.
- La licencia MIT permite uso comercial, pero el repositorio no esta afiliado ni respaldado por Apple u OpenAI, y las marcas pertenecen a sus titulares.
- El formato `.aimodel` limita el despliegue al ecosistema Apple; no es portable a otras plataformas sin reconversion.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria adicional.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-medium.en-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Paper: https://arxiv.org/abs/2212.04356
