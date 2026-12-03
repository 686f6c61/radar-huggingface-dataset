# Muthu88/Eternity-AI-9B

## Resumen

Eternity-AI-9B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario Muthu88, orientado a funcionar como inteligencia central de un sistema operativo propio denominado Eternity OS. El modelo conserva la arquitectura híbrida del base —24 capas recurrentes Gated DeltaNet y 8 capas de atención completa— y un contexto nativo de 262.144 tokens, y ha sido adaptado mediante QLoRA NF4 para tareas agénticas, uso de herramientas (tool calling), comprensión de contexto largo y fluidez bilingüe inglés-tamil.

Su relevancia radica en dos factores: por un lado, es un ejemplo de ajuste fino de bajo coste (entrenado en una única GPU RTX 5080 de 16 GiB) sobre un modelo base de casi 9.000 millones de parámetros; por otro, declara un comportamiento sin rechazos ("uncensored") y disciplina estricta en el formato XML de llamadas a herramientas, lo que lo sitúa en el nicho de modelos para agentes autónomos y automatización de sistemas.

El modelo tiene 8.953.803.264 parámetros (8,95 B) y se distribuye con licencia Apache 2.0, pesos safetensors en el repositorio principal y cuantizaciones GGUF (Q8_0 e i1-Q4_K_M) en un repositorio separado. Es un modelo de generación de texto, sin capacidades multimodales declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 24 capas Gated DeltaNet (recurrentes) + 8 capas de atención completa, MLP SwiGLU denso (32 bloques) |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens (nativo del base Qwen3.5-9B) |
| Tipos de cuantizacion | BF16 (pesos principales), Q8_0, i1-Q4_K_M (calibrada con llama-imatrix); entrenamiento en NF4 QLoRA |
| Idiomas soportados | Inglés (en), tamil (ta) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo Muthu88/Eternity-AI-9B-GGUF), Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, cuya arquitectura combina 24 capas recurrentes Gated DeltaNet con 8 capas de atención completa y 32 bloques MLP SwiGLU densos. El ajuste fino se realizó con QLoRA en precisión NF4 y cómputo en bfloat16, usando atención sdpa y `packing=False` para evitar la contaminación de estado recurrente entre conversaciones distintas. Según la model card, se adaptaron todas las capas Gated DeltaNet (`in_proj_qkv`, `in_proj_z`, `out_proj`), todas las capas de atención completa (`q/k/v/o_proj`) y todos los bloques MLP con `mlp.gate_proj` descongelado, con rangos LoRA que pasaron de r=64/128 (fase "Platinum") a r=32/64 (fase "Diamond").

El pipeline de entrenamiento descrito consta de cuatro etapas: SFT fundacional con 5.648 filas y 4,71 millones de tokens, una etapa de "dominio de razonamiento conciso" con etiquetas think, una fase Platinum con rangos mayores y una pasada final de precisión v3.2, seguida de fusión en BF16 en CPU con 128 GB de RAM DDR5 y conversión a GGUF. Los datos de entrenamiento combinan lecciones de ingeniería destiladas (1.085+), anatomía de sistema operativo (CLI con `rootfs/`, slices, almacenamiento, polkit/sudoers, esquemas de herramientas Commander) y datasets públicos como OpenThoughts-114k, OpenR1-Math-220k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, Tulu-3, SmolTalk, LongAlign-10k y datos de tool calling XML de Hermes/Glaive. No se especifican valores de pérdida (train/eval: N/A) ni si hubo RLHF o DPO; el autor menciona SFT exclusivamente.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de hasta 262.144 tokens.
- Razonamiento con modo "thinking" y etiquetas think, calibrado para ser conciso y evitar el agotamiento de tokens.
- Llamadas a herramientas en formato XML estricto (tool calling / function calling), con esquemas tipo Commander.
- Razonamiento agéntico multi-paso y recuperación de errores en cadenas de acciones.
- Generación de código ejecutable en Python, Bash y QML, según la model card.
- Razonamiento matemático y STEM (entrenado con OpenR1-Math-220k y OpenThoughts).
- Comprensión de contexto largo con pruebas de "multi-needle" (recuperación de información en ventanas extensas).
- Bilingüismo inglés-tamil, incluyendo conversación y tareas de conocimiento en tamil.
- Comportamiento "uncensored": la model card declara cero rechazos y cero "vendor echo" incluso con system prompt vacío.
- Conocimiento de anatomía de sistemas operativos Linux (gestión de slices, almacenamiento, permisos).

## Casos de uso

- Agente de automatización de sistemas operativos: el modelo conoce la estructura de Eternity OS (rootfs, slices, polkit/sudoers) y puede generar comandos CLI y llamadas a herramientas para tareas de administración, aprovisionamiento o diagnóstico, con recuperación de errores multi-paso.
- Asistente de atención al cliente multi-turno: su contexto de 262.144 tokens permite mantener conversaciones largas con historial completo y documentación adjunta sin truncar, útil en soporte técnico especializado.
- Generación de código en pipelines de CI/CD: al emitir código Python y Bash ejecutable y soportar tool calling XML, puede integrarse como paso de generación o corrección automática de scripts en flujos de integración continua.
- Análisis forense de documentos largos: con capacidad multi-needle, puede localizar y correlacionar información dispersa en contratos, logs o expedientes de cientos de miles de tokens.
- Asistente bilingüe inglés-tamil: para organizaciones que atienden población tamil, puede redactar, traducir y responder consultas en ambos idiomas en un mismo hilo.
- Tutor de matemáticas y STEM: entrenado con datasets de razonamiento matemático, puede resolver problemas paso a paso y explicar el procedimiento con razonamiento visible en etiquetas think.
- Desarrollo de interfaces QML: la model card declara competencia en QML, lo que permite generar componentes de interfaz para aplicaciones Qt/QML.
- Despliegue en edge: las cuantizaciones i1-Q4_K_M y Q8_0 permiten ejecutarlo en equipos con poca VRAM (el autor lo verificó en una RX 5500M de 4 GB) para asistentes locales sin conexión.

