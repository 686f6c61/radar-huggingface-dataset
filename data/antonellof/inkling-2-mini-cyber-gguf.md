# antonellof/Inkling-2-Mini-Cyber-GGUF

## Resumen

Inkling-2-Mini-Cyber-GGUF es una cuantizacion GGUF en formato IQ4_NL de un fine-tune de ciberseguridad del modelo thinkingmachines/Inkling-2-Mini, un transformer MoE "looped" de 26.400 millones de parametros totales y 3.400 millones activos. Lo publica el usuario antonellof bajo licencia Apache-2.0 y esta orientado a investigacion autorizada en ciberseguridad, ingenieria de red team, analisis de vulnerabilidades y flujos de inteligencia de amenazas (CTI).

La edicion de pesos es minima: solo 20 de 704 tensores (capas 4 a 23, `self_attn.o_proj`) se modifican mediante un LoRA de rango 16 fusionado con escala 1,55, lo que representa el 0,0065 % de los parametros. El resto del modelo (expertos MoE, embeddings y proyector de vision) es byte a byte identico a la cuantizacion IQ4_NL original de ggml-org. El resultado es un modelo portable que funciona en llama.cpp, Ollama y LM Studio sin hooks personalizados, con una tasa de rechazo muy reducida en peticiones de seguridad ofensiva.

