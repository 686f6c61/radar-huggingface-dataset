# ianblenke/qwen4-35b-a3b-cleffy

## Resumen

`ianblenke/qwen4-35b-a3b-cleffy` es un adaptador LoRA junto con una cabeza de esquema conjunta ("joint schema head") entrenados sobre el modelo base `Qwen/Qwen4-35B-A3B`. No es un modelo generativo de texto libre: es un "decision model" de estilo Clef que, dada una entrada de texto y un esquema de preguntas tipadas (elección, puntuación, sí/no), devuelve en una única pasada hacia delante una probabilidad para cada opción permitida de cada pregunta, sin generación libre ni parseo de salida.

El modelo sigue el diseño que Cloudflare publicó para Clef: un LoRA sobre el backbone más una cabeza pequeña que lee los estados ocultos finales del backbone. Se destiló a partir de los modelos Clef de Qwen3.8-27B publicados por Cloudflare (Clef-flash etiquetó cada registro de entrenamiento y Clef reetiquetó los inciertos). No es un Clef oficial ni está afiliado a Cloudflare.

La relevancia práctica radica en su enfoque de salida estructurada calibrada: en lugar de pedir al LLM que genere JSON y confiar en un parser, el modelo produce directamente distribuciones de probabilidad por pregunta, lo que simplifica el enrutamiento, la clasificación y la toma de decisiones automatizada con umbrales de confianza explícitos. Solo se publican el LoRA y la cabeza; el backbone Qwen4 no está incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (rango 256, alpha 256, capas 25 a 39) + cabeza de esquema conjunta sobre backbone Qwen4-35B-A3B (MoE) |
| Parametros totales | No disponible para el modelo completo; adaptador LoRA: 115M; cabeza conjunta: 109M |
| Parametros activos | No disponible (el backbone es MoE, pero no se detalla el número de parámetros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se publica adaptador GGUF f16; el backbone admite cuantizaciones como UD-IQ4_XS según la model card) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (LoRA y cabeza), PEFT adapter, GGUF (adaptador LoRA f16) |

## Arquitectura y entrenamiento

El modelo se compone de tres piezas: el backbone `Qwen/Qwen4-35B-A3B` (arquitectura MoE, en bf16, aproximadamente 70 GB, con tablas de embeddings n-gram en RAM de host y el resto en una GPU), un LoRA de rango 256 y alpha 256 aplicado sobre las capas 25 a 39 (115M parámetros en fp32), y una cabeza de esquema conjunta de 109M parámetros en fp32 que lee los estados ocultos finales del backbone y produce logits por pregunta y opción. La cabeza es un redimensionado del diseño de Clef a la dimensión oculta de 2048 de Qwen4.

El entrenamiento consistió en destilación desde los modelos Clef de Qwen3.8-27B de Cloudflare: Clef-flash etiquetó todos los registros de entrenamiento y Clef reetiquetó los inciertos. Los datasets empleados incluyen `PolyAI/banking77`, `clinc/clinc_oos`, `tasksource/procedural-typed-decisions`, `n4ze3m/typed-decisions-synth` y `helmo/synthetic-typed-decisions`. El prompt sigue el formato de chat de Qwen4 con el razonamiento desactivado (etiquetas think vacías). Se incluye una calibración por familia mediante temperaturas ajustadas (`temperatures.json`). Existe una versión v2 en la carpeta `v2/` que añade entrada de imagen mediante una continuación de una época sobre imágenes sintéticas, con su propio adaptador PEFT y pesos, pero sin adaptador GGUF.

## Capacidades

- Clasificación y decisión estructurada: devuelve probabilidades por opción para preguntas de tipo elección, puntuación y sí/no en una sola pasada.
- Salida calibrada: temperaturas por familia ajustadas para reducir el error de calibración (ECE).
- Sin generación de texto libre ni parseo de salida, lo que elimina fallos de formato.
- Soporte de múltiples preguntas simultáneas por registro mediante una cabeza de esquema conjunta.
- Procesamiento por lotes (batching) de registros.
- v2 (opcional) añade entrada de imagen para pantallas de UI, formas y texto renderizado, aunque solo con datos sintéticos.
- No soporta tool calling, agentes ni razonamiento multi-paso de forma nativa; no es un modelo conversacional.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo clasifica cada mensaje en un departamento (facturación, técnico, etc.) y responde a preguntas de urgencia con probabilidades calibradas, lo que permite aplicar umbrales de confianza para escalar a revisión humana.
- Clasificación de intenciones en asistentes de voz o chat: con datasets como Banking77 o CLINC150, se puede integrar como componente de NLU que devuelve la intención más probable sin necesidad de parsear texto generado.
- Moderación y etiquetado de contenido: preguntas sí/no y de puntuación permiten asignar etiquetas con probabilidad asociada, útil para colas de revisión priorizadas por confianza.
- Extracción de decisiones en pipelines de negocio: por ejemplo, evaluar solicitudes con un esquema de preguntas tipadas y registrar la probabilidad de cada opción para auditoría.
- Filtrado de datos para entrenamiento: clasificar grandes volúmenes de registros con un esquema fijo y usar las probabilidades para seleccionar o descartar ejemplos.
- Evaluación de UI (v2): clasificar pantallas renderizadas o formas sintéticas en tareas de inspección visual, aunque limitado a datos sintéticos y sin probar en capturas reales.
- Investigación en calibración: servir como caso de estudio de destilación de modelos de decisión con salida probabilística y ECE medido.

