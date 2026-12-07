# kevinhermawan/whisper-tiny-CoreAI

## Resumen

Whisper tiny para CoreAI es una conversión del modelo de reconocimiento automático del habla Whisper tiny de OpenAI al formato CoreAI de Apple, orientada a inferencia en dispositivo. El autor de la conversión es Kevin Hermawan, mientras que el modelo original fue desarrollado por OpenAI y publicado en 2022 bajo licencia MIT. El modelo resuelve la transcripción de audio a texto en 99 idiomas y está pensado para ejecutarse localmente en hardware Apple sin depender de servicios en la nube.

La relevancia de esta versión radica en su formato: los pesos se han dividido en tres artefactos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) que exponen las etapas del pipeline de Whisper de forma separada, lo que permite integrar el modelo en aplicaciones nativas de Apple mediante CoreAI. El encoder y el decoder están en float16, mientras que el modelo de features calcula en float32. El repositorio ocupa aproximadamente 0,1 GB.

Whisper tiny es la variante más pequeña de la familia Whisper, con unos 39 millones de parámetros, y esta conversión mantiene la arquitectura transformer encoder-decoder original. Al tratarse de una cuantización y conversión de formato, no se han añadido capacidades nuevas respecto al modelo base; el interés está en el despliegue on-device y en la paridad de tokens verificada frente a Transformers.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | aproximadamente 39 millones (modelo base whisper-tiny) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 segundos por segmento |
| Tipos de cuantizacion | float16 (encoder y decoder), float32 (modelo de features) |
| Idiomas soportados | 99 idiomas, incluidos es, en, fr, de, it, pt, zh, ja, ar, hi, ru y otros |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | CoreAI (`.aimodel`), más `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper tiny: un transformer encoder-decoder con atención multi-cabeza estándar, entrenado por OpenAI sobre una supervisión débil a gran escala de audio y transcripciones. El modelo original se entrenó con aproximadamente 680 000 horas de audio multilingüe y multitarea, e incorpora tokens especiales para detección de idioma, transcripción y traducción al inglés. Esta conversión no reentrena ni modifica los pesos; únicamente los reorganiza en tres modelos CoreAI.

La innovación de esta versión es la separación del pipeline en tres artefactos. El modelo de features recibe 30 segundos de muestras mono a 16 kHz y devuelve características log-mel en float16 calculadas en float32. El encoder consume esas características y emite las claves y valores de cross-attention de cada capa del decoder. El decoder recibe tokens y devuelve logits junto con las puntuaciones de cross-attention de las cabezas de alineación. El `manifest.json` contiene la versión de formato y las constantes de decodificación: tokens especiales, idiomas y cabezas de alineación. El autor verifica que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas, con detección automática de idioma.
- Transcripción de audio de hasta 30 segundos por segmento de entrada.
- Traducción de audio a texto en inglés (tarea de traducción de Whisper).
- Salida de marcas de tiempo mediante las cabezas de alineación expuestas por el decoder.
- Ejecución on-device en hardware Apple mediante CoreAI, sin conexión a red.
- No incluye tool calling, function calling ni capacidades de agente.
- No es un modelo multimodal más allá del audio: no procesa imagen ni vídeo.
- No dispone de modo de razonamiento extendido ni de etiquetas think.

## Casos de uso

- Transcripción de notas de voz en aplicaciones iOS y macOS: el modelo procesa segmentos de 30 segundos localmente, lo que evita enviar audio a servidores y reduce la latencia en dispositivos Apple.
- Subtitulado automático de reuniones y entrevistas: la salida de marcas de tiempo permite alinear el texto con el audio, y el soporte de 99 idiomas cubre equipos internacionales.
- Dictado por voz en entornos sin conectividad: al ejecutarse on-device, funciona en modo avión o en redes restringidas, útil en campo, sanidad o industria.
- Traducción de audio a inglés en herramientas de accesibilidad: la tarea de traducción de Whisper permite generar texto en inglés a partir de audio en otro idioma para subtítulos o resúmenes.
- Indexación y búsqueda de archivos de audio: la transcripción local de grabaciones permite construir índices de texto sin exponer el audio a terceros, relevante por privacidad y cumplimiento.
- Prototipado rápido de pipelines ASR: la separación en features, encoder y decoder facilita integrar etapas intermedias, como reutilizar las claves y valores de cross-attention para experimentos de alineación o diarización.
- Preprocesado de voz para asistentes locales: la transcripción en el dispositivo alimenta comandos de voz o resúmenes sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo indica que, sobre `jfk.flac`, los tokens greedy del modelo convertido coinciden con los de `generate` de Transformers; no se aportan cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo de aproximadamente 39 millones de parámetros en float16, el peso de los pesos ronda decenas de megabytes y el repositorio completo ocupa unos 0,1 GB.
- GPU recomendadas: el formato CoreAI está orientado a hardware Apple (chips de la serie M y A con soporte CoreAI); no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: no disponible para el formato CoreAI; el modelo base whisper-tiny en otros formatos es apto para hardware de consumo, pero esta conversión no documenta compatibilidad fuera del ecosistema Apple.
- Opciones de despliegue: CoreAI de Apple mediante los artefactos `.aimodel`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| whisper-tiny-CoreAI (esta ficha) | aprox. 39 M | 30 s por segmento | 99 | MIT | CoreAI |
| openai/whisper-tiny | aprox. 39 M | 30 s por segmento | 99 | MIT | safetensors / PyTorch |
| openai/whisper-base | aprox. 74 M | 30 s por segmento | 99 | MIT | safetensors / PyTorch |
| openai/whisper-small | aprox. 244 M | 30 s por segmento | 99 | MIT | safetensors / PyTorch |

La comparación con whisper-tiny original es directa: mismos pesos y misma licencia, con la diferencia del formato CoreAI y la separación en tres artefactos. Frente a whisper-base y whisper-small, esta versión prioriza tamaño reducido y despliegue on-device, a costa de una precisión de transcripción presumiblemente inferior, aunque no se dispone de cifras de WER en la información proporcionada.

## Limitaciones y advertencias

- Al ser una conversión de whisper-tiny, hereda los sesgos del modelo original y su menor precisión frente a variantes mayores de Whisper.
- Riesgo de alucinación en audio con ruido, silencios largos o habla solapada, habitual en modelos Whisper pequeños.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación externa.
- El rendimiento varía notablemente entre idiomas; los idiomas con menos datos de entrenamiento presentan mayor tasa de error.
- La licencia MIT permite uso comercial, pero el aviso de copyright de OpenAI debe conservarse.
- El repositorio no está afiliado, respaldado ni patrocinado por Apple ni por OpenAI, según indica el autor.
- El formato CoreAI limita el despliegue al ecosistema Apple; no se documenta compatibilidad con otras plataformas.
- No se aportan métricas de calidad ni de latencia, por lo que la evaluación en producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kevinhermawan/whisper-tiny-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-tiny
- Paper de Whisper: https://arxiv.org/abs/2212.04356
