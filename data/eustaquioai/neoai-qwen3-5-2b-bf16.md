# EustaquioAI/neoai-qwen3.5-2b-bf16

## Resumen

neoai-qwen3.5-2b-bf16 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-2B-Base, publicado por el usuario EustaquioAI en Hugging Face. Se distribuye en formato BF16 con pesos safetensors y es compatible con la libreria transformers. El repositorio ocupa 4,6 GB y contiene 2.274.069.824 parametros reales segun los metadatos de safetensors. La model card incluida en el repositorio reproduce integramente la documentacion del Qwen3.5-2B original, por lo que las especificaciones tecnicas descritas a continuacion corresponden al modelo base sobre el que se ha realizado el ajuste.

El modelo pertenece a la familia Qwen3.5, que introduce una arquitectura hibrida que combina Gated Delta Networks (atencion lineal) con atencion con compuertas (Gated Attention) y una fundacion vision-lenguaje unificada mediante entrenamiento de fusion temprana sobre tokens multimodales. El pipeline declarado es image-text-to-text, lo que indica que el modelo acepta entradas de imagen y texto y genera texto. Su ventana de contexto nativa es de 262.144 tokens.

La relevancia de esta ficha radica en que se trata de un modelo pequeno (2B) con capacidades multimodales y contexto muy largo, orientado a prototipado, ajuste fino especifico de tareas y desarrollo experimental. No obstante, al ser un finetune de un autor independiente con cero descargas y sin model card propia, conviene tratar los datos de rendimiento como referidos al modelo base y no necesariamente al ajuste publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 2.274.069.824 (2B) |
| Parametros activos | no disponible (la model card menciona MoE disperso pero no detalla parametros activos) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | no disponible (el repo se distribuye en BF16; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card del modelo base) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de transformer causal con encoder de vision. El layout de capas es 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), es decir, 24 capas en total organizadas en bloques que alternan atencion lineal y atencion con compuertas. La dimension oculta es 2048, el embedding de tokens es de 248.320 (con padding) y la salida LM esta atada a dicho embedding. Gated DeltaNet usa 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; Gated Attention usa 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y dimension de RoPE de 64. La FFN tiene dimension intermedia 6144. El modelo fue entrenado con multi-token prediction (MTP) en varios pasos.

Segun la model card del modelo base, Qwen3.5 aplica entrenamiento de fusion temprana sobre tokens multimodales, lo que logra paridad cross-generacional con Qwen3 y supera a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento combina pre-entrenamiento y post-entrenamiento, e incluye un escalado de aprendizaje por refuerzo sobre entornos multi-agente con distribuciones de tareas progresivamente complejas. La infraestructura de entrenamiento alcanza cerca del 100 % de eficiencia multimodal respecto al entrenamiento solo de texto. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el ajuste concreto aplicado por EustaquioAI sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (no-thinking) y, presumiblemente, modo thinking mediante etiquetas think.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text) gracias al encoder de vision integrado.
- Generacion de codigo y resolucion de problemas matematicos.
- Soporte de tool calling / function calling, segun las capacidades declaradas para la familia Qwen3.5.
- Razonamiento multi-paso y uso en entornos de agentes, reforzado por el entrenamiento con RL sobre entornos multi-agente.
- Capacidades multilingues ampliadas a 201 idiomas y dialectos.
- Contexto largo de hasta 262.144 tokens para documentos extensos o conversaciones prolongadas.
- Compatibilidad con transformers, vLLM, SGLang y KTransformers para despliegue.

## Casos de uso