## Benchmarks y rendimiento

Resultados publicados en la model card frente al profesor Clef-flash en cuatro tareas públicas (500 ítems cada una), en precisión (%) y error de calibración (ECE):

| Tarea | Diferencia frente a Clef-flash |
|---|---|
| Banking77 | -0,6 / -1,2 puntos (no cumple el umbral de 3 puntos / 0,02 ECE) |
| AG News con alias | -0,2 puntos (no cumple el umbral) |
| Resto de tareas públicas | Dentro de 0,4 a 4,2 puntos de precisión y 0,02 de ECE |

En un conjunto de registros de decisión del mundo real producidos por otro profesor, el modelo está a la par de los profesores. La model card indica que no cumple plenamente su propio umbral de aceptación (dentro de 3 puntos y 0,02 ECE).

Resultados de la versión v2 (imágenes, precisión %):

| Conjunto | v2 | Clef-flash | Clef |
|---|---|---|---|
| Pantallas de UI sintéticas | 100,0 | 99,0 | 100,0 |
| Formas sintéticas | 87,7 | 79,3 | 82,7 |
| Banking77 como imagen | 94,0 | 96,4 | 95,6 |
| CLINC150 / AG News / Emotion como imágenes | 94,4 / 85,2 / 50,0 | 98,0 / 89,2 / 57,6 | 96,8 / 90,0 / 56,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El backbone `Qwen/Qwen4-35B-A3B` en bf16 ocupa aproximadamente 70 GB; las tablas de embeddings n-gram permanecen en RAM de host y el resto cabe en una GPU.
- El adaptador LoRA (115M) y la cabeza (109M) en fp32 añaden una fracción pequeña de memoria.
- GPU recomendadas: no se especifican modelos concretos; por el tamaño del backbone se requiere una GPU de gran memoria (clase A100/H100 de 80 GB) o cuantización del backbone.
- No cabe en GPU de consumo en bf16; con cuantización del backbone (por ejemplo UD-IQ4_XS para llama.cpp) podría reducirse, pero no se detallan requisitos exactos.
- Opciones de despliegue: transformers con `Qwen4MoeForConditionalGeneration`, `peft`, `safetensors`, `tiktoken` y `trust_remote_code=True`; llama.cpp con el adaptador GGUF f16 para backbones que fusionan pesos de atención lineal como `attn_qkv_gate`; vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen4-35b-a3b-cleffy | LoRA 115M + cabeza 109M sobre Qwen4-35B-A3B | No disponible | A 0,4-4,2 puntos de Clef-flash en tareas públicas; no cumple umbral propio en Banking77 y AG News | Apache-2.0 | Hugging Face (adaptador y cabeza; backbone aparte) |
| Cloudflare Clef (Qwen3.8-27B) | No disponible | No disponible | Profesor de referencia; supera al modelo en Banking77 y AG News | No disponible en la información | Hugging Face (`Cloudflare/clef`) |
| Clef-flash | No disponible | No disponible | Profesor; referencia de comparación | No disponible en la información | No disponible |

## Limitaciones y advertencias

- No es un Clef oficial ni está afiliado a Cloudflare.
- Solo se publican LoRA y cabeza; el backbone Qwen4 debe descargarse por separado y no está incluido.
- No genera texto libre: no sirve para tareas conversacionales ni de generación.
- Solo inglés; sin soporte multilingüe.
- No cumple su propio umbral de aceptación en Banking77 (0,6 / 1,2 puntos) y en la variante AG News con alias (0,2 puntos).
- La carga a través de PEFT no se probó; los tensores se verificaron idénticos a `lora.safetensors` y el conversor de LoRA de llama.cpp aceptó el adaptador.
- La versión v2 con imágenes se entrenó con datos sintéticos; capturas reales y fotos no están probadas, y no hay adaptador GGUF para v2.
- No se dispone de datos de sesgos, riesgo de alucinación (limitado al no generar texto libre), latencia ni throughput.
- Uso comercial permitido por Apache-2.0, pero el backbone Qwen4 tiene su propia licencia que debe verificarse.

## Enlaces

- Hugging Face: https://huggingface.co/ianblenke/qwen4-35b-a3b-cleffy
- Repositorio de código y evaluación: https://github.com/ianblenke/qwen4-35b-a3b-cleffy
- Clef de Cloudflare: https://huggingface.co/Cloudflare/clef
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
