# bsulivn/medgemma-2-E4B-pi-harness-adapter-stage-a

## Resumen

MedGemma 2 E4B Pi Harness Adapter (Stage A) es un adaptador LoRA de investigación publicado por el usuario bsulivn sobre el modelo médico `google/medgemma-2-E4B-it` de Google. Su objetivo no es mejorar las capacidades clínicas del modelo base, sino adaptarlo para que pueda operar como motor de razonamiento dentro de Pi, un harness de agente de código (`@earendil-works/pi-coding-agent` v1.5.2) con herramientas integradas de lectura, escritura, edición y ejecución de shell. El adaptador se entrenó para que el modelo emita llamadas de herramienta estructuradas y complete tareas agénticas sobre datos clínicos sintéticos en formato FHIR.

El adaptador emplea LoRA con rango 32 y alpha 64 sobre las siete proyecciones lineales de las 42 capas del decodificador de texto, dejando congelados los torres de visión y audio. Se entrenó localmente en un Apple M4 Pro de 48 GB con `mlx-lm` sobre 328 trayectorias verificadas y sin fuga de test, y se distribuyen pesos tanto en formato PEFT de Hugging Face como en formato nativo MLX para Apple Silicon. El repositorio ocupa 0,6 GB y acumula 48 descargas y 3 likes en el momento de la consulta.

La relevancia de esta ficha es doble: por un lado, documenta un experimento reproducible de adaptación de un modelo médico a un harness agéntico concreto; por otro, sus propios resultados muestran que el ajuste estático mejora el uso estructurado de herramientas pero no resuelve el razonamiento clínico ni la verbosidad del modo thinking. Es, por tanto, un artefacto de investigación, no un componente listo para producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only multimodal (Gemma 4 / MedGemma 2 E4B); visión y audio congelados |
| Parametros totales | No disponible para el adaptador; 69,76 M de parámetros entrenables (0,94 % del total) |
| Parametros activos | No disponible (el modelo base no se describe como MoE en la información proporcionada) |
| Longitud de contexto | No disponible de forma explícita; la evaluación usa un techo controlado de 12 288 tokens (`max_tokens=12288`) frente a la línea base de 4K |
| Tipos de cuantizacion | Pesos base en 8-bit MLX (`nativ-community/medgemma-2-E4B-it-8bit`); el adaptador se distribuye en safetensors PEFT y en formato MLX |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `health-ai-developer-foundations` (HAI-DEF Terms of Use de Google); tag `license:other` |
| Formato de pesos | safetensors (PEFT) y pesos MLX nativos en subcarpeta `mlx/` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y `lora_alpha=64` (escala 2,0) con dropout 0,05, aplicado a `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` en las 42 capas del decodificador de texto del modelo base. Las torres de visión y audio permanecen congeladas, de modo que el entrenamiento afecta únicamente a la ruta de texto. El modelo base utilizado es una cuantización MLX de 8 bits verificada bit a bit contra `google/medgemma-2-E4B-it`, con coincidencia exacta de `text_config` y `chat_template.jinja`.

El conjunto de entrenamiento consta de 328 ejemplos (37 de validación), agrupados por tarea y sin fuga hacia el test: 108 trayectorias Pi verificadas sobre el split de train de MedCalc-Bench-Verified (muestreo por rechazo, enfoque Python-first, con dos notas PMC solapadas con el test oficial detectadas y excluidas), 76 tareas FHIR sintéticas disjuntas con pacientes `SYN1xxxx` que cubren los 10 arquetipos de MedAgentBench, y 35 ejemplos de preservación de MedQA generados on-policy por el propio E4B. El enmascaramiento de pérdida se aplicó solo a los turnos del asistente, incluyendo las etiquetas think de Gemma 4 y las llamadas de herramienta, con verificación token a token y cero discrepancias. La optimización se realizó con `mlx_lm.lora`, 180 iteraciones y tamaño de lote efectivo 4, en un Apple M4 Pro de 48 GB.

## Capacidades

