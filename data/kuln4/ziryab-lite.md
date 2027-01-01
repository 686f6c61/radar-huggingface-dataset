# kuln4/ziryab-lite

## Resumen

Ziryab Lite es un modelo de reconocimiento automático del habla (ASR) especializado en dariya marroquí conversacional, desarrollado por el usuario kuln4 como un ajuste fino de Qwen3-ASR-0.6B. Resuelve un problema concreto: transcribir habla informal y rápida en la que los hablantes alternan entre dariya, francés e inglés a mitad de frase, un escenario habitual en Marruecos y mal cubierto por los modelos multilingües genéricos.

Con 0,6B de parámetros, el modelo está pensado para ejecutarse en dispositivo (on-device) y para conversación. Según los datos del autor, iguala en WER a MoulSot v0.3 (1,7B) y reduce significativamente los errores de carácter frente a Voxtral Mini Realtime Arabic (4,4B), con un tercio del tamaño. Cuantizado a 8 bits ocupa 850 MB sin pérdida medible de precisión.

Su relevancia actual radica en que demuestra que un modelo pequeño, entrenado sobre conversaciones reales y con cuantización GGUF para CPU, puede ofrecer una calidad competitiva en un idioma de bajos recursos como el dariya, donde los modelos grandes no necesariamente rinden mejor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (fine-tune de Qwen3-ASR-0.6B) |
| Parametros totales | 0,6B (según nombre y model card; recuento no verificado) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (entrenado con clips de hasta 28 s; se recomiendan segmentos de 1 a ~20 s) |
| Tipos de cuantizacion | GGUF Q8_0 (850 MB) y Q4_K_M (590 MB); bfloat16 en transformers |
| Idiomas soportados | ary (dariya marroquí), ar (árabe), fr (francés), en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Ziryab Lite es un ajuste fino de Qwen3-ASR-0.6B orientado a reconocimiento de voz. La información disponible no detalla la arquitectura interna del modelo base (tipo de transformer, mecanismo de atención, etc.) ni el número exacto de tokens de entrenamiento.

El entrenamiento se realizó mayoritariamente sobre conversaciones reales de dariya marroquí, con clips de hasta 28 segundos. La evaluación se hizo sobre un conjunto held-out de 650 clips (aproximadamente 1 hora) procedentes de 25 grabaciones conversacionales no vistas en entrenamiento, transcritas por un hablante nativo con múltiples pasadas de revisión. El modelo puede emitir etiquetas de eventos no verbales como `[ضحك]` (risas), `[موسيقى]` (música) o `[غير مفهوم]` (ininteligible).

## Capacidades

- Transcripción de voz a texto en dariya marroquí conversacional, árabe, francés e inglés.
- Manejo de code-switching (cambio de idioma a mitad de frase) entre dariya, francés e inglés.
- Procesamiento por lotes de clips de audio mediante la librería `qwen-asr`.
- Ejecución en CPU sin Python mediante GGUF con transcribe.cpp.
- Emisión de etiquetas de eventos no verbales (risas, música, ininteligible), que pueden eliminarse del texto final.
- Pensado para segmentos cortos (1 a ~20 s); no está orientado a grabaciones largas sin segmentación previa.
- No se menciona soporte de tool calling, agentes, visión ni modo de razonamiento en la información disponible.

## Casos de uso

