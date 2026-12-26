# Hooshaai/llava-qwen-0.5b-hymba-transx-scienceqa

## Resumen

`llava-qwen-0.5b-hymba-transx-scienceqa` es un checkpoint multimodal de imagen-texto publicado por el usuario Hooshaai (track "Attention Surgery Zoo" de NeuralOps) que parte del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`. La intervención consiste en una "cirugía de atención": 18 de las 24 capas del decodificador Qwen2 se sustituyen por bloques híbridos `HymbaTransXBlock` (familia SSM, combinación de transformer diferencial y espacio de estados), manteniendo 6 capas cuadráticas de anclaje en los índices 3, 7, 11, 15, 19 y 23. El resultado es un modelo vision-language de aproximadamente 0.5B parámetros en el decodificador, con torre visual SigLIP congelada y proyector MLP de 2 capas, ajustado mediante destilación de conocimiento sobre ScienceQA.

El propósito declarado del checkpoint es servir como referencia reproducible (operador `hymba_transx`, patrón `hybrid_3_1`) de cómo reemplazar atención cuadrática por SSM en un VLM pequeño con recuperación de calidad mediante destilación, en lugar de ofrecer un modelo de propósito general. La relevancia práctica es acotada: es una pieza experimental con 38 descargas y sin verificación de terceros, útil para investigación en eficiencia de arquitecturas híbridas y en destilación offline, no como modelo listo para producción.

El paquete pesa 311.31 MB, de los cuales 296.11 MB corresponden a `attention_weights.safetensors` en FP16, lo que supone un 82.6% menos que el base FP16 (1.66 GB). La evaluación declarada sobre el subconjunto con imágenes de ScienceQA (validation) da 41.25% de accuracy y perplejidad 3.29, frente a 63.75%/2.45 del teacher y 38.12%/2206.83 antes de la destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida VLM: torre visual SigLIP congelada (27 capas) + proyector MLP 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con 18/24 capas sustituidas por bloques `HymbaTransXBlock` (familia SSM) y 6 capas de atención cuadrática de anclaje en índices 3, 7, 11, 15, 19, 23 |
| Parametros totales | No disponible como cifra explícita; el modelo base es Qwen-0.5B y el repo se presenta bajo la denominación "0.5B" |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; los pesos publicados están en FP16 (`attention_weights.safetensors`) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT (según `license_link`, repositorio NeuralOps) |
| Formato de pesos | safetensors (FP16), con `surgical_manifest.json`, `config.json` y `training_metrics.json` como metadatos |

## Arquitectura y entrenamiento

La arquitectura parte de `llava-interleave-qwen-0.5b-hf`: SigLIP como encoder visual (congelado, 27 capas), un proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión 1024, 16 cabezas y `head_dim` 64. La modificación quirúrgica reemplaza el módulo `self_attn` en 18 de las 24 capas por `HymbaTransXBlock`, descrito por el autor como un bloque híbrido de transformer diferencial y modelo de espacio de estados (patrón `hybrid_3_1`, con anclajes cuadráticos cada cuatro capas). Permanecen congelados y fuera del artefacto guardado la torre visual, el proyector multimodal, las 6 capas de atención cuadrática ancladas, los MLP y los embeddings del decodificador. También se entrenan las `layernorm` del decodificador.

El ajuste se realiza por destilación de conocimiento con la "NeuralOps Offline Representation Caching Architecture (§21.1)", es decir, caché offline de representaciones del teacher, ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con 0 MB de VRAM dedicada al teacher. El entrenamiento consta de 16 pasos de optimización (5 en etapa 1 y 11 en etapa 2), con 121.8 s de duración y un pico de VRAM de 21 465 MB. No se indica el número de tokens de entrenamiento del modelo base, la composición del dataset original de LLaVA-Qwen ni si hubo RLHF o DPO; el único dataset declarado en esta ficha es `derek-thomas/ScienceQA`. El coste de la conversión a SSM es apreciable: la perplejidad pasa de 2.45 (teacher) a 2206.83 antes de la destilación, y se reduce a 3.29 tras ella, todavía por encima del teacher, mientras la accuracy pasa de 38.12% a 41.25% frente al 63.75% del teacher.

## Capacidades

- Respuesta a preguntas visuales (VQA) de tipo STEM sobre imágenes, tarea para la que se ha ajustado el checkpoint.
- Generación de texto condicionada a imagen en formato conversacional (pipeline `image-text-to-text`, plantilla de chat incluida).
- Razonamiento visual básico limitado a una única imagen por turno, con la plantilla `<image>` del formato LLaVA-Interleave.
- Capacidad multilingüe: únicamente inglés.
- Conversación multi-turno: soportada por la plantilla de chat heredada, aunque sin datos de evaluación específica.
- Soporte de tool calling y function calling: no disponible / no declarado.
- Soporte de agentes y razonamiento multi-paso: no declarado.
- Modo de razonamiento explícito (etiquetas think): no declarado.
- Entrada de audio o vídeo: no soportada.

## Casos de uso

- Investigación en eficiencia de arquitecturas híbridas: el checkpoint permite medir la pérdida de calidad al sustituir 18 de 24 capas de atención cuadrática por bloques SSM en un VLM de 0.5B, usando ScienceQA como referencia reproducible de 41.25% de accuracy.
- Validación de pipelines de destilación offline: reproduce el flujo de caché de representaciones del teacher en una única RTX 3090, con 16 pasos y 121.8 s de entrenamiento, para comparar coste/calidad frente a entrenamiento con teacher en GPU.
- Prototipos académicos de tutoría en ciencias: el modelo responde preguntas tipo test con letra de opción sobre figuras de ScienceQA, adecuado para demostraciones de VQA educativa en inglés con recursos mínimos (296 MB de pesos).
- Despliegue en entornos de memoria limitada: el artefacto de 296.11 MB FP16 frente a 1.66 GB del base permite pruebas en GPUs de gama media y en CPU con cuantización posterior, aunque la cuantización no está documentada por el autor.
- Base para ablaciones de atención: utilizando `surgical_manifest.json`, el índice de capas modificadas (3, 7, 11, 15, 19, 23 como anclajes) permite experimentar con distintos patrones de intercalado transformer/SSM sin reentrenar desde cero.
- Auditoría de artefactos y seguridad de cadena de suministro: los directorios previos con manifiestos quirúrgicos explícitos y tamaños de fichero documentados facilitan comparar qué componentes se modificaron y cuáles permanecen congelados.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros, campo `verified: false`), sobre ScienceQA, subconjunto con imágenes de contenido STEM, split validation:

| Metrica | Teacher | Antes de destilacion | Final (checkpoint) | Delta |
|---|---:|---:|---:|---:|
| Accuracy (%) | 63.75 | 38.12 | 41.25 | +3.13 |
| Perplejidad | 2.45 | 2206.83 | 3.29 | -2203.54 |

Telemetría de entrenamiento declarada: RTX 3090 (24 GB), 16 pasos de optimización (5 en etapa 1, 11 en etapa 2), 121.8 s, pico de VRAM 21 465 MB, timestamp 2026-11-11T07:47:30Z. No hay comparativas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no declarada por el autor. Con un decodificador de 0.5B más torre SigLIP (27 capas), la inferencia en FP16 se sitúa habitualmente en el rango de 2 a 4 GB, pero no hay dato oficial: considerar "no disponible".
- GPU de entrenamiento: el autor usó una NVIDIA GeForce RTX 3090 (24 GB) con pico de 21 465 MB, es decir, el proceso de destilación cabe en una GPU consumer de gama alta.
- GPU recomendadas para inferencia: no disponibles; por el tamaño del artefacto (296.11 MB de pesos) cualquier GPU con al menos 4-6 GB debería ser suficiente, incluida una RTX 3060 o superior.
- Cabe en GPU consumer: sí, con los pesos publicados (296.11 MB) y sin necesidad de cuantizar.
- Opciones de despliegue: el checkpoint se carga con la librería `neuralops` (`neuralops.hub.load_surgeried_model`), no estándar. No hay confirmación de soporte en vLLM, llama.cpp, Ollama ni TGI; al ser pesos safetensors con bloques SSM personalizados, vLLM/TGI/llama.cpp requerirían implementación de `HymbaTransXBlock` y no se declara compatible. Considerar "no disponible" para estos servidores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScienceQA (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-hymba-transx-scienceqa` | ~0.5B (Qwen2) + SigLIP | No disponible | 41.25% acc / 3.29 PPL | MIT | Hugging Face, librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (base) | ~0.5B + SigLIP | No disponible | No disponible (teacher declarado: 63.75% acc / 2.45 PPL en el mismo subconjunto) | No disponible en la información | Hugging Face, Transformers |
| Otros modelos de ~0.5B multimodal | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación con datos es frente al teacher y al estado pre-destilación del mismo modelo; no se han encontrado alternativas cuantificadas con la misma métrica en la información disponible.