- Prototipado rapido de asistentes multimodales: el modelo acepta imagen y texto en una sola llamada, lo que permite construir demos de descripcion de imagenes, respuesta a preguntas visuales o extraccion de informacion de capturas y documentos escaneados sin necesidad de un pipeline separado de vision.
- Ajuste fino especifico de dominio: al ser un modelo de 2B en BF16 (4,6 GB), cabe en una sola GPU consumer de gama alta y sirve como base para fine-tuning con LoRA sobre datos propios de un sector concreto (legal, sanitario, industrial).
- Procesamiento de documentos largos: con 262.144 tokens de contexto, puede ingerir contratos, informes o expedientes completos y responder preguntas sobre ellos en una sola pasada, sin troceado agresivo.
- Atencion al cliente automatizada: gestiona conversaciones multi-turno con historial extenso y puede integrarse con function calling para consultar sistemas de ticketing o bases de conocimiento.
- Generacion de codigo en pipelines de CI/CD: el soporte de tool calling permite conectarlo a herramientas de analisis estatico o de ejecucion de tests, y su tamano reducido abarata el coste por inferencia en comparacion con modelos de mayor escala.
- Agentes autonomos de bajo coste: el entrenamiento con RL sobre entornos multi-agente y el contexto largo lo hacen adecuado para tareas de orquestacion de pasos multiples donde el coste por token es critico.
- Traduccion y localizacion multilingue: la cobertura de 201 idiomas permite desplegar traduccion o atencion multilingue con un unico modelo pequeno.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden al modelo base Qwen3.5-2B en modo instruct (no-thinking). No se han publicado resultados especificos del finetune de EustaquioAI.

| Benchmark | Qwen3-4B-2507 | Qwen3-1.7B | Qwen3.5-2B | Qwen3.5-0.8B |
|---|---|---|---|---|
| MMLU-Pro | 69,6 | 40,2 | 55,3 | 29,7 |
| MMLU-Redux | 84,2 | 64,4 | 69,2 | 48,5 |
| C-Eval | 80,2 | 61,0 | 65,2 | 46,4 |

No se dispone en la informacion proporcionada de resultados de HumanEval, GSM8K ni de benchmarks multimodales para este modelo.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 8-10 GB para inferencia con contexto moderado.
- En cuantizacion de 8 bits, los pesos ocuparian unos 2,3 GB; en 4 bits, unos 1,2 GB (estimaciones teoricas, no se distribuyen variantes cuantizadas oficiales).
- GPU recomendadas: A100 o H100 para despliegue con contexto muy largo o alto throughput; RTX 4090, RTX 4080 o RTX 3090 para inferencia en BF16 con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16; con cuantizacion podria caber en 4-6 GB.
- Opciones de despliegue: transformers, vLLM, SGLang y KTransformers segun la model card; llama.cpp u Ollama requeririan conversion a GGUF, no disponible en el repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neoai-qwen3.5-2b-bf16 | 2,27B | 262.144 | 55,3 (base) | apache-2.0 | Hugging Face |
| Qwen3-1.7B | 1,7B | no disponible | 40,2 | apache-2.0 | Hugging Face |
| Qwen3-4B-2507 | 4B | no disponible | 69,6 | apache-2.0 | Hugging Face |
| Qwen3.5-0.8B | 0,8B | no disponible | 29,7 | apache-2.0 | Hugging Face |

El modelo se situa en rendimiento entre Qwen3-1.7B y Qwen3-4B-2507 en los benchmarks de lenguaje publicados, con la ventaja de un contexto nativo muy superior y capacidades multimodales integradas.

## Limitaciones y advertencias

- El repositorio es un finetune de un autor independiente con cero descargas y una sola interaccion; no hay model card propia ni documentacion del proceso de ajuste, por lo que el comportamiento real puede diferir del modelo base.
- Los benchmarks mostrados corresponden al modelo base Qwen3.5-2B, no al finetune; no deben atribuirse al artefacto publicado.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en razonamiento complejo, matematicas avanzadas y contextos muy largos.
- La model card menciona una arquitectura MoE dispersa, pero no se detalla el numero de parametros activos; el rendimiento efectivo por token puede no corresponder al total de 2,27B.
- Sesgos conocidos: no documentados para este finetune; los modelos Qwen pueden reflejar sesgos de sus datos de entrenamiento, no especificados.
- Limitaciones de idioma: aunque se declaran 201 idiomas, la calidad relativa por idioma no esta documentada y puede ser desigual.
- Licencia apache-2.0 permite uso comercial, pero al ser un finetune conviene verificar las condiciones del modelo base Qwen3.5-2B-Base y citar correctamente la procedencia.
- No se distribuyen variantes cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de baja VRAM sin conversion manual.
- Para produccion, se recomienda validar el modelo en el dominio objetivo y comparar contra el base original antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EustaquioAI/neoai-qwen3.5-2b-bf16
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-2B/blob/main/LICENSE
