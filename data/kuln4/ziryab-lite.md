# kuln4/ziryab-lite

## Resumen

Ziryab Lite es un modelo de reconocimiento automático del habla (ASR) especializado en dariya marroquí conversacional, es decir, el árabe dialectal de Marruecos tal como se habla en la calle, con cambios de código frecuentes hacia el francés y el inglés dentro de la misma frase. Lo desarrolla el autor independiente kuln4 como un ajuste fino (fine-tune) del modelo base Qwen3-ASR-0.6B de Alibaba, y se distribuye bajo licencia MIT. Su relevancia radica en que ataca un nicho poco cubierto por los modelos ASR multilingües genéricos: el dariya no tiene ortografía estandarizada y los modelos entrenados en árabe estándar moderno fallan de forma sistemática en él.

El modelo tiene 782 millones de parámetros (0,6B nominales) y una arquitectura derivada de Qwen3-ASR, un transformer encoder-decoder orientado a transcripción con soporte de etiquetas de no-habla. Se ofrece en pesos safetensors para transformers y en cuantizaciones GGUF (Q8_0 y Q4_K_M) para inferencia en CPU mediante transcribe.cpp, lo que permite despliegue en dispositivo con un peso de tan solo 850 MB en 8 bits.

Su principal argumento es la eficiencia: según la model card, iguala en tasa de error de palabras (WER) a MoulSot v0.3 (1,7B) y comete menos errores de carácter que Voxtral Mini Realtime Arabic (4,4B), con un tercio o un séptimo del tamaño respectivamente, sobre un conjunto de evaluación conversacional propio. Es, por tanto, una opción interesante para transcripción de audio real de bajo recursos y para despliegue on-device en entornos marroquíes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (derivada de Qwen3-ASR) |
| Parametros totales | 782.426.112 (0,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con clips de hasta 28 s; se recomiendan segmentos de 1 a 20 s) |
| Tipos de cuantizacion | safetensors (bf16), GGUF Q8_0, GGUF Q4_K_M |
| Idiomas soportados | ary (dariya marroquí), ar (árabe), fr (francés), en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Ziryab Lite es un fine-tune del modelo Qwen3-ASR-0.6B, que emplea una arquitectura transformer encoder-decoder para reconocimiento automático del habla. El modelo base está diseñado para transcripción con soporte de etiquetas de eventos no verbales; Ziryab Lite hereda esa estructura y la especializa en dariya conversacional. La model card no detalla la composición exacta de capas ni la dimensión oculta, pero el recuento de parámetros (782 millones) es coherente con el tamaño 0,6B del modelo base.

El entrenamiento se realizó principalmente sobre audio conversacional real en dariya, con etiquetas transcritas manualmente y múltiples pasadas de revisión. La model card menciona una tabla de fuentes de datos que incluye "audio conversacional en dariya" con una cantidad que aparece truncada en la información disponible ("hundre..."), por lo que no se puede confirmar el número exacto de horas. El conjunto de evaluación held-out consta de 650 clips (aproximadamente 1 hora) procedentes de 25 grabaciones conversacionales nunca vistas en entrenamiento, transcritas desde cero por un hablante nativo. No se documenta en la información proporcionada si hubo RLHF, DPO u otras fases de alineación.

Una innovación destacable es la recomendación de decodificación con detección de bucles: como muchos modelos seq2seq de habla, Ziryab Lite puede repetir una frase hasta alcanzar el límite de tokens, especialmente en clips largos y música. La model card propone un fallback que redecodifica con `repetition_penalty=1.05` cuando menos de la mitad de las secuencias de 3 palabras son distintas o cuando se alcanza el límite de tokens. También se recomienda segmentar con detección de actividad de voz (VAD) en lugar de cortes fijos de 30 segundos.

## Capacidades

