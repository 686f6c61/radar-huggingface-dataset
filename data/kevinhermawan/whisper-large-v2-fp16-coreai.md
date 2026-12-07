# kevinhermawan/whisper-large-v2-fp16-CoreAI

## Resumen

Whisper large-v2 fp16 Core AI es una conversion del modelo de reconocimiento automatico del habla (ASR) Whisper large-v2 de OpenAI al formato Core AI de Apple, orientada a la inferencia en dispositivo (on-device). El trabajo de conversion lo firma Kevin Hermawan, mientras que el modelo original y la licencia MIT pertenecen a OpenAI. El objetivo es empaquetar el modelo en componentes `.aimodel` que Apple Core AI puede ejecutar directamente, sin depender de PyTorch ni de Transformers en tiempo de ejecucion.

Whisper large-v2 es un transformer encoder-decoder de aproximadamente 1550 millones de parametros, entrenado con 680 000 horas de audio debilmente supervisado y con una ventana de audio de 30 segundos a 16 kHz. La conversion mantiene los pesos del encoder y del decoder en float16 y calcula las caracteristicas log-mel en float32, con el objetivo de reproducir los mismos tokens que `generate` de Transformers en modo greedy.

La relevancia de esta ficha es practica: permite evaluar el uso de Whisper large-v2 en entornos Apple (macOS, iOS, iPadOS) mediante Core AI, con transcripcion multilingue en mas de 90 idiomas, traduccion al ingles y deteccion de actividad de voz. No se trata de un modelo nuevo ni de un fine-tune, sino de una redistribucion cuantizada a fp16 del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v2) |
| Parametros totales | 1550 millones (aprox., segun el modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por ventana (16 kHz mono) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el calculo de caracteristicas log-mel |
| Idiomas soportados | 99 idiomas listados en la model card (af, am, ar, ..., zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI: `features.aimodel`, `encoder.aimodel`, `decoder.aimodel`, `tokens.json`, `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper large-v2: un transformer encoder-decoder con atencion multi-cabeza, entrenado por OpenAI con supervision debil a gran escala sobre 680 000 horas de audio y texto emparejado. El encoder procesa caracteristicas log-mel de 30 segundos de audio a 16 kHz; el decoder genera tokens autoregresivamente y expone las claves y valores de cross-attention de cada capa, asi como las puntuaciones de las cabezas de alineacion.

En esta conversion, el modelo se descompone en tres artefactos Core AI. `features.aimodel` recibe 30 segundos de muestras mono a 16 kHz y devuelve caracteristicas log-mel en float16, calculando internamente en float32. `encoder.aimodel` recibe las caracteristicas log-mel y devuelve las claves y valores de cross-attention de cada capa del decoder. `decoder.aimodel` recibe tokens y devuelve logits y las puntuaciones de cross-attention de las cabezas de alineacion. Los metadatos de decodificacion (tokens especiales, idiomas y cabezas de alineacion) se guardan en `manifest.json`, y los bytes de cada token, en base64, en `tokens.json`. La model card indica que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers. No se documenta en la informacion disponible ningun reentrenamiento, RLHF ni DPO adicional.

## Capacidades

- Reconocimiento automatico del habla (ASR) en mas de 90 idiomas, con deteccion automatica del idioma de entrada.
- Traduccion de audio a texto en ingles (tarea de traduccion de Whisper).
- Deteccion de actividad de voz y segmentacion por marcas de tiempo mediante las cabezas de alineacion.
- Transcripcion de audio de hasta 30 segundos por ventana; para audios mas largos se requiere segmentacion externa y concatenacion de resultados.
- Ejecucion en dispositivo mediante Apple Core AI, sin dependencia de PyTorch ni de Transformers en tiempo de inferencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No soporta vision, audio de entrada mas alla del audio crudo ni generacion de texto libre fuera de la tarea de transcripcion o traduccion.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa ventanas de 30 segundos de audio y permite construir un pipeline de diarizacion y actas sin enviar audio a la nube, gracias a su ejecucion on-device en Core AI.
- Subtitulado de video multilingue: con deteccion automatica de idioma y marcas de tiempo por alineacion, se puede generar un archivo de subtitulos en el idioma original o traducido al ingles.
- Dictado por voz en aplicaciones macOS e iOS: la integracion como componente `.aimodel` permite ofrecer dictado en mas de 90 idiomas dentro de una app nativa, con latencia baja al no requerir red.
- Asistentes de voz para atención al cliente en kioscos o terminales: la inferencia local evita problemas de privacidad y dependencia de conectividad, adecuado para entornos con audio sensible.
- Analisis de llamadas y compliance: transcripcion por lotes de grabaciones de centros de llamadas en local, con marcas de tiempo para auditoria y busqueda posterior.
- Accesibilidad: generacion de transcripciones en tiempo real para personas con discapacidad auditiva en eventos presenciales, usando el modelo en un dispositivo Apple.
- Investigacion en ASR multilingue: base para experimentos de evaluacion y comparacion con otras variantes de Whisper, al estar disponible en formato Core AI y con licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que, sobre `jfk.flac`, los tokens greedy coinciden con los de `generate` de Transformers, lo que es una prueba de equivalencia funcional, no una metrica de calidad (WER, BLEU, etc.).

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 3,1 GB; con pesos en float16, el encoder y el decoder requieren del orden de 3 GB de memoria unificada o dedicada, mas el overhead de Core AI.
- GPU recomendadas: no aplica en el sentido tradicional; el destino es Apple Silicon (M1, M2, M3, M4 y posteriores) mediante Core AI. No se documenta soporte para CUDA ni ROCm en esta conversion.
- Cabe en GPU de consumo: si, en el ecosistema Apple Silicon con memoria unificada de 8 GB o superior; en GPUs NVIDIA consumer no hay soporte documentado para este formato.
- Opciones de despliegue: Apple Core AI (formato `.aimodel`). Para otros entornos, usar el modelo base `openai/whisper-large-v2` con Transformers, faster-whisper, whisper.cpp o vLLM (si aplica).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Whisper large-v2 fp16 Core AI (este) | ~1550 M | 30 s | 99 | MIT | Core AI (.aimodel) |
| openai/whisper-large-v2 | ~1550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| openai/whisper-large-v3 | ~1550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| whisper-large-v3-turbo | ~809 M | 30 s | 99 | MIT | safetensors / PyTorch |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de rendimiento de esta conversion frente a alternativas de otros autores. La diferencia principal de este artefacto es el formato Core AI y la cuantizacion fp16, no la calidad del modelo subyacente.

## Limitaciones y advertencias

- Alucinaciones en ASR: Whisper puede generar texto plausible en segmentos con silencio, ruido o audio musical; es un riesgo conocido del modelo base y no se corrige con la conversion.
- Sesgos: el modelo hereda los sesgos del entrenamiento de OpenAI con supervision debil, incluida una representacion desigual entre idiomas y acentos.
- Contexto limitado a 30 segundos por ventana; audios mas largos requieren segmentacion externa y pueden producir errores en las fronteras.
- Idiomas con menos datos (por ejemplo, lenguas de bajos recursos) tienen peor calidad que ingles, espanol, frances o aleman.
- Dependencia del ecosistema Apple: el formato Core AI no es portable a CUDA, ROCm ni a la mayoria de servidores Linux sin reconversion.
- La licencia MIT permite uso comercial, pero se debe conservar el aviso de copyright de OpenAI; el autor de la conversion no esta afiliado a Apple ni a OpenAI.
- No hay garantia de equivalencia exacta con el modelo original mas alla del caso `jfk.flac` documentado; conviene validar con un conjunto propio antes de produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v2-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Repositorio oficial de OpenAI Whisper: https://github.com/openai/whisper
