# gringo1980/gemma4-creative-nano-e4b

## Resumen

Gemma4 Creative Nano E4B es un ajuste fino de tipo "abliterated" y orientado a ingenieria de prompts creativos, publicado por el usuario gringo1980 sobre el modelo base google/gemma-4-E4B-it. Se distribuye como paquete de Ollama (Modelfile mas pesos del modelo base) y esta pensado como asistente de prompt-engineering: convierte una idea breve en un prompt tecnico detallado para modelos externos de imagen o video (ComfyUI, FLUX, Z-Image, etc.), o analiza una imagen de referencia para reconstruir prompts, ediciones e indicaciones negativas.

La ficha corresponde a la edicion "Nano" de una familia de tres variantes (26B, Nano E4B y Micro E2B), todas con el mismo system prompt creativo base. El modelo no genera imagenes ni video: genera y optimiza texto de prompting, con soporte de vision para analizar imagenes de referencia. La etiqueta "abliterated" indica que se ha eliminado o reducido el mecanismo de rechazo del modelo base.

La relevancia practica radica en su huella de memoria: segun las mediciones del autor en una RTX 3090 Ti, consume aproximadamente 3,2 GB de VRAM en generacion de texto con contexto de 8192 tokens y unos 4,8 GB con entrada de vision, lo que lo hace viable en GPUs de 8-12 GB. El autor advierte que la compatibilidad con tarjetas de 8 GB y 12 GB es una estimacion, no una medicion directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base google/gemma-4-E4B-it; el autor menciona arquitectura elastica "Gemma 4 E4B" con QAT Q4_K_M) |
| Parametros totales | No disponible (la nomenclatura E4B sugiere aproximadamente 4B efectivos, dato no confirmado en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 65536 tokens documentados por el autor (~5,7 GB de VRAM); contexto por defecto de Ollama: 4096 |
| Tipos de cuantizacion | Q4_K_M (QAT) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete de Ollama (Modelfile + pesos del modelo base); descarga upstream de ~6,29 GB |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base google/gemma-4-E4B-it en la documentacion proporcionada. El autor indica que el modelo se reconstruye sobre la arquitectura elastica Gemma 4 E4B con cuantizacion QAT Q4_K_M, y que incorpora un proyector CLIP de 478M parametros para el soporte de vision (que anade aproximadamente 1,6 GB de VRAM cuando se usa entrada de imagen).

El ajuste fino de gringo1980 consiste en un system prompt creativo compartido por toda la familia (identico byte a byte entre ediciones, salvo una instruccion final adicional en la edicion Micro) mas parametros de generacion definidos en el Modelfile. No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF o DPO. La etiqueta "abliterated" indica una modificacion para reducir los rechazos del modelo base, aunque el autor no detalla la metodologia empleada.

## Capacidades

- Expansion detallada de prompts creativos para generacion de imagen a partir de texto.
- Prompting de texto a video e imagen a video con especificacion explicita de movimiento de camara.
- Analisis de imagenes de referencia y reconstruccion de prompts mediante vision.
- Generacion de instrucciones de edicion de imagen que preservan los elementos no modificados.
- Optimizacion de prompts especifica por modelo (por ejemplo, bloques de etiquetas para ComfyUI).
- Generacion de prompts negativos, unicamente cuando se solicitan.
- Reconocimiento automatico de intencion creativa: clasifica cada peticion (texto a imagen, imagen a imagen, texto a video, imagen a video, analisis de referencia, reconstruccion de prompt, edicion de imagen, mejora de prompt u optimizacion por modelo) y aplica la guia correspondiente sin seleccion manual de modo.
- No se documenta soporte de tool calling, function calling ni comportamiento de agente multi-paso.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Generacion de prompts para ComfyUI: el modelo transforma una idea breve ("a rainy neon alley at dusk") en un prompt con bloques de etiquetas compatibles con ComfyUI, listo para pegar en el nodo de texto de un flujo de trabajo.
- Produccion de video generativo: convierte una descripcion textual en un prompt de texto a video con indicaciones explicitas de movimiento de camara, util para modelos de video que dependen de lenguaje de camara preciso.
- Edicion de imagenes: a partir de una imagen de referencia, el modelo genera instrucciones de edicion que conservan los elementos que no deben cambiar, reduciendo iteraciones manuales en el flujo de trabajo.
- Reconstruccion de prompts a partir de imagenes: analiza una imagen de referencia con su proyector CLIP y devuelve un prompt reconstruido, util para reproducir estilos o documentar piezas existentes.
- Integracion en Open WebUI: el autor documenta la integracion con Open WebUI, lo que permite usar el modelo como asistente conversacional de prompting dentro de una interfaz compartida por equipos.
- Despliegue en equipos con GPU de gama media: con unos 3,2 GB de VRAM en texto a contexto 8192 y unos 4,8 GB con vision, es adecuado para estaciones de trabajo con GPUs de 8-12 GB que no pueden ejecutar la edicion 26B (~16,3 GiB).
- Optimizacion de prompts por modelo destino: el modelo reconoce la intencion de optimizacion especifica y adapta el formato del prompt al modelo de generacion objetivo (FLUX, Z-Image, ComfyUI).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor indica explicitamente que no reclama metricas de calidad (`metrics: []`). Si se documentan mediciones de rendimiento en una RTX 3090 Ti con descarga completa en GPU:

| Medicion | Valor |
|---|---|
| VRAM de texto, contexto 4096 | 3072 MiB |
| VRAM de texto, contexto 8192 | 3203 MiB |
| VRAM de texto, contexto 65536 | ~5,7 GB |
| VRAM con entrada de vision, contexto 8192 | 4778 MiB (incluye proyector CLIP de 478M parametros, ~1,6 GB) |
| Velocidad de generacion en caliente | 121-134 tok/s |
| Carga en frio | ~2,5 s |
| Suite de doce categorias de showcase | 0,5-5,0 s por categoria |
| Velocidad de la edicion Micro E2B (referencia) | 186,5-198,2 tok/s; 19,9 tok/s en CPU |

Las cifras de VRAM corresponden a la asignacion del proceso del modelo segun nvidia-smi, no al uso total de la GPU cuando coexisten otros procesos de inferencia.

## Requisitos de hardware

- VRAM estimada para inferencia: ~3,2 GB en texto con contexto 8192; ~4,8 GB con imagen de referencia; ~5,7 GB con contexto de 65536.
- GPU recomendadas: el autor midio en una RTX 3090 Ti; la guia indica que cabe en tarjetas de 8 GB y que las de 12 GB son comodas incluso con vision y otros modelos coexistiendo. Esta compatibilidad con 8 GB y 12 GB es una estimacion, no una medicion directa.
- Cabe en GPU de consumo: si, segun la estimacion del autor, en tarjetas de 8 GB o superiores.
- Opciones de despliegue: Ollama (`ollama pull gringo1980/gemma4-creative:e4b`), creacion local con el Modelfile proporcionado (`ollama create`) e integracion con Open WebUI documentada en `docs/INSTALL.md`.
- Latencia y throughput: carga en frio de ~2,5 s; generacion en caliente de 121-134 tok/s en RTX 3090 Ti; las doce categorias del showcase se completaron en 0,5-5,0 s cada una.
- La descarga upstream de pesos supone ~6,29 GB; el paquete del repositorio en tarjeta es inferior a 200 KiB (solo configuracion).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM texto @ 8192 | Velocidad medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma4 Creative Nano E4B | No disponible (base E4B) | Hasta 65536 | 3203 MiB | 121-134 tok/s | Apache 2.0 | Ollama (gringo1980/gemma4-creative:e4b) |
| Gemma4 Creative 26B (flagship de la misma familia) | No disponible | No disponible | ~16,3 GiB | 129,5-133,7 tok/s | Apache 2.0 | Ollama (gringo1980/gemma4-creative:26b) |
| Gemma4 Creative Micro E2B (hermano menor) | No disponible | No disponible | 3202 MiB | 186,5-198,2 tok/s (19,9 tok/s en CPU) | Apache 2.0 | Ollama (gringo1980/gemma4-creative:e2b) |

El autor advierte que la calidad de salida, el detalle descriptivo y el seguimiento de instrucciones pueden diferir entre ediciones, y que ninguna debe asumirse como sustituto identico de otra. No se dispone de comparativas con modelos externos a la familia.

## Limitaciones y advertencias

- El modelo es un asistente de ingenieria de prompts, no un generador de imagenes ni de video; no debe esperarse salida visual directa.
- La etiqueta "abliterated" implica que se ha reducido el mecanismo de rechazo del modelo base; en produccion conviene revisar las salidas por si aparecen contenidos no deseados.
- Solo soporta ingles; el uso en castellano no esta documentado ni garantizado.
- Riesgo de alucinacion: no se han publicado metricas de calidad y el autor no reclama ninguna; conviene validar los prompts generados antes de usarlos en pipelines de produccion.
- Las cifras de compatibilidad con GPUs de 8 GB y 12 GB son estimaciones derivadas de mediciones en una RTX 3090 Ti, no pruebas realizadas en esas tarjetas.
- El system prompt difiere ligeramente en la edicion Micro (instruccion final adicional para suprimir prompts negativos no solicitados), por lo que el comportamiento entre ediciones no es identico.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base google/gemma-4-E4B-it puede tener condiciones adicionales que deben verificarse antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (publicado el 7 de diciembre de 2026) sin validacion externa conocida.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en flujos automatizados que requieran llamadas a funciones.

## Enlaces

- Hugging Face: https://huggingface.co/gringo1980/gemma4-creative-nano-e4b
- Modelo base: google/gemma-4-E4B-it (referenciado en la model card, sin URL directa proporcionada)
- Edicion 26B de la familia: https://huggingface.co/gringo1980/gemma4-creative-26b
- Edicion Micro E2B de la familia: https://huggingface.co/gringo1980/gemma4-creative-micro-e2b
- Instalacion en Ollama: `ollama pull gringo1980/gemma4-creative:e4b`
- Documentacion de instalacion (referenciada): docs/INSTALL.md
- Documentacion de rendimiento (referenciada): docs/PERFORMANCE.md
- Showcase de doce categorias (referenciado): showcase-prompts/SHOWCASE.md
- Comparativa con la edicion 26B (referenciada): docs/COMPARISON.md
