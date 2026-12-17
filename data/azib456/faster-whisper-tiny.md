# Azib456/faster-whisper-tiny

## Resumen

`Azib456/faster-whisper-tiny` es la conversion del modelo de reconocimiento automatico del habla (ASR) `openai/whisper-tiny` al formato de CTranslate2, publicada por el usuario Azib456. No se trata de un modelo entrenado desde cero, sino de un artefacto derivado: los pesos originales de OpenAI se convierten a FP16 mediante `ct2-transformers-converter` para su uso con la libreria CTranslate2 y, por extension, con `faster-whisper`.

Su relevancia practica es la eficiencia: CTranslate2 aplica optimizaciones de inferencia (fusion de operadores, cuantizacion configurable en tiempo de carga) que reducen el uso de memoria y la latencia frente a la implementacion original en PyTorch. Al ser la variante "tiny" de Whisper, esta pensado para transcripcion rapida en entornos con recursos limitados: CPU, GPUs de gama baja, dispositivos embebidos o pipelines de alto volumen donde la precision absoluta es secundaria frente al coste por hora de audio.

El modelo soporta cerca de 100 idiomas segun los metadatos de la model card, se distribuye con licencia MIT y el repositorio ocupa aproximadamente 0,1 GB. Es un componente de infraestructura mas que un modelo de investigacion: util para transcripcion, subtitulado y preprocesado de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper tiny), convertido a CTranslate2 |
| Parametros totales | 39 M (valor de referencia de Whisper tiny; no indicado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper; no indicado en la model card) |
| Tipos de cuantizacion | float16 en los pesos; configurable en carga via `compute_type` de CTranslate2 (int8, int8_float16, float32, etc.) |
| Idiomas soportados | ~99 idiomas (en, zh, de, es, ru, ko, fr, ja, pt, tr, pl, ca, nl, ar, sv, it, id, hi, fi, vi, he, uk, el, ms, cs, ro, da, hu, ta, no, th, ur, hr, bg, lt, la, mi, ml, cy, sk, te, fa, lv, bn, sr, az, sl, kn, et, mk, br, eu, is, hy, ne, mn, bs, kk, sq, sw, gl, mr, pa, si, km, sn, yo, so, af, oc, ka, be, tg, sd, gu, am, yi, lo, uz, fo, ht, ps, tk, nn, mt, sa, lb, my, bo, tl, mg, as, tt, haw, ln, ha, ba, jw, su) |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (binarios del runtime); el tokenizer se copia como `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Whisper tiny: un transformer encoder-decoder con atencion completa, disenado para tareas de ASR y traduccion de voz. El encoder procesa espectrogramas Mel de 30 segundos y el decoder genera tokens de texto autoregresivamente, con tokens especiales de idioma y de tarea (transcribir o traducir). El modelo original fue entrenado por OpenAI sobre una mezcla de audio supervisado y no supervisado a gran escala con datos multilingues, aunque la model card de esta conversion no detalla el corpus, el numero de tokens de audio ni si hubo etapas de ajuste fino con RLHF o DPO.

La innovacion de este repositorio no esta en el entrenamiento sino en la conversion: el comando `ct2-transformers-converter --model openai/whisper-tiny --output_dir faster-whisper-tiny --copy_files tokenizer.json --quantization float16` produce pesos en FP16 optimizados para el runtime de CTranslate2. La cuantizacion efectiva puede cambiarse al cargar el modelo mediante la opcion `compute_type`, lo que permite elegir entre precision y velocidad sin reconvertir el modelo. No se documentan tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reconocimiento automatico del habla (ASR) en audio de hasta 30 segundos por ventana, con segmentacion automatica de audios mas largos.
- Deteccion automatica de idioma y transcripcion multilingue en cerca de 99 idiomas.
- Traduccion de voz a texto en ingles (tarea `translate` heredada de Whisper).
- Generacion de marcas de tiempo por segmento (`segment.start`, `segment.end`).
- Integracion con la libreria `faster-whisper` mediante la clase `WhisperModel`.
- Ejecucion en CPU y GPU con CTranslate2, incluyendo cuantizacion int8 para CPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni vision: es exclusivamente un modelo de audio a texto.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Transcripcion de reuniones y llamadas: el modelo procesa audio en ventanas de 30 s y devuelve segmentos con marcas de tiempo, adecuado para generar actas automaticas en tiempo casi real sobre CPU.
- Subtitulado de video a gran escala: el bajo coste por hora de audio y la salida con timestamps permiten generar subtitulos SRT/VTT en lotes sobre infraestructura modesta.
- Preprocesado de datasets de audio para entrenamiento: transcripcion masiva de corpus de voz para construir datasets etiquetados antes de entrenar modelos mayores.
- Asistentes de voz en dispositivos embebidos: los 39 M de parametros y la cuantizacion int8 permiten ejecutar ASR local en Raspberry Pi o moviles sin conexion.
- Enrutado de idioma en pipelines multilingues: la deteccion automatica de idioma sirve para clasificar audios antes de enviarlos a un modelo mayor o a un traductor.
- Prototipado rapido de aplicaciones de voz: la API de `faster-whisper` permite integrar transcripcion en pocas lineas de codigo para validar productos antes de invertir en modelos mayores.
- Indexacion de archivos de audio y busqueda por contenido: transcripcion de archivos historicos para hacerlos buscables en un indice de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de WER, comparativas ni evaluaciones por idioma. Como referencia externa al repositorio, Whisper tiny es la variante menos precisa de la familia Whisper, con una tasa de error notablemente superior a las variantes small, medium y large, especialmente en idiomas de bajos recursos y audio con ruido.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP16; alrededor de 0,1-0,3 GB en int8. El repositorio ocupa 0,1 GB en disco.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien funciona en GPUs de datacenter (A100, H100) aunque el modelo no las aprovecha.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `faster-whisper` (recomendado), CTranslate2 directamente, y servidores compatibles con CTranslate2. No se distribuye en GGUF ni en formato para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada. En la practica, Whisper tiny en CTranslate2 con int8 en CPU suele procesar audio mas rapido que tiempo real en CPUs modernas, pero no hay cifras oficiales en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Azib456/faster-whisper-tiny | 39 M | 30 s por ventana | ~99 | MIT | CTranslate2 |
| openai/whisper-tiny | 39 M | 30 s por ventana | ~99 | MIT | PyTorch (safetensors) |
| openai/whisper-small | 244 M | 30 s por ventana | ~99 | MIT | PyTorch |
| openai/whisper-large-v3 | 1550 M | 30 s por ventana | ~99 | MIT | PyTorch |

La diferencia frente a `openai/whisper-tiny` es exclusivamente el runtime: mismos pesos, distinto formato y optimizaciones de inferencia. Frente a `whisper-small` o `whisper-large-v3`, esta variante sacrifica precision por velocidad y huella de memoria; para produccion con requisitos de exactitud altos conviene evaluar variantes mayores o modelos ASR especializados.

## Limitaciones y advertencias

- Precision limitada: al ser la variante tiny, la tasa de error es alta en comparacion con modelos mayores, especialmente con acentos, ruido de fondo, audio telefonico y idiomas de bajos recursos.
- Riesgo de alucinacion: Whisper puede generar texto inventado en segmentos de silencio o musica, un comportamiento conocido de la familia que se acentua en modelos pequenos.
- Ventana de 30 s: los audios largos requieren segmentacion, lo que puede introducir cortes en palabras y perdida de contexto entre segmentos.
- Idiomas de bajos recursos: aunque se listan ~99 idiomas, el rendimiento en muchos de ellos es muy inferior al de ingles o espanol.
- Licencia MIT: permisiva para uso comercial, pero el usuario debe verificar el cumplimiento de la licencia del modelo original de OpenAI (tambien MIT).
- Repositorio de terceros: publicado por el usuario Azib456 con 0 descargas y 0 likes; no es un artefacto oficial de OpenAI ni de Systran. Conviene validar la integridad de los pesos antes de usarlo en produccion y, si es posible, reconvertir desde `openai/whisper-tiny`.
- Sin garantias de mantenimiento: el repositorio se creo y actualizo en la misma fecha, sin historial de versiones ni soporte documentado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Azib456/faster-whisper-tiny
- Modelo original: https://huggingface.co/openai/whisper-tiny
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- faster-whisper: https://github.com/systran/faster-whisper
- Documentacion de cuantizacion de CTranslate2: https://opennmt.net/CTranslate2/quantization.html