## Limitaciones y advertencias

- El checkpoint es un artefacto de investigación (38 descargas, 0 likes, enlaces del autor apuntan a un repositorio `tahamajs/NeuralOps` distinto del usuario publicado, `Hooshaai`), no un modelo validado para producción.
- La accuracy de 41.25% en ScienceQA es muy inferior a la del teacher (63.75%), lo que indica una pérdida sustancial de calidad tras la cirugía de atención.
- La perplejidad final (3.29) es superior a la del teacher (2.45) y el estado previo a destilación mostraba 2206.83, señal de que la arquitectura SSM degrada gravemente el modelo sin ajuste posterior.
- Métricas no verificadas por terceros (`verified: false`): no hay evaluación independiente.
- Solo inglés; no hay datos de rendimiento en otros idiomas.
- Sin datos de contexto máximo, cuantización soportada, sesgos o tasa de alucinación en la información disponible.
- El despliegue requiere la librería `neuralops` y los bloques `HymbaTransXBlock`; no se declara compatibilidad con servidores de inferencia estándar (vLLM, TGI, llama.cpp, Ollama). El snippet de la model card aparece truncado en la información proporcionada.
- Restricción de licencia: MIT según el enlace a `github.com/tahamajs/NeuralOps/blob/main/LICENSE`, pero la licencia efectiva de derivación del base `llava-interleave-qwen-0.5b-hf` debería comprobarse antes de cualquier uso comercial.
- El peso del artefacto no incluye los componentes congelados (torre visual, proyector, embeddings, MLP): es un delta quirúrgico, por lo que la carga requiere el modelo base subyacente correctamente emparejado.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-hymba-transx-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/ssm/hymba_transx.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset: https://huggingface.co/datasets/derek-thomas/ScienceQA
