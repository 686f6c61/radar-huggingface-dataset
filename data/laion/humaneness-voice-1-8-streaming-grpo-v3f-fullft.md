# laion/Humaneness-Voice-1.8-Streaming-GRPO-v3f-FullFT

## Resumen

Humaneness Voice 1.8 Streaming GRPO v3f FullFT es un modelo de síntesis de voz (text-to-speech) en streaming desarrollado por LAION, con 4.129.990.144 parámetros (aproximadamente 4,13 B) y ajuste completo (*full fine-tuning*). Parte de la familia MOSS-TTS y se especializa en habla expresiva con control emocional, *voice cloning*, ráfagas vocales (*vocal bursts*) y consistencia de hablante entre fragmentos (*chunks*) de audio generados de forma continua.

El modelo se entrena con GRPO (Group Relative Policy Optimization) en línea, con 380 pasos y 194.560 rollouts multi-chunk con tamaño de grupo G=16 sobre 32 GPU H100, en 57,3 minutos y sin valores NaN. La innovación principal de esta versión es el *dual-anchor speaker consistency*: la recompensa evalúa la similitud de hablante (EARS y CAM++ cosine) frente a la referencia original y frente al fragmento inmediatamente anterior, lo que reduce la deriva de hablante fuera del umbral 0,58 del 21,7 % al 1,7 %.

Es relevante porque aborda uno de los problemas prácticos más críticos de TTS en streaming: la degradación progresiva de la identidad vocal y la transición brusca de emoción entre fragmentos consecutivos. El modelo está disponible en safetensors con licencia CC-BY-4.0 y soporta cinco idiomas (inglés, alemán, francés, español y neerlandés).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en MOSS-TTS (transformers neuronales para TTS en streaming); detalles internos de capas no disponibles |
| Parametros totales | 4.129.990.144 (≈ 4,13 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en), alemán (de), francés (fr), español (es), neerlandés (nl) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (código personalizado, `custom_code`; etiqueta `moss_tts_local`) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia MOSS-TTS orientada a TTS en streaming, con capacidad nativa de generar audio por fragmentos continuos (*multi-chunk carry-forward*) y conservar contexto entre ellos. El entrenamiento se ha realizado con ajuste completo en precisión FP32 bajo FSDP2 (*Fully Sharded Data Parallel*), partiendo del modelo `laion/Humaneness-Voice-1.8-Streaming-GRPO-v3e-FullFT`. Las etiquetas del Hub indican módulos de código personalizado (`custom_code`), por lo que la inferencia requiere cargar definiciones asociadas al modelo y no solo los pesos.

El ajuste se ha realizado con RL por GRPO en línea durante 380 pasos, con 194.560 rollouts multi-chunk de tamaño de grupo G=16, sobre 800 trayectorias nuevas de 10-12 fragmentos (160 por idioma) con 50 % de referencias de contraste emocional fuera de contexto (*out-of-context*). La función de recompensa incorpora: consistencia de hablante a doble ancla (similitud frente a referencia y frente al fragmento previo, con pesos del 24-28 % y un multiplicador anti-deriva), *context-aware blending* de ráfagas vocales y transiciones emocionales (evaluado sobre la concatenación del fragmento previo y el actual, con pesos específicos por tipo de fragmento), y métricas de calidad de audio (AudioBox PQ, DNSMOS P808). El modelo base MOSS-TTS no se describe con detalle en la información disponible.

## Capacidades

- Síntesis de voz en streaming con generación multi-chunk y continuidad contextual entre fragmentos.
- Control de emociones con cambiado explícito de emoción entre fragmentos (switch emocional) e ironía/ sarcasmo.
- Ráfagas vocales expresivas (suspiros, jadeos, risa) con integración contextual y sin falsos positivos no solicitados según la model card.
- *Voice cloning* con referencia de audio (incluida referencia nativa por idioma).
- Consistencia de hablante entre fragmentos y frente a la voz de referencia (medida con EARS y CAM++).
- Soporte multilingüe en inglés, alemán, francés, español y neerlandés.
- Capacidad de mantener calidad expresiva y de audio en habla continua larga (multi-chunk).
- No se documentan capacidades de *tool calling*, agentes o multimodalidad fuera del audio.

## Casos de uso

