# Hooshaai/llava-qwen-0.5b-galerkin-attention-scienceqa

## Resumen

`llava-qwen-0.5b-galerkin-attention-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por Hooshaai dentro del proyecto NeuralOps (Attention Surgery Zoo). Se obtiene cirugía de atención sobre el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`: en concreto, se sustituye la atención cuadrática de 18 de las 24 capas del decodificador Qwen2 por un operador lineal de proyección Petrov-Galerkin denominado `GalerkinAttention`, manteniendo seis capas cuadráticas como anclas. El resultado es un artefacto compacto de pesos delta (147,61 MB en safetensors FP16) sobre un total de paquete de 162,80 MB.

El modelo está especializado en razonamiento visual sobre ScienceQA, un conjunto de preguntas de ciencia en formato visual y textual. Tras un proceso de destilación de conocimiento con caché offline de representaciones, el autor reporta un 62,50 % de exactitud en el subconjunto de validación con imágenes de ScienceQA y una perplejidad de 2,10, frente a un 63,75 % y 2,45 del profesor de referencia.

Su relevancia práctica es doble: por un lado, demuestra que es posible sustituir mecanismos de atención por operadores lineales con una caída de precisión inferior a 1,3 puntos porcentuales respecto al modelo original; por otro, reduce el artefacto de pesos en un 91,3 % respecto al base FP16 (1,66 GB), lo que permite entrenamiento y despliegue en una única GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLaVA (torre de visión SigLIP congelada de 27 capas + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas con atención híbrida: 18 capas con GalerkinAttention lineal y 6 capas cuadráticas en los índices 3, 7, 11, 15, 19 y 23) |
| Parametros totales | No disponible de forma explícita; el base `llava-interleave-qwen-0.5b-hf` se referencia como 0,5B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en FP16) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors FP16 (pesos delta de atención, `attention_weights.safetensors`, 147,61 MB); empaquetado con libreta de manifiesto JSON y tokenizador BPE |

Datos adicionales relevantes de la configuración: dimensión oculta del decodificador D=1024, 16 cabezas de atención y head_dim=64.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LLaVA-interleave con torre de visión SigLIP congelada, proyector multimodal de dos capas MLP y decodificador Qwen2 de 24 capas. La intervención quirúrgica afecta únicamente al bloque de auto-atención de 18 capas seleccionadas según el patrón `hybrid_3_1`: se reemplaza la atención cuadrática por `GalerkinAttention`, un operador neuronal de proyección Petrov-Galerkin perteneciente a la familia lineal. Las capas de atención cuadrática preservadas en los índices 3, 7, 11, 15, 19 y 23 actúan como anclas de representación. Quedan congelados y excluidos de la modificación la torre de visión (`vision_tower.*`), el proyector multimodal, los MLP del decodificador y los embeddings; se entrenan además las `layernorm` del decodificador.

El ajuste se realizó mediante destilación de conocimiento sobre el dataset `derek-thomas/ScienceQA` usando la arquitectura de caché offline de representaciones de NeuralOps, que permite entrenar sin mantener el profesor residente en VRAM. El autor reporta 238 pasos de optimización (91 en etapa 1 y 147 en etapa 2) durante 120,5 segundos en una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 17.788 MB de VRAM. El salto de precisión reportado por la destilación es notable: de 32,50 % en zero-shot previo al ajuste a 62,50 % tras él (+30,00 puntos porcentuales), con la perplejidad bajando de 5,12 a 2,10.

## Capacidades

- Respuesta visual a preguntas (VQA) sobre contenido STEM con imágenes y texto intercalados.
- Razonamiento multimodal de un solo turno y conversacional con plantilla de chat incluida (`chat_template.json`).
- Evaluación de opciones de respuesta en formato de pregunta de test, con salida en letra de opción.
- Procesamiento de imágenes con preprocesador configurado (`preprocessor_config.json`, 384x384 en el ejemplo de la model card).
- Capacidad multilingüe limitada al inglés.
- No se documentan capacidades de tool calling, agentes, modo de razonamiento extendido, audio ni generación de código.

## Casos de uso

