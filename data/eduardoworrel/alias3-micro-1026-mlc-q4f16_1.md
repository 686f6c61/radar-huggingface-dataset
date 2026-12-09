# eduardoworrel/alias3-micro-1026-MLC-q4f16_1

## Resumen

alias3-micro-1026-MLC-q4f16_1 es una compilación cuantizada para MLC-LLM y WebLLM del modelo aliasrobotics/alias3-micro-1026, desarrollado por Alias Robotics y orientado a ciberseguridad con una arquitectura de doble sistema (System 1 / System 2). Esta variante concreta, publicada por el usuario eduardoworrel, empaqueta los pesos en formato q4f16_1 (2,37 GB distribuidos en 76 shards) junto con una biblioteca de modelo WebGPU, de modo que el modelo puede ejecutarse íntegramente en el navegador mediante WebLLM 0.2.86 sobre Chrome y WebGPU.

El modelo base emplea una arquitectura híbrida etiquetada como qwen3_5 con soporte nativo de GatedDeltaNet, y añade una interfaz de "cabeza de decisión" bilineal (pointer head) que permite leer decisiones tipadas —sí/no, opción múltiple y severidad— en un único forward pass, sin bucle de decodificación. Esta build está pensada para chat y para decisiones de System 1 en el navegador, y su relevancia radica en que demuestra inferencia local de un modelo de ciberseguridad con lectura de logits y de hidden state sin servidor.

La licencia es Apache 2.0 y la model card del autor base califica los pesos como "research preview". El conjunto de tests de decisión es reducido (50-65 preguntas por modo), por lo que las comparaciones de precisión solo detectan pérdidas grandes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido qwen3_5 con GatedDeltaNet (según la model card) |
| Parametros totales | no disponible (la model card no los declara; el nombre "micro" y el tamaño de 2,37 GB en q4f16_1 sugieren un modelo pequeño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card indica que el contexto se fijó en `mlc-chat-config.json`, sin especificar el valor) |
| Tipos de cuantizacion | q4f16_1 (pesos de 4 bits, activaciones en fp16); existe también una variante q4f32_1 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC (params_shard_0.bin … params_shard_75.bin), model-lib.wasm, mlc-chat-config.json, ndarray-cache.json, tensor-cache.json |

## Arquitectura y entrenamiento

La model card describe el modelo base como un transformer híbrido con soporte nativo `qwen3_5` y GatedDeltaNet, una variante de atención lineal con estado recurrente que reduce el coste de contexto largo frente a la atención cuadrática estándar. Sobre esa base, el modelo incorpora una interfaz de decisión tipada inspirada en las pointer networks de Vinyals et al. (2015) y en la línea Jev / System One de TypeSafe AI: una cabeza bilineal (`head.bin` para sí/no y opción múltiple, `head_score.bin` para severidad) que lee el hidden state y emite una decisión en un solo forward pass. El marco System 1 / System 2 adapta el enfoque de doble proceso de Kahneman: System 1 son decisiones rápidas de un solo paso y System 2 es la generación autoregresiva habitual a partir de los mismos pesos.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La model card menciona que la cabeza de severidad es una prueba de concepto ajustada sobre 30 casos sintéticos. Esta build concreta se produjo con mlc-llm usando soporte nativo de `qwen3_5`, reescribiendo los nombres de claves del checkpoint en la cabecera de safetensors, y reutilizando la biblioteca oficial precompilada `Qwen3.5-4B-q4f16_1_cs1k-webgpu.wasm` (v0_2_86), byte a byte idéntica. El nombre de esa biblioteca sugiere una base de 4B parámetros, aunque la model card no lo confirma explícitamente para este modelo.

## Capacidades

- Generación de texto conversacional (System 2) mediante el bucle de decodificación estándar.
- Decisiones tipadas de un solo forward pass (System 1): sí/no, opción múltiple y puntuación de severidad.
- Lectura de logits directamente desde el modelo, útil para clasificación binaria o de dígitos.
- Lectura del hidden state a través de la cabeza bilineal (`head.bin`, `head_score.bin`).
- Enfoque específico en ciberseguridad, según las etiquetas y la model card del autor base.
- Ejecución en navegador con WebGPU mediante WebLLM 0.2.86, sin runtime de servidor.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Clasificación de alertas de seguridad en el navegador: el modelo puede emitir decisiones sí/no o de opción múltiple sobre una alerta concreta en un único forward pass (mediana de 0,82 s por decisión en un Apple M2 Pro), lo que permite triaje local sin enviar datos a un servidor.
- Puntuación de severidad de incidentes: mediante `head_score.bin` se obtiene una estimación de severidad, útil como señal preliminar en paneles de operaciones de seguridad, siempre que se valide con un conjunto etiquetado mayor.
- Asistente de chat para analistas: la generación (System 2) permite conversaciones multi-turno sobre conceptos de seguridad y explicaciones de decisiones tomadas por el modelo.
- Demos y prototipos sin infraestructura: al ejecutarse íntegramente en el navegador con WebLLM, sirve para validar flujos de decisión en entornos donde no se puede desplegar un servidor GPU.
- Evaluación de cuantización en el borde: este repo permite comparar la fidelidad de q4f16_1 frente a la variante q4f32_1 y frente al original en PyTorch bf16, con lecturas de cabeza correlacionadas (Pearson 0,955-0,963 frente a ONNX decode-only).
- Filtrado previo en pipelines de revisión: usar la decisión de sí/no como primer filtro barato antes de invocar un modelo mayor o un analista humano, reduciendo coste por consulta.
- Investigación sobre cabezas de decisión tipadas: la combinación de logits y hidden state en un mismo artefacto facilita reproducir experimentos de pointer networks aplicadas a dominios de seguridad.

