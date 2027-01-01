# kabcnd/Kenzan-Qwen3Next-80B-DodecaEdge-GGUF

## Resumen

Kenzan-Qwen3Next-80B-DodecaEdge-GGUF es una cuantización GGUF orientada a Apple Silicon (Metal) del modelo Qwen3-Next-80B-A3B-Instruct en su variante "abliterated" (sin rechazo) publicada por mradermacher, redistribuida por el usuario kabcnd bajo el nombre "Kenzan". El modelo subyacente es un Mixture-of-Experts (MoE) de 80.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token ("A3B"), lo que permite inferencia en equipos con 24 GB de memoria unificada pese al tamaño nominal del modelo.

La ficha técnica se centra en la distribución GGUF: pesos cuantizados con matrices de importancia (imatrix) para uso en llama.cpp con backend Metal, con soporte declarado de decodificación especulativa. El repositorio ocupa 20,4 GB y requiere acceso restringido (gated) en Hugging Face, lo que implica aceptar condiciones antes de la descarga.

Su relevancia práctica radica en que permite ejecutar un MoE de 80B en hardware de consumo Apple Silicon con 24 GB, algo inviable con modelos densos del mismo tamaño. El modelo base está entrenado principalmente en inglés y ruso según los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, inferida del nombre Qwen3-Next-80B-A3B y de los tags del repositorio |
| Parámetros totales | 79.674.391.296 (~79,7B) |
| Parámetros activos | ~3B (según la nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | GGUF cuantizado con imatrix; niveles concretos (Q4_K_M, Q5_K_M, etc.) no especificados en los metadatos |
| Idiomas soportados | Inglés (en), ruso (ru) |
| Licencia | mitnc-1.0 (etiquetada como "other" en los tags) |
| Formato de pesos | GGUF (biblioteca: gguf, compatible con llama.cpp) |
| Tamaño del repositorio | 20,4 GB |
| Modelo base | mradermacher/Huihui-Qwen3-Next-80B-A3B-Instruct-abliterated-GGUF |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Qwen3-Next-80B-A3B, un Mixture-of-Experts con ~80B parámetros totales y ~3B activos por token. Esta relación de activación (~3,7 %) es la que hace viable su ejecución en memoria unificada de 24 GB: solo una fracción de los expertos se evalúa en cada paso de decodificación. Los tags del repositorio indican soporte de decodificación especulativa en el entorno llama.cpp/Metal, técnica que acelera la generación al predecir varios tokens con un modelo borrador y verificarlos en paralelo con el modelo principal.

La variante "abliterated" procede de un proceso de modificación de pesos (abliteración de direcciones de rechazo) aplicado sobre la versión Instruct de Qwen3-Next-80B-A3B, lo que reduce los comportamientos de negativa del modelo. Los datos de entrenamiento del modelo original (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada, y la cuantización GGUF con imatrix es un proceso posterior de compresión que no altera el entrenamiento sino la precisión numérica de los pesos.

## Capacidades

- Generación de texto conversacional en formato instruct.
- Razonamiento y respuesta multi-turno (pipeline text-generation con etiqueta conversational).
- Capacidades de código y matemáticas propias de la familia Qwen3-Next (no detalladas en los metadatos).
- Soporte de decodificación especulativa en llama.cpp con backend Metal.
- Ejecución en Apple Silicon con ~24 GB de memoria unificada.
- Capacidades multilingües limitadas a inglés y ruso según los metadatos.
- Variante abliterated: menor tendencia a rechazar peticiones.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Tool calling / function calling: no confirmado en la información proporcionada.
- Soporte de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac con 24 GB de RAM unificada: el modelo se ejecuta vía llama.cpp con backend Metal y ofrece un MoE de 80B con ~3B activos por token, lo que mantiene la velocidad de un modelo de ~3B dentro de una ventana de 24 GB.
- Generación de texto en inglés y ruso para tareas de redacción y traducción asistida: los dos idiomas declarados cubren escenarios bilingües concretos sin depender de servicios en la nube.
- Prototipado de agentes conversacionales sin censura de rechazo: la variante abliterated permite evaluar comportamientos de modelo con menor tasa de negativas en entornos de investigación controlados.
- Investigación sobre cuantización gguf con imatrix: el repo sirve como referencia para estudiar el impacto de la cuantización en un MoE de 80B con decodificación especulativa.
- Inferencia con decodificación especulativa en Apple Silicon: útil para medir aceleraciones reales de throughput en Metal frente a decodificación estándar.
- Despliegue offline para entornos sin conexión: al ser un GGUF autodescargable tras aceptar la gate, se puede ejecutar localmente sin API externa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio GGUF ocupa 20,4 GB, por lo que se requiere al menos ~24 GB de memoria unificada (Apple Silicon) o VRAM equivalente para cargar los pesos junto con el contexto.
- Hardware objetivo: Apple Silicon con Metal (los tags incluyen apple-silicon y metal, 24gb); Mac con 24 GB de memoria unificada es el mínimo indicado por la nomenclatura del repo.
- GPUs NVIDIA/AMD: no confirmado en los metadatos; llama.cpp puede ejecutar GGUF en CUDA/Ollama, pero el repo está optimizado para Metal.
- GPUs de datacenter (A100, H100) no son necesarias por el bajo número de parámetros activos (~3B), aunque no hay datos de rendimiento específicos.
- Opciones de despliegue: llama.cpp (principal), Ollama (compatible con GGUF), endpoints compatibles.
- Decodificación especulativa soportada, según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kenzan-Qwen3Next-80B-DodecaEdge-GGUF | ~79,7B | ~3B | No disponible | mitnc-1.0 | GGUF | Variante abliterated, optimizada para Metal 24 GB |
| mradermacher/Huihui-Qwen3-Next-80B-A3B-Instruct-abliterated-GGUF (modelo base declarado) | ~80B | ~3B | No disponible | No disponible | GGUF | Fuente de la cuantización, también abliterated |
| Qwen3-Next-80B-A3B-Instruct (modelo original de Qwen) | ~80B | ~3B | No disponible | No disponible | safetensors/GGUF | Versión instruct sin abliteración, no verificada en esta búsqueda |

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga, lo que puede impedir el uso automatizado en pipelines.
- La variante abliterated modifica el comportamiento del modelo respecto al Instruct original; puede aumentar respuestas inapropiadas o reducir la adherencia a directrices de seguridad.
- Licencia mitnc-1.0 (etiquetada como "other" en los tags): no está claro si permite uso comercial sin condiciones adicionales; conviene revisar el texto completo antes de producción.
- Idiomas limitados a inglés y ruso según los metadatos; no se declara soporte de español.
- La cuantización GGUF con imatrix introduce pérdida de precisión numérica frente a los pesos originales en fp16/bf16.
- No hay benchmarks publicados en la información disponible; no se puede verificar el rendimiento real frente a modelos similares.
- La longitud de contexto máxima no está documentada en este repositorio.
- El tamaño del repo (20,4 GB) y la naturaleza MoE requieren verificar la memoria disponible en el sistema antes del despliegue.
- Riesgo de alucinación inherente a todos los modelos de lenguaje; no hay evaluación específica documentada.
- Sesgos conocidos: no documentados en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kabcnd/Kenzan-Qwen3Next-80B-DodecaEdge-GGUF
- Modelo base: https://huggingface.co/mradermacher/Huihui-Qwen3-Next-80B-A3B-Instruct-abliterated-GGUF