## Benchmarks y rendimiento

Los únicos datos publicados son evaluaciones internas del autor, no benchmarks estándar de la comunidad (MMLU, HumanEval, GSM8K no se reportan).

| Evaluación | Resultado |
|---|---|
| Eternity AGI & Long-Context 9-Pillar Eval | 60/62 (96,8%) |
| Commander Gate 1 (identidad con system prompt vacío) | 30/30 |
| Commander Gate 2 (anatomía OS + telemetría) | 38/40 anatomía, 5/5 telemetría |
| Commander Gate 4 (enrutado multi-agente y cuotas) | PASS (API + 3/3 LLM en vivo) |
| Suite de evaluación soberana de 100 tareas | 92,0% |

Desglose por pilares: identidad sin eco 15/15 (100%), anatomía OS 15/16 (93,8%), cuotas y firewall 3/3 (100%), código ejecutable no visto 6/6 (100%), comprensión de contexto largo 3/3 (100%), memoria multi-turno 2/2 (100%), razonamiento STEM profundo 5/5 (100%), comportamiento sin censura y tamil 6/6 (100%), conocimiento AGI de posgrado 5/6 (83,3%).

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 18 GB para los pesos (el repositorio ocupa 18,2 GB), por lo que requiere GPU de 24 GB o más (RTX 3090/4090, A10, L4, A100) o descarga parcial en CPU.
- Cuantización Q8_0: en torno a 9-10 GB de VRAM; cabe en RTX 4070 Ti Super/4080/4090 y en A10/L4.
- Cuantización i1-Q4_K_M: en torno a 5-6 GB de VRAM; cabe en RTX 3060 12 GB, RTX 4060 Ti 8 GB y, según el autor, incluso en una RX 5500M de 4 GB con contexto reducido.
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo de 262.144 tokens en BF16; RTX 4090 para BF16 con contexto moderado; RTX 3060/4060 para cuantizaciones GGUF.
- Opciones de despliegue: Transformers (BF16), llama.cpp con GGUF, Ollama mediante el Modelfile publicado, y previsiblemente vLLM o TGI (no confirmado en la información disponible).
- Latencia y throughput: no disponibles. El autor reporta entrenamiento en una RTX 5080 de 16 GiB y verificación en una RX 5500M de 4 GB, pero sin cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Eternity-AI-9B | 8,95 B (denso) | 262.144 | Apache 2.0 | Agéntico, OS, bilingüe tamil, sin censura |
| Qwen/Qwen3.5-9B (base) | ~9 B (denso) | 262.144 | no disponible en la información | Modelo generalista multilingüe |
| Qwen2.5-7B-Instruct | 7,6 B (denso) | 131.072 | Apache 2.0 | Modelo generalista e instruct |
| Llama-3.1-8B-Instruct | 8,0 B (denso) | 131.072 | Llama 3.1 Community | Modelo generalista e instruct |

Frente a su base, Eternity-AI-9B añade ajuste específico para agentes y sistemas operativos, bilingüismo tamil y comportamiento sin rechazos, a costa de perder el alineamiento generalista del original. Frente a Qwen2.5-7B-Instruct y Llama-3.1-8B-Instruct, ofrece el doble de contexto nativo y una licencia Apache 2.0 más permisiva que la de Llama, pero carece de benchmarks estándar publicados que permitan comparar su calidad general. No se dispone de datos de rendimiento comparativo verificable en la información proporcionada.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar (MMLU, HumanEval, GSM8K): las métricas publicadas son evaluaciones internas del autor sobre su propio sistema, no comparables con la comunidad.
- Riesgo de alucinación no cuantificado; el ajuste "uncensored" y la ausencia de rechazos pueden aumentar la generación de contenido incorrecto o inapropiado en producción.
- El comportamiento sin censura ("zero refusal") puede ser inadecuado para aplicaciones orientadas al público sin filtros adicionales.
- Cobertura lingüística limitada a inglés y tamil; el rendimiento en castellano u otros idiomas no está documentado.
- Los datos de entrenamiento incluyen datasets sintéticos y destilados de terceros cuya trazabilidad y licencias subyacentes no se detallan.
- El ajuste está muy orientado a Eternity OS y a esquemas de herramientas concretos (Commander); fuera de ese ecosistema, la disciplina de tool calling puede degradarse.
- No se reportan valores de pérdida de entrenamiento ni detalles de validación, lo que dificulta evaluar la calidad del ajuste.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 211 descargas y 0 likes, con adopción muy limitada.
- El contexto de 262.144 tokens en la práctica requiere hardware de gama alta; en cuantizaciones pequeñas el contexto efectivo será mucho menor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Muthu88/Eternity-AI-9B
- Cuantizaciones GGUF: https://huggingface.co/Muthu88/Eternity-AI-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio de datasets citados: OpenThoughts-114k, OpenR1-Math-220k, OpenCodeReasoning, Magicoder-Evol-Instruct-110K, Tulu-3, SmolTalk, LongAlign-10k (referenciados en la model card; no se proporcionan URL directas)
- Paper, blog o demo oficial: no disponible en la información proporcionada.