- **Audiolibros expresivos y locución multi-personaje:** el modelo puede narrar capítulos largos fraccionados en chunks manteniendo la misma voz (similitud de referencia 0,728 y continuidad entre chunks 0,803 en SWITCH-10), lo que evita que el personaje cambie de identidad a lo largo de la narración.
- **Voces sintéticas para asistentes conversacionales de baja latencia:** el modo streaming y la generación por fragmentos permiten iniciar la reproducción mientras se sigue generando el resto del texto, reduciendo el tiempo hasta el primer audio en aplicaciones de atención al cliente.
- **Doblaje localizado en cinco idiomas:** la disponibilidad en en/de/fr/es/nl y la referencia de voz por idioma (*VC Native Ref*) permiten reutilizar una voz base en varios mercados con buen WER en alemán, español y neerlandés (2,2 % en la medición reportada).
- **Publicidad y contenido emocional de marca:** las puntuaciones de *EmoZ +1,452* y *switch dZ +0,445* indican que el modelo puede cambiar de tono entre fragmentos, útil para cuñas donde se requiere pasar de sorpresa a alivio o de ironía a entusiasmo dentro del mismo anuncio.
- **Preservación de identidad vocal en audiolibros de autor:** el *voice cloning* permitiría reconstruir una voz a partir de una referencia y mantenerla consistente a lo largo de capítulos enteros, algo crítico cuando el oyente percibe cualquier cambio de timbre.
- **Generación de contenido para podcast y radio automatizados:** las ráfagas vocales contextuales (suspiros y jadeos integrados en la prosodia) y las transiciones emocionales permiten un estilo más natural en formatos de voz sintética sin guion rígido.
- **Prototipado de experiencias de voz en videojuegos o narración interactiva:** el modelo puede generar respuestas sonoras breves y expresivas con cambios de emoción controlados, útil para NPC con personalidad o narradores dinámicos donde no se dispone de locuciones grabadas para todas las ramas.

## Benchmarks y rendimiento

Los resultados reportados por el autor en el conjunto SWITCH-10 (60 *chunks* no vistos de *streaming* y 48 *chunks* de *voice cloning* multiidioma) son:

| Modelo / condicion | WER medio ↓ | Target Emo Z ↑ | Switch sw_dZ ↑ | Mismatch sw_dZ ↑ | VB provocado (FP) | Spk Ref / Prev ↑ | Deriva <0,58 ↓ | EARS Gen ↑ | AudioBox PQ ↑ | Blend Loc / Ctx ↑ | P808 / OVRL ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GRPO v2 (baseline) | 11,72 % | +0,793 | −0,034 | −0,214 | 97,8 % (100,0 %) | 0,674 / 0,733 | 25,0 % | 4,221 | 7,404 | 7,57 / 7,08 | 3,65 / 3,24 |
| GRPO v3d | 9,31 % | +1,222 | +0,196 | +0,066 | 95,6 % (6,7 %) | 0,703 / 0,738 | 25,0 % | 4,421 | 7,499 | 7,86 / 7,26 | 3,69 / 3,31 |
| GRPO v3e | 4,50 % | +1,432 | +0,401 | +0,118 | 93,3 % (0,0 %) | 0,674 / 0,753 | 21,7 % | 4,422 | 7,514 | 7,87 / 7,24 | 3,72 / 3,33 |
| **GRPO v3f** | 5,31 % | **+1,452** | **+0,445** | **+0,274** | **95,6 % (0,0 %)** | **0,728 / 0,803** | **1,7 %** | **4,438** | **7,600** | **7,89 / 7,30** | **3,79 / 3,39** |
| GRPO v3e + VC Native Ref | 1,67 % | +1,332 | +0,367 | +0,037 | 91,7 % (0,0 %) | — / 0,815 | — | 4,413 | 7,805 | 8,02 / 7,54 | 3,77 / 3,40 |
| **GRPO v3f + VC Native Ref** | 6,26 % (DE/ES/NL 2,2 %) | **+1,410** | **+0,501** | **+0,118** | 91,7 % (8,3 %) | — / 0,775 | — | **4,478** | 7,795 | **8,09 / 7,70** | 3,74 / 3,38 |

Observaciones del autor: se reduce la deriva de hablante por debajo de 0,58 en 13× (de 21,7 % a 1,7 %), se mejora la similitud de referencia (0,674 → 0,728) y la continuidad entre chunks (0,753 → 0,803), y se alcanza el mejor valor en AudioBox PQ (7,600) y DNSMOS P808 (3,787). El WER empeora ligeramente respecto a v3e en la condición sin VC Ref (4,50 % → 5,31 %), lo que conviene considerar en despliegues con tolerancia estricta a errores de transcripción.

## Requisitos de hardware

