# Ashish-Ranjan/qwen35-9b-system1-extract

## Resumen

`Ashish-Ranjan/qwen35-9b-system1-extract` es un checkpoint afinado (fine-tune) del modelo base `Qwen/Qwen3.5-9B`, publicado en Hugging Face por el usuario Ashish-Ranjan bajo licencia Apache 2.0. El modelo conserva la arquitectura y el tamaño del original (8.953.803.264 parámetros según los metadatos del Hub, es decir, aproximadamente 9.000 millones) y se distribuye en formato safetensors compatible con la librería `transformers`, con la etiqueta de arquitectura `qwen3_5_text`.

La model card publicada es extremadamente escueta: se limita a declarar la licencia, el modelo base y la librería, sin aportar información sobre el dataset de ajuste, los hiperparámetros, los objetivos de entrenamiento ni los resultados obtenidos. El nombre del repositorio sugiere un ajuste orientado a "extracción" con un enfoque de "sistema 1" (razonamiento rápido, sin cadena de pensamiento explícita), pero esta interpretación no está confirmada por documentación alguna del autor.

Por tanto, esta ficha describe lo que se puede verificar a partir de los metadatos y de las características conocidas del modelo base Qwen3.5-9B, y marca explícitamente como "no disponible" todo aquello que el autor no ha documentado. Es relevante para desarrolladores que quieran evaluar un checkpoint derivado de Qwen3.5-9B, pero debe tratarse con cautela en producción dada la ausencia de evaluación publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta Hub `qwen3_5_text`, derivada de Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9.000 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card (heredada del base Qwen3.5-9B, no confirmada) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors; no se publican GGUF ni AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El checkpoint se presenta con la etiqueta `qwen3_5_text`, lo que indica que reutiliza la pila de texto del modelo Qwen3.5-9B: un transformer decoder-only de aproximadamente 9.000 millones de parámetros. Los metadatos del Hub confirman el recuento exacto de pesos (8.953.803.264) y un tamaño de repositorio de 33,8 GB, coherente con pesos en precisión de 16 bits o superior. No se dispone de información sobre si el modelo base emplea atención lineal, decodificación especulativa u otras innovaciones, ni sobre su ventana de contexto nativa.

Respecto al proceso de ajuste, la model card no documenta nada: se desconoce el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF, DPO o SFT supervisado, y si el ajuste se centró en una tarea concreta de extracción de información. El nombre "system1-extract" sugiere un entrenamiento para producir respuestas directas (sin razonamiento extendido) orientadas a tareas de extracción, pero es una inferencia a partir del nombre y no un dato confirmado. Tampoco se indica si se congelaron capas, si se usó LoRA y se fusionaron los adaptadores, ni la tasa de aprendizaje empleada.

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3.5-9B.
- Presunta especialización en tareas de extracción de información (según el nombre del repositorio), no documentada.
- Presunto modo de respuesta directa tipo "sistema 1" (sin cadena de pensamiento explícita), no documentado.
- Soporte de tool calling / function calling: no disponible (no confirmado para este checkpoint).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el Hub no declara idiomas).
- Capacidades de visión o audio: no disponibles (la etiqueta es `qwen3_5_text`, solo texto).
- Modo thinking: no disponible; si el modelo base lo soporta, este checkpoint no lo documenta.

## Casos de uso

- Extracción de entidades y campos estructurados: si el ajuste cumple lo que sugiere su nombre, podría emplearse para convertir texto libre (correos, contratos, artículos) en JSON con campos predefinidos, aprovechando el tamaño de 9.000 M para mantener calidad en dominios especializados.
- Clasificación y etiquetado de documentos a escala: un modelo de 9.000 M cabe en una GPU de 24 GB en cuantización de 8 bits, lo que permite procesar lotes de documentos en pipelines internos de enriquecimiento de datos.
- Asistente conversacional de dominio cerrado: al derivar de Qwen3.5-9B, puede usarse como chatbot especializado si el ajuste se realizó sobre un corpus concreto, aunque requiere validación previa por la falta de evaluación publicada.
- Generación de resúmenes extractivos: el enfoque "extract" del nombre encaja con tareas de selección de fragmentos relevantes en informes largos, siempre que se valide empíricamente el comportamiento.
- Prototipado e investigación: útil como punto de partida para experimentos de ajuste adicional o para comparar con el modelo base en tareas de extracción, dado que la licencia Apache 2.0 permite modificarlo y redistribuirlo.
- Evaluación comparativa interna: sirve como candidato en pruebas A/B frente a Qwen3.5-9B original para medir si el fine-tune aporta mejoras en extracción, aunque el autor no publique métricas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de KV cache; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos, con margen para contexto; viable en GPUs de 16-24 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB de pesos; viable en GPUs consumer de 8-12 GB, aunque no se publican GGUF oficiales y habría que generarlos.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para producción en FP16; RTX 4090 (24 GB) o RTX 3090 para FP16 ajustado o 8 bits; RTX 4060 Ti 16 GB para 8 bits.
- Cabe en GPU consumer: sí, en RTX 4090/3090 en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: `transformers` (soporte nativo declarado), vLLM y TGI si la arquitectura `qwen3_5_text` está soportada por esas herramientas (no confirmado); llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `Ashish-Ranjan/qwen35-9b-system1-extract` | ~9.000 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) | Fine-tune sin documentación ni benchmarks |
| `Qwen/Qwen3.5-9B` (base) | ~9.000 M | no disponible | Apache 2.0 | Hugging Face (oficial) | Modelo original con model card y evaluación del autor |
| Alternativas de ~8-9 B (p. ej. Llama 3.1 8B, Mistral 7B) | 7.000-8.000 M | 8k-128k según modelo | Licencias variables (Llama community, Apache 2.0) | Hugging Face | Ecosistema maduro, cuantizaciones GGUF oficiales |

La comparación directa con el modelo base es la más relevante: este checkpoint no aporta métricas que demuestren una mejora sobre Qwen3.5-9B, por lo que en ausencia de evaluación debe asumirse un comportamiento equivalente o incierto.

## Limitaciones y advertencias

- Ausencia total de documentación: la model card no describe datos, método ni evaluación, lo que impide verificar la calidad del ajuste.
- Riesgo de olvido catastrófico: un fine-tune sobre un dataset no documentado puede degradar capacidades generales del modelo base (código, matemáticas, multilingüismo).
- Riesgo de alucinación: sin benchmarks ni evaluación humana publicada, no hay garantía sobre la fidelidad de las extracciones.
- Sesgos desconocidos: al no documentarse la composición del dataset de ajuste, no se pueden evaluar sesgos de género, raza, idioma o dominio.
- Idiomas no declarados: se desconoce si el ajuste conserva el multilingüismo del base o lo ha reducido a un solo idioma.
- Contexto no confirmado: no se especifica la ventana de contexto efectiva tras el ajuste.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el usuario asume toda la responsabilidad sobre el comportamiento del modelo.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación por la comunidad.
- Fecha de creación futura en los metadatos (2026-12-13), lo que obliga a verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Hugging Face: https://huggingface.co/Ashish-Ranjan/qwen35-9b-system1-extract
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
