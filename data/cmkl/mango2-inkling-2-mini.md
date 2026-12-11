# CMKL/MANGO2-Inkling-2-Mini

## Resumen

MANGO2-Inkling-2-Mini es un ajuste fino supervisado en tailandés del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por CMKL University dentro de su iniciativa Thai MANGO (Thai Multi-modal Adaptive Neural Generative Orchestrator). Se trata, según el autor, del primer ajuste fino centrado en tailandés sobre un transformer con bucles (looped transformer), una arquitectura en la que las 12 capas centrales de un total de 24 se ejecutan tres veces compartiendo pesos. El modelo base es un MoE disperso de 26,4B parámetros totales con 3,4B activos, y esta versión conserva esa estructura.

El objetivo del ajuste es mejorar el rendimiento en tailandés sin degradar las capacidades del modelo base en inglés y en tareas agénticas (programación, tool calling, agentes de ingeniería de software). Para ello se mezcla el corpus tailandés con un conjunto de repetición en inglés que cubre chat, razonamiento, seguimiento de instrucciones, tool calling, código y visión, y el vector de tarea resultante se fusiona a escala reducida (λ = 0,75) para equilibrar la mejora en tailandés con la retención del inglés.

El modelo acepta texto e imagen como entrada y produce texto, con una ventana de contexto de 262.144 tokens validada en la configuración de despliegue del autor. Es un artefacto de investigación e ingeniería, no endurecido para producción ni certificado en seguridad, y solo ha pasado por ajuste supervisado, sin etapa de optimización de preferencias ni RLHF. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles (looped transformer) y MoE disperso; multimodal texto+imagen a texto |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | 3,4B (MoE disperso) |
| Longitud de contexto | 262.144 tokens (validado en la configuración de despliegue del autor) |
| Tipos de cuantizacion | Expertos MoE en NVFP4 (capas 0-19) y MXFP8 (capas 20-23); pesos de atención en bf16; soporte de caché KV fp8; tag 8-bit / modelopt |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; configuración de cuantización `hf_quant_config.json`; borrador de decodificación especulativa `mtp.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer con bucles: de sus 24 capas, las 12 centrales se ejecutan tres veces con pesos compartidos, lo que incrementa la profundidad efectiva de cómputo sin aumentar el número de parámetros. Sobre esa columna vertebral se dispone un MoE disperso de 26,4B parámetros totales con 3,4B activos por token. La entrada es multimodal (texto e imagen) y la salida es solo texto; el codificador de visión permanece congelado en este ajuste. Los pesos de atención se almacenan en bf16 y los expertos MoE en NVFP4 (capas 0-19) y MXFP8 (capas 20-23), con el mismo esquema de cuantización que la release oficial del modelo base.

El ajuste fino emplea rsLoRA (LoRA con estabilización de rango) sobre todas las proyecciones de atención y sobre todos los expertos MoE, con los pesos base congelados y posterior fusión en los pesos base; el repositorio es un checkpoint completo e independiente, no un adaptador. El corpus tailandés se mezcla con un conjunto de repetición en inglés que cubre chat, razonamiento, seguimiento de instrucciones, tool calling, código y visión. El vector de tarea se fusiona a escala λ = 0,75 para equilibrar la mejora en tailandés con la retención del inglés. No hay etapa de optimización de preferencias ni RLHF. Se incluye un borrador de decodificación especulativa DSpark (`mtp.safetensors`) reentrenado para este modelo, con la misma arquitectura y formato que la release base. El control de esfuerzo de razonamiento del modelo base (`reasoning_effort`, por defecto 0,9) se mantiene sin cambios.

## Capacidades

- Generación de texto y razonamiento en tailandés e inglés, con modo de razonamiento activado por defecto (`reasoning_effort` = 0,9).
- Comprensión de imágenes: preguntas en tailandés fundamentadas en fotos, documentos, recibos y escritura manuscrita (codificador de visión congelado).
- Programación y tareas de ingeniería de software al nivel del modelo base.
- Tool calling y function calling, con parser `inkling` en vLLM y `--enable-auto-tool-choice`.
- Cargas de trabajo agénticas y razonamiento multi-paso.
- Traducción, resumen y respuesta a preguntas entre tailandés e inglés.
- Decodificación especulativa mediante borrador DSpark (hasta 7 tokens especulativos).
- Separación del razonamiento respecto de la respuesta final (`reasoning_content`) con el parser de razonamiento `inkling`.
- Capacidades bilingües limitadas a tailandés e inglés; no se declaran otros idiomas.

## Casos de uso

- Atención al cliente en tailandés: el modelo gestiona conversaciones multi-turno con hasta 262.144 tokens de contexto, lo que permite mantener historiales largos y documentación de referencia en la misma ventana sin truncar.
- Procesamiento de documentos tailandeses con visión: extracción de datos de recibos, formularios y manuscritos mediante preguntas en tailandés sobre la imagen, aprovechando la entrada multimodal texto+imagen.
- Asistentes de programación bilingües: generación y revisión de código en inglés con explicaciones en tailandés, integrable en pipelines de CI/CD mediante tool calling y el parser `inkling` de vLLM.
- Agentes de ingeniería de software: tareas multi-paso con llamadas a herramientas, apoyadas en la ventana de contexto larga y en el modo de razonamiento por defecto.
- Traducción y localización th-en: traducción de documentación técnica y contenido conversacional, con la mezcla de repetición en inglés que busca preservar la calidad en ambos idiomas.
- Resumen de reuniones o informes largos en tailandés: la ventana de 262k tokens permite resumir actas o informes extensos en una sola pasada.
- Investigación sobre transformers con bucles: al ser, según el autor, el primer ajuste fino centrado en tailandés de un LLM con bucles, sirve como referencia para estudiar la transferencia entre idiomas en este tipo de arquitecturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que todos los resultados de Inkling-2-Mini y MANGO2 se produjeron con la imagen nightly de vLLM del commit `3d7020db`, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de evaluaciones en tailandés en el contenido disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 20,2 GB; con caché KV fp8 y contexto de 262.144 tokens la huella crece de forma significativa. La configuración validada por el autor emplea 2× A100-40GB con `--gpu-memory-utilization 0.98`.
- GPU recomendadas: A100-40GB (sm80) en tensor-parallel 2 según la receta del autor; H100 y GPUs Ada son compatibles con la build de vLLM indicada. En A100, los expertos NVFP4/MXFP8 se ejecutan como cuantización solo de pesos (se decodifican a bf16 dentro de cada GEMM).
- Caché KV fp8 en Ampere/Ada: requiere una build de vLLM que incluya el PR #70581 (merged 2026-11-30).
- GPU de consumo: no disponible; no se documenta despliegue en RTX 4090 ni en GPUs de consumo.
- Opciones de despliegue: vLLM (recomendado, con soporte Inkling2 y parser `inkling`), imagen `vllm/vllm-openai:nightly-3d7020db2ea8e435eee38150c48bb758d9e34749` o build posterior al commit. No se documentan llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponible; la model card no publica cifras de tokens por segundo. La decodificación especulativa DSpark con 7 tokens especulativos y muestreo probabilístico está habilitada en la configuración validada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| MANGO2-Inkling-2-Mini | 26,4B totales / 3,4B activos (MoE) | 262.144 | th, en | Apache 2.0 | Ajuste fino tailandés sobre transformer con bucles; multimodal texto+imagen |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B totales / 3,4B activos (MoE) | 262.144 | no disponible en la informacion proporcionada | Apache 2.0 | Modelo base sin ajuste en tailandés; referencia directa de comparación |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Solo ajuste supervisado: no ha pasado por optimización de preferencias ni RLHF, por lo que no está endurecido para producción ni certificado en seguridad.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones específicas de factualidad tras el ajuste.
- Idiomas limitados a tailandés e inglés; el rendimiento en otros idiomas no está garantizado.
- El borrador de decodificación especulativa DSpark fue entrenado para el modelo base y, tras el ajuste en tailandés, rara vez coincide con MANGO2 en tailandés (la model card se interrumpe en ese punto); conviene validar la ganancia de la decodificación especulativa en cargas tailandesas.
- En A100 los expertos cuantizados se ejecutan como solo pesos, con decodificación a bf16 en cada GEMM, lo que afecta al rendimiento frente a GPUs con soporte nativo de NVFP4/MXFP8.
- La caché KV fp8 en Ampere/Ada exige una build concreta de vLLM (PR #70581); sin ella hay que recurrir a otra configuración de caché.
- Licencia Apache 2.0: permite uso comercial, pero se heredan las limitaciones y condiciones del modelo base; conviene revisar la licencia de thinkingmachines/Inkling-2-Mini.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación externa.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CMKL/MANGO2-Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Receta de vLLM para Inkling-2-Mini: https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini
- PR de vLLM #70581 (caché KV fp8 en Ampere y Ada): https://github.com/vllm-project/vllm/pull/70581
- Commit de vLLM de referencia: https://github.com/vllm-project/vllm/commit/3d7020db2ea8e435eee38150c48bb758d9e34749
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Paper referenciado en los tags (arXiv:2609.23490): no disponible como enlace verificado en la informacion proporcionada
