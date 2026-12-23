# DarylYoungYang/faster-whisper-tiny

## Resumen

DarylYoungYang/faster-whisper-tiny es la conversion a formato CTranslate2 del modelo openai/whisper-tiny, el checkpoint mas pequeno de la familia Whisper de OpenAI para reconocimiento automatico del habla (ASR). El repositorio no introduce un modelo nuevo: empaqueta los pesos originales en FP16 para su uso con CTranslate2 o con la libreria faster-whisper, que acelera la inferencia frente a la implementacion de referencia en PyTorch.

El modelo resuelve transcripcion de audio a texto multilingue con un coste computacional muy bajo (repo de 0,1 GB), lo que lo hace adecuado para entornos con recursos limitados, CPU o GPUs de gama de entrada. Declara soporte para mas de 90 idiomas, incluido el espanol, y se distribuye bajo licencia MIT.

Su relevancia practica radica en que permite desplegar ASR local sin dependencias de servicios en la nube, con la ventaja de velocidad de CTranslate2 y la compatibilidad directa con el ecosistema faster-whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny) |
| Parametros totales | 39 millones (modelo original whisper-tiny; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 segundos por segmento (caracteristica de Whisper; no se detalla en la model card) |
| Tipos de cuantizacion | Pesos guardados en FP16; CTranslate2 permite cambiar el tipo en carga con `compute_type` (int8, int8_float16, float16, float32) |
| Idiomas soportados | Mas de 90 idiomas, entre ellos en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (binarios del modelo); tokenizer.json incluido |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper tiny de OpenAI, una arquitectura transformer encoder-decoder disenada para tareas de speech-to-text, traduccion de voz y deteccion de idioma. El audio se procesa como espectrograma log-Mel y se pasa por el encoder; el decoder genera los tokens de texto de forma autorregresiva. Es el checkpoint mas pequeno de la familia Whisper, con 39 millones de parametros.

Esta ficha corresponde a una conversion, no a un entrenamiento nuevo: los pesos se obtuvieron con `ct2-transformers-converter --model openai/whisper-tiny --output_dir faster-whisper-tiny --copy_files tokenizer.json --quantization float16`. No se documentan en la informacion disponible detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de alineacion (RLHF/DPO) del modelo original.

La innovacion practica reside en el formato CTranslate2, que optimiza la inferencia (uso de kernels eficientes y cuantizacion configurable en carga) y permite ejecutar el modelo con faster-whisper.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en mas de 90 idiomas, con soporte de espanol.
- Deteccion automatica de idioma en el audio de entrada.
- Traduccion de voz a texto en ingles (capacidad heredada de Whisper; no verificada en esta conversion).
- Generacion de marcas temporales por segmento (`segment.start`, `segment.end`) en la API de faster-whisper.
- Inferencia sobre ficheros de audio (por ejemplo, `audio.mp3`) mediante la clase `WhisperModel`.
- Ejecucion en CPU y GPU gracias a CTranslate2.
- No dispone de tool calling, modo de razonamiento, vision ni capacidades de agente: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en local: con la API de faster-whisper se procesan ficheros de audio en CPU o GPU de gama baja, evitando enviar contenido sensible a servicios en la nube.
- Subtitulado automatico de videos: los segmentos con marcas de inicio y fin permiten generar ficheros de subtitulos (SRT/VTT) en espanol u otros idiomas.
- Asistentes de voz en aplicaciones de escritorio o moviles: al ocupar 0,1 GB en disco y permitir cuantizacion int8, es viable integrarlo en herramientas ligeras de dictado.
- Analisis de llamadas de atencion al cliente: transcripcion por lotes de grabaciones para posterior indexacion o busqueda, con coste de inferencia minimo.
- Prototipado e investigacion en ASR: sirve como linea base rapida para comparar pipelines de reconocimiento de voz o para validar integraciones con CTranslate2 antes de escalar a checkpoints mayores.
- Pipelines de accesibilidad: generacion de transcripciones en tiempo casi real para contenido audiovisual en entornos sin conectividad.
- Filtrado y moderacion de audio: transcripcion previa de contenido hablado para alimentar sistemas de clasificacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 (modelo de 39 millones de parametros); aun menor con `compute_type="int8"`.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Funciona en GPUs consumer como RTX 3060, RTX 4090 o integradas con soporte CUDA.
- Cabe en GPU consumer y tambien en CPU: es el checkpoint mas ligero de Whisper, pensado para entornos con recursos muy limitados.
- Opciones de despliegue: faster-whisper (libreria principal), CTranslate2 directamente, y proyectos basados en CTranslate2. No se documenta soporte nativo en vLLM, Ollama o TGI.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DarylYoungYang/faster-whisper-tiny | 39 M (whisper-tiny) | 30 s por segmento | MIT | CTranslate2 | Conversion FP16 de whisper-tiny |
| openai/whisper-tiny | 39 M | 30 s por segmento | MIT | PyTorch/safetensors | Modelo original de OpenAI |
| faster-whisper-small (conversion equivalente) | 244 M | 30 s por segmento | MIT | CTranslate2 | Mayor precision, mayor coste; no disponible como enlace en la informacion |
| whisper-base | 74 M | 30 s por segmento | MIT | PyTorch/safetensors | Intermedio entre tiny y small; no disponible como enlace en la informacion |

La comparativa se limita a la familia Whisper; no se dispone de datos de benchmarks para comparar rendimiento numerico entre variantes.

## Limitaciones y advertencias

- Al ser el checkpoint tiny, la precision de transcripcion es inferior a la de whisper-base, small, medium o large; puede cometer errores en audio con ruido, acentos marcados o vocabulario tecnico.
- Riesgo de alucinacion en segmentos sin voz o con audio degradado (comportamiento conocido de Whisper; no verificado en esta conversion).
- El modelo solo procesa ventanas de audio de 30 segundos; los ficheros largos se dividen en segmentos, lo que puede perder contexto entre ellos.
- Aunque declara mas de 90 idiomas, el rendimiento en idiomas con pocos recursos es previsiblemente bajo; no hay datos de WER por idioma en la informacion disponible.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero se recomienda conservar el aviso de copyright.
- Es una conversion de terceros (DarylYoungYang) con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de OpenAI ni de la comunidad.
- Para produccion con requisitos de precision, se recomienda evaluar checkpoints mayores de la misma familia o validar el WER en el dominio concreto.

## Enlaces

- Hugging Face: https://huggingface.co/DarylYoungYang/faster-whisper-tiny
- Modelo original: https://huggingface.co/openai/whisper-tiny
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
