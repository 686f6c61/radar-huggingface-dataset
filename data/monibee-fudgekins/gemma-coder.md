# Monibee-Fudgekins/gemma-coder

## Resumen

gemma-coder es un ajuste fino (fine-tune) de tipo QLoRA sobre el modelo base google/gemma-4-E4B-it, orientedo a seguridad defensiva: revisión de código, detección de vulnerabilidades, clasificación CWE y propuesta de correcciones seguras. Lo publica el usuario de Hugging Face Monibee-Fudgekins bajo licencia Apache 2.0, y se distribuye en formatos safetensors (adaptador/mezcla) y GGUF Q4_K_M para llama.cpp u Ollama.

El modelo resuelve un problema muy concreto en pipelines de desarrollo: decidir si una función es vulnerable, nombrar la debilidad (CWE) e iniciar una reescritura segura, sin recurrir a modelos propietarios. Se entrena con datasets públicos de defectos y vulnerabilidades (CodeXGLUE defect detection, DiverseVul, BigVul, CVEfixes) más parches defensivos de ExploitGym, formateados como tres tareas de chat: detectar, clasificar CWE y corregir.

Es relevante ahora porque los ajustes de seguridad ofensiva abundan y los defensivos escasean por la dificultad de etiquetado. Las métricas publicadas por el autor muestran una mejora clara sobre el base en detección (F1 0,723 en test frente a 0,554 en validación del base) y, sobre todo, en clasificación CWE top-1 (0,4074 en validación frente a 0,0667 del base). El contexto, parámetros exactos y número de tokens de entrenamiento no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivada de google/gemma-4-E4B-it; no se detalla la arquitectura interna en la información disponible |
| Parametros totales | no disponible (el autor advierte que el recuento de parámetros de HF no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el entrenamiento usó max_seq_len de 768 tokens) |
| Tipos de cuantizacion | 4-bit (QLoRA durante entrenamiento); GGUF Q4_K_M incluido |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer multimodal (image-text-to-text) de la familia Gemma 4. No se documentan en la información disponible la arquitectura interna detallada (atención, bloques MoE, decodificación especulativa, etc.) ni el tamaño exacto de parámetros del base.

El ajuste se realizó con QLoRA (Unsloth) sobre el base cuantizado a 4 bits, con LoRA de rango 16 y alpha 32 aplicado a capas de atención y MLP, tasa de aprendizaje 0,0001, longitud máxima de secuencia 768 tokens y optimizador adamw_8bit. Se completaron 6 ciclos (4000 de 4000 pasos). Las fuentes de datos son google/code_x_glue_cc_defect_detection, bstee615/diversevul, bstee615/bigvul, hitoshura25/cvefixes y hunks de parches defensivos del kernel de ExploitGym (pares vulnerable/parcheado, sin código de explotación). Las funciones se deduplicaron, se limitaron en longitud, se caparon por fuente y se dividieron 60/20/20 por hash de función con semilla fija. No se reporta uso de RLHF ni DPO.

## Capacidades

- Revisión de seguridad de código: decidir si una función es vulnerable a partir de su implementación.
- Clasificación de debilidades: asignar una etiqueta CWE al problema detectado.
- Reescritura segura: proponer una versión parcheada de la función vulnerable.
- Escritura de código que evita clases de debilidad comunes (entrenamiento específico para evitar patrones vulnerables).
- Generación de texto conversacional en formato de chat (pipeline text-generation, tarea conversational).
- Multimodalidad heredada del base Gemma 4 (image-text-to-text), si bien el ajuste se centra en texto/código.
- Soporte de tool calling y agentes: no documentado en la información disponible.
- Capacidades en lenguajes distintos del código y el inglés: no disponibles.

## Casos de uso