- Evaluación de preguntas de ciencia con figuras en contextos educativos: el modelo responde preguntas de ScienceQA a partir de una imagen y un enunciado, devolviendo la letra de la opción correcta, tal como se muestra en el ejemplo de uso de la model card.
- Investigación sobre mecanismos de atención eficientes: el checkpoint sirve como punto de comparación reproducible entre atención cuadrática y operadores lineales tipo Galerkin, con métricas documentadas de profesor, zero-shot y post-destilación.
- Prototipado rápido de asistentes de estudio en GPU de consumo: el artefacto de 147,61 MB permite iterar sobre modelos multimodales pequeños en tarjetas de 24 GB sin cargar el base completo.
- Estudio de destilación con caché de representaciones: el `training_metrics.json` y el `surgical_manifest.json` permiten reproducir la configuración de entrenamiento y auditar qué prefijos de capas se modificaron.
- Benchmarking interno de cuantización y eficiencia: al ser un modelo de 0,5B con capas híbridas, es una base razonable para medir latencia y memoria en pipelines de inferencia local sin depender de hardware de centro de datos.
- Validación de pipelines de evaluación multimodal: con su `model-index` declarado en la tarjeta, sirve como referencia para comprobar que un arnés de evaluación de VQA produce los mismos números (62,5 % de exactitud y 2,1 de perplejidad) que el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (métricas no verificadas, `verified: false`). Evaluación sobre ScienceQA, subconjunto de validación con imágenes (STEM).

| Modelo / etapa | Exactitud (%) | Perplejidad | Delta exactitud | Delta PPL |
|---|---:|---:|---:|---:|
| Profesor (baseline) | 63,75 | 2,45 | — | — |
| Zero-shot antes de destilación | 32,50 | 5,12 | — | — |
| Checkpoint final (post-KD) | 62,50 | 2,10 | +30,00 frente a zero-shot; -1,25 frente al profesor | -3,02 frente a zero-shot; -0,35 frente al profesor |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- El entrenamiento reportado se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB) con un pico de 17.788 MB de VRAM; no se indica el uso de VRAM en inferencia.
- El artefacto de pesos delta ocupa 147,61 MB y el paquete completo 162,80 MB, aunque el modelo debe cargarse sobre la arquitectura base `llava-hf/llava-interleave-qwen-0.5b-hf` (1,66 GB en FP16), por lo que la memoria de inferencia efectiva será la del base más la torre de visión.
- Al tratarse de un modelo de 0,5B de parámetros, es razonable esperar que quepa en GPU de consumo con al menos 4-8 GB de VRAM en FP16; no se han publicado mediciones oficiales de VRAM de inferencia.
- Opciones de despliegue: la librería declarada es `neuralops`, con la API `neuralops.hub.load_surgeried_model`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles (solo se publican datos de duración de entrenamiento, 120,5 s para 238 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Notas |
|---|---|---|---|---|---|
| `Hooshaai/llava-qwen-0.5b-galerkin-attention-scienceqa` | ~0,5B | No disponible | 62,50 % exactitud y 2,10 PPL en ScienceQA (subconjunto con imágenes, validación) | MIT | 18/24 capas con atención lineal Galerkin; artefacto delta de 147,61 MB |
| `llava-hf/llava-interleave-qwen-0.5b-hf` | ~0,5B | No disponible en la información proporcionada | 63,75 % de exactitud y 2,45 PPL como profesor en la evaluación del autor | No disponible en la información proporcionada | Modelo base sin cirugía de atención; pesos completos de 1,66 GB en FP16 |
| Alternativas multimodales de tamaño similar (otros modelos Qwen/Llava de 0,5B) | No disponible | No disponible | No disponible | No disponible | No hay datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Las métricas del `model-index` figuran como no verificadas (`verified: false`); proceden del propio autor y no han pasado un proceso de validación independiente.
- El entrenamiento y la evaluación se limitan a ScienceQA; no hay evidencia publicada de generalización a otros dominios visuales o tareas VQA.
- El modelo solo declara soporte de inglés; no hay datos sobre rendimiento en castellano u otros idiomas.
- La arquitectura base se ha modificado en 18 de 24 capas de atención; cualquier carga requiere la librería `neuralops` y el manifiesto quirúrgico (`surgical_manifest.json`). No es un checkpoint estándar de `transformers` y puede no ser compatible con arneses genéricos de inferencia.
- La exactitud final es 1,25 puntos porcentuales inferior a la del profesor, y la caída en zero-shot previo a la destilación (32,50 %) indica que el modelo sin ajuste no es utilizable.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento bajo contexto largo; conviene tratarlos como riesgos no medidos en producción.
- La licencia es MIT, lo que permite uso comercial con atribución; no obstante, el repositorio base `llava-hf/llava-interleave-qwen-0.5b-hf` debe revisarse por separado antes de un despliegue comercial, ya que sus términos no aparecen en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hooshaai/llava-qwen-0.5b-galerkin-attention-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de GalerkinAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/galerkin_attention.py
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