## Benchmarks y rendimiento

Los datos disponibles no son benchmarks estándar (MMLU, HumanEval, GSM8K), sino un conjunto propio de decisiones. Se presentan tal cual, sin inventar cifras adicionales.

| Prueba | Original (PyTorch bf16) | MLC q4f16_1 |
|---|---|---|
| Sí/no (65 preguntas), logits | 54/65 | 52/65 |
| Sí/no (65 preguntas), head.bin | 54/65 | 56/65 |
| Opción múltiple (57), logits | 39/57 | 38/57 |
| Opción múltiple (57), head.bin | 46/57 | 44/57 |
| Severidad exacta (50), logits | 20/50 | 20/50 |
| Severidad exacta (50), head_score.bin | 26/50 | 25/50 |
| Severidad ±1 (50), head_score.bin | 47/50 | 47/50 |
| Respuestas cambiadas vs original | — | 17,4 % |

Rendimiento en navegador: carga de 11,7 s en Chrome WebGPU sobre Apple M2 Pro; una decisión con un solo prefill tiene mediana de 0,82 s y p90 de 2,8 s; la media por sonda con todas las lecturas es de 4,3 s. Coincidencia con el original: 142/172 decisiones (lectura por defecto según modo). Las diferencias no son estadísticamente distinguibles (0 de 10 tests pareados de McNemar, antes o después de corrección de Holm), pero el conjunto de test solo detecta pérdidas grandes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el artefacto ocupa 2,37 GB en disco y está pensado para ejecutarse en el navegador sobre WebGPU, por lo que la memoria necesaria depende del backend gráfico del equipo.
- GPU recomendadas: cualquier GPU con soporte WebGPU en Chrome; la model card reporta mediciones en un Apple M2 Pro.
- Cabe en GPU de consumo: sí, al menos en el equipo de referencia (Apple M2 Pro); no se detallan otras GPU.
- Opciones de despliegue: WebLLM 0.2.86 sobre Chrome WebGPU; variantes alternativas del mismo autor para ONNX (transformers.js, GenAI, decode-only) y LiteRT.js.
- Latencia y throughput: mediana de 0,82 s por decisión con un prefill, p90 de 2,8 s; 4,3 s de media por sonda con todas las lecturas; carga de 11,7 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| alias3-micro-1026-MLC-q4f16_1 | no disponible | no disponible | MLC / WebLLM | Apache 2.0 | Build de navegador, System 1 + System 2 |
| alias3-micro-1026-MLC-q4f32_1 | no disponible | no disponible | MLC / WebLLM | Apache 2.0 | Misma base, mayor fidelidad para lecturas de cabeza |
| alias3-micro-1026-ONNX-decode-only | no disponible | no disponible | ONNX | Apache 2.0 | Referencia usada para medir correlación de la cabeza |
| aliasrobotics/alias3-micro-1026 (original) | no disponible | no disponible | PyTorch bf16 | Apache 2.0 | Modelo base, "research preview" |

No se dispone de datos de benchmarks comparables con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Los pesos base están etiquetados como "research preview" por Alias Robotics; no están pensados para producción crítica sin validación adicional.
- El conjunto de evaluación de decisiones es pequeño (50-65 preguntas por modo) y solo detecta pérdidas grandes de precisión; las conclusiones de equivalencia con el original son limitadas.
- La cabeza de severidad (`head_score.bin`) se ajustó sobre 30 casos sintéticos; usarla como puntuador de severidad requiere un conjunto etiquetado mayor e independiente.
- El 17,4 % de las decisiones individuales cambian respecto al original, aunque la precisión agregada no difiera de forma significativa.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni idiomas soportados.
- Riesgo de alucinación en la generación (System 2): no se han publicado evaluaciones específicas.
- La ejecución depende de WebGPU y de Chrome; el rendimiento y la disponibilidad pueden variar en otras plataformas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de la biblioteca precompilada de mlc-ai.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f16_1
- Modelo base: https://huggingface.co/aliasrobotics/alias3-micro-1026
- Variante MLC q4f32_1: https://huggingface.co/eduardoworrel/alias3-micro-1026-MLC-q4f32_1
- Variante ONNX (transformers.js): https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX
- Variante ONNX GenAI: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-genai
- Variante ONNX decode-only: https://huggingface.co/eduardoworrel/alias3-micro-1026-ONNX-decode-only
- Variante LiteRT.js: https://huggingface.co/eduardoworrel/alias3-micro-1026-LiteRT
- Paper: https://arxiv.org/abs/2610.16550
- Pointer networks (Vinyals et al., 2015): https://arxiv.org/abs/1506.03134
- Documentación de TypeSafe AI: https://docs.typesafe.ai
