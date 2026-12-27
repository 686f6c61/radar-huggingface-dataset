# AmberJar/Kurisu-Fish-Speech-S2-Pro

## Resumen

Kurisu-Fish-Speech-S2-Pro es un ajuste fino (fine-tune) de investigacion para sintesis de voz en japones, construido sobre el modelo base `fishaudio/s2-pro` de Fish Audio. Lo publica el usuario de Hugging Face AmberJar con el objetivo de producir voz sintetica en japones a partir de texto, sin necesidad de una grabacion de referencia en tiempo de inferencia. El repositorio contiene unicamente el diccionario de estado (state dict) del generador en PyTorch BF16, de 4.561.852.416 parametros y 9,1 GB, junto con ficheros de verificación (SHA-256) y metadatos de validacion.

El modelo es relevante para desarrolladores e investigadores que trabajan en TTS japones de codigo abierto y quieren evaluar un punto de partida ya especializado, con pesos completos y verificables, aunque con un regimen de licencia restrictivo (Fish Audio Research License, solo investigacion y uso no comercial). No es un paquete autocontenido de pipeline de Transformers: requiere descargar por separado el tokenizador, la configuracion y el codec congelado desde `fishaudio/s2-pro`, y ejecutar el codigo de inferencia publicado en un repositorio externo de GitHub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador TTS de Fish Audio S2-Pro (red neuronal de sintesis de audio); detalles internos de capas no disponibles en la informacion proporcionada |
| Parametros totales | 4.561.852.416 (358 tensores) |
| Parametros activos | No es MoE / no disponible |
| Longitud de contexto | No disponible (modelo de texto-a-audio; no se especifica ventana de contexto) |
| Tipos de cuantizacion | Pesos publicados en BF16 (`q08.pt`); no se documentan otras cuantizaciones |
| Idiomas soportados | Japones (ja) |
| Licencia | Fish Audio Research License (`fish-audio-research-license`, etiquetada como `other`) |
| Formato de pesos | State dict de PyTorch BF16 (`q08.pt`), carga con `torch.load(..., weights_only=True, mmap=True, map_location="cpu")` y carga estricta; salida de audio mono 24 kHz PCM16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del generador de `fishaudio/s2-pro`. Solo se optimizo el generador; el codec, el tokenizador y la configuracion se toman congelados del modelo base. El entrenamiento consta de dos fases: primero, cinco pasadas completas sobre 12.832 ejemplos (2.005 actualizaciones); despues, dos pasadas sobre 7.802 ejemplos de la ruta objetivo en japones (976 actualizaciones adicionales). En la segunda fase se recodificaron tramos silenciosos seleccionados y se ponderó la terminacion de enunciados. Los ficheros de audio y transcripciones originales no se incluyen en el repositorio. El fichero `q08.json` registra las perdidas de validacion en el paso de especializacion 976, correspondiente a dos pasadas completas.

No se especifica en la informacion disponible si hubo RLHF, DPO u otras tecnicas de alineacion, ni detalles internos de atencion o decodificacion. El perfil de inferencia por defecto (`v13-pause-02-safe`) aplica ajustes especificos para pausas y nombres propios; segun el autor, en 388 pruebas internas de seleccion no se produjeron fallos ni pausas superiores a dos segundos, el error de kana ajustado fue del 3,04 % y el primer bloque generado tuvo una mediana de 286 ms (incluyendo procesado de texto y silencio). Estas cifras proceden de una seleccion sobre las mismas indicaciones y no constituyen un benchmark independiente.

## Capacidades

- Sintesis de voz en japones a partir de texto (text-to-speech), con salida mono 24 kHz PCM16.
- No requiere clip de referencia en la inferencia.
- Gestion por defecto de lecturas de nombres propios y de pausas excesivamente largas (perfil `v13-pause-02-safe`).
- Modos alternativos `raw` y `read` para ablaciones.
- Generacion de audio sintetico con primer bloque de salida de mediana inferior a 300 ms en las pruebas internas declaradas.
- No se documentan capacidades de vision, audio de entrada, tool calling, agentes, razonamiento multimodal ni otros idiomas distintos del japones.

## Casos de uso

