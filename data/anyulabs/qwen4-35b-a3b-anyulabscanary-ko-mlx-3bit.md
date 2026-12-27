# AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit

## Resumen

AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit es un checkpoint archivado de un ajuste fino en coreano sobre el modelo base Qwen/Qwen4-35B-A3B, desarrollado por AnyuLabs y empaquetado en formato Apple Silicon MLX de 3 bits con cuantización propietaria AnyuLabs-KLC. El pipeline declarado es image-text-to-text: el repo conserva el codificador visual original en BF16, por lo que admite inferencia multimodal (imagen y texto) además de texto puro. El nombre indica una arquitectura MoE de 35.000 millones de parámetros totales con 3.000 millones activos, aunque el recuento de parámetros de la ficha de Hugging Face aparece sin verificar.

Su relevancia es limitada y de carácter histórico: el autor lo marca explícitamente como "archived", con el ciclo de snapshots rodantes de la línea Canary cerrado en la instantánea `canary-20261222`. Para uso estable recomienda la rama Mainline BF16 o MLX-3bit, y para coreano en Apple Silicon la rama Preview-KO1.0. Se ofrece como material de reproducibilidad y referencia de experimentos de RL en línea, no como opción de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo de modelo declarado: `qwen4_exp`), con codificador visual en BF16 |
| Parametros totales | 35B (según el identificador del modelo; recuento sin verificar en Hugging Face) |
| Parametros activos | 3B (según el identificador del modelo; sin verificar) |
| Longitud de contexto | No disponible como valor oficial; la evaluación interna incluye pruebas de contexto largo de 164K |
| Tipos de cuantizacion | MLX 3-bit (AnyuLabs-KLC Ultra 3-bit), con codificador visual BF16 sin cuantizar; existen variantes GGUF y MLX de 2, 4 y 8 bits en ramas hermanas |
| Idiomas soportados | Coreano (`ko`); el resto de idiomas no está declarado |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 26,67 GiB en 26 ficheros; el tamaño reportado por la API es 41,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un modelo MoE al que se aplicó un post-entrenamiento en coreano basado en RL en línea mediante el pipeline interno AnyuSDK de AnyuLabs. Tras ese proceso, los pesos se convirtieron a una configuración de calibración KL propietaria ("AnyuLabs-KLC") en 3 bits para MLX. Destaca el diseño de doble motor en un único repositorio: gracias al `model_type: qwen4_exp`, `mlx-vlm` (versión >= 0.8.4) carga el modelo junto al codificador visual y ejecuta inferencia multimodal con un pico medido de 28,83 GiB en imágenes 1080p, mientras que `mlx-lm` puede cargar el mismo repositorio en modo solo texto sin coste adicional de memoria por el codificador visual (0 MB).

No se han publicado detallados los tokens de entrenamiento, la composición del dataset ni el uso de métodos como RLHF o DPO más allá de la mención genérica a RL en línea. Sí se documenta que el snapshot final es un punto de cierre de múltiples ciclos exploratorios iterativos, no una trayectoria de entrenamiento continua, y que las métricas reportadas son internas (evaluación determinista de referencia Q8_0 y verificación real sobre Apple Silicon), no puntuaciones de leaderboards públicos.

## Capacidades

- Generación de texto conversacional en coreano, con énfasis en preguntas cortas y conversaciones multiturno.
- Inferencia multimodal imagen-texto mediante `mlx-vlm`: comprensión de imágenes combinada con instrucciones de texto.
- Razonamiento y generación de código, matemáticas y salidas JSON, según la evaluación interna por categorías.
- Soporte de tool calling y function calling (etiquetas `tool-use`, `coding`).
- Capacidad de seguimiento multiturno prolongado: la validación interna incluye coherencia a 20 turnos y una prueba de contexto largo de 164K.
- Modo de razonamiento visible en la evaluación interna (se mide la fuga del proceso de razonamiento).
- Capacidades multilingües limitadas: solo el coreano está declarado; la evaluación vigila la contaminación por idiomas distintos del coreano.

## Casos de uso

- Reproducción de experimentos de RL en línea: el repo conserva pesos, etiquetas de Git (`canary-20261222`, `canary-20261214`) y manifest de SHA-256, por lo que sirve para verificar resultados de la línea Canary.
- Investigación sobre cuantización KLC a 3 bits en MLX: permite comparar la degradación de un mismo ajuste en 3 bits frente a las variantes MLX-4bit, MLX-8bit y GGUF del mismo autor.
- Evaluación de modelos MoE con codificador visual en Apple Silicon: el dual engine (`mlx-vlm` y `mlx-lm`) permite medir el coste real del codificador visual, que en modo texto es de 0 MB.
- Prototipos de asistentes conversacionales en coreano en máquinas Mac con 48 GB o más de memoria unificada, aprovechando la coherencia multiturno medida a 20 turnos.
- Experimentos de tool calling en local: el soporte declarado de function calling lo hace útil como banco de pruebas de agentes pequeños para integración de herramientas.
- Análisis de contexto muy largo en tareas exploratorias (hasta 164K tokens según la evaluación interna), siempre que se combine con cuantización del KV cache.

