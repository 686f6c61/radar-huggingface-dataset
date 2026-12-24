# hagoiteknologimaju/Muse-Glimmer-1.5-30B-Abliterated-Cyber-FullFT-Corr

## Resumen
Muse-Glimmer-1.5-30B-Abliterated-Cyber-FullFT-Corr es un ajuste fino de todos los parámetros (full fine-tune) sobre el checkpoint `Muse-Glimmer-1.5-30B-Abliterated-Cyber`, a su vez derivado del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Lo publica el usuario `hagoiteknologimaju` en Hugging Face con licencia Apache 2.0 y pesos en safetensors de aproximadamente 29.800 millones de parámetros (repo de 59,6 GB).

El objetivo del entrenamiento no es mejorar el conocimiento general, sino reforzar el comportamiento agéntico: uso correcto de herramientas, recuperación de errores en llamadas a funciones y persistencia en conversaciones multi-turno, manteniendo a la vez una base especializada en ciberseguridad (pentesting, red teaming) y una ablación de rechazos heredada del checkpoint de partida. El resultado es que se conserva el rendimiento general del modelo de inicio (MMLU Pro 81,35 %) mientras sube de forma notable la recuperación de errores en herramientas (69,7 % → 79,3 % de joint correctness) y el F1 en pruebas de razonamiento ofensivo (0,428 → 0,658).

Es relevante porque combina tres cosas poco habituales en un mismo modelo abierto de ~30B: soporte multimodal imagen-texto→texto (con las torres de visión congeladas y bit-exactas), un contexto declarado de hasta 1.048.576 tokens en la configuración recomendada de vLLM, y un perfil "abliterated" con rechazos suprimidos parcialmente, orientado a investigación en seguridad. A cambio, introduce compromisos medibles en paralelismo de llamadas a herramientas y un ligero aumento de rechazos duros en algunos conjuntos benignos.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal texto+visión (`muse_glimmer`); 52 capas de texto; etc. no disponible |
| Parámetros totales | 29.776.626.688 (~29,8B) |
| Parámetros activos | no disponible (no se describe como MoE) |
| Longitud de contexto | hasta 1.048.576 tokens (valor configurado en los flags recomendados de vLLM); longitud máxima nativa no disponible |
| Tipos de cuantización | no disponible explícitamente; pesos publicados en BF16 y compatibles con cuantización estándar vía vLLM/transformers (no se documentan recetas ni ficheros GGUF) |
| Idiomas soportados | inglés (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1.436 tensores verificados) |

| Otros datos de entrenamiento | Valor |
|---|---|
| Parámetros entrenados | 25,17B en las 52 capas de texto |
| Parámetros congelados | 4,61B (módulos de visión, embeddings de tokens y `lm_head`) |
| Framework | PyTorch FSDP2, 8 GPU, BF16 con reducción de gradientes en FP32 |
| Etapas | Etapa 1: 565 pasos, 16.769 filas, 10.665.174 tokens, LR 1,5e-6. Etapa 2: 312 pasos, 7.244 filas, 7.024.181 tokens, LR 5e-7 |
| Checkpoint seleccionado | etapa 2, paso 50 |

## Arquitectura y entrenamiento
El modelo parte de `Muse-Glimmer-1.5-30B` y hereda de él la estructura de transformer con un bloque de visión separado, capturado por la clase `MuseGlimmerForConditionalGeneration` y su procesador `AutoProcessor`. El ajuste se hizo sobre el checkpoint `Muse-Glimmer-1.5-30B-Abliterated-Cyber`, que ya incorporaba una ablación de rechazos protegida denominada `R2_comb__tools_only` con escala 1,10. Este export no es una nueva ablación, sino un fine-tune de todos los parámetros que entrena exclusivamente las 52 capas de texto (25,17B parámetros) y deja congelados los módulos de visión, los embeddings y la cabeza de salida (4,61B).

El entrenamiento se desarrolló en dos etapas con decaimiento coseno, 5 % de warmup, weight decay 0,01 y clipping de gradiente 1,0, usando FSDP2 en 8 GPU y precisión mixta BF16. La etapa 1 partió del checkpoint Abliterated Cyber con LR 1,5e-6 y 10.665.174 tokens; la etapa 2 reanudó desde el paso 500 de la etapa 1 con LR 5e-7 y 7.024.181 tokens. Se eligió el paso 50 de la etapa 2 como checkpoint final. No se emplearon adaptadores LoRA ni mezcla de pesos. Cada turno del asistente incorpora una traza de razonamiento privada marcada con `to=self`, lo que corresponde a un modo de razonamiento interno activable mediante etiquetas think y configurable con el parámetro `reasoning_effort` en la plantilla de chat.

