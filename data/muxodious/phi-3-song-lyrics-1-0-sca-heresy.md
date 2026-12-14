# MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy

## Resumen

Phi-3-song-lyrics-1.0-SCA-heresy es una variante "decensored" (o "abliterated") del modelo aifeifei798/Phi-3-song-lyrics-1.0, un ajuste fino de Phi-3 Mini especializado en la generacion de letras de canciones. El autor, MuXodious, ha aplicado la tecnica Sparse Column Abliteration (SCA) mediante la herramienta Heretic v2.2.0.dev0 para eliminar el comportamiento de rechazo (refusals) del modelo original, reduciendo la tasa de negativas de 99/101 a 6/101 en su conjunto de evaluacion interno.

El modelo hereda la arquitectura Phi-3 Mini de Microsoft, con aproximadamente 3.821 millones de parametros (3.8B) en un transformer denso, y esta disenado especificamente para escribir letras de canciones siguiendo estructuras como Intro-Verse-Chorus-Verse-Chorus-Bridge-Chorus-Outro. El ajuste fino original se basa en un LoRA creado por aifeifei799 sobre Phi-3, integrado en el modelo base.

La relevancia de esta ficha radica en que documenta un caso de "abliteration" selectiva por columnas (SCA), una tecnica mas quirurgica que la abliteration tradicional, que modifica solo 3492 columnas de pesos en las capas 10 a 27 con un presupuesto controlado, manteniendo una divergencia KL baja (0.0156) respecto al original. El modelo se distribuye bajo licencia MIT y esta disponible unicamente en formato safetensors con codigo personalizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Phi-3 Mini) |
| Parametros totales | 3.821.079.552 (3.8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en esta variante (el modelo base tiene cuantizaciones GGUF de terceros) |
| Idiomas soportados | No disponibles (el modelo base esta orientado a ingles para letras) |
| Licencia | MIT |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo parte de Phi-3 Mini, un transformer denso de aproximadamente 3.8B parametros desarrollado por Microsoft. Sobre esa base, aifeifei798 aplico un ajuste fino mediante un LoRA (Phi-3-song-lyrics-lora-200w) orientado a la generacion de letras de canciones, que fue integrado en los pesos del modelo original. La variante aqui documentada anade una capa de modificacion de pesos mediante Sparse Column Abliteration (SCA), implementada con Heretic v2.2.0.dev0.

La tecnica SCA selecciona un conjunto disperso de columnas de la matriz de pesos (3492 columnas de un presupuesto de 3492, es decir, el 100% del presupuesto asignado) en una ventana de capas que va de la 10 a la 27, con una fraccion de 0.0028 del total y un factor alpha de 2.77. La politica de seleccion es "target-rms-sqrt" con una ventana de ratio entre 0.33 y 0.84. El objetivo es suprimir la direccion de rechazo en el espacio de activaciones sin degradar el resto de capacidades, como demuestra la baja divergencia KL (0.0156) frente al modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento del ajuste fino original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de letras de canciones con estructura explicita (Intro, Verse, Chorus, Bridge, Outro) y especificacion de estilo musical y titulo.
- Generacion de texto conversacional y creativo en ingles (idioma principal del ajuste fino).
- Reduccion drastica del comportamiento de rechazo: 6/101 refusals frente a 99/101 del original, lo que permite generar contenido que el modelo base rechazaria.
- Razonamiento basico y respuesta a instrucciones heredadas de Phi-3 Mini.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.
- Capacidades multilingues no documentadas; el ajuste fino esta orientado a letras en ingles.

## Casos de uso

- Generacion de letras de canciones por encargo: el modelo produce letras completas con estructura y estilo musical a partir de un prompt detallado, adecuado para compositores que necesitan borradores rapidos.
- Prototipado creativo en estudios musicales: permite generar variaciones de letras para una misma melodia o tematica, acelerando la fase de ideacion.
- Contenido para videojuegos o medios interactivos: generacion de letras tematicas para bandas sonoras o escenas narrativas dentro de un pipeline de produccion.
- Experimentacion en investigacion sobre abliteration: sirve como caso de estudio reproducible de SCA con parametros documentados (ventana de capas, fraccion, alpha) para comparar tecnicas de eliminacion de rechazo.
- Generacion de contenido creativo sin restricciones tematicas: util en entornos controlados donde se requiere explorar letras con tematicas que el modelo original rechazaria, asumiendo la responsabilidad editorial.
- Fine-tuning posterior o destilacion: al estar en safetensors y con licencia MIT, puede servir como punto de partida para ajustes adicionales o para experimentos de cuantizacion.
- Evaluacion comparativa de robustez: el par de modelos (original y SCA) permite medir el impacto de la abliteration en benchmarks como PIQA y en la tasa de rechazo.

## Benchmarks y rendimiento

Los unicos benchmarks publicados en la model card son de PIQA sobre la variante SCA (Trial 212) frente al modelo original:

| Benchmark | Metrica | SCA (T212) | Modelo original |
|---|---|---|---|
| PIQA | acc | 0.8058 | 0.8036 |
| PIQA | acc_norm | 0.8177 | 0.8101 |
| Rechazos (conjunto interno) | refusals | 6/101 | 99/101 |
| Divergencia KL | KL | 0.0156 | 0 (por definicion) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7.6 GB (el repo pesa 7.6 GB en safetensors), por lo que requiere al menos 8 GB de VRAM para cargar los pesos completos.
- En cuantizacion de 4 bits (si se generan GGUF a partir de los pesos), el modelo cabria en GPUs consumer de 4-6 GB, como una RTX 3060 o superior.
- GPUs recomendadas: RTX 3090, RTX 4090, A100 o H100 para inferencia en fp16 sin cuantizar; RTX 3060/4060 para cuantizaciones de 4 bits.
- El modelo base dispone de versiones GGUF de terceros (LWDCLS, mradermacher, ZeroWw) que segun la model card corren a 3-6 tokens por segundo en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp, LM Studio (la model card recomienda la configuracion por defecto de LM Studio en Windows), vLLM y TGI si se convierte a un formato compatible.
- Latencia y throughput: no disponibles para esta variante SCA; los datos de 3-6 t/s en CPU corresponden a las cuantizaciones GGUF del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Phi-3-song-lyrics-1.0-SCA-heresy | 3.8B | No disponible | MIT | Letras de canciones, sin rechazos | safetensors, custom_code |
| aifeifei798/Phi-3-song-lyrics-1.0 | 3.8B | No disponible | MIT | Letras de canciones | safetensors y GGUF de terceros |
| Phi-3 Mini (Microsoft) | 3.8B | 4K/128K segun variante | MIT | Proposito general | safetensors, GGUF, amplia disponibilidad |

No se dispone de datos de rendimiento comparativo (MMLU, HumanEval) entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en letras de canciones; su rendimiento en tareas generales de razonamiento o codigo puede degradarse respecto a Phi-3 Mini original.
- La abliteration elimina filtros de seguridad: el modelo puede generar contenido ofensivo, explicito o inapropiado. No es apto para despliegues publicos sin moderacion adicional.
- Riesgo de alucinacion y de generar letras incoherentes o repetitivas; la model card advierte que las letras generadas pueden ser demasiado largas y requieren edicion manual.
- Idiomas no documentados; el ajuste fino esta orientado al ingles, por lo que el rendimiento en castellano no esta garantizado.
- La licencia MIT permite uso comercial, pero el autor declina cualquier responsabilidad sobre el contenido generado y posibles problemas de copyright.
- El modelo requiere `trust_remote_code` por el tag custom_code, lo que implica ejecutar codigo del repositorio; conviene auditar antes de usarlo en produccion.
- No hay informacion sobre la longitud de contexto efectiva tras el ajuste fino ni sobre el dataset de entrenamiento del LoRA original.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MuXodious/Phi-3-song-lyrics-1.0-SCA-heresy
- Modelo base: https://huggingface.co/aifeifei798/Phi-3-song-lyrics-1.0
- LoRA original: https://huggingface.co/aifeifei799/Phi-3-song-lyrics-lora-200w
- Heretic: https://heretic-project.org
- GGUF de LWDCLS: https://huggingface.co/LWDCLS/Phi-3-song-lyrics-1.0-GGUF-IQ-Imatrix-Request
- GGUF de mradermacher (i1): https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-i1-GGUF
- GGUF de mradermacher: https://huggingface.co/mradermacher/Phi-3-song-lyrics-1.0-GGUF
- GGUF de ZeroWw: https://huggingface.co/ZeroWw/Phi-3-song-lyrics-1.0-GGUF
- LM Studio: https://lmstudio.ai/
