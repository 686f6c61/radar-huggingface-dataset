# ICTNLP/LiveAct

## Resumen
LiveAct es un adaptador (LoRA más capa de proyección de audio) publicado por ICTNLP sobre el modelo base abierto openbmb/MiniCPM-o-4_5. Se trata de un modelo de voz a voz (speech-to-speech) full-duplex orientado a uso agéntico: escucha y habla de forma simultánea, delega tareas en herramientas externas de forma asíncrona e interrumpe la generación de inmediato cuando el usuario toma la palabra. El repositorio contiene únicamente los pesos del adaptador (0,4 GB), no el modelo completo, y se distribuye con licencia Apache 2.0.

La propuesta técnica combina adaptación en dos etapas sobre 1.082 horas de audio con fusión WiSE-FT (alpha = 0.85), un enfoque pensado para preservar la inteligencia general del modelo base mientras se incorporan habilidades full-duplex y de delegación de herramientas. En la evaluación Full-Duplex-Bench (FDB) v3.0 reportada por sus autores alcanza 62,0% Pass@1, 97,7% Tool F1, 100,0% Turn-Taking y 3,0% de interrupción temprana.

Es relevante ahora porque los sistemas de voz en tiempo real con agentes (llamada a funciones, interrupción barge-in, tolerancia a ruido de fondo) requieren adaptaciones específicas que normalmente implican reentrenar modelos grandes; LiveAct demuestra que un adaptador de bajo coste sobre un backbone de 8B puede cerrar buena parte de esa brecha frente a sistemas propietarios. Toda la información disponible se refiere a un único idioma de trabajo: inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) + capa de proyección de audio sobre harMneg MiniCPM-o-4_5; interfaz audio-to-audio full-duplex |
| Parámetros totales | No disponible (repositorio de 0,4 GB; el backbone se cita como 8B en la ruta del checkpoint) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (los pesos del adaptador se distribuyen en BF16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 (el uso del modelo base queda sujeto a la licencia de openbmb/MiniCPM-o-4_5) |
| Formato de pesos | safetensors (LoRA) y `.pt` (capa de proyección de audio) |

## Arquitectura y entrenamiento
LiveAct no es un modelo completo, sino un par de artefactos que se cargan sobre MiniCPM-o-4_5: un adaptador LoRA con rango r=64 y lora_alpha=128 aplicado a las proyecciones `q/k/v/o_proj`, `gate/up/down_proj` y `lm_head`, y una capa de proyección de audio adaptada (`audio_projection_layer.pt`, 41 MB). La capa LoRA ocupa unos 369 MB en BF16 y ambos componentes se han fusionado con WiSE-FT (Weight-Space Ensembling of Fine-Tuning) usando alpha = 0.85, técnica que interpola los pesos ajustados con los originales para reducir olvido catastrófico y mantener las capacidades generales de conversación.

El entrenamiento parte de 1.082 horas de habla en inglés mediante adaptación en dos etapas, pensada para habilitar delegación asíncrona de herramientas independiente del esquema (schema-agnostic), inmunidad a distractores acústicos y aborto instantáneo durante la intervención del usuario. El modo agéntico delega en un backend LLM externo compatible con la API de OpenAI, por lo que el adaptador se limita a la capa de voz y control de turnos. No se detallan en la información disponible la composición exacta del dataset, el número de tokens vistos ni el uso de RLHF o DPO.

## Capacidades
- Speech-to-speech full-duplex: entrada y salida de audio simultáneas con un reloj de 1 segundo en la demo.
- Turn-taking: gestión de turnos con turno de palabra reportado del 100,0% en FDB v3.0.
- Interrupción (barge-in): aborto instantáneo del habla del agente cuando el usuario interviene, con 3,0% de interrupciones tempranas medidas.
- Delegación asíncrona de herramientas con independencia del esquema (schema-agnostic), apoyándose en un LLM externo compatible con OpenAI.
- Inmunidad a distractores: robustez frente a ruido de fondo o habla irrelevante.
- Reconocimiento de voz integrado en el pipeline de demo (con Whisper large-v3 en el modo Gradio).
- Capacidades de proyección de audio ajustadas y pesos fusionados para preservar el comportamiento conversacional del base.
- Idiomas: exclusivamente inglés según la model card.

## Casos de uso
- Central de llamadas con atención en tiempo real: el modelo gestiona conversaciones de voz multi-turno permitiendo al usuario interrumpir en cualquier momento, lo que encaja con el 100% de turn-taking de la evaluación FDB v3.0.
- Asistente de voz para operaciones en manos libres: al ser full-duplex, puede escuchar instrucciones o ruido de fondo mientras emite respuestas habladas, útil en entornos como conducción o laboratorio.
- Enrutado de peticiones a agentes externos: el modo agéntico delega la resolución en un backend LLM (por ejemplo, Qwen o cualquier endpoint compatible con OpenAI), de forma que LiveAct actúa como interfaz de voz agnóstica respecto al modelo de razonamiento.
- Recepciones y agenda telefónica: con delegación a herramientas I devuelto en JSON, se integra en un calendario o CRM para citas, consultas de disponibilidad y confirmación por voz.
- Transcripción y trazabilidad de soporte: la demo exporta trazas JSON por unidad y una línea temporal estéreo usuario/agente, adecuada para auditar y revisar conversaciones atendidas.
- Investigación en interacción hablada: como adaptador ligero (0,4 GB) permite experimentar con protocolos full-duplex sobre un backbone congelado sin reentrenar el modelo completo.
- Prototipado de agentes de voz con barge-in: el modo Gradio y el CLI del repositorio permiten probar el comportamiento con backend configurable y Whisper para la transcripción.

## Benchmarks y rendimiento
Los únicos resultados publicados aparecen para Full-Duplex-Bench (FDB) v3.0 en modo agéntico end-to-end. Las cifras provienen de la model card; no se aportan comparativas numéricas con modelos concretos.

| Benchmark | Métrica | LiveAct |
|---|---|---|
| Full-Duplex-Bench v3.0 | Pass@1 | 62,0% |
| Full-Duplex-Bench v3.0 | Tool F1 | 97,7% |
| Full-Duplex-Bench v3.0 | Turn-Taking | 100,0% |
| Full-Duplex-Bench v3.0 | Early Interruption | 3,0% |

No se han publicado en la información disponible resultados de benchmarks adicionales como MMLU, HumanEval o GSM8K, ni comparativas cuantitativas frente a otros modelos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible la cifra exacta; el adaptador suma unos 0,4 GB sobre el modelo base, que la información disponible identifica como de 8B en la ruta del checkpoint (el modelo base pesa en orden de decenas de GB en BF16).
- La carga del ejemplo usa `torch.bfloat16` y `attn_implementation="sdpa"` sobre GPU (`model.eval().cuda()`).
- GPU recomendadas: no disponible en la información proporcionada; no hay listado de A100, H100 ni RTX.
- Si cabe en consumer GPU: no disponible.
- Opciones de despliegue: `transformers` + `peft` en carga programática; el repositorio incluye `demo/run_demo.py` (CLI) y `demo/app_gradio.py` (interfaz web en el puerto 7860). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiveAct | Adaptador sobre base 8B | No disponible | Full-duplex S2S agéntico | Apache 2.0 | Hugging Face + GitHub |
| openbmb/MiniCPM-o-4_5 | 8B (base) | No disponible | Modelo base multimodal y de audio | Licencia propia del base | Hugging Face |
| Otros modelos full-duplex abiertos | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Solo inglés según la model card; no se documentan capacidades multilingües.
- Depende de openbmb/MiniCPM-o-4_5 y de su licencia: los términos comerciales del base deben revisarse aparte del Apache 2.0 del adaptador.
- Requiere un backend LLM externo para el modo agéntico; su rendimiento depende de ese modelo y de la infraestructura.
- No se documentan sesgos conocidos, pero al ser un modelo de habla entrenado sobre datos mayoritariamente ingleses, es esperable sesgo de acento y de variedad dialectal; no disponible el detalle.
- Riesgo de alucinación: el backbone es un modelo de 8B y la información disponible no reporta evaluaciones de fidelidad factual.
- Las bajas cifras de la evaluación provienen de un único benchmark (FDB v3.0) y no hay medidas de latencia o consumo.
- El repositorio no incluye el modelo base: es necesario descargarlo y aplicar la capa de proyección y el LoRA en el orden documentado.
- No hay cifras de cuantización ni de despliegue optimizado (vLLM, TGI), lo que limita las estimaciones de coste de producción.

## Enlaces
- Hugging Face: https://huggingface.co/ICTNLP/LiveAct
- Modelo base: https://huggingface.co/openbmb/MiniCPM-o-4_5
- Paper (arXiv): https://arxiv.org/abs/2612.32383
- Repositorio GitHub: https://github.com/ictnlp/LiveAct
- Perfil del autor: https://scholar.google.com/citations?user=XwHtPyAAAAAJ&hl=zh-CN
- Contacto: guoshoutao@ict.ac.cn