- **VRAM estimada para inferencia:** no disponible de forma explícita. Con 4,13 B parámetros en FP16 los pesos ocupan ~8,3 GB; en FP32 ~16,5 GB; la model card no proporciona la huella real de inferencia ni cuantizaciones alternativas.
- **GPU recomendadas:** el entrenamiento se realizó sobre 32× NVIDIA H100 (FP32 FSDP2), pero no hay recomendación de GPU para inferencia en la información disponible.
- **Viabilidad en GPU de consumo:** no confirmada. Los 4,13 B en FP16 (~8,3 GB de pesos) quedarían en el límite de GPUs consumer de 12-16 GB (p. ej., RTX 4070 Ti Super, RTX 4080, RTX 4090) antes de contar con overhead de KV cache y buffers propios del modelo de audio.
- **Opciones de despliegue:** no se documentan en la model card opciones como vLLM, llama.cpp, Ollama o TGI; las etiquetas indican `moss_tts_local` y `custom_code`, lo que sugiere inferencia con el runtime específico de MOSS-TTS.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunks | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaneness Voice 1.8 Streaming GRPO v3f FullFT | 4,13 B | Multi-chunk streaming, hasta 10-12 chunks en SWITCH-10 | EARS 4,438; AudioBox PQ 7,600; WER 5,31 % (sin ref) | CC-BY-4.0 | Hugging Face (LAION) |
| Humaneness Voice 1.8 Streaming GRPO v3e FullFT (modelo base) | 4,13 B (4.129.990.144) | Multi-chunk streaming | EARS 4,422; PQ 7,514; WER 4,50 %; deriva 21,7 % | CC-BY-4.0 | Hugging Face (LAION) |
| MOSS-TTS (familia base) | No disponible | No disponible | No disponible | No disponible | No disponible en la información entregada |
| Otros sistemas TTS expresivo en streaming | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos externos comparables con datos cuantitativos homogéneos (métricas EARS, AudioBox PQ, P808, deriva de hablante). La única comparación fiable es frente a las versiones previas de la propia familia (v2, v3d, v3e), recogidas en las tablas de benchmarks.

## Limitaciones y advertencias

- **WER no es el mejor de la familia:** en la condición sin referencia de voz, v3f obtiene 5,31 % frente al 4,50 % de v3e; solo con VC Native Ref se logra 6,26 % con 2,2 % en de/es/nl. En aplicaciones con tolerancia estricta a errores de transcripción (p. ej., audiolibros con revisión automática) puede ser preferible v3e.
- **Falsos positivos de ráfagas vocales:** aunque el autor reporta 0,0 % de FP sin referencia, en la condición con VC Native Ref (48 chunks) aparece un 8,3 % de FP, por lo que las ráfagas no solicitadas pueden aparecer en *voice cloning* multilingüe.
- **Dependencia de código personalizado:** el uso de `custom_code` y `moss_tts_local` implica que los pesos no son directamente cargables por bibliotecas estándar sin el módulo asociado; hay que verificar compatibilidad de versiones y seguridad del código publicado.
- **Cobertura lingüística limitada:** cinco idiomas (en, de, fr, es, nl); no hay evidencia de soporte para otros idiomas ni datos de idiomas fuera de los entrenados.
- **Sesgos:** no se documentan análisis de sesgos en la información disponible; la clonación de voz presenta riesgo de uso indebido (suplantación) y conviene aplicar controles adicionales en producción.
- **Riesgo de alucinación en audio:** no se reporta evaluación específica; sin embargo, en TTS en streaming existe riesgo de inserción de vocalizaciones no solicitadas, como refleja el 8,3 % de FP mencionado.
- **Licencia CC-BY-4.0:** permite uso comercial con atribución; conviene revisar las condiciones de atribución requeridas en productos derivados y la política de LAION al respecto.
- **Reproducibilidad de benchmarks:** los resultados proceden de la model card del autor; no hay evaluación independiente publicada en la información disponible.
- **Metadatos incompletos en el Hub:** pipeline no disponible, descargas 0 y likes 0 en el momento de la consulta; la información de contexto y cuantización no está documentada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3f-FullFT
- Modelo base (GRPO v3e): https://huggingface.co/laion/Humaneness-Voice-1.8-Streaming-GRPO-v3e-FullFT
- Demo interactiva y playbook GRPO: https://huggingface.co/spaces/laion/humaneness-voice-1.8-streaming-demo
- Muestras de audio de la model card: carpeta `samples/` del repositorio del modelo (URLs `resolve/main/samples/...` citadas en la model card)
