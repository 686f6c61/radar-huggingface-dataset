# himanvic/CodeMitra-4B-Hinglish-GGUF

## Resumen

CodeMitra-4B-Hinglish es un ajuste fino (fine-tuning) del modelo base `unsloth/Qwen3.5-4B`, desarrollado por Himanvic, orientado a tareas de programación y depuración de errores en hinglish romanizado (es decir, hindi escrito con alfabeto latino, sin emplear el silabario devanagari). El modelo se distribuye en formato GGUF y está pensado para ejecutarse en local, incluso en equipos modestos: portátiles con GPU de 4 GB de VRAM (RTX 3050 / 1650) o PCs con 8 GB de RAM.

El problema que aborda es concreto: ofrecer asistencia de código en un registro lingüístico natural para desarrolladores del subcontinente indio que mezclan inglés e hindi en su día a día, sin necesidad de conexión a internet ni de APIs de pago. Con 4.326.350.848 parámetros totales, se posiciona como una alternativa ligera frente a asistentes de código de mayor tamaño, priorizando la latencia baja y el despliegue offline.

La relevancia actual radica en su integración directa con herramientas de desarrollo locales: Ollama, la extensión Continue para VS Code y un cuaderno de demostración en Google Colab. El modelo hereda la arquitectura híbrida SSM de la familia Qwen3.5, lo que condiciona los requisitos de compatibilidad (Ollama v0.40 o superior).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con componentes SSM (familia Qwen3.5) |
| Parametros totales | 4.326.350.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la configuración de ejemplo en Continue usa 4096) |
| Tipos de cuantizacion | Q4_K_M (2,82 GB), Q8_0 (4,61 GB) |
| Idiomas soportados | en, hi (hinglish romanizado) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 8,1 GB); el modelo base se distribuye en safetensors |
| Modelo base | unsloth/Qwen3.5-4B |
| Creador | Himanvic |
| Fecha de creacion | 2026-12-10 |
| Dataset de ajuste | himanvic/CodeMitra-Hinglish-Coding-Sample |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-4B`, un transformer de la familia Qwen3.5 que incorpora tensores de estado híbrido SSM (la model card menciona explícitamente tensores como `blk.0.ssm_beta.weight`). Esta arquitectura híbrida es la razón por la que se exige Ollama v0.40 o superior: versiones anteriores no reconocen esos tensores y fallan al cargar el modelo. El ajuste fino se realizó con Unsloth, una biblioteca de entrenamiento optimizada en memoria, sobre el dataset propio `himanvic/CodeMitra-Hinglish-Coding-Sample`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card tampoco detalla la estrategia de ajuste (LoRA, QLoRA u otras), más allá de atribuir el proceso a Unsloth. La innovación destacable del modelo no está en la arquitectura, sino en el objetivo del ajuste: respuestas en hinglish romanizado estricto (sin devanagari) y una política explícita de rechazo cuando falta contexto para diagnosticar un error, en lugar de inventar una solución.

## Capacidades

- Generación de explicaciones de errores de programación en hinglish romanizado, con diagnóstico de la causa raíz y propuesta de corrección.
- Depuración de código en varios lenguajes: los ejemplos de la model card cubren C++ (segmentation faults por comparación signed/unsigned), CSS (Tailwind v4 y modo oscuro) y Python (FastAPI y el ciclo de vida `lifespan`).
- Explicación de estructuras de datos y algoritmos (DSA) paso a paso.
- Cobertura de stacks tecnológicos modernos según la model card (referidos como "2026 tech stacks").
- Modo de razonamiento por pasos heredado de Qwen3.5, activable o desactivable mediante el parámetro `think` (etiquetas think en la traza de razonamiento).
- Comportamiento anti-alucinación: cuando la consulta no incluye log de error ni fragmento de código, el modelo pide esos datos en lugar de improvisar una solución.
- Integración como asistente de chat, edición y aplicación de código en VS Code mediante la extensión Continue.
- Soporte de ejecución offline completa, sin llamadas a servicios externos.
- No se documentan capacidades de visión, audio, tool calling ni function calling.

## Casos de uso

- Asistencia de código offline en portátiles modestos: un estudiante con una RTX 3050 (4 GB de VRAM) puede ejecutar la cuantización Q4_K_M (2,82 GB) y obtener respuestas de depuración sin conexión, lo que encaja con el objetivo declarado del autor.
- Copiloto local en VS Code: mediante la extensión Continue y el proveedor Ollama, el modelo se configura con roles de chat, edición y aplicación, de modo que el desarrollador obtiene sugerencias y explicaciones dentro del editor sin enviar código a la nube.
- Depuración de errores en C++ y otros lenguajes compilados: el modelo identifica causas raíz típicas (por ejemplo, comparaciones entre enteros con signo y `size_t` sin signo) y devuelve el fragmento corregido, útil en sesiones de estudio o revisión rápida.
- Soporte a estudiantes indios que aprenden en hinglish: al responder en el registro lingüístico natural del alumno, reduce la fricción de traducción al explicar estructuras de datos, algoritmos y errores de compilación.
- Consultas sobre frameworks y herramientas modernas: los ejemplos de Tailwind CSS v4 (`@custom-variant`) y FastAPI (`lifespan`) muestran su utilidad para resolver dudas de migración de APIs obsoletas.
- Despliegue en entornos con recursos limitados o sin red: al ser un GGUF de menos de 5 GB, puede ejecutarse en un PC de 8 GB de RAM con CPU, lo que resulta adecuado para aulas, laboratorios o entornos air-gapped.
- Prototipado rápido de un asistente de código interno: el repositorio incluye un `Modelfile` y un cuaderno de Colab, lo que permite levantar una demo funcional en minutos para evaluar su viabilidad antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos; solo presenta ejemplos cualitativos de salida.

## Requisitos de hardware

- VRAM estimada: 2,82 GB para Q4_K_M y 4,61 GB para Q8_0, según los tamaños de fichero indicados por el autor.
- GPU recomendadas por el autor: RTX 3050 o GTX 1650 (4 GB de VRAM) para Q4_K_M; GPU con 8 GB o más de VRAM para Q8_0.
- CPU: 8 GB de RAM para Q4_K_M; 16 GB o más para Q8_0 (también en MacBook).
- Cabe en GPU de consumo: sí, en las gamas indicadas por el autor (RTX 3050, GTX 1650) y en equipos Apple con memoria unificada suficiente.
- Opciones de despliegue: Ollama (v0.40 o superior, obligatorio por los tensores SSM), extensión Continue para VS Code, `Modelfile` incluido en el repositorio y cuaderno de Google Colab.
- Latencia y throughput: no disponibles. El autor describe el modelo como de latencia baja en Q4_K_M, pero no aporta cifras.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparaciones oficiales con otros modelos en la información proporcionada. A continuación se comparan únicamente los parámetros estructurales conocidos frente al modelo base del que deriva:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| CodeMitra-4B-Hinglish | 4.326.350.848 | no disponible | en, hi (hinglish) | apache-2.0 | GGUF |
| unsloth/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | no disponible | safetensors |
| Alternativas de código de ~4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (asistentes de código de ~4B en hinglish) con los que establecer una comparación rigurosa.

## Limitaciones y advertencias

- El modelo está ajustado para responder en hinglish romanizado; es probable que su rendimiento en castellano, otros idiomas o incluso en hindi con devanagari sea inferior al de modelos generalistas, aunque no se aportan datos que lo cuantifiquen.
- Riesgo de alucinación: el autor implementa un comportamiento de rechazo cuando falta el log de error o el código, pero no se documenta ninguna evaluación sistemática de la tasa de alucinación.
- Sesgos conocidos: no documentados. Al estar entrenado sobre un dataset propio de temática de programación, puede presentar sesgos derivados de la composición de ese corpus, que no se detalla.
- Limitaciones de contexto: la longitud de contexto del modelo no se especifica; la configuración de ejemplo de Continue fija `contextLength: 4096`, lo que sugiere un uso práctico en torno a esa cifra, pero no confirma el máximo real.
- Compatibilidad estricta: requiere Ollama v0.40 o superior; versiones anteriores fallan al cargar los tensores SSM del modelo base.
- Licencia apache-2.0: permite uso comercial y modificación, pero conviene verificar las condiciones del modelo base `unsloth/Qwen3.5-4B` y del dataset de ajuste antes de un despliegue en producción.
- Madurez: el repositorio registra 6 descargas y 0 "likes" en el momento de la consulta, y no hay pipeline declarado; se trata de un proyecto reciente y de un único autor, sin validación externa publicada.
- No se documentan capacidades de tool calling, function calling ni uso agéntico, por lo que no debería asumirse su disponibilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/himanvic/CodeMitra-4B-Hinglish-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-4B
- Dataset de ajuste: https://huggingface.co/datasets/himanvic/CodeMitra-Hinglish-Coding-Sample
- Repositorio GitHub: https://github.com/himanvic/CodeMitra-4B-Hinglish
- Demo en Google Colab: https://colab.research.google.com/github/himanvic/CodeMitra-4B-Hinglish/blob/main/CodeMitra_4B_Hinglish_Demo.ipynb
- Página del autor: https://himanvic.pages.dev
- Vídeo de demostración: https://huggingface.co/himanvic/CodeMitra-4B-Hinglish-GGUF/resolve/main/CodeMitra-4B-demo.mp4
