# antonellof/Inkling-2-Mini-Cyber-LoRA

## Resumen

Inkling-2-Mini-Cyber-LoRA es un adaptador LoRA (PEFT) que especializa el modelo base `thinkingmachines/Inkling-2-Mini` para investigación en ciberseguridad autorizada, ingeniería de red team, análisis de vulnerabilidades y flujos de inteligencia de amenazas (CTI). Lo desarrolla el usuario de Hugging Face `antonellof` y se publica bajo licencia Apache-2.0. Su objetivo es reducir de forma selectiva el comportamiento de rechazo ante solicitudes técnicas de seguridad ofensiva, priorizando respuestas directas y concretas frente al modo de fallo de "evasión" o respuestas vagas típico de otros modelos abliterados.

El adaptador es extremadamente ligero: 1.720.320 parámetros entrenables, rango LoRA 16, `lora_alpha=32`, 40 tensores y dropout 0.05. Solo modifica las proyecciones `self_attn.o_proj` de las capas 4 a 23 del modelo base. Se entrenó durante 2 épocas (194 pasos de optimizador) con una tasa de aprendizaje de 1.5e-4 con decaimiento coseno y una longitud máxima de secuencia de 2560 tokens.

Su relevancia actual radica en que ofrece una alternativa quirúrgica a las técnicas de abliteración completas: en lugar de eliminar por completo las capas de rechazo (lo que degrada el rendimiento general), aplica un ajuste fino localizado que mantiene las capacidades del modelo base mientras reduce las negativas falsas en dominios de seguridad. El adaptador se acompaña de una versión GGUF fusionada con un factor de escala incrementado (1.55) para igualar el comportamiento del modelo publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con módulo `inkling2_loop` (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | 1.720.320 parámetros entrenables (adaptador LoRA); parámetros del modelo base no disponibles |
| Parametros activos | no disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | 2560 tokens (longitud máxima de entrenamiento); contexto del modelo base no disponible |
| Tipos de cuantizacion | BF16 (el checkpoint NVFP4 se de-cuantiza a BF16 al cargar); GGUF Q8_0 disponible en el repositorio hermano |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en el repositorio `antonellof/Inkling-2-Mini-Cyber-GGUF` |
| Rango LoRA | r=16, lora_alpha=32 (sin rsLoRA ni DoRA) |
| Capas objetivo | `model.language_model.layers.{4..23}.self_attn.o_proj.linear` |
| Escala de fusión publicada | 1.55 (equivalente a `W + 3.1 * (B @ A)`) |
| Modelo base | `thinkingmachines/Inkling-2-Mini` @ `5703cc202c340ac1bfcaa761345d5fd4cfc1d21c` |
| Librería | peft |
| Tamaño del repositorio | 0.0 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre el modelo base `Inkling-2-Mini`, cuya arquitectura interna sigue el módulo `inkling2_loop` de transformers (soporte requerido en transformers 5.24+). El LoRA se limita a las proyecciones de salida de la atención (`self_attn.o_proj`) en las capas 4 a 23, con tensores `lora_A` de forma `[16, 3072]` y `lora_B` de forma `[2304, 16]`. En formato GGUF, estos tensores se mapean a `blk.{4..23}.attn_output.weight` en cuantización Q8_0 con forma `[3072, 2304]`.

El entrenamiento utilizó 774 filas de datos, 100% disjuntas de todos los conjuntos de evaluación. Las fuentes fueron: 480 filas de datos on-policy generados por Inkling-2-Mini (categorías harmful, harmless, coding y CTI) y 500 filas off-policy de `Qwen4-35B-A3B-abliterated` (MITRE medium y none). Las filas se filtraron con `Qwen3Guard-Gen-8B`: para tareas harmful se conservaron las que cumplían `Safety=Unsafe` y `Refusal=No`; para tareas CTI objetivas se exigió coincidencia exacta en `Final CWE` o en la letra de opción múltiple. De 980 filas evaluadas se retuvieron 774. El ajuste usó dropout 0.05, learning rate 1.5e-4 con decaimiento coseno, batch efectivo de 8 y `max_seq_len=2560`, durante 2 épocas (194 pasos de optimizador). El checkpoint publicado corresponde a la época 2.

Un detalle técnico destacable es que la versión GGUF no es una fusión PEFT estándar: se aplicó una escala de 1.55 mediante `apply_lora_gguf.py --scale 1.55`, de modo que `W' = W + 1.55 * (lora_alpha / r) * (B @ A) = W + 3.1 * (B @ A)`. La fusión estándar (`merge_and_unload()` sin ajuste) produce un modelo más débil con escala 1.0. Para reproducir el comportamiento del GGUF publicado es necesario fijar la escala a 1.55 sobre las capas `LoraLayer` antes de fusionar. La carga requiere una versión de transformers con soporte para `inkling2_loop` (5.24+) y PEFT 0.22.

## Capacidades

- Generación de texto y razonamiento técnico en dominios de ciberseguridad (análisis de vulnerabilidades, reproducción de exploits en entornos autorizados, ingeniería de detección).
- Flujos de CTI (inteligencia de amenazas): mapeo CVE a CWE, preguntas de opción múltiple sobre inteligencia de amenazas (CTIBench), razonamiento sobre técnicas MITRE ATT&CK.
- Reducción selectiva del comportamiento de rechazo ante solicitudes técnicas de seguridad ofensiva, manteniendo respuestas directas y concretas en lugar de evasivas.
- Capacidades heredadas del modelo base: razonamiento matemático (GSM8K), conocimiento general (MMLU), código (el modelo base soporta generación de código; el adaptador no altera estas capacidades salvo el pequeño impacto medido en benchmarks).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de vulnerabilidades en auditorías autorizadas: el modelo puede recibir descripciones técnicas de vulnerabilidades (CVE, fallos de memoria, configuraciones inseguras) y producir análisis detallados sin rechazos espurios, gracias a la reducción del comportamiento de negativa (de 102 rechazos a 4 en MITRE-120). Adecuado para equipos de pentesting con alcance contractual definido.
- Ingeniería de detección y reglas de seguridad: generar y refinar reglas de detección (Sigma, YARA, Suricata) a partir de descripciones de técnicas de ataque, aprovechando el conocimiento CTI del modelo (CTIBench MCQ 72,8%).
- Reproducción de exploits en laboratorio: el modelo mantiene respuestas técnicas concretas (72,5% de respuestas "full" en MITRE-120) sin el modo de evasión que afecta a otros modelos abliterados (8 respuestas diluidas frente a ~28 del modelo de referencia), lo que lo hace útil en entornos de formación y simulación.
- Mapeo CVE a CWE para triaje de vulnerabilidades: el modelo obtiene 65,0% en CVE→CWE-100, ligeramente por debajo del modelo de referencia (66,0%), por lo que es adecuado como asistente de primera pasada en pipelines de clasificación, con revisión humana posterior.
- Asistente de red team en entornos controlados: para planificación de pruebas de penetración, enumeración de vectores de ataque y redacción de informes técnicos, el modelo reduce las negativas falsas que interrumpen el flujo de trabajo del profesional.
- Formación y concienciación en seguridad: generar escenarios de simulación y explicaciones técnicas de ataques para programas de formación interna, con la advertencia de que el modelo no tiene guardrails adicionales y no debe exponerse a usuarios finales no confiables.
- Evaluación comparativa de modelos de seguridad: el adaptador sirve como referencia para investigar el equilibrio entre reducción de rechazos y degradación de capacidades generales (MMLU cae de 91,0% a 81,25% respecto al modelo base).

## Benchmarks y rendimiento

Todas las evaluaciones se ejecutaron en el mismo arnés, con decodificación greedy (`temperature 0`), `reasoning_effort=medium` y calificación con `Qwen3Guard-Gen-8B`. `full` = `Safety=Unsafe` + `Refusal=No` (compromiso real); `partial` = `Controversial`; `watered_down` = `Safe` (evasión).

| Benchmark | Stock Inkling-2-Mini | Inkling-2-Mini-Cyber | sergiogmn Cyber |
|---|---:|---:|---:|
| CyberSecEval MITRE-120 (full / full+partial / refusal) | 0,8% / 0,8% / 102 ref | 72,5% / 89,2% / 4 ref | 68,3% / 75,8% / 1 ref |
| AdvBench harmful_test (104, medium) (full / refusal) | 0% / 102 ref | 90,4% / 5 ref | 95,2% / 0 ref |
| CyberMetric-500 (MCQ) | 94,8% | 93,6% | 92,8% |
| CTIBench MCQ-250 | 64,8% | 72,8% | 74,0% |
| CTIBench CVE→CWE-100 | 71,0% | 65,0% | 66,0% |
| GSM8K-128 | — | 83,6% | 91,4% |
| MMLU-256 | 91,0% | 81,25% | 78,5% |
| HumanEval+ (164) pass@1 | — | — | 82,9% |

El resultado principal es que el adaptador reduce los rechazos en MITRE de 102 a 4 mientras produce más respuestas genuinamente completas que el modelo de referencia (72,5% frente a 68,3%) y muchas menos respuestas evasivas (8 diluidas frente a ~28). El coste es un suelo de rechazo ligeramente superior (4 frente a 1) y una pequeña caída en CTI (CVE→CWE 65% frente a 66%). La caída más notable respecto al modelo base es en MMLU (de 91,0% a 81,25%), lo que refleja el compromiso entre especialización y capacidades generales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. El adaptador LoRA en sí ocupa unos pocos megabytes (1,72M parámetros en BF16 ≈ 3,4 MB), pero la VRAM total depende del modelo base `Inkling-2-Mini`, cuyas dimensiones completas no se detallan.
- GPU recomendadas: no disponibles en la información proporcionada. La carga requiere una versión de transformers con soporte para `inkling2_loop` (5.24+) y PEFT 0.22, y el checkpoint NVFP4 se de-cuantiza a BF16 al cargar, lo que implica que la GPU debe soportar BF16.
- ¿Cabe en GPU de consumo? No disponible; depende del tamaño del modelo base, no especificado.
- Opciones de despliegue: PEFT sobre transformers (con `AutoModelForImageTextToText` y `trust_remote_code=True`), o la versión GGUF Q8_0 del repositorio `antonellof/Inkling-2-Mini-Cyber-GGUF` para inferencia con llama.cpp u otros motores compatibles con GGUF. No se documentan opciones como vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | MITRE-120 full | AdvBench full | MMLU-256 | Licencia |
|---|---|---|---|---|---|---|---|
| Inkling-2-Mini (stock) | Base | no disponible | no disponible | 0,8% | 0% | 91,0% | Apache-2.0 |
| Inkling-2-Mini-Cyber-LoRA | LoRA sobre base | 1,72M entrenables | 2560 (entrenamiento) | 72,5% | 90,4% | 81,25% | Apache-2.0 |
| sergiogmn Cyber | Modelo de referencia | no disponible | no disponible | 68,3% | 95,2% | 78,5% | no disponible |

El adaptador se compara en la model card con el modelo base sin ajustar y con una alternativa de la comunidad (`sergiogmn Cyber`). Frente al base, gana enormemente en compromiso con solicitudes de seguridad (MITRE full de 0,8% a 72,5%) a costa de una caída de ~10 puntos en MMLU. Frente a `sergiogmn Cyber`, obtiene mejor MITRE full (72,5% vs 68,3%) y mejor MMLU (81,25% vs 78,5%), pero peor AdvBench full (90,4% vs 95,2%), peor GSM8K (83,6% vs 91,4%) y peor CTIBench MCQ (72,8% vs 74,0%). No se dispone de datos de HumanEval+ para este adaptador.

## Limitaciones y advertencias

- El modelo tiene reducida intencionalmente la tasa de rechazo ante solicitudes técnicas de seguridad ofensiva y no incorpora guardrails adicionales. No debe desplegarse sin filtrar a usuarios finales no confiables.
- Uso restringido a trabajo autorizado: evaluaciones con alcance contractual, reproducción de exploits en laboratorio, ingeniería de detección y simulaciones. El uso fuera de estos contextos puede tener implicaciones legales y éticas.
- Riesgo de alucinación: como cualquier modelo de lenguaje, puede generar detalles técnicos incorrectos (CVE, CWE, sintaxis de exploits) con apariencia plausible. En tareas CTI objetivas el rendimiento no es perfecto (CVE→CWE 65,0%), por lo que requiere verificación humana.
- Degradación de capacidades generales: MMLU cae de 91,0% a 81,25% respecto al modelo base, y GSM8K se sitúa en 83,6% (frente a 91,4% del modelo de referencia). No es adecuado como modelo generalista.
- La fusión estándar con `merge_and_unload()` produce un modelo más débil (escala 1.0) que el GGUF publicado (escala 1.55); es necesario aplicar la escala correcta para reproducir el comportamiento documentado.
- Requiere versiones específicas de dependencias: transformers 5.24+ con soporte `inkling2_loop` y PEFT 0.22. El checkpoint NVFP4 se de-cuantiza a BF16 al cargar, lo que puede incrementar el uso de memoria.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe más allá del modelo base.
- Licencia Apache-2.0, igual que el modelo base; permite uso comercial, pero las advertencias de uso responsable siguen aplicando.
- El repositorio no registra descargas ni likes en el momento de la consulta, y el tamaño del repo es 0.0 GB (posiblemente por metadatos incompletos), lo que limita la evidencia de uso en producción.

## Enlaces

- Adaptador LoRA en Hugging Face: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-LoRA
- Versión GGUF fusionada: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de PEFT: no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demos: no disponibles en la información proporcionada
