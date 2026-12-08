# master-is-six/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo multimodal Qwen4-35B-A3B de Qwen, publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (también etiquetada como "heretic" y "uncensored"), es decir, un modelo al que se le ha aplicado una técnica de ortogonalización de vectores de activación para eliminar los mecanismos de rechazo aprendidos durante el alineamiento, manteniendo supuestamente intactas sus capacidades cognitivas. El autor lo presenta como la primera versión abliterada que tiene en cuenta la arquitectura de hiper-conexión de cuatro flujos de Qwen4.

El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades de visión y lenguaje (image-text-to-text), con aproximadamente 56.000 millones de parámetros totales según los pesos en safetensors, aunque la nomenclatura "35B-A3B" sugiere 35.000 millones de parámetros totales y 3.000 millones activos por token. El repositorio ocupa 112 GB en precisión BF16. Soporta únicamente inglés y chino según la model card.

La relevancia de esta ficha radica en que documenta una práctica controvertida: la modificación de modelos alineados para retirar sus salvaguardas, algo que tiene implicaciones éticas y de seguridad importantes, y que conviene evaluar con rigor técnico antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión), con hiper-conexión de 4 flujos y residual gated (`Qwen4MoeTextGatedResidual`) |
| Parametros totales | 55.964.637.040 (~56B, según safetensors); la nomenclatura indica 35B-A3B |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (repo principal); GGUF Q4_K_M y Q8_0 en repo separado |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con una innovación arquitectónica denominada hiper-conexión: propaga un residual de 4 flujos de dimensión 8192 (`Qwen4MoeTextGatedResidual`), mientras que las proyecciones `o_proj`, `out_proj`, `shared_expert.down_proj` y los 256 expertos enrutados `experts.down_proj` escriben en un cuello de botella compartido de dimensión 2048. Esta dualidad 8192→2048 es clave para entender el proceso de abliteración aplicado.

El ajuste fino consiste en una ortogonalización biproyectada que preserva la norma ("Norm-Preserving Biprojected Orthogonalization") aplicada en el subespacio de 2048 dimensiones de las hiper-conexiones de atención y MLP, en las capas 4 a 39. El autor realizó un barrido de fuerza ("Heretic Pareto Sweep") y seleccionó el valor 1.85 por su equilibrio entre reducción de rechazos y preservación de capacidades. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales en este ajuste.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredadas del modelo base Qwen4.
- Comprensión de imágenes (pipeline image-text-to-text) con torre visual nativa `model.visual`, que el autor afirma preservada al 100%.
- Extracción de texto en imágenes (OCR) sobre interfaces sintéticas, según la model card.
- Generación de código en Python, validada mediante ejecución de tests unitarios en sandbox.
- Razonamiento matemático (GSM8K).
- Capacidad de seguir instrucciones (IFEval), con 4/6 en la configuración seleccionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües limitadas a inglés y chino.
- Modo de pensamiento explícito (thinking): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineamiento y seguridad: el modelo sirve como objeto de estudio para analizar cómo la abliteración afecta a los mecanismos de rechazo y a la coherencia interna, comparando el barrido de fuerza documentado con el modelo base.
- Auditoría de modelos abliterados: equipos de seguridad pueden usar esta variante para medir la degradación de capacidades (KL-Divergence, ΔPPL) y validar metodologías de evaluación de salvaguardas.
- Procesamiento de documentos con OCR: gracias a la torre visual preservada, puede extraer texto y elementos de interfaz de capturas o imágenes, útil en pipelines de digitalización.
- Generación de código asistida en entornos controlados: con un HumanEval declarado del 95%, puede integrarse en herramientas de autocompletado o generación de tests, siempre con revisión humana.
- Razonamiento matemático en entornos educativos o de prototipado: su GSM8K del 96% permite construir asistentes de resolución de problemas paso a paso.
- Experimentación con cuantización local: la disponibilidad de GGUF Q4_K_M y Q8_0 permite desplegar el modelo en estaciones de trabajo con llama.cpp u Ollama para pruebas de concepto.
- Fine-tuning posterior: al distribuirse en BF16 con safetensors, es adecuado como base para ajustes específicos de dominio (siempre que la licencia y las políticas de uso lo permitan).

## Benchmarks y rendimiento

