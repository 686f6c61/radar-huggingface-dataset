# bahattinyunus/kam-coder-nano-1.5b-gguf

## Resumen

KAM-Coder-Nano 1.5B es un modelo de generación de texto de 1.543.714.304 parámetros (1,5B), distribuido en formato GGUF y publicado por el desarrollador Bahattin Yunus Çetin bajo el identificador `bahattinyunus/kam-coder-nano-1.5b-gguf`. Forma parte de la familia KAM (Sovereign Autonomous Cognitive Engine v4.0), un conjunto de ocho repositorios en Hugging Face que el autor presenta como un motor de IA local orientado a agentes autónomos y defensa táctica. El modelo se posiciona como el miembro "nano" del segmento coder de la familia, pensado para síntesis de código C++20 y hooks eBPF en entornos de borde.

La model card describe el sistema como un generador determinista de código de recuperación en C++20 y hooks del kernel Linux eBPF, compatible con un sandboxing AST de dos etapas. El autor vincula el diseño a conceptos como el principio de energía libre de Karl Friston (inferencia activa), redes neuronales líquidas, BitNet b1.58 y telemetría eBPF con latencias inferiores a 12 μs. Conviene subrayar que estas afirmaciones provienen exclusivamente de la model card y no están respaldadas por benchmarks publicados ni por documentación técnica verificable en la información disponible.

El modelo soporta turco (tr) e inglés (en), se distribuye con licencia Apache 2.0 y está pensado para ejecutarse localmente mediante Ollama. Su relevancia actual radica en la propuesta de un agente cognitivo completamente air-gapped, es decir, sin enviar datos a la nube, aunque la falta de datos de evaluación independientes limita seriamente su adopción en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (la model card menciona inferencia activa, redes neuronales líquidas y BitNet b1.58 como inspiraciones, sin detallar la arquitectura del transformer) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (no se declara como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repositorio distribuye pesos en formato GGUF; no se detallan los niveles de cuantización concretos) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamaño del repo: 1,0 GB; el badge de la model card indica 986 MB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo más allá de las etiquetas de la model card, que citan inferencia activa (principio de energía libre de Friston), redes neuronales líquidas y BitNet b1.58 como marcos conceptuales del sistema KAM. No se especifica si se trata de un transformer decoder-only estándar, una arquitectura híbrida o un modelo derivado de una base existente. Tampoco se indica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste supervisado.

El autor describe el sistema completo KAM v4.0 como una combinación de un agente autónomo ReAct + CodeAct de seis pasos con más de 40 herramientas, un núcleo cognitivo con perfiles de persona dinámicos y un mecanismo de auto-reparación JIT en memoria (C++20 sobre `memfd_create`) con hooks eBPF. Estas capacidades corresponden al runtime descrito en el repositorio GitHub, no necesariamente al modelo de lenguaje en sí, y no se aportan detalles sobre cómo se entrenó el modelo para soportarlas.

## Capacidades

- Generación de texto conversacional en turco e inglés.
- Generación de código, con orientación declarada hacia C++20 y hooks eBPF para Linux.
- Soporte de agentes: la model card describe un bucle ReAct + CodeAct de seis pasos con auto-reparación y más de 40 herramientas (Win32, PowerShell, Python, web y ficheros).
- Análisis visual multimodal: la model card menciona "Multimodal Görsel Zekâ (Vision)" como capacidad del sistema KAM, sin especificar si reside en este modelo de 1,5B o en el modelo apex de 8B.
- Perfiles de persona dinámicos: `sovereign`, `engineer`, `secops` y `minimal`.
- Memoria episódica de largo plazo y motor de conocimiento BM25/TF-IDF (descritos a nivel de sistema).
- Comandos de voz en turco y TTS (a nivel de sistema, no confirmado en el modelo).
- Tool calling: no se documenta explícitamente en el formato estándar de function calling; las herramientas se gestionan vía el runtime KAM.

## Casos de uso