- Transcripción de conversaciones telefónicas de atención al cliente en Marruecos: el modelo maneja cambios de dariya a francés a mitad de frase, típicos en este contexto, y con 0,6B puede desplegarse en servidores modestos o incluso en el dispositivo del agente.
- Subtitulado de contenido audiovisual informal: vídeos de redes sociales o entrevistas en dariya conversacional, segmentando previamente con detección de actividad de voz (VAD) para evitar bucles de repetición.
- Notas de voz y mensajería de voz en aplicaciones móviles: con la versión GGUF Q8_0 (850 MB) el modelo puede ejecutarse en el propio teléfono o en un portátil con CPU, sin depender de la nube, lo que también evita enviar audio sensible a terceros.
- Resumen de reuniones o grupos de trabajo donde se mezclan dariya, francés e inglés: transcribiendo clips cortos por turnos de habla y posteriormente pasando el texto a un modelo de lenguaje para resumir.
- Investigación lingüística y creación de corpus de dariya: el modelo permite transcribir grandes volúmenes de grabaciones a bajo coste, con la advertencia de que el dariya carece de ortografía estándar y el texto generado requiere revisión.
- Asistencia a personas con discapacidad auditiva en entornos donde el habla es informal: el despliegue on-device con transcribe.cpp permite transcripción en tiempo casi real en un portátil sin GPU.
- Evaluación comparativa de ASR en árabe dialectal: como referencia ligera y de código abierto (MIT) para comparar con modelos de mayor tamaño en tareas de conversación.

## Benchmarks y rendimiento

Los siguientes resultados proceden de la model card del autor (no verificados en el model-index). La evaluación held-out usa 650 clips conversacionales (aprox. 1 hora) de 25 grabaciones no vistas en entrenamiento, normalización de texto común y decodificación greedy.

### Audio conversacional held-out

| Modelo | Tamaño | WER [IC 95%] | CER | Salidas vacías |
|---|---|---|---|---|
| Ziryab | 1,7B | 0,567 [0,538; 0,594] | 0,324 | 0 |
| Voxtral Mini Realtime Arabic | 4,4B | 0,567 [0,542; 0,590] | 0,364 | 57 |
| **Ziryab Lite** | **0,6B** | **0,603 [0,575; 0,628]** | **0,342** | **0** |
| MoulSot v0.3 | 1,7B | 0,627 [0,587; 0,684] | 0,374 | 0 |
| Qwen3-ASR-0.6B (base) | 0,6B | 0,959 [0,942; 0,977] | 0,640 | 0 |

El autor señala que los números absolutos son altos para todos los modelos porque el audio es difícil (habla rápida, solapamientos, risas, code-switching) y porque el dariya no tiene ortografía estándar.

### Con cuantización GGUF (transcribe.cpp)

| Fichero | Tamaño | WER held-out | CER held-out |
|---|---|---|---|
| `ziryab-lite-Q8_0.gguf` (recomendado) | 850 MB | 0,605 | 0,350 |
| `ziryab-lite-Q4_K_M.gguf` | 590 MB | 0,620 | 0,352 |

El autor indica que 8 bits no difiere significativamente de precisión completa (0,602 WER en transcribe.cpp) y que 4 bits pierde aproximadamente 2 puntos de WER.

### Habla con code-switching y técnica (DarijaCS)

La model card menciona que en habla técnica con code-switching Ziryab Lite es mucho más débil que modelos mayores y que fihrIA 0.6B, pero la tabla aparece truncada en la información disponible: solo se muestran resultados parciales (fihrIA 1.7B: Prism WER 0,128, CER 0,059, Probe WER 0,163, CER 0,078; fihrIA 0.6B: Prism WER 0,159, CER 0,075, Probe WER 0,189, CER 0,089). Los valores de Ziryab Lite en DarijaCS no están disponibles en el texto proporcionado.

## Requisitos de hardware

- El modelo tiene 0,6B de parámetros; según la model card, la versión cuantizada a 8 bits ocupa 850 MB y "cabe en el dispositivo". El tamaño del repositorio completo es de 3,0 GB (incluye safetensors y GGUF).
- No se proporcionan estimaciones de VRAM para inferencia en GPU. Por el tamaño no verificado de 0,6B, es previsible que quepa en GPUs de consumo, pero este dato no aparece en la información disponible y no se calcula.
- Despliegue en GPU con la librería `qwen-asr` (ejemplo con `device_map="cuda:0"` y `dtype=torch.bfloat16`, `max_new_tokens=448`).
- Despliegue en CPU sin Python mediante transcribe.cpp y los ficheros GGUF.
- La model card menciona que la evaluación con Ziryab, MoulSot y el modelo base se hizo con vLLM (greedy), lo que sugiere soporte de vLLM, aunque no se detalla.
- No se publican cifras de latencia ni throughput.
- Recomendación del autor: procesar clips de 1 a ~20 s y cortar con detección de actividad de voz, no a marcas fijas de 30 s, para evitar bucles de repetición.

