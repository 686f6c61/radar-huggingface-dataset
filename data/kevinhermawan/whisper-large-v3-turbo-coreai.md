# kevinhermawan/whisper-large-v3-turbo-CoreAI

## Resumen

Whisper large-v3-turbo for CoreAI es una conversión del modelo de reconocimiento automático del habla (ASR) Whisper large-v3-turbo de OpenAI al formato CoreAI de Apple, pensada para inferencia en dispositivo (on-device) en el ecosistema Apple. El autor de la conversión es Kevin Hermawan, mientras que el modelo original es de OpenAI. El repositorio no está afiliado ni respaldado por Apple ni por OpenAI.

El modelo resuelve el problema de transcribir audio a texto en 99 idiomas directamente en hardware Apple, sin depender de servicios en la nube. Al estar empaquetado en formato CoreAI (archivos `.aimodel`), se puede ejecutar de forma local con la pila de Apple, lo que resulta relevante para aplicaciones que requieren privacidad, baja latencia o funcionamiento sin conexión.

El repositorio ocupa 1,6 GB y se distribuye bajo licencia MIT. La conversión mantiene el encoder y el decoder en float16 y el modelo de features en float32, y según el autor los tokens greedy coinciden con los de `generate` de Transformers sobre la grabación de prueba `jfk.flac` de OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s (16 kHz mono) |
| Tipos de cuantizacion | float16 (encoder y decoder), float32 (modelo de features) |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT |
| Formato de pesos | CoreAI (`.aimodel`), `tokens.json`, `manifest.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder entrenado con supervisión débil a gran escala para reconocimiento robusto del habla (paper arXiv:2212.04356). La variante turbo de large-v3 reduce el número de capas del decoder respecto a large-v3, lo que acelera la inferencia manteniendo la calidad del encoder. El modelo procesa ventanas de audio de 30 segundos a 16 kHz mono y produce tokens de texto.

La conversión a CoreAI descompone el modelo en tres artefactos: `features.aimodel` (entrada de audio de 30 s, salida de features log-mel en float16, cálculo interno en float32), `encoder.aimodel` (features log-mel de entrada, claves y valores de cross-attention de cada capa del decoder de salida) y `decoder.aimodel` (tokens de entrada, logits y puntuaciones de cross-attention de las cabezas de alineación de salida). Los archivos `tokens.json` y `manifest.json` contienen los bytes de cada token codificados en base64 y las constantes de decodificación (tokens especiales, idiomas y cabezas de alineación). No se documentan en la información disponible detalles sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF o DPO, ya que se trata de una conversión del modelo original.

## Capacidades

- Reconocimiento automático del habla (ASR) en 99 idiomas, incluidos castellano, catalán, gallego y euskera.
- Transcripción de audio de hasta 30 segundos por ventana a 16 kHz mono.
- Detección de idioma y transcripción multilingüe.
- Salida de logits y puntuaciones de cross-attention de las cabezas de alineación, lo que permite obtener marcas temporales (timestamps) por token.
- Inferencia on-device en el ecosistema Apple mediante el formato CoreAI.
- No se documenta soporte de tool calling, agentes, visión ni audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones y notas de voz en apps de macOS e iOS: el modelo procesa ventanas de 30 s de audio localmente, lo que permite transcribir sin enviar datos a la nube y preservar la privacidad.
- Subtitulado automático de vídeo: las puntuaciones de las cabezas de alineación permiten generar marcas temporales por token para sincronizar subtítulos en 99 idiomas.
- Dictado por voz en aplicaciones de escritorio: la inferencia on-device con CoreAI ofrece baja latencia y funcionamiento sin conexión, adecuado para editores de texto y herramientas de productividad.
- Búsqueda y indexación de archivos de audio: transcripción local de grandes volúmenes de grabaciones para construir índices de texto consultables sin coste de API.
- Accesibilidad: generación de transcripciones en tiempo real para personas con discapacidad auditiva en dispositivos Apple, con soporte multilingüe.
- Análisis de llamadas de atención al cliente: transcripción por lotes en servidores o equipos locales para extraer texto y alimentar pipelines de análisis, con la ventaja de la licencia MIT y la ausencia de dependencia de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente indica que, sobre la grabación de prueba `jfk.flac` de OpenAI, los tokens greedy de los modelos convertidos coinciden con los de `generate` de Transformers, lo que valida la fidelidad de la conversión pero no constituye una evaluación de rendimiento ASR.

## Requisitos de hardware

- El repositorio ocupa 1,6 GB, por lo que se requiere al menos ese espacio de almacenamiento para los pesos.
- VRAM/RAM estimada para inferencia: no disponible de forma explícita; el encoder y el decoder están en float16 y el modelo de features en float32, por lo que la huella en memoria es del orden de los GB, pero no se documenta una cifra concreta.
- GPU recomendadas: no disponible. El formato CoreAI está orientado al hardware y la pila de Apple (chips de la serie M y A), no a GPU NVIDIA.
- Compatibilidad con GPU de consumo: no disponible; el modelo está empaquetado para CoreAI, no para CUDA.
- Opciones de despliegue: pila CoreAI de Apple. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato `.aimodel` es específico de CoreAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Whisper large-v3-turbo (CoreAI) | no disponible | ventanas de 30 s | 99 | MIT | CoreAI (`.aimodel`) | Hugging Face |
| openai/whisper-large-v3-turbo | no disponible | ventanas de 30 s | 99 | MIT | safetensors / PyTorch | Hugging Face |
| openai/whisper-large-v3 | no disponible | ventanas de 30 s | 99 | MIT | safetensors / PyTorch | Hugging Face |

La diferencia principal frente a los modelos originales de OpenAI es el formato: la versión CoreAI está optimizada para inferencia on-device en Apple, mientras que los originales se distribuyen en formato PyTorch/safetensors para ejecución con Transformers. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión de un modelo existente; no se documentan datos de entrenamiento, sesgos ni evaluación de calidad propios.
- Riesgo de alucinación inherente a los modelos ASR de Whisper, especialmente en audio con ruido, acentos marcados o idiomas de bajos recursos.
- La ventana de audio está limitada a 30 segundos por procesamiento; audios más largos requieren segmentación externa.
- El formato CoreAI limita el despliegue al ecosistema Apple; no es portable directamente a otras pilas de inferencia.
- No se documentan cifras de VRAM, latencia ni throughput, lo que dificulta la planificación de producción.
- Licencia MIT permite uso comercial, pero el repositorio no está afiliado ni respaldado por Apple ni por OpenAI; las marcas pertenecen a sus titulares.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria documentada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-v3-turbo-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Paper de Whisper: https://arxiv.org/abs/2212.04356
