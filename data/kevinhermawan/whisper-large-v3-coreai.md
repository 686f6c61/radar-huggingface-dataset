# kevinhermawan/whisper-large-v3-CoreAI

## Resumen

Whisper large-v3 CoreAI es una conversion del modelo de reconocimiento automatico del habla Whisper large-v3 de OpenAI al formato Core AI de Apple, orientada a inferencia en dispositivo (on-device). El trabajo lo firma Kevin Hermawan, un desarrollador independiente, y se distribuye con licencia MIT. El modelo original resuelve la transcripcion de audio a texto en 99 idiomas y es uno de los sistemas ASR abiertos mas utilizados de la industria.

La relevancia de esta version concreta es el empaquetado: en lugar de pesos en safetensors o GGUF, el repositorio ofrece cuatro artefactos `.aimodel` que dividen el pipeline en extraccion de caracteristicas log-mel, encoder y decoder, mas un fichero `tokens.json` con el vocabulario y un `manifest.json` con las constantes de decodificacion. Esto permite ejecutar el modelo dentro del runtime Core AI de Apple sin depender de PyTorch ni de Python en el dispositivo.

El modelo conserva la arquitectura transformer encoder-decoder de Whisper large-v3 (aproximadamente 1550 millones de parametros) y una ventana de audio de 30 segundos por inferencia. El repositorio ocupa 3,1 GB, coherente con pesos en float16. No se trata de un modelo nuevo ni de un fine-tuning: es una conversion de formato con paridad funcional verificada frente a `generate` de Transformers sobre el audio de prueba `jfk.flac`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), conversion a formato Core AI |
| Parametros totales | no disponible en la informacion proporcionada (Whisper large-v3 ronda los 1550 M, dato no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible como contexto de texto; ventana de audio de 30 s a 16 kHz mono por inferencia |
| Tipos de cuantizacion | float16 en encoder y decoder; computo en float32 en el modelo de caracteristicas |
| Idiomas soportados | 99 idiomas, entre ellos es, en, fr, de, it, pt, ca, gl, eu, zh, ja, ko, ar, hi, ru, etc. |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | `.aimodel` (Core AI), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large-v3: un transformer encoder-decoder con atencion completa, entrenado por OpenAI con supervision debil a gran escala sobre cientos de miles de horas de audio multilingue y tareas auxiliares de deteccion de idioma y marcas temporales. El modelo original incorpora 128 canales mel (frente a 80 en versiones anteriores), 32 capas de encoder y 32 de decoder, y una dimension de modelo de 1280. La model card no detalla el dataset de entrenamiento ni procesos de RLHF o DPO; esa informacion pertenece al paper de Whisper (arXiv:2212.04356).

La conversion a Core AI segmenta el grafo en tres modulos: `features.aimodel` recibe 30 s de muestras a 16 kHz mono y emite caracteristicas log-mel en float16 calculando internamente en float32; `encoder.aimodel` recibe esas caracteristicas y emite las claves y valores de atencion cruzada de cada capa del decoder; `decoder.aimodel` recibe tokens y devuelve logits junto con las puntuaciones de atencion cruzada de las cabezas de alineamiento. El `manifest.json` transporta las constantes de decodificacion (tokens especiales, lista de idiomas y cabezas de alineamiento). La verificacion de paridad se realizo comparando los tokens generados en modo greedy con la salida de `generate` de Transformers sobre `jfk.flac`.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 99 idiomas, con deteccion automatica de idioma.
- Transcripcion con marcas temporales a nivel de palabra mediante las cabezas de alineamiento expuestas por el decoder.
- Traduccion de voz a texto en ingles desde cualquiera de los idiomas soportados (capacidad heredada de Whisper).
- Procesamiento de audio de hasta 30 segundos por ventana; audios mas largos requieren segmentacion externa.
- Inferencia en dispositivo sin dependencia de Python, PyTorch ni servicios en la nube.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No procesa vision, audio generativo ni texto libre como un LLM; su salida es transcripcion.

## Casos de uso

- Transcripcion local de reuniones y notas de voz en macOS/iOS: el formato Core AI permite ejecutar el modelo en el dispositivo sin enviar audio a servidores, lo que resulta adecuado para entornos con requisitos de privacidad.
- Subtitulado automatico de video con marcas temporales: las cabezas de alineamiento del decoder permiten generar subtitulos sincronizados por palabra, utiles en herramientas de edicion.
- Dictado por voz en aplicaciones nativas de Apple: la ventana de 30 s y el bajo consumo de un modelo float16 lo hacen viable para captura de voz en tiempo real con segmentacion.
- Indexacion y busqueda de archivos de audio corporativos: transcripcion por lotes de grabaciones de call center o archivos historicos para alimentar motores de busqueda textual.
- Accesibilidad: generacion de transcripciones en vivo para personas con discapacidad auditiva en aplicaciones de videollamada, con la ventaja de no requerir conectividad.
- Analisis de contenido multilingue: al cubrir 99 idiomas, permite clasificar y resumir audio en idiomas minoritarios sin desplegar modelos separados por lengua.
- Prototipado rapido en el ecosistema Apple: investigadores que necesiten un ASR de referencia en Core AI pueden usar este repositorio como base sin convertir el modelo ellos mismos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta una prueba de paridad cualitativa: los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers sobre `jfk.flac`. No se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 3,1 GB; en inferencia cabe esperar un uso de memoria en el rango de 2 a 4 GB segun el backend y el buffer de audio, aunque no se documenta oficialmente.
- GPU recomendadas: no disponible; el formato Core AI esta pensado para la GPU y el Neural Engine de Apple (chips M-series y A-series), no para CUDA.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD.
- Opciones de despliegue: runtime Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-v3-CoreAI | ~1550 M (no confirmado en card) | 30 s | 99 | MIT | Core AI (.aimodel) |
| openai/whisper-large-v3 | ~1550 M | 30 s | 99 | MIT | safetensors / PyTorch |
| whisper-large-v3 (GGUF, comunidad) | ~1550 M | 30 s | 99 | MIT | GGUF |
| faster-whisper (CTranslate2) | ~1550 M | 30 s | 99 | MIT | CTranslate2 |

La diferencia principal frente a las alternativas no es de calidad sino de ecosistema: este repositorio solo es ejecutable en el runtime Core AI de Apple, mientras que las otras variantes cubren CUDA, CPU y otros backends. No se dispone de datos de rendimiento comparativo.

## Limitaciones y advertencias

- Solo ejecutable en el runtime Core AI de Apple; no es portable a otros backends sin reconversion.
- Hereda los sesgos y errores de Whisper large-v3: mayor tasa de error en idiomas de bajos recursos, acentos no estandar y audio con ruido o solapamiento de hablantes.
- Riesgo de alucinacion conocido en Whisper: en silencios o audio ininteligible puede generar texto inventado o repetir frases.
- Ventana fija de 30 s: audios largos requieren segmentacion y pueden perder coherencia entre segmentos.
- No es un modelo conversacional ni soporta instrucciones; no debe usarse como LLM.
- La licencia MIT permite uso comercial, pero el autor aclara que el repositorio no esta afiliado ni respaldado por Apple u OpenAI; las marcas pertenecen a sus titulares.
- El repositorio tiene muy poca traccion (13 descargas, 0 likes) y no se documenta mantenimiento ni versionado a largo plazo.
- No se aportan cifras de WER ni pruebas de robustez mas alla del audio de referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Paper de Whisper: https://arxiv.org/abs/2212.04356