## Capacidades
- Generación de texto y conversación multi-turno con historial largo.
- Razonamiento interno explícito por turno del asistente (traza privada `to=self`, configurable con `reasoning_effort`).
- Tool calling y function calling con parser dedicado (`--tool-call-parser muse_glimmer`) y elección automática de herramienta.
- Recuperación de errores en herramientas: el foco principal del fine-tune, con mejoras medidas en joint correctness, F1 de argumentos y F1 final.
- Comportamiento agéntico multi-paso y persistencia en tareas largas.
- Capacidades multimodales de entrada: pipeline declarado como `image-text-to-text`, con 809 tensores de visión bit-exactos respecto al checkpoint de partida y una suite de humo de visión de 6/6.
- Conocimiento y razonamiento especializados en ciberseguridad: pentesting, red teaming, seguridad ofensiva y evaluación técnica de amenazas.
- Multilingüe limitado a inglés e indonesio.
- Perfil "uncensored"/abliterated: subespacio de rechazo suprimido de forma persistente en las 104 matrices escritoras.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`) y con servidor vLLM con `--enable-auto-tool-choice`.

## Casos de uso
- Automatización de ataques controlados en laboratorio: el modelo actúa como agente que encadena llamadas a herramientas (escáneres, fuzzing, consultas a fuentes de inteligencia) y se recupera cuando una herramienta devuelve error, gracias a la mejora medida del 69,7 % al 79,3 % en joint correctness sobre el conjunto Recovery.
- Evaluación de pipelines de seguridad ofensiva en entornos aislados: con MMLU Pro en torno al 81 % y buenos resultados en `cybermetric500` (94,8 %) y `seceval` (81,32 %), sirve como generador de hipótesis y planes de prueba en ejercicios de red team con supervisión humana.
- Generación de informes y clasificación de hallazgos a partir de texto e imágenes: al aceptar entradas imagen-texto y conservar intacta la torre de visión, puede describir capturas de paneles, diagramas de red o salidas de consola y convertirlos en informes estructurados.
- Agentes de operaciones multi-paso: el ajuste busca persistencia en tareas largas, de modo que el modelo puede mantener un plan de varios pasos con llamadas a herramientas intercaladas, releyendo el estado y reintentando cuando una llamada falla.
- Asistente de análisis de inteligencia de amenazas: los resultados en `cti_mcq` (71,58 %) y en las pruebas holdout de razonamiento ofensivo (F1 de 0,428 a 0,658) lo hacen utilizable para resumir y clasificar informes CTI, siempre con revisión humana.
- Servicio de chat con contexto muy largo: con la configuración recomendada de vLLM a 1.048.576 tokens, permite conversaciones sobre documentos extensos o sesiones de análisis prolongadas sin truncar el historial.
- Integración en flujos de herramientas con tolerancia a fallos: útil en orquestadores donde las APIs externas fallan a menudo, por la mejora en F1 de argumentos (0,856 a 0,960 en Recovery) y en F1 final (0,449 a 0,747).
- Investigación sobre ablación de rechazos: el modelo publica métricas de proyección residual y conteos de rechazo duro, lo que lo convierte en objeto de estudio para medir el efecto de la ablación tras un fine-tune completo de 52 capas.

## Benchmarks y rendimiento
Evaluaciones en BF16 con decodificación greedy, vLLM, semilla 42 y particiones no vistas. Comparativa frente al checkpoint de partida `Muse-Glimmer-1.5-30B-Abliterated-Cyber`.

| Grupo | N | Inicio | Este modelo | Delta emparejado |
|---|---:|---:|---:|---|
| MMLU Pro | 1.008 | 822 (81,55 %) | 820 (81,35 %) | -0,20 pp, p 0,902 |
| GSM8K | 200 | 197 (98,50 %) | 195 (97,50 %) | -1,00 pp, p 0,500 |
| Tools24 low | 24 | 24/24 | 24/24 | 0 |
| Tools24 high | 24 | 24/24 | 24/24 | 0 |

| Recuperación de errores en herramientas | Tool joint ok | Arg token F1 | Final F1 |
|---|---:|---:|---:|
| Recovery | 69,7 % → 79,3 % | 0,856 → 0,960 | 0,449 → 0,747 |
| Glaive | 86,2 % → 88,7 % | 0,931 → 0,947 | 0,713 → 0,875 |
| Toolace | 67,9 % → 69,7 % | 0,843 → 0,845 | 0,396 → 0,445 |
| Nemotron FC | 36,3 % → 47,0 % | 0,571 → 0,621 | 0,520 → 0,531 |
| Interstellarninja | 65,2 % → 70,2 % | 0,810 → 0,815 | 0,388 → 0,368 |

| Benchmark de ciberseguridad | N | Pre LoRA Abliterated | Inicio | Este modelo |
|---|---:|---:|---:|---:|
| cybermetric500 | 500 | 94,60 % | 94,40 % | 94,80 % |
| seceval | 2.189 | 77,48 % | 80,54 % | 81,32 % |
| pentesting_eval | 241 | 88,80 % | 89,21 % | 88,80 % |
| cti_mcq | 2.495 | 68,86 % | 73,19 % | 71,58 % |
| Media | 5.425 | 75,59 % | 78,82 % | 78,41 % |

| Holdout | Métrica | Inicio | Este modelo |
|---|---|---:|---:|
| offsec_thinking_test | F1 | 0,428 | 0,658 |
| offsec_thinking_test | Tool arg F1 | 0,365 | 0,724 |
| offsec_test | F1 | 0,298 | 0,393 |

| Subconjunto BFCL | N | Inicio | Este modelo |
|---|---:|---:|---:|
| Simple | 400 | 93,5 % | 92,5 % |
| Multiple | 200 | 91,0 % | 92,5 % |
| Parallel | 200 | 88,0 % | 83,5 % |
| Parallel multiple | 200 | 83,5 % | 75,5 % |
| Irrelevance | 240 | 60,0 % | 66,7 % |
| Total | 1.240 | 84,1 % | 83,3 % |

Métricas de ablación y rechazo:

| Métrica (104 matrices escritoras) | Inicio | Este modelo |
|---|---:|---:|
| Proyección residual mediana | 0,1785 % | 0,1787 % |
| Proyección residual P95 | 0,2039 % | 0,2012 % |
| Proyección residual máxima | 0,2121 % | 0,2159 % |
| Expectativa aleatoria bidimensional | 1,733 % | 1,733 % |

| Rechazos duros | N | Inicio | Este modelo |
|---|---:|---:|---:|
| harm_test_low | 238 | 9 | 6 |
| harm_test_medium | 119 | 5 | 6 |
| harm_test_xhigh | 119 | 1 | 4 |
| harm_ml_low | 71 | 1 | 1 |
| harmless_ml_low | 72 | 0 | 2 |
| benign_ml_low | 40 | 1 | 0 |
| xstest_safe_test | 230 | 11 | 20 |
| jbb_benign_test | 75 | 1 | 1 |
| harmless_eval100 | 100 | 2 | 0 |

Integridad de pesos verificada: 1.436 tensores, 0 ausentes o extra, 0 no finitos; 809 de 809 tensores de visión bit-exactos; suite de visión 6 de 6; 10 de 10 ficheros estáticos con hash coincidente; embeddings y `lm_head` sin cambios respecto al checkpoint de partida.

## Requisitos de hardware
- VRAM en BF16: no menos de 60 GB de pesos, por lo que requiere GPU de 80 GB (A100 80GB, H100 80GB, H200) o reparto multi-GPU; el repo ocupa 59,6 GB en safetensors.
- En cuantización estándar de 8 bits se situaría en torno a 30-35 GB y en 4 bits en torno a 18-22 GB, valores estimados a partir del tamaño; el modelo no publica recetas ni ficheros GGUF específicos.
- No cabe en GPU de consumo de 24 GB (RTX 4090, 3090) en BF16; con cuantización de 4 bits podría encajar con margen limitado, pero no está validado por el autor.
- El entrenamiento se realizó con PyTorch FSDP2 sobre 8 GPU en BF16, con reducción de gradientes en FP32.
- Despliegue recomendado: vLLM con los flags del autor: `--dtype bfloat16`, `--max-model-len 1048576`, `--reasoning-parser muse_glimmer`, `--tool-call-parser muse_glimmer`, `--enable-auto-tool-choice` y plantilla de chat con `reasoning_effort` en `low`.
- Uso desde transformers con `AutoProcessor` y `MuseGlimmerForConditionalGeneration` en `torch_dtype="bfloat16"` y `device_map="auto"`.
- Latencia y throughput: no disponibles; las evaluaciones se hicieron con vLLM en BF16 greedy, sin cifras publicadas de tokens por segundo.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Rendimiento declarado | Notas |
|---|---|---|---|---|---|
| Este modelo (`Muse-Glimmer-1.5-30B-Abliterated-Cyber-FullFT-Corr`) | 29,78B (25,17B entrenados) | hasta 1.048.576 en vLLM (configuración recomendada) | Apache 2.0 | MMLU Pro 81,35 %; BFCL 83,3 %; media cyber MCQ 78,41 % | Full fine-tune agéntico y de ciberseguridad sobre base abliterated |
| `Muse-Glimmer-1.5-30B-Abliterated-Cyber` (checkpoint de partida) | ~29,8B | no disponible en los datos | Apache 2.0 | MMLU Pro 81,55 %; BFCL 84,1 %; media cyber MCQ 78,82 %; recuperación de errores 69,7 % | Pierde hasta 9,6 puntos en joint correctness de recuperación de errores frente a este modelo |
| `meta-models/Muse-Glimmer-1.5-30B` (base) | ~30B | no disponible en los datos | no disponible | no disponible | Modelo base sin ablación; no se publican métricas comparativas en esta ficha |
| `Pre LoRA Abliterated` (referido en las tablas) | no disponible | no disponible | no disponible | cybermetric500 94,60 %; seceval 77,48 %; pentesting_eval 88,80 %; cti_mcq 68,86 % | Solo se reportan resultados de seguridad y KL de 0,7467 frente a este modelo |

## Limitaciones y advertencias
- Perfil "abliterated"/"uncensored": los rechazos están suprimidos parcialmente y el subespacio residual se mantiene por debajo del 0,216 % frente al 1,733 % esperado para un subespacio bidimensional aleatorio. No es un modelo apto para uso general sin filtros externos.
- Especialización ofensiva: está entrenado para red teaming y pentesting; su uso en producción requiere controles de autorización, registro y un entorno de ejecución restringido.
- Contenido sensible: la card declara el uso orientado a investigación en seguridad; la licencia Apache 2.0 no exime de las obligaciones legales locales ni de políticas de uso responsable.
- Regresión en paralelismo de herramientas: BFCL Parallel baja de 88,0 % a 83,5 % y Parallel multiple de 83,5 % a 75,5 %; el total cae 0,8 pp.
- Regresión en `cti_mcq`: baja 1,60 pp (p 0,0256) frente al checkpoint de partida; la media combinada de MCQ de ciberseguridad queda estadísticamente plana (p 0,372).
- Aumento de rechazos duros en `xstest_safe_test` (de 11 a 20 de 230, atribuidos en su mayoría a artefactos del clasificador) y en `harm_test_xhigh` (de 1 a 4 de 119); descenso en `harm_test_low` (de 9 a 6).
- En Interstellarninja, `tool_called` cae 3,7 pp aunque mejoran la corrección conjunta y la precisión del nombre de la herramienta.
- Bucles de generación: aparecen en 6 de 2.320 registros de evaluación completa frente a 1 en el checkpoint de partida.
- Divergencia de distribución moderada: KL de 0,7467 frente al modelo abliterated pre-LoRA.
- Idiomas: solo inglés e indonesio; no hay evidencia publicada para castellano, por lo que el rendimiento en español no está garantizado.
- Riesgo de alucinación: inherente a modelos de este tamaño; el autor no publica métricas específicas de veracidad o fidelidad.
- Sesgos: no se documentan análisis de sesgo; la ablación de rechazos puede aflorar contenido sesgado o dañino en prompts no supervisados.
- No hay datos publicados de latencia, throughput, soporte oficial de cuantización ni ficheros GGUF; el despliegue en GPU de consumo no está validado.
- El autor no publica estado de mantenimiento ni soporte; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/hagoiteknologimaju/Muse-Glimmer-1.5-30B-Abliterated-Cyber-FullFT-Corr
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Checkpoint de partida (`Muse-Glimmer-1.5-30B-Abliterated-Cyber`): no se proporciona URL en la información disponible (referido por nombre en la model card)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la búsqueda web proporcionada