## Benchmarks y rendimiento

El autor reporta métricas de evaluación interna determinista, no de leaderboards externos:

| Metrica | Valor |
|---|---|
| Set de código, matemáticas, JSON y consultas normales | 97,5 % (media ponderada de cuatro categorías; suma simple 69/71 = 97,2 %) |
| Prueba de coreano de frase corta y multiturno | Prueba de 20 preguntas cortas y 16 turnos; se registra la tasa de acierto y los casos de contaminación lingüística o truncamiento |
| Prueba de continuidad y contexto largo | 20 turnos de continuidad; contexto de 164K midiendo repetición máxima por turno, truncamiento y fuga de razonamiento; dos semillas con `presence_penalty = 0.0` |
| Pico de memoria (MLX 3-bit, imagen 1080p) | 28,83 GiB |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria unificada recomendada: 48 GB o más; 64 GB o más si se combinan contextos largos y multimodalidad.
- Pico real medido en multimodal a 1080p: 28,83 GiB, que excede el límite por defecto de Metal en equipos de 36 GB de memoria unificada, por lo que en esos equipos se recomienda limitarse al modo texto con `mlx-lm`, contexto corto y KV cuantizado.
- En equipos de 32 GB, el autor remite a la variante GGUF `IQ2_XS` (23,97 GiB de pesos). En 24 GB o menos no es viable ni ese modelo ni los pesos MLX-3bit.
- No es un modelo apto para GPUs CUDA con los pesos de este repositorio: la librería es `mlx`, orientada a Apple Silicon. Para CUDA habría que recurrir a la variante GGUF o al modelo base en safetensors.
- Opciones de despliegue documentadas: `mlx-vlm >= 0.8.4`, `mlx-lm` y `oMLX`. No se documenta soporte con vLLM, TGI, Ollama o llama.cpp para este repo concreto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit | 35B (3B activos, sin verificar) | 164K probado internamente, no oficial | 97,5 % en set interno de 4 categorías | Apache 2.0 | Archivado; 26,67 GiB en MLX 3-bit, solo Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B (3B activos) | No disponible | No disponible | No disponible | Activo |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0 (Mainline BF16) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | Activo, recomendado por el autor |
| AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | Activo, sucesor de esta línea |

## Limitaciones y advertencias

- Estado archivado: no recibirá nuevos snapshots ni mantenimiento; es un artefacto para reproducibilidad, no para producción.
- Solo está declarado el idioma coreano; no hay garantías de calidad en castellano ni en otros idiomas.
- Cuantización a 3 bits: produce degradación adicional respecto a BF16 y a las variantes MLX-8bit o MLX-4bit; el autor recomienda BF16 o MLX-3bit Mainline para uso estable.
- Ponytails internas del autor: reconoce la posibilidad de contaminación lingüística, caracteres corruptos, truncamiento, repetición y fuga del proceso de razonamiento, todos ellos medidos en su bucle de evaluación.
- Riesgo de alucinación inherente al tipo de modelo; el autor advierte explícitamente de información errónea, código defectuoso y expresiones inapropiadas en las salidas.
- El aviso legal del autor solicita no usarlo en producción, en ámbitos médicos, legales, financieros o de seguridad, ni en sistemas automatizados sin supervisión humana; matiza que esto no añade restricciones más allá de la Apache 2.0.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks públicos y el estado archivado desaconsejan basar decisiones de producción en este checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Ramas hermanas: [Mainline BF16](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0), [Mainline MLX-3bit](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsEdition1.0-MLX-3bit), [Preview-KO1.0-MLX-3bit](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-3bit), [Preview-KO1.0-MLX-8bit](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-8bit), [Preview-KO1.0-MLX-4bit](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-4bit), [Preview-KO1.0-MLX-2bit-24GB](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-MLX-2bit-24GB), [Preview-KO1.0-GGUF](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsPreview-KO1.0-GGUF), [Canary-JA-MLX-3bit](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-JA-MLX-3bit), [Canary-KO-GGUF](https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-GGUF)
- Colección Preview Spins: https://huggingface.co/collections/AnyuLabs/qwen4-35b-a3b-anyulabs-preview-spins-6b302a840999d687a0243d63
- Discusiones del repo: https://huggingface.co/AnyuLabs/Qwen4-35B-A3B-AnyuLabsCanary-KO-MLX-3bit/discussions
- Perfil del autor: https://huggingface.co/AnyuLabs
