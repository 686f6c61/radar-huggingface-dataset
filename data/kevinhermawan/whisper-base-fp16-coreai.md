# kevinhermawan/whisper-base-fp16-CoreAI

## Resumen

Whisper base fp16 Core AI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper base de OpenAI al formato Core AI de Apple, orientada a la inferencia en dispositivo (on-device). El trabajo de conversión lo firma Kevin Hermawan y se distribuye con licencia MIT, heredada del modelo original. El repositorio ocupa aproximadamente 0,1 GB y contiene los pesos ya troceados en tres artefactos (`features.aimodel`, `encoder.aimodel` y `decoder.aimodel`) más los ficheros auxiliares de tokenización y manifiesto.

El modelo resuelve el problema de transcribir audio a texto en 99 idiomas con un pipeline encoder-decoder transformer de tipo Whisper, pero empaquetado para ejecutarse localmente en el ecosistema de Apple sin depender de servicios en la nube. Frente al checkpoint original de Hugging Face, la conversión a Core AI busca reducir la fricción de despliegue en aplicaciones nativas de macOS e iOS, manteniendo la fidelidad de la decodificación greedy respecto a la implementación de referencia de Transformers.

Es relevante porque demuestra el patrón de portar modelos ASR consolidados a runtimes de dispositivo con precisión mixta: encoder y decoder en float16 mientras el extractor de características calcula en float32. No obstante, la información pública disponible es muy limitada: la model card describe los ficheros y la conversión, pero no detalla parámetros, contexto ni resultados de benchmarks propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia Whisper) |
| Parametros totales | no disponible (el modelo base Whisper base se sitúa en torno a 74 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s por segmento (16 kHz mono) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de características |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`), mas `tokens.json` y `manifest.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper, un transformer encoder-decoder entrenado por OpenAI con supervisión débil a gran escala sobre pares audio-transcripción multilingües, según el paper *Robust Speech Recognition via Large-Scale Weak Supervision* (Radford et al., 2022). El modelo recibe audio mono a 16 kHz y produce log-mel spectrograms como entrada al encoder; el decoder genera tokens de texto de forma autorregresiva. La variante base es la segunda talla más pequeña de la familia.

Esta versión concreta no reentrena ni ajusta el modelo: es una conversión de formato. El autor indica que el encoder y el decoder se almacenan en float16, mientras que el modelo de características calcula en float32. La validación de fidelidad se hizo sobre la grabación de prueba `jfk.flac` de OpenAI, comprobando que los tokens generados en decodificación greedy coinciden con los de `generate` de Transformers. No se documentan detalles adicionales sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO, ya que corresponden al modelo original y no se reproducen en esta ficha.

## Capacidades

- Reconocimiento automático del habla (transcripción) sobre audio mono a 16 kHz en segmentos de 30 segundos.
- Soporte multilingüe en 99 idiomas, incluyendo español, inglés, francés, alemán, árabe, chino, hindi y una amplia lista de lenguas de bajos recursos.
- Inferencia en dispositivo mediante el runtime Core AI de Apple, sin necesidad de conexión a red.
- Decodificación greedy verificada como equivalente a la implementación de Transformers sobre la grabación de referencia.
- Salida de logits y puntuaciones de atención cruzada de las cabezas de alineación, lo que permite marcas temporales (timestamps) a nivel de palabra.
- No se documentan capacidades de traducción explícita, diarización, tool calling ni razonamiento multi-paso en la información disponible.

## Casos de uso

- Transcripción de reuniones y notas de voz en aplicaciones nativas de macOS e iOS: el modelo procesa segmentos de 30 s y devuelve texto con marcas temporales, lo que permite construir un historial navegable sin enviar audio a servidores externos.
- Subtitulado automático de vídeo en dispositivos Apple: las puntuaciones de las cabezas de alineación facilitan la generación de subtítulos sincronizados por palabra, útil en editores de vídeo ligeros.
- Dictado por voz en aplicaciones de productividad: al ejecutarse on-device, la latencia no depende de la red y se preserva la privacidad del usuario, adecuado para entornos corporativos con datos sensibles.
- Transcripción multilingüe de entrevistas o atención al cliente: la cobertura de 99 idiomas permite procesar grabaciones de usuarios en distintos mercados sin desplegar un modelo distinto por idioma.
- Indexación y búsqueda de archivos de audio locales: transcribir una biblioteca de podcasts o grabaciones para habilitar búsqueda por texto, aprovechando el tamaño reducido del modelo base.
- Prototipado de pipelines ASR en el ecosistema Apple: sirve como referencia para validar la conversión a Core AI antes de portar variantes mayores (small, medium) o de integrar el modelo en una app de demostración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La única validación documentada es la equivalencia de tokens greedy frente a Transformers sobre `jfk.flac`, que no constituye una métrica de calidad (WER) sino una comprobación de fidelidad de la conversión.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,1 GB, lo que sugiere un modelo muy ligero, pero no se detalla el consumo en ejecución.
- GPU recomendadas: no disponible. El formato Core AI está orientado a hardware Apple (Apple Silicon y Neural Engine), no a GPUs NVIDIA.
- Compatibilidad con GPU de consumo: no aplica en el sentido habitual; el despliegue previsto es en dispositivos Apple con Core AI.
- Opciones de despliegue: runtime Core AI de Apple; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no soportan este formato.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-base-fp16-CoreAI | no disponible (base Whisper) | 30 s por segmento | 99 | MIT | Core AI |
| openai/whisper-base | no disponible (base Whisper) | 30 s por segmento | 99 | MIT | safetensors / PyTorch |
| openai/whisper-small | no disponible (small Whisper) | 30 s por segmento | 99 | MIT | safetensors / PyTorch |

La comparación relevante es con el checkpoint original de OpenAI, del que este repositorio es una conversión cuantizada a float16. Frente a él, la diferencia principal es el formato de pesos y el runtime objetivo, no la arquitectura ni el rendimiento esperado. No se dispone de datos de benchmarks para comparar calidad entre ambos.

## Limitaciones y advertencias

- La model card no aporta métricas de calidad (WER) ni comparativas con el modelo original; la única validación es la coincidencia de tokens greedy en un único fichero de prueba.
- El modelo hereda los sesgos y errores del Whisper base original, incluidas posibles alucinaciones en audio con ruido, silencios largos o acentos poco representados.
- La ventana de audio es de 30 segundos por segmento; audios más largos requieren segmentación externa y gestión de solapamientos.
- Aunque declara 99 idiomas, el rendimiento varía notablemente entre lenguas y el modelo base es la variante más pequeña, con menor precisión que las tallas superiores.
- La licencia MIT permite uso comercial, pero el autor aclara que el repositorio no está afiliado ni respaldado por Apple u OpenAI; conviene revisar los términos de uso del runtime Core AI.
- El formato Core AI limita el despliegue al ecosistema Apple; no es portable a otras plataformas sin reconversión.
- El repositorio tiene un volumen de descargas muy bajo (3) y ningún "like", por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-base-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-base
- Paper de Whisper: https://arxiv.org/abs/2212.04356