## Comparativa con modelos similares

| Modelo | Tamaño | WER held-out | CER held-out | Licencia | Disponible en HF |
|---|---|---|---|---|---|
| Ziryab Lite | 0,6B | 0,603 | 0,342 | MIT | Sí (kuln4/ziryab-lite) |
| Ziryab | 1,7B | 0,567 | 0,324 | No disponible | Sí (kuln4/ziryab) |
| MoulSot v0.3 | 1,7B | 0,627 | 0,374 | No disponible | Sí (atlasia/moulsot.v0.3) |
| Voxtral Mini Realtime Arabic | 4,4B | 0,567 | 0,364 | No disponible | Sí (mistralai/Voxtral-Mini-4B-Realtime-Arabic) |
| Qwen3-ASR-0.6B (base) | 0,6B | 0,959 | 0,640 | No disponible | Sí (Qwen/Qwen3-ASR-0.6B) |
| fihrIA 0.6B | 0,6B | No disponible en la información (solo DarijaCS: Prism WER 0,159, Probe WER 0,189) | Prism CER 0,075, Probe CER 0,089 | No disponible | Sí (fihriaLab/fihrIA-ASR-0.6B) |

Resumen de la comparación según el autor: Ziryab Lite está a la par de MoulSot v0.3 (1,7B) en WER y comete menos errores de carácter, con aproximadamente un tercio del tamaño. Frente a Voxtral Mini Realtime (4,4B) comete menos errores de carácter pero más errores de palabra; además, Voxtral produce 57 salidas vacías frente a 0 de Ziryab Lite. En habla técnica con code-switching, fihrIA 0.6B supera a Ziryab Lite.

## Limitaciones y advertencias

- Débil en habla técnica y con code-switching intensivo: el propio autor indica que es "mucho más débil" que modelos mayores y que fihrIA 0.6B en ese escenario.
- Bucles de repetición: como muchos modelos secuencia-a-secuencia de voz, puede repetir una frase hasta alcanzar el límite de tokens, sobre todo en clips largos y música. El autor recomienda un mecanismo de respaldo que reelabora el clip con `repetition_penalty=1.05` si menos de la mitad de las secuencias de 3 palabras son distintas o si se alcanza el límite de tokens.
- Segmentación necesaria: entrenado con clips de hasta 28 s; para grabaciones largas hay que cortar con VAD. Cortar a marcas fijas de 30 s favorece los bucles.
- Etiquetas no verbales: puede emitir `[ضحك]`, `[موسيقى]` o `[غير مفهوم]`, que deben eliminarse si solo se quieren palabras.
- Ortografía no estandarizada del dariya: el WER absoluto es alto porque variantes de escritura correctas cuentan como error frente a la referencia.
- Riesgo de alucinación no evaluado de forma específica; las métricas publicadas son WER y CER, ambas no verificadas oficialmente.
- Recuento de parámetros no verificado: la información de Hugging Face indica que el recuento no está verificado; no se deben inferir tamaños de pesos ni VRAM a partir de él.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen3-ASR-0.6B, no disponible en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuln4/ziryab-lite
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Ziryab (1,7B): https://huggingface.co/kuln4/ziryab
- Demo de Ziryab: https://huggingface.co/spaces/mpterk/ziryab
- Artículo sobre construcción y evaluación: https://huggingface.co/spaces/kuln4/ziryab-article
- MoulSot v0.3: https://huggingface.co/atlasia/moulsot.v0.3
- Voxtral Mini Realtime Arabic: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic
- fihrIA ASR 0.6B: https://huggingface.co/fihriaLab/fihrIA-ASR-0.6B
- Dataset DarijaCS: https://huggingface.co/datasets/Morocco-MITNRA-Labs/DarijaCS-asr-eval
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