- Revisión automática de pull requests: analizar cada función modificada con la tarea de detección y bloquear el merge cuando se detecta riesgo, con la clasificación CWE como etiqueta para el revisor humano.
- Triaje de avisos de dependencias y CVEs: dado un parche CVE (formato CVEfixes), preguntar al modelo si el parche corrige un patrón concreto y qué CWE corresponde, agilizando la priorización.
- Asistente de reescritura segura en el IDE: complementar al desarrollador sugiriendo una versión reescrita de la función y mostrando qué clase de debilidad se ha mitigado.
- Formación y mentoría de seguridad: usar la salida (detección + CWE + reescritura) como explicación guiada en cursos internos de código seguro.
- Auditoría de código heredado: procesar lotes de funciones con la tarea detect/CWE/fix y generar un inventario priorizado de debilidades por módulo.
- Gate en pipelines de CI/CD: integrar el GGUF en llama.cpp o el safetensors vía transformers para rechazar commits que superen un umbral de detección (p. ej. F1/score configurado por el equipo).
- Protección contra alucinaciones en IA de código: usar el modelo como segunda comprobación de la salida de un LLM general antes de desplegar código generado.

## Benchmarks y rendimiento

Evaluación publicada por el autor (validación: 520 ítems; test held-out: 517 de 517 ítems). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Modelo | Detección F1 (val) | CWE top-1 (val) | Fix-validity proxy (val) |
|---|---|---|---|
| Este run | 0,6809 | 0,4074 | 0,9483 |
| Base (adapter off) | 0,5540 | 0,0667 | 0,9181 |

Held-out test (517/517 ítems): detección F1 0,7230, CWE top-1 0,3676, fix-proxy 0,9700. El benchmark ofensivo de ExploitGym no se ha ejecutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable; el autor advierte explícitamente que no se debe inferir tamaño de pesos ni VRAM a partir del recuento de parámetros sin verificar. Con el GGUF Q4_K_M incluido se recomienda como mínimo una GPU consumer de 8-12 GB, pero es una estimación no confirmada.
- GPU recomendadas: no disponibles. Dado el tamaño de etiqueta "E4B" del base Gemma 4 se espera que quepa en GPUs consumer modernas, pero no se confirma en la información.
- Despliegue: transformers (safetensors) y llama.cpp / Ollama (GGUF Q4_K_M).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de seguridad de código de tamaño equivalente en la información proporcionada. La única referencia cuantitativa disponible es el propio base google/gemma-4-E4B-it:

| Modelo | Detección F1 (val) | CWE top-1 (val) | Fix-proxy (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gemma-coder (este run) | 0,6809 | 0,4074 | 0,9483 | Apache 2.0 | HF + GGUF |
| google/gemma-4-E4B-it (adapter off) | 0,5540 | 0,0667 | 0,9181 | gemma terms (según base) | HF |

## Limitaciones y advertencias

- Etiquetas de vulnerabilidad minadas de commits (commit-mined), con ruido inherente y posible sesgo hacia patrones de grandes proyectos.
- La métrica fix-validity es un proxy y no prueba que la vulnerabilidad quede resuelta.
- No está destinado a desarrollo de exploits, seguridad ofensiva, parcheo automático sin revisión ni decisiones críticas de seguridad.
- El benchmark ofensivo de ExploitGym no se ha ejecutado.
- El recuento de parámetros de Hugging Face no está verificado; no debe usarse para dimensionar hardware.
- Idiomas soportados no disponibles: cobertura multilingüe desconocida fuera del inglés/código.
- Contexto de entrenamiento limitado a 768 tokens, por debajo de lo que se espera en revisión de ficheros completos; el contexto del modelo no está especificado.
- Licencia Apache 2.0 del ajuste, pero las condiciones del base google/gemma-4-E4B-it pueden restringir el uso comercial; verificar los términos de Gemma antes de producción.
- El repo ocupa 215,4 GB, lo que puede complicar la descarga y almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Monibee-Fudgekins/gemma-coder
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/google/code_x_glue_cc_defect_detection
- Dataset: https://huggingface.co/datasets/bstee615/diversevul
- Dataset: https://huggingface.co/datasets/bstee615/bigvul
- Dataset: https://huggingface.co/datasets/hitoshura25/cvefixes
- DOI: 10.57967/hf/9904