- Transcripción de voz a texto en dariya marroquí conversacional, incluyendo habla rápida e informal.
- Manejo de cambios de código (code-switching) entre dariya, francés e inglés dentro de la misma frase.
- Soporte de árabe, francés e inglés además del dariya.
- Emisión de etiquetas de no-habla como `[ضحك]` (risa), `[موسيقى]` (música) y `[غير مفهوم]` (ininteligible), que pueden eliminarse si solo se desean palabras.
- Inferencia en CPU sin Python mediante transcribe.cpp con pesos GGUF.
- Inferencia en GPU mediante la librería qwen-asr y transformers con dtype bfloat16.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción de conversaciones telefónicas en centros de atención al cliente marroquíes: el modelo está entrenado específicamente con audio conversacional real y maneja cambios de código dariya-francés, lo que lo hace adecuado para transcribir llamadas de soporte donde el cliente alterna idiomas.
- Subtitulado de contenido audiovisual marroquí: series, podcasts y vídeos de redes sociales donde el habla es informal y mezcla dariya con francés; se recomienda segmentar con VAD y aplicar el fallback de repetición.
- Despliegue on-device en aplicaciones móviles o dispositivos embebidos: la cuantización Q8_0 ocupa 850 MB y mantiene una precisión prácticamente idéntica al modelo completo (WER 0,605 frente a 0,602 en transcribe.cpp), lo que permite transcripción local sin conexión.
- Generación de actas y notas de reuniones en entornos empresariales marroquíes: con segmentos de 1 a 20 segundos y limpieza de etiquetas de no-habla, puede alimentar pipelines de resumen posteriores.
- Investigación lingüística y creación de corpus de dariya: el modelo facilita la transcripción a gran escala de grabaciones conversacionales para estudios sociolingüísticos o para construir datasets de habla marroquí.
- Accesibilidad para personas con discapacidad auditiva en contextos donde el dariya es la lengua vehicular: transcripción en tiempo casi real en dispositivos de bajo consumo gracias a su tamaño reducido.
- Prototipado rápido de asistentes de voz para el mercado marroquí: su licencia MIT y su despliegue sencillo con transformers o transcribe.cpp permiten integrarlo en pruebas de concepto sin coste de licencia.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card del autor. El conjunto held-out de dariya conversacional consta de 650 clips (aproximadamente 1 hora) de 25 grabaciones no vistas en entrenamiento.

| Modelo | Tamano | WER [IC 95%] | CER | Salidas vacias |
|---|---|---|---|---|
| Ziryab (research preview) | 1,7B | 0,567 [0,538; 0,594] | 0,324 | 0 |
| Voxtral Mini Realtime Arabic | 4,4B | 0,567 [0,542; 0,590] | 0,364 | 57 |
| **Ziryab Lite** | **0,6B** | **0,603 [0,575; 0,628]** | **0,342** | **0** |
| MoulSot v0.3 | 1,7B | 0,627 [0,587; 0,684] | 0,374 | 0 |
| Qwen3-ASR-0.6B (base) | 0,6B | 0,959 [0,942; 0,977] | 0,640 | 0 |

Benchmarks públicos (WER, entre paréntesis MTNRA):

| Modelo | Casablanca | MGB-5 | Omnilingual | MoulSot test |
|---|---|---|---|---|
| Ziryab (research preview) | 0,500 (0,442) | 0,561 (0,521) | 0,550 (0,503) | 0,353 (0,289) |
| Voxtral Mini Realtime Arabic | 0,521 (0,455) | 0,549 (0,504) | 0,531 (0,492) | 0,338 (0,268) |
| MoulSot v0.3 | 0,535 (0,470) | 0,581 (0,549) | 0,589 (0,537) | 0,348 (0,297) |
| **Ziryab Lite** | **0,569 (0,517)** | **0,635 (0,605)** | **0,595 (0,557)** | **0,457 (0,396)** |
| Qwen3-ASR-0.6B (base) | 0,891 (0,860) | 0,819 (0,799) | 0,823 (0,807) | 0,787 (0,743) |

Notas de la model card: MoulSot v0.3 fue entrenado con datos de MoulSot (ventaja de familiaridad); Ziryab Lite nunca vio ese conjunto. El split de entrenamiento de Omnilingual forma parte de los datos de entrenamiento de Ziryab Lite. Los números absolutos son altos para todos los modelos porque el audio es difícil (habla rápida, solapamientos, risas, code-switching) y porque el dariya no tiene ortografía estándar.

Resultados de cuantización GGUF en transcribe.cpp:

| Fichero | Tamano | WER held-out | CER held-out |
|---|---|---|---|
| `gguf/ziryab-lite-Q8_0.gguf` (recomendado) | 850 MB | 0,605 | 0,350 |
| `gguf/ziryab-lite-Q4_K_M.gguf` (menor) | 590 MB | 0,620 | 0,352 |

El 8 bits no difiere significativamente de la precisión completa (0,602 WER en transcribe.cpp); el 4 bits pierde unos 2 puntos de WER.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,6 GB para los pesos (782M parámetros a 2 bytes por parámetro), más overhead de activaciones y caché; en la práctica cabe en cualquier GPU con 4 GB o más.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias pero funcionan. El modelo está pensado para ser ligero.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 4 GB de VRAM en bf16; en cuantización GGUF Q8_0 (850 MB) cabe incluso en dispositivos de gama baja.
- Despliegue: transformers con la librería qwen-asr (GPU, bf16), transcribe.cpp (CPU, sin Python, con GGUF), y potencialmente vLLM según la model card (mencionado para la decodificación de la evaluación). No se documenta soporte explícito de Ollama, llama.cpp o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo indica que la cuantización Q8_0 no introduce pérdida medible de precisión y que el modelo está pensado para ejecución on-device.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | WER held-out dariya | CER held-out dariya | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| **Ziryab Lite** | 0,6B | clips hasta 28 s (recomendado 1-20 s) | 0,603 | 0,342 | MIT | Hugging Face (safetensors + GGUF) |
| Ziryab (research preview) | 1,7B | no disponible | 0,567 | 0,324 | no disponible | Hugging Face (demo en Spaces) |
| MoulSot v0.3 | 1,7B | no disponible | 0,627 | 0,374 | no disponible | Hugging Face |
| Voxtral Mini Realtime Arabic | 4,4B | no disponible | 0,567 | 0,364 | no disponible | Hugging Face |
| Qwen3-ASR-0.6B (base) | 0,6B | no disponible | 0,959 | 0,640 | no disponible | Hugging Face |

Ziryab Lite destaca por su relación tamaño-rendimiento: con 0,6B iguala en WER a MoulSot v0.3 (1,7B) y supera en CER a Voxtral Mini Realtime Arabic (4,4B), aunque este último obtiene mejor WER. Frente a su modelo base Qwen3-ASR-0.6B, la mejora es drástica (WER de 0,959 a 0,603), lo que confirma el valor del ajuste fino en dariya.

## Limitaciones y advertencias

- El WER absoluto es alto (0,603) incluso para el mejor modelo, debido a la dificultad del audio conversacional y a la ausencia de ortografía estándar en dariya; una palabra correctamente oída pero escrita de forma distinta cuenta como error.
- Riesgo de bucles de decodificación: el modelo puede repetir una frase hasta alcanzar el límite de tokens, especialmente en clips largos y música. Se recomienda aplicar el fallback con `repetition_penalty=1.05` descrito en la model card.
- El modelo puede emitir etiquetas de no-habla (`[ضحك]`, `[موسيقى]`, `[غير مفهوم]`) que deben eliminarse si solo se desean palabras.
- Se recomienda alimentar segmentos cortos (1 a 20 segundos) y segmentar con VAD en lugar de cortes fijos de 30 segundos.
- No se documentan sesgos específicos en la información proporcionada, pero al ser un modelo entrenado con audio conversacional real, puede reflejar sesgos de los hablantes y contextos presentes en el corpus.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero el modelo base Qwen3-ASR-0.6B puede tener sus propias condiciones que conviene verificar.
- El tamaño del repo (3,0 GB) incluye los pesos safetensors y los GGUF; la descarga completa no es necesaria si solo se usa una cuantización.
- No se documenta soporte de tool calling, agentes ni otras capacidades más allá de la transcripción.
- La información sobre el número exacto de horas de entrenamiento está truncada en la model card disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kuln4/ziryab-lite
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo Ziryab (1,7B) y demo: https://huggingface.co/spaces/mpterk/ziryab
- Articulo sobre construccion y evaluacion: https://huggingface.co/spaces/kuln4/ziryab-article
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Modelo MoulSot v0.3: https://huggingface.co/atlasia/moulsot.v0.3
- Modelo Voxtral Mini Realtime Arabic: https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-Arabic
