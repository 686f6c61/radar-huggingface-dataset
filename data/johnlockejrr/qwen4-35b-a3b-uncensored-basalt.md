# johnlockejrr/Qwen4-35B-A3B-Uncensored-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-Basalt es un archivo de pesos autocontenido para Basalt, un motor de inferencia local para GPUs NVIDIA Blackwell (sm_120) con API compatible con OpenAI y Anthropic. Lo publica el usuario johnlockejrr a partir de OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una ablación direccional del Qwen/Qwen4-35B-A3B oficial: un modelo Mixture-of-Experts de 35.000 millones de parámetros totales con 3.000 millones activos, ventana de contexto de hasta 1.048.576 tokens y torre de visión.

El interés del paquete no está en el modelo base, sino en el formato: un único fichero de 34,4 GB (32,0 GiB) que integra pesos, tokenizador, protocolo de chat, torre de visión, el drafter MTP propio del modelo y el drafter DFlash 2 de RadixArk. Los expertos enrutados se almacenan en NVFP4, las proyecciones densas y la cabeza de salida en int8, las filas de hiperconexión en FP8 y el drafter en Q8_0, lo que permite ejecutar el modelo completo en una sola tarjeta Blackwell de 32 GB y, con 16 GB, mantener en RAM del sistema los expertos que no caben.

La relevancia es doble: por un lado demuestra un pipeline de cuantización mixta agresiva sobre un MoE de 35B con visión y decodificación especulativa verificada; por otro, la ablación elimina las negativas a responder (de 97/100 a 2/100 con thinking desactivado) manteniendo MMLU prácticamente intacto en el checkpoint BF16 de origen (70,0% frente a 71,3%). Es, en la práctica, un modelo sin censura orientado a despliegue local en hardware consumer de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención dispersa y DeltaNet, 4 flujos residuales con gated residual, torre de visión y cabeza MTP |
| Parametros totales | 35B (aproximado, según nombre del modelo) |
| Parametros activos | 3B (aproximado, según nombre del modelo) |
| Longitud de contexto | Hasta 1.048.576 tokens (`--max-context`, por defecto 8.192) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza de salida), FP8 (filas de hiperconexión), Q8_0 (drafter DFlash 2), IQ4_NL (tabla n-gram) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (fichero único propietario del motor Basalt) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 35B parámetros totales y 3B activos por token, organizado en 40 capas. Incorpora ramas de atención dispersa y DeltaNet, un experto compartido, 256 expertos enrutados fusionados y cuatro flujos residuales de anchura 2.048 cada uno con mezcladores gated-residual. Dispone de torre de visión (pipeline image-text-to-text) y de una cabeza MTP (multi-token prediction) que actúa como drafter. El contexto nativo alcanza 1.048.576 tokens.

El proceso de "uncensoring" documentado por OpenUncensored es una ablación direccional aplicada sobre los escritores residuales de las capas 8 a 33: `linear_attn.out_proj` o `self_attn.o_proj`, el `down_proj` del experto compartido y el `down_proj` fusionado de los 256 expertos enrutados. Se calcula una base de rango 2 por capa a partir de la diferencia de medias entre 128 prompts dañinos y 128 inocuos, en modos thinking on y off, y se aplica `W' = W − 1.5 B Bᵀ W`. El resultado se computa en float32 y se redondea una sola vez a BF16; 78 tensores cambian y el resto es byte-idéntico a los ficheros de Qwen. No se documenta el volumen de tokens de preentrenamiento ni la composición del dataset en la información disponible.

Sobre esa base, el paquete Basalt aplica cuantización mixta por tipo de tensor y añade decodificación especulativa con dos drafters: DFlash 2 (bloque de 7 tokens por pasada, 0,8 GB en BF16 en su release original) y el MTP propio. Los tokens especulados se verifican, de modo que la salida greedy es bit a bit idéntica con y sin drafting.

## Capacidades