- Generación de texto y razonamiento clínico en inglés sobre el modelo base MedGemma 2 E4B.
- Emisión de llamadas de herramienta estructuradas compatibles con el parser `gemma4` de `mlx-lm` y con el harness Pi (`read`, `bash`, `edit`, `write`).
- Ejecución de tareas agénticas multi-paso sobre datos FHIR: ventanas de laboratorio de 24 h, guardarraíles condicionales (por ejemplo, magnesio), tendencias de glucosa y cierre explícito con `FINISH([...])`.
- Cálculo clínico asistido sobre el conjunto de 55 calculadoras de MedCalc-Bench Verified.
- Preservación de conocimiento médico de libro cerrado (MedQA) tras el ajuste.
- Capacidades multimodales heredadas del modelo base (visión y audio), aunque no entrenadas por el adaptador.
- Modo thinking heredado del base, con etiquetas think; el adaptador no reduce su verbosidad según los resultados publicados.
- Sin soporte multilingüe declarado: solo inglés.

## Casos de uso

- Investigación en harness agénticos médicos: el adaptador sirve para estudiar cómo un modelo pequeño (E4B) se comporta al operar herramientas de shell y edición dentro de Pi, comparando su tasa de éxito frente al modelo base sin adaptar y frente a un techo de 12K tokens.
- Automatización de tareas FHIR sintéticas: permite prototipar flujos que consultan ventanas de laboratorio de 24 h, aplican guardarraíles condicionales y emiten un cierre JSON estructurado, útil para validar pipelines de agentes antes de tocar datos reales.
- Evaluación de metodologías de fine-tuning: al publicar pesos PEFT y MLX junto con el conjunto de 328 trayectorias y las pruebas McNemar pareadas, sirve como referencia reproducible para comparar SFT estático frente a RL online (el autor sugiere AsyncGRPO como siguiente paso).
- Reproducción en Apple Silicon: al incluir pesos MLX nativos, permite ejecutar el adaptador en un M4 Pro de 48 GB con `mlx_lm.server`, sin GPU dedicada, para experimentos de laboratorio.
- Estudio de olvido catastrófico: los guardarraíles de MedQA (200) y PubMedQA (200) permiten medir si un ajuste agéntico degrada el conocimiento médico de libro cerrado del modelo base.
- Detección de alucinaciones de herramienta en chat plano: el conjunto de 20 pruebas de "Plain-Chat Tool Hallucinations" sirve para validar que el adaptador no inventa llamadas a herramientas cuando la conversación no lo requiere.
- Prototipado de asistentes de cálculo clínico: aunque el rendimiento en MedCalc es limitado (48,0 % frente al 54,0 % del techo sin adaptar), el adaptador puede usarse para estudiar estrategias Python-first en calculadoras médicas.

## Benchmarks y rendimiento

Todas las ejecuciones se realizaron dentro de Pi v1.5.2 vía `mlx_lm.server` (`mlx-lm 0.32.2`, parser `gemma4`), con muestreo recomendado por Google (`temp=1.0`, `top_p=0.95`, `top_k=64`, timeout de 300 s). El autor compara la línea base de 4K, un techo controlado sin adaptar de 12K y el adaptador LoRA bajo el mismo techo de 12K.

| Benchmark / guardarraíl | Google publicado (test completo) | E4B 4K base | E4B 12K techo | E4B Pi LoRA (12K) | Delta vs. techo 12K (McNemar p) | Referencia 26B-A4B 12K |
|---|---|---|---|---|---|---|
| MedAgentBench (30 tareas FHIR) | 53,3 % / 86,3 % | 16/30 (53,3 %) | 19/30 (63,3 %) | 21/30 (70,0 %) | +6,7 pp (p = 0,75; +6 / −4) | 27/30 (90,0 %) |
| MedCalc-Bench Verified (50 tareas) | 59,1 % / 72,8 % | 23/50 (46,0 %) | 27/50 (54,0 %) | 24/50 (48,0 %) | −6,0 pp (p = 0,45; +2 / −5) | 32/50 (64,0 %) |
| Agéntico combinado (80 tareas) | — | 39/80 (48,8 %) | 46/80 (57,5 %) | 45/80 (56,3 %) | −1,3 pp (p = 1,00; +8 / −9) | 59/80 (73,8 %) |
| Guardarraíl de olvido: MedQA (200) | — | — | 121/200 (60,5 %) | 122/200 (61,0 %) | +0,5 pp | — |
| Guardarraíl de olvido: PubMedQA (200) | — | — | 84/200 (42,0 %) | 79/200 (39,5 %) | −2,5 pp | — |
| Alucinaciones de herramienta en chat plano (20) | — | — | 0/20 | 0/20 | 0 | — |