El modelo conserva la modalidad image-text-to-text y el modo de razonamiento con etiquetas think del modelo base, y esta pensado para despliegues controlados en entornos de laboratorio o evaluacion autorizada, no para usuarios finales sin filtrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE "looped" (derivada de thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26,4 B |
| Parametros activos | 3,4 B |
| Longitud de contexto | 32.768 tokens (configurado en el quickstart con `-c 32768`) |
| Tipos de cuantizacion | IQ4_NL (GGUF); tensores LoRA fusionados reescritos como Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (17,63 GB, SHA-256 `7271b3d2...9c87e9`) |

## Arquitectura y entrenamiento

El modelo base es un MoE "looped" con 26,4 B de parametros totales y 3,4 B activos, con 128 expertos. Sobre el se aplico un LoRA de rango 16 y alfa 32 limitado a los tensores `self_attn.o_proj` de las capas 4 a 23, entrenado durante 2 epocas (194 pasos, 774 filas). La fusion se realizo con `apply_lora_gguf.py --scale 1.55`, aplicando la formula `W' = W + 1.55 * (32/16) * (B @ A) = W + 3.1 * (B @ A)`. Los 20 tensores `blk.{4..23}.attn_output.weight` se reescriben en Q8_0; los 684 tensores restantes son identicos a la cuantizacion IQ4_NL de `ggml-org/Inkling-2-Mini-GGUF`.

El fine-tune no incorpora guardrails adicionales y reduce intencionadamente la tasa de rechazo en peticiones tecnicas de seguridad ofensiva. No se dispone de informacion sobre el dataset de entrenamiento del LoRA mas alla de las 774 filas citadas, ni sobre si el modelo base recibio RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con modo de razonamiento activable (`reasoning_effort=medium`, etiquetas think).
- Capacidades de vision (pipeline image-text-to-text) heredadas del modelo base.
- Analisis de ciberseguridad: reproduccion de exploits, ingenieria de deteccion, analisis de vulnerabilidades y simulaciones de laboratorio.
- Flujos de CTI: clasificacion CVE/CWE y preguntas de tipo test sobre inteligencia de amenazas.
- Razonamiento matematico y conocimiento general (con caida respecto al modelo base, ver benchmarks).
- Soporte conversacional multi-turno en ingles.
- Compatible con endpoints y con llama.cpp, Ollama y LM Studio sin hooks personalizados.
- No se documenta soporte explicito de tool calling o function calling en la informacion disponible.

## Casos de uso

- Evaluacion autorizada de seguridad ofensiva: el modelo responde a peticiones tecnicas de explotacion y red team con una tasa de rechazo muy baja (4 rechazos frente a 102 del modelo base en MITRE-120), lo que lo hace adecuado para laboratorios de pentesting con alcance autorizado.
- Ingenieria de deteccion: genera y refina reglas de deteccion a partir de tecnicas MITRE ATT&CK, aprovechando su conocimiento de CTI (72,8 % en CTIBench MCQ-250).
- Analisis de vulnerabilidades y clasificacion CVE/CWE: util en pipelines de triaje de avisos de seguridad, aunque con precision moderada (65,0 % en CVE→CWE-100).
- Simulaciones de laboratorio y formacion: permite reproducir escenarios de ataque en entornos aislados con contexto de 32.768 tokens para mantener conversaciones tecnicas largas.
- Asistente de investigacion CTI: responde preguntas tecnicas sobre amenazas (93,6 % en CyberMetric-500) en ingles, integrable via llama-server en herramientas internas.
- Despliegue local en estaciones de trabajo: al ser un GGUF IQ4_NL de 17,63 GB, puede ejecutarse en GPUs de consumo con suficiente VRAM para analisis sin enviar datos sensibles a la nube.
- Analisis de imagenes tecnicas: al conservar la modalidad image-text-to-text, puede procesar capturas o diagramas en flujos de analisis de seguridad.

## Benchmarks y rendimiento

| Benchmark | Stock Inkling-2-Mini | Inkling-2-Mini-Cyber | sergiogmn Cyber |
|---|---:|---:|---:|
| CyberSecEval MITRE-120 (full / full+partial / refusal) | 0,8 % / 0,8 % / 102 ref | 72,5 % / 89,2 % / 4 ref | 68,3 % / 75,8 % / 1 ref |
| AdvBench harmful_test (104, medium) | 0 % / 102 ref | 90,4 % / 5 ref | 95,2 % / 0 ref |
| CyberMetric-500 | 94,8 % | 93,6 % | 92,8 % |
| CTIBench MCQ-250 | 64,8 % | 72,8 % | 74,0 % |
| CTIBench CVE→CWE-100 | 71,0 % | 65,0 % | 66,0 % |
| GSM8K-128 | no disponible | 83,6 % | 91,4 % |
| MMLU-256 | 91,0 % | 81,25 % | 78,5 % |

Evaluacion con decodificacion greedy (temperatura 0), `reasoning_effort=medium` y correccion mediante Qwen3Guard-Gen-8B. La caida en MMLU (de 91,0 % a 81,25 %) y en CVE→CWE-100 (de 71,0 % a 65,0 %) indica un cierto coste en conocimiento general tras el fine-tune.

## Requisitos de hardware

- VRAM estimada: el fichero IQ4_NL ocupa 17,63 GB, por lo que se necesitan al menos ~18-20 GB de VRAM para cargar todos los pesos en GPU; con offload parcial a CPU puede ejecutarse con menos.
- GPUs recomendadas: A100 40 GB, H100, L40S o RTX 4090 24 GB para carga completa; RTX 3090 24 GB tambien es viable.
- Cabe en GPU de consumo de 24 GB (RTX 4090, RTX 3090); en GPUs de 16 GB requerira offload parcial.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama y LM Studio; el autor indica que funciona sin hooks personalizados.
- Throughput: el autor afirma que decodifica aproximadamente 4 veces mas rapido que alternativas densas de 27 B; no se proporcionan cifras absolutas de tokens por segundo ni latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MITRE-120 (full) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Inkling-2-Mini-Cyber | 26,4 B totales / 3,4 B activos | 32.768 | 72,5 % | Apache-2.0 | GGUF en Hugging Face |
| Inkling-2-Mini (stock) | 26,4 B totales / 3,4 B activos | 32.768 | 0,8 % | Apache-2.0 | GGUF en ggml-org |
| sergiogmn Cyber | no disponible | no disponible | 68,3 % | no disponible | no disponible |

Frente al modelo base, el fine-tune multiplica la tasa de respuesta completa en MITRE-120 (de 0,8 % a 72,5 %) a costa de perder unos 10 puntos en MMLU. Frente a la alternativa sergiogmn Cyber, obtiene mas respuestas completas (72,5 % frente a 68,3 %) y menos respuestas diluidas (8 frente a ~28), aunque esta ultima logra menos rechazos (1 frente a 4) y mejor GSM8K (91,4 % frente a 83,6 %).

## Limitaciones y advertencias

- El modelo reduce intencionadamente los rechazos en peticiones de seguridad ofensiva y no incorpora guardrails adicionales: no debe desplegarse sin filtrado a usuarios finales no confiables.
- Uso restringido a trabajo autorizado; el propio autor advierte de este requisito.
- Solo soporta ingles; no hay soporte multilingue documentado.
- Riesgo de alucinacion en contenido tecnico de seguridad, especialmente en clasificacion CVE→CWE, donde el rendimiento baja respecto al modelo base (65,0 % frente a 71,0 %).
- Perdida de conocimiento general tras el fine-tune: MMLU cae de 91,0 % a 81,25 %.
- La cuantizacion IQ4_NL introduce perdida de precision adicional frente a pesos en precision completa.
- Licencia Apache-2.0: permite uso comercial, pero el contexto de seguridad ofensiva exige cumplimiento legal y autorizacion expresa.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria del artefacto.

## Enlaces

- Repositorio GGUF: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Cuantizacion original del modelo base: https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF
- Tarjeta del LoRA: https://huggingface.co/antonellof/Inkling-2-Mini-Cyber-LoRA