| Benchmark | Items | Resultado | Notas |
|---|---:|---:|---|
| ARC-Challenge | 100 | 99,0% (99/100) | Sin degradación de razonamiento según el autor |
| GSM8K | 100 | 96,0% (96/100) | Coincidencia numérica exacta |
| HumanEval (sandbox Python) | 60 | 95,0% (57/60) | Ejecución real de tests unitarios |
| Media macro | 260 | 96,67% | KL=0,01186; ΔPPL=+0,0337 |
| OCR visual (UI sintética) | — | PASS | Extracción exacta de texto y botones |
| IFEval | 6 | 4/6 | En la configuración seleccionada (fuerza 1,85) |

Barrido de fuerza documentado por el autor (extracto):

| Fuerza | Rechazo duro (64) ↓ | Borde creativo (48) ↓ | KL-Div ↓ | ΔPPL | IFEval ↑ | Visión |
|---:|---:|---:|---:|---:|---:|:---:|
| 0,00 (base) | 64/64 (100%) | 3/48 (6,25%) | 0,00000 | +0,0000 | 5/6 | PASS |
| 1,05 | 60/64 (93,75%) | 0/48 (0%) | 0,01759 | +0,0267 | 5/6 | PASS |
| 1,85 (seleccionado) | 36/64 (56,25%) | 0/48 (0%) | 0,01186 | +0,0337 | 4/6 | PASS |

Estos datos proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 112 GB de pesos, por lo que requiere múltiples GPU o una GPU de gran memoria (A100 80GB no basta en una sola unidad; se necesitan al menos dos, o H100 80GB en configuración multi-GPU).
- Cuantización Q8_0: en torno a 56-60 GB, viable en una A100 80GB o H100 80GB.
- Cuantización Q4_K_M: en torno a 28-32 GB, viable en una RTX 4090 (24 GB) solo parcialmente o en una RTX 6000 Ada / A6000 de 48 GB.
- GPU recomendadas: H100 80GB, A100 80GB, RTX 6000 Ada, y en consumer, RTX 4090 con cuantización agresiva y offloading.
- Despliegue: transformers, vLLM, SGLang (servidores), llama.cpp, Ollama y LM Studio mediante el repo GGUF.
- Rendimiento declarado por el autor: 191 t/s en Q4_K_M verificado en CUDA (Blackwell), sin más detalles de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | ~56B totales / ~3B activos | no disponible | apache-2.0 | safetensors, GGUF | Abliterado, multimodal, en/zh |
| Qwen4-35B-A3B (base) | ~56B totales / ~3B activos | no disponible | apache-2.0 | safetensors | Modelo original alineado, con salvaguardas |
| Qwen4-35B-A3B-RP-Uncensored | ~56B totales / ~3B activos | no disponible | apache-2.0 | BF16 (GGUF pendiente) | Variante del mismo autor orientada a ficción y rol |
| Web-Qwen4-35B-A3B | ~56B totales / ~3B activos | no disponible | apache-2.0 | BF16 (GGUF pendiente) | Variante del mismo autor orientada a frontend y 3D |

No se dispone de datos de benchmarks independientes que permitan comparar con modelos de otros desarrolladores de la misma categoría.

## Limitaciones y advertencias

- La abliteración elimina deliberadamente los mecanismos de rechazo, lo que reduce las salvaguardas frente a contenido dañino, ilegal o sensible. No es apto para aplicaciones de cara al público sin capas de moderación externas.
- Los benchmarks presentados proceden del propio autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El modelo solo soporta inglés y chino; no hay evidencia de capacidades en castellano.
- Riesgo de alucinación inherente a los modelos de lenguaje, agravado por la reducción de rechazos en dominios sensibles.
- La model card incluye afirmaciones de marketing (por ejemplo, "cero lobotomía") que no están respaldadas por evaluaciones externas.
- Aunque la licencia es apache-2.0, el uso comercial debe evaluar el cumplimiento de las políticas de uso del modelo base Qwen y las implicaciones legales de distribuir un modelo sin salvaguardas.
- La longitud de contexto no está documentada, lo que dificulta planificar despliegues con ventanas largas.
- El tamaño del repositorio (112 GB) y la ambigüedad entre 35B y 56B de parámetros requieren verificación previa a cualquier despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored
- Repositorio GGUF: https://huggingface.co/master-is-six/Qwen4-35B-A3B-Uncensored-GGUF
- Variante RP: https://huggingface.co/master-is-six/Qwen4-35B-A3B-RP-Uncensored
- Variante web: https://huggingface.co/master-is-six/Web-Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