El autor destaca una mejora de +16,7 pp sobre el E4B publicado y +6,7 pp sobre el techo de 12K en MedAgentBench, concentrada en tareas con cobertura FHIR sintética densa (`task4` pasó de 3/9 a 8/9; `task5` alcanzó 3/3), con reducción de errores `missing_finish` de 5 a 3 y cero errores de parseo JSON o de herramienta. En cambio, el SFT estático no mejoró el cálculo clínico (48,0 % frente a 54,0 %) ni redujo la mediana de tokens de salida (1.776,5 frente a 1.657,0), y el autor sugiere RL online con AsyncGRPO para esa parcela.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador añade 69,76 M de parámetros entrenables sobre un base E4B cuantizado en 8 bits, por lo que el peso dominante es el del modelo base.
- GPU recomendadas: no se documentan GPUs dedicadas; el entrenamiento y la evaluación se realizaron en un Apple M4 Pro de 48 GB.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el adaptador se distribuye con pesos MLX nativos orientados a Apple Silicon.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 en la evaluación) con `mlx_lm.server` y parser `gemma4`; pesos PEFT estándar para cargar con la librería `peft` sobre el modelo base.
- Latencia y throughput: no disponibles; la evaluación usa timeout de 300 s por ejecución y reporta medianas de tokens de salida (1.776,5 en MedCalc para el adaptador frente a 1.657,0 del techo sin adaptar).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MedAgentBench (30) | MedCalc-50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MedGemma 2 E4B Pi LoRA (este) | 69,76 M entrenables sobre E4B | 12K en evaluación | 21/30 (70,0 %) | 24/50 (48,0 %) | HAI-DEF | Hugging Face (PEFT + MLX) |
| google/medgemma-2-E4B-it (base sin adaptar) | E4B | 4K base / 12K techo | 19/30 (63,3 %) con techo 12K | 27/50 (54,0 %) con techo 12K | HAI-DEF | Hugging Face |
| Referencia 26B-A4B 4-bit (profesor) | 26B (A4B) | 12K | 27/30 (90,0 %) | 32/50 (64,0 %) | No disponible | No disponible |

La comparativa se limita a los tres sistemas medidos en la model card; no se aportan datos de otros adaptadores médicos comparables.

## Limitaciones y advertencias

- No validado para diagnóstico, tratamiento ni atención al paciente; es un artefacto de investigación sobre tareas sintéticas y splits públicos de entrenamiento.
- Licencia HAI-DEF de Google: el uso comercial está sujeto a los términos de Health AI Developer Foundations y a las condiciones del modelo base; conviene revisarlos antes de cualquier despliegue.
- Solo inglés; no hay soporte multilingüe declarado.
- El SFT estático no mejora el cálculo clínico en MedCalc-Bench Verified (48,0 % frente a 54,0 % del techo sin adaptar) y no reduce la verbosidad del modo thinking.
- Las mejoras en MedAgentBench no alcanzan significación estadística con la muestra de 30 tareas (McNemar p = 0,75); deben interpretarse como indicio, no como evidencia robusta.
- Ligero deterioro en PubMedQA (−2,5 pp) y dependencia de la cobertura sintética FHIR: las ganancias se concentran en los arquetipos vistos durante el entrenamiento.
- Riesgo de alucinación clínica y de herramienta inherente al modelo base; el guardarraíl de chat plano reporta 0/20, pero la muestra es pequeña.
- El adaptador está acoplado a una versión concreta del harness Pi (v1.5.2) y al parser `gemma4` de `mlx-lm` 0.32.2; cambios de versión pueden alterar el comportamiento.
- La evaluación se realizó sobre pesos MLX de 8 bits, no sobre el modelo en precisión completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bsulivn/medgemma-2-E4B-pi-harness-adapter-stage-a
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- Cuantización MLX 8-bit usada: https://huggingface.co/nativ-community/medgemma-2-E4B-it-8bit
- Harness Pi: https://github.com/earendil-works/pi
- Términos HAI-DEF: https://developers.google.com/health-ai-developer-foundations/terms
- Dataset MedCalc-Bench-Verified: https://huggingface.co/datasets/nsk7153/MedCalc-Bench-Verified
- Dataset MedQA-USMLE-4-options: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Evaluación detallada: `EVALUATION.md` en el repositorio del modelo