- Generacion de locuciones en japones para prototipos de videojuegos o aplicaciones: el modelo produce audio 24 kHz reproducible directamente y no necesita grabacion de referencia, lo que simplifica la integracion en pipelines de generacion de contenido.
- Investigacion en TTS japones: al publicarse el state dict completo con verificacion SHA-256 y el codigo de entrenamiento e inferencia, sirve como punto de partida reproducible para estudiar tecnicas de ajuste de pausas, nombres propios y terminacion de enunciados.
- Sintesis de voz para narracion de contenidos educativos o audiolibros experimentales en japones, siempre que se indique que el audio es sintetico y se respeten los derechos de voz.
- Evaluacion comparativa de perfiles de decodificacion: los modos `safe`, `raw` y `read` permiten medir el efecto de ajustes de pausas y lectura sobre muestras controladas.
- Generacion de dialogos sinteticos para crear datasets de audio etiquetado en japones, usado en tareas de ASR o clasificacion de audio.
- Pruebas de integracion de TTS en flujos de investigacion con inferencia local sobre GPU, aprovechando el primer bloque rapido (mediana de 286 ms) para streaming experimental.
- Prototipos de accesibilidad: lectura de texto japones en pantallas o interfaces para experimentacion academica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos de rendimiento son internos del autor:

| Metrica | Valor | Contexto |
|---|---|---|
| Error de kana ajustado | 3,04 % | 388 pruebas internas de seleccion |
| Pausas > 2 s / fallos | 0 / 0 | 388 pruebas internas de seleccion |
| Mediana de primer bloque generado | 286 ms | Incluye procesado de texto y silencio; no es garantia de latencia extremo a extremo |
| Perdidas de validacion | registradas en `q08.json` | Paso de especializacion 976 |

## Requisitos de hardware

- VRAM estimada para inferencia: el state dict publicado ocupa 9,1 GB en BF16, por lo que se requiere al menos esa cantidad mas la memoria del codec congelado, el tokenizador y los buffers de activacion; la cifra exacta no esta disponible.
- GPU recomendadas: no disponibles especificamente. Por tamano (4.561 M de parametros en BF16) encaja en GPUs con >= 16-24 GB, como A100, H100 o similares de clase datacenter, pero el autor no publica recomendaciones.
- En GPU de consumo: probablemente factible en tarjetas de 24 GB (por ejemplo RTX 4090) en BF16 si la memoria adicional del codec es moderada; no confirmado por la informacion disponible.
- Opciones de despliegue: el autor proporciona codigo de inferencia propio en GitHub (`synthesize.py`) con carga via `torch.load`; no se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de primer bloque de 286 ms segun datos internos; no se proporcionan cifras de RTF ni throughput en produccion.

## Comparativa con modelos similares

No se dispone de comparaciones publicadas con otros modelos TTS japoneses dentro de la informacion proporcionada. Como referencia de contexto, se puede situar frente al modelo base del que deriva:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| AmberJar/Kurisu-Fish-Speech-S2-Pro | 4.561.852.416 (generador, BF16) | no disponible | Fish Audio Research License | Hugging Face (repo de 9,1 GB) |
| fishaudio/s2-pro (base) | no disponible | no disponible | no disponible en la informacion | Hugging Face |
| Otros TTS japoneses | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia restrictiva: Fish Audio Research License, solo investigacion y uso no comercial; para licencias comerciales hay que contactar con Fish Audio.
- Riesgo de lectura incorrecta de nombres propios, terminos especializados y puntuacion inusual, reconocido por el autor.
- Las metricas de rendimiento (3,04 % de error de kana, 286 ms de mediana) provienen de seleccion sobre las mismas indicaciones y no son un benchmark independiente ni garantia de latencia.
- Solo soporta japones; no se documentan otros idiomas.
- El repositorio no incluye pipeline de Transformers: requiere codec, tokenizador y configuracion descargados aparte, ademas de codigo de inferencia externo.
- Uso etico obligado: hay que declarar que el audio es sintetico y no suplantar a personas reales ni sugerir que un intérprete original grabo la linea generada; debe respetarse la titularidad de voz, interpretacion y grabacion.
- No se incluyen datos de entrenamiento (audio ni transcripciones), lo que limita la auditoria del dataset y el analisis de sesgos.
- Sesgos especificos no documentados.
- No disponible informacion sobre comportamiento en prompts largos ni sobre degradacion de calidad fuera del dominio de entrenamiento.

## Enlaces

- [Hugging Face: AmberJar/Kurisu-Fish-Speech-S2-Pro](https://huggingface.co/AmberJar/Kurisu-Fish-Speech-S2-Pro)
- [Modelo base: fishaudio/s2-pro](https://huggingface.co/fishaudio/s2-pro)
- [Repositorio de codigo y entrenamiento (GitHub)](https://github.com/PengchengFang-cs/Kurisu-Fish-Speech)
- [Protocolo de evaluacion](https://github.com/PengchengFang-cs/Kurisu-Fish-Speech/blob/main/EVALUATION.md)
- [Fichero de licencia del modelo](https://huggingface.co/AmberJar/Kurisu-Fish-Speech-S2-Pro/blob/main/LICENSE.md)
- [Notice de responsabilidad](https://huggingface.co/AmberJar/Kurisu-Fish-Speech-S2-Pro/blob/main/Notice)
