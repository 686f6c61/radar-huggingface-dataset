# kevinhermawan/whisper-large-fp16-CoreAI

## Resumen

Whisper large for Core AI (float16) es una conversion del modelo de reconocimiento automatico del habla Whisper large de OpenAI al formato Core AI de Apple, orientada a inferencia en dispositivo (on-device). El trabajo lo publica Kevin Hermawan y no guarda afiliacion con Apple ni con OpenAI. El modelo resuelve transcripcion de audio a texto multilingue y traduccion al ingles, manteniendo la calidad del original pero empaquetado en artefactos que un runtime Core AI puede cargar directamente en hardware Apple.

La relevancia de esta ficha es practica: no se trata de un modelo nuevo, sino de una reempaquetado que separa el pipeline en tres grafos (`features.aimodel`, `encoder.aimodel`, `decoder.aimodel`) y anade metadatos de decodificacion (`tokens.json`, `manifest.json`). Esto permite ejecutar Whisper large sin depender de PyTorch ni de Transformers en el dispositivo final, algo interesante para aplicaciones macOS/iOS que necesitan transcripcion local con privacidad.

El modelo base es el Whisper large original (arquitectura transformer encoder-decoder, ~1550 millones de parametros), con licencia MIT heredada de OpenAI. La conversion usa float16 en encoder y decoder, y float32 en el extractor de caracteristicas. El repo ocupa 3,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large) |
| Parametros totales | ~1550 millones (segun el modelo base openai/whisper-large; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 s a 16 kHz mono (ventana de entrada fija del modelo) |
| Tipos de cuantizacion | float16 en encoder y decoder; float32 en el modelo de caracteristicas |
| Idiomas soportados | 99 idiomas listados en la model card (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | MIT (Copyright (c) 2022 OpenAI) |
| Formato de pesos | Core AI (`.aimodel`) + `tokens.json` + `manifest.json`; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper large: un transformer encoder-decoder con atencion completa, entrenado por OpenAI sobre 680 000 horas de audio debilmente supervisado y descrito en el paper "Robust Speech Recognition via Large-Scale Weak Supervision" (arXiv:2212.04356). El encoder procesa espectrogramas log-mel de 80 canales sobre ventanas de 30 s; el decoder genera tokens de texto de forma autorregresiva con atencion cruzada sobre la salida del encoder.

La conversion a Core AI no reentrena ni ajusta el modelo: solo cambia el empaquetado y la precision. El autor separa el pipeline en tres artefactos: `features.aimodel` calcula caracteristicas log-mel en float32 a partir de 30 s de audio mono a 16 kHz; `encoder.aimodel` produce las claves y valores de atencion cruzada por capa del decoder; y `decoder.aimodel` devuelve logits y las puntuaciones de atencion de las cabezas de alineacion. El autor afirma que, sobre la grabacion de prueba `jfk.flac` de OpenAI, los tokens generados en modo greedy coinciden con los de `generate` de Transformers, lo que sugiere que la conversion preserva el comportamiento del original en ese caso. No se documentan datos de entrenamiento adicionales, RLHF ni DPO, porque no los hay: es una conversion, no un fine-tuning.

## Capacidades

- Reconocimiento automatico del habla (ASR) multilingue en 99 idiomas, con salida de texto y marcas de tiempo a nivel de palabra o segmento mediante las cabezas de alineacion.
- Traduccion de voz a texto en ingles desde cualquiera de los idiomas soportados (capacidad heredada de Whisper).
- Deteccion de idioma automatica a partir del audio de entrada.
- Procesamiento de ventanas de 30 s; para audio mas largo hay que segmentar y encadenar ventanas con solapamiento.
- Inferencia en dispositivo sin dependencia de PyTorch ni de Transformers en tiempo de ejecucion (siempre que el runtime Core AI este disponible).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de ASR/traduccion.
- No soporta vision ni audio en streaming nativo; el pipeline esta pensado para bloques de 30 s.

## Casos de uso

- Transcripcion local de reuniones en macOS/iOS: el pipeline de tres grafos permite procesar grabaciones de 30 s en bloques y producir transcripciones sin enviar audio a la nube, lo que simplifica el cumplimiento de privacidad.
- Subtitulado de video en dispositivos Apple: las cabezas de alineacion del decoder permiten obtener marcas de tiempo por palabra, utiles para generar subtitulos sincronizados sin servicio externo.
- Dictado por voz en aplicaciones de escritorio: al ejecutarse on-device con pesos float16, se evita la latencia de red y se mantiene la funcionalidad sin conexion.
- Traduccion de audio a ingles en entornos offline: util para periodistas o investigadores que trabajan con material en otros idiomas y no pueden subir audio a servicios cloud.
- Indexacion y busqueda de archivos de audio: transcribir lotes de grabaciones para construir indices de texto buscables, aprovechando el soporte de 99 idiomas para corpus multilingues.
- Accesibilidad: generacion de transcripciones en vivo o diferidas para personas con discapacidad auditiva en aplicaciones nativas de Apple, con la ventaja de que el audio no sale del dispositivo.
- Preprocesado de datasets de voz: transcripcion por lotes en maquinas Apple para etiquetar corpus antes de entrenar otros modelos, sin coste de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una comprobacion cualitativa: sobre `jfk.flac`, los tokens greedy de la conversion coinciden con los de `generate` de Transformers. No hay cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM/RAM estimada: el repo ocupa 3,1 GB; en inferencia hay que sumar activaciones y buffers del runtime Core AI. Como referencia, Whisper large en float16 ronda los 3 GB de pesos, por lo que se necesita al menos ~4-6 GB de memoria unificada disponible para el pipeline completo.
- GPU recomendadas: hardware Apple con Core AI (chips de la familia M y equivalentes). No se documenta soporte para A100, H100 ni RTX 4090, ya que el formato `.aimodel` es especifico de Core AI.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; no aplica a GPUs NVIDIA/AMD en este formato.
- Opciones de despliegue: runtime Core AI de Apple. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama ni TGI, y el formato no es compatible con ellos sin conversion adicional.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| kevinhermawan/whisper-large-fp16-CoreAI | ~1550 M | 30 s de audio | 99 | MIT | Core AI (`.aimodel`) |
| openai/whisper-large | ~1550 M | 30 s de audio | 99 | MIT | PyTorch/safetensors |
| openai/whisper-large-v3 | ~1550 M | 30 s de audio | 99 | MIT | PyTorch/safetensors |
| openai/whisper-medium | ~769 M | 30 s de audio | 99 | MIT | PyTorch/safetensors |

La diferencia principal frente a los originales de OpenAI es el empaquetado para Core AI y la separacion en tres grafos; en calidad y cobertura linguistica deberia comportarse como whisper-large, aunque no hay benchmarks publicados que lo confirmen. Frente a whisper-medium, ofrece mas parametros y presumiblemente mejor WER, a costa de mayor memoria. Frente a whisper-large-v3, la version convertida se basa en whisper-large (no v3), por lo que puede quedar por detras en algunos idiomas y en robustez ante ruido.

## Limitaciones y advertencias

- Es una conversion, no un modelo nuevo: hereda todos los sesgos y errores de Whisper large, incluidos los conocidos problemas de alucinacion en silencios, musica o audio de baja calidad.
- La ventana de entrada es fija de 30 s; audio mas largo requiere segmentacion manual y puede introducir errores en las fronteras.
- No hay benchmarks publicados; la unica validacion es la coincidencia de tokens en `jfk.flac`, un caso unico y en ingles.
- El formato `.aimodel` solo es utilizable con el runtime Core AI de Apple; no es portable a otros stacks sin reconversion.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni reportes de la comunidad.
- La licencia MIT permite uso comercial, pero el autor declara no estar afiliado a Apple ni a OpenAI; conviene revisar los terminos de Core AI y de las marcas citadas.
- No soporta streaming nativo, tool calling ni razonamiento; no debe presentarse como un modelo de proposito general.
- El rendimiento en idiomas distintos del ingles puede degradarse, como en el Whisper original; no se aportan cifras por idioma.

## Enlaces

- Hugging Face: https://huggingface.co/kevinhermawan/whisper-large-fp16-CoreAI
- Modelo base: https://huggingface.co/openai/whisper-large
- Paper: https://arxiv.org/abs/2212.04356
- Repo de OpenAI Whisper: no disponible en la informacion proporcionada
- Blog o demo del autor: no disponible en la informacion proporcionada