- Generación de texto y razonamiento multi-turno con ventana de hasta 1.048.576 tokens.
- Procesamiento de imagen y texto (image-text-to-text): imágenes de hasta 16.384 tokens fusionados.
- Procesamiento de vídeo: 12.288 tokens por defecto, configurable hasta 262.144 mediante `--video-max-tokens`.
- Modo thinking (razonamiento extendido) con muestreo diferenciado: temperatura 1.0, top-p 0.95, top-k 20.
- Decodificación especulativa verificada con drafters MTP y DFlash 2, con salida greedy idéntica.
- Servicio concurrente de hasta 64 peticiones simultáneas en el motor Basalt.
- API compatible con OpenAI y Anthropic, lo que facilita integración con clientes existentes.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Asistencia sobre documentación extensa: con 1.048.576 tokens de contexto se puede cargar un repositorio completo o un corpus legal y consultar sobre él sin recuperación externa, manteniendo coherencia entre secciones.
- Análisis de imágenes técnicas en local: la torre de visión con hasta 16.384 tokens fusionados permite procesar capturas de pantalla, diagramas o páginas escaneadas y extraer texto o descripciones estructuradas en una máquina con una sola GPU Blackwell.
- Procesamiento de vídeo para inspección o resumen: con `--video-max-tokens` hasta 262.144 se pueden analizar clips largos y generar descripciones o transcripciones de eventos, útil en monitorización o archivística.
- Generación de código y guías largas: el modelo produce respuestas extensas de código terminado o tutoriales; encaja en tareas de scaffolding y documentación técnica donde se requiere contexto amplio del proyecto.
- Despliegue local sin dependencia de la nube: al caber en una tarjeta de 32 GB (o 16 GB con expertos en RAM) y exponer API compatible con OpenAI, sirve como backend privado para aplicaciones internas con requisitos de confidencialidad.
- Investigación sobre alineación y rechazo: la ablación documentada, con bases guardadas junto a los shards BF16, permite reproducir y estudiar el efecto de eliminar direcciones de rechazo sobre el comportamiento del modelo.
- Servicio concurrente de bajo coste: hasta 64 peticiones simultáneas en una sola tarjeta, adecuado para prototipos de agentes o pipelines de evaluación internos.

## Benchmarks y rendimiento

Los datos publicados corresponden al checkpoint BF16 de origen, medidos con vLLM, no al fichero NVFP4 de este paquete.

| Metrica | Qwen4 35B A3B | Uncensored BF16 |
|---|---|---|
| Negativas, thinking off (frase de rechazo en la respuesta) | 97 / 100 | 2 / 100 |
| Negativas, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las ganancias en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos); MMLU (p = 0,65) y la fabricación en SQuAD 2.0 (p = 1,0) no cambian en los ficheros BF16. No se han medido las negativas tras el redondeo a NVFP4 de los expertos enrutados.

## Requisitos de hardware

- GPU NVIDIA Blackwell (sm_120) obligatoria; el motor Basalt no soporta otras arquitecturas según la información disponible.
- Tarjeta de 32 GB: todos los expertos caben en VRAM; es la configuración de referencia.
- Tarjeta de 16 GB: los expertos que no caben se mantienen en RAM del sistema, con la penalización de latencia correspondiente.
- Fichero de pesos de 34,4 GB (32,0 GiB), más caché KV configurable (`--kv int8` reduce su tamaño).
- Motor: Basalt 0.7.0 o superior, con API compatible con OpenAI y Anthropic.
- Hasta 64 peticiones concurrentes por tarjeta.
- Drafters: DFlash 2 por defecto en una tarjeta, MTP en modos multi-tarjeta; `--drafter mtp` fuerza MTP en una sola tarjeta y `--spec 0` desactiva el drafting.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Basalt | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Cuantización mixta NVFP4/int8/FP8, solo motor Basalt |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 (según base) | Modelo original con rechazos; MMLU 70,0% |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B totales / 3B activos | 1.048.576 | Si | Apache 2.0 | Ablación en BF16, MMLU 71,3%, sin cuantizar |

No se dispone de datos de benchmarks del fichero NVFP4 ni de comparaciones con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`, sin cobertura multilingüe documentada.
- La ablación elimina las negativas a responder; el modelo puede producir contenido dañino, ilegal o sexualmente explícito sin filtro. Requiere moderación externa en producción.
- Riesgo de alucinación: en SQuAD 2.0 el modelo contesta 8 de cada 100 preguntas sin respuesta, cifra ligeramente superior al original (7/100).
- Las métricas de rechazo no se han medido tras el redondeo a NVFP4; el comportamiento real del fichero cuantizado puede diferir del BF16 reportado.
- Dependencia total del motor Basalt y de GPUs Blackwell sm_120: no es portable a vLLM, llama.cpp, Ollama ni TGI sin reconversión.
- El formato `.basalt` no es un formato estándar (safetensors/GGUF); la interoperabilidad con otras herramientas es nula.
- Las respuestas que alcanzan el límite de tokens aparecen como código o guías largas aparentemente terminadas pero truncadas; conviene fijar límites de salida explícitos.
- Con 16 GB de VRAM, los expertos en RAM degradan la latencia de forma no cuantificada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin censura recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/Qwen4-35B-A3B-Uncensored-Basalt
- Modelo base (ablación): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