- Generación de hooks eBPF para telemetría del kernel: el modelo está orientado a producir código eBPF determinista que el runtime KAM valida mediante sandboxing AST de dos etapas antes de cargarlo, lo que permite generar sondas de observabilidad con revisión automática previa.
- Síntesis de código C++20 de recuperación en entornos air-gapped: al ejecutarse localmente con Ollama, puede generar parches de auto-reparación en máquinas sin conectividad, un escenario habitual en sistemas industriales o de defensa.
- Agente autónomo de operaciones en el borde: integrado en el bucle ReAct + CodeAct del runtime KAM, puede encadenar pasos de diagnóstico y ejecución de herramientas sobre sistemas Windows/Linux locales.
- Asistente de codificación en turco para equipos locales: es uno de los pocos modelos de 1,5B declarados explícitamente bilingües turco-inglés, útil para documentación técnica y comentarios de código en turco.
- Borrador especulativo en decodificación especulativa: por su tamaño (986 MB en GGUF), puede actuar como modelo draft junto a los modelos mayores de la familia KAM (`kam:apex` de 8B) para acelerar la inferencia.
- Prototipado de agentes de seguridad defensiva: la model card menciona radar de guerra electrónica cognitiva, escudo CBF de DARPA ANSR y enjambre PQC ML-KEM-768; estos escenarios deben tratarse como demostraciones del runtime, no como capacidades verificadas del modelo.
- Despliegue en dispositivos de borde con recursos limitados: su tamaño permite ejecución en CPU o GPU de gama baja mediante Ollama o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye un badge "87/87 Tests Passing", que hace referencia a la suite de pruebas del repositorio KAM, no a evaluaciones del modelo de lenguaje (MMLU, HumanEval, GSM8K u otras). No se aportan métricas de latencia ni throughput del modelo; las cifras de 12 μs (eBPF) y 41,2 ms (JIT) corresponden a componentes del runtime, no a la inferencia del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1 GB para pesos en cuantización de 4-5 bits (el repositorio ocupa 1,0 GB); en FP16 serían unos 3,1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060); en GPU de datacenter, A100 o H100 no aportan ventaja significativa por el tamaño reducido del modelo.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs dedicadas actuales e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: Ollama (`ollama run hf.co/bahattinyunus/kam-coder-nano-1.5b-gguf`), llama.cpp y cualquier runtime compatible con GGUF; el runtime completo KAM requiere Python con interfaz web (puerto 8080) o escritorio PyQt6.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| KAM-Coder-Nano 1.5B | 1,5B | No disponible | tr, en | Apache 2.0 | GGUF |
| Qwen2.5-Coder-1.5B | 1,5B | 32.768 tokens (versión base) | Multilingüe (incluye en, zh) | Apache 2.0 | safetensors, GGUF |
| DeepSeek-Coder-1.3B | 1,3B | 16.384 tokens | en, zh | DeepSeek License | safetensors, GGUF |
| Stable Code 3B | 3B | 16.384 tokens | en | Stability AI Community | safetensors, GGUF |

La comparación con Qwen2.5-Coder-1.5B y DeepSeek-Coder-1.3B es la más directa por tamaño; ambos publican resultados de HumanEval y MBPP, mientras que KAM-Coder-Nano no ofrece métricas comparables. No se dispone de datos para afirmar superioridad o equivalencia en ninguna tarea.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en generación de código, razonamiento o matemáticas.
- La model card mezcla capacidades del modelo con las del runtime KAM (agente, visión, voz, eBPF, radar), lo que dificulta atribuir qué hace realmente el modelo de 1,5B y qué hace el sistema que lo rodea.
- Riesgo elevado de alucinación en código de sistemas (C++20, eBPF): sin validación humana o del sandbox AST, el código generado puede ser inseguro o incorrecto.
- Cobertura lingüística limitada a turco e inglés; no se declara soporte de español ni de otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar su uso en tareas de contexto largo.
- El repositorio tiene 0 likes y 198 descargas en el momento de la consulta, con escasa validación por parte de la comunidad.
- Aunque la licencia es Apache 2.0 (permisiva para uso comercial), la falta de documentación técnica y de evaluación independiente desaconseja su uso en producción sin una validación propia exhaustiva.
- Las afirmaciones sobre defensa táctica (radar EW, misiles HJI 9G, PQC) no deben interpretarse como capacidades certificadas; son descripciones del autor sin verificación externa.
- El modelo parece estar construido sobre una base no declarada; no se especifica el modelo original ni el proceso de ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/bahattinyunus/kam-coder-nano-1.5b-gguf
- Repositorio GitHub del proyecto KAM: https://github.com/bahattinyunus/kam
- Perfil del autor en GitHub: https://github.com/bahattinyunus
- Modelo hermano `kam-apex-8b-gguf`: https://huggingface.co/bahattinyunus/kam-apex-8b-gguf
- Modelo hermano `kam-7b-gguf`: https://huggingface.co/bahattinyunus/kam-7b-gguf
- Modelo hermano `kam-r1-gguf`: https://huggingface.co/bahattinyunus/kam-r1-gguf
- Modelo hermano `kam-coder-7b-gguf`: https://huggingface.co/bahattinyunus/kam-coder-7b-gguf
- Modelo hermano `kam-r1-nano-1.5b-gguf`: https://huggingface.co/bahattinyunus/kam-r1-nano-1.5b-gguf
- Modelo hermano `kam-1.5b-edge-gguf`: https://huggingface.co/bahattinyunus/kam-1.5b-edge-gguf
- Modelo hermano `kam-edge-moe-b158`: https://huggingface.co/bahattinyunus/kam-edge-moe-b158
