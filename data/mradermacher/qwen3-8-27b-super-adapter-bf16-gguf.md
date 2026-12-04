# mradermacher/Qwen3.8-27B-super-adapter-bf16-GGUF

## Resumen

Qwen3.8-27B-super-adapter-bf16-GGUF es una distribución de cuantizaciones estáticas en formato GGUF del modelo prithivMLmods/Qwen3.8-27B-super-adapter-bf16, preparada por el cuantizador habitual mradermacher. No se trata de un modelo entrenado desde cero, sino de un derivado del modelo base indicado, empaquetado para su uso con llama.cpp y entornos compatibles con GGUF. El modelo base declara 27.320.697.856 parámetros (unos 27,3 mil millones) y una licencia Apache 2.0.

La model card del repositorio describe el modelo como un adaptador orientado a agentes y a entornos de ejecución de tareas (harness), con etiquetas que mencionan decodificación especulativa (MTP), GRPO y async-GRPO, LoRA, tool calling y entornos como Harbor, OpenEnv o Hermes. El conjunto de datos de entrenamiento declarado incluye harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. La información pública disponible es escasa y no detalla la arquitectura interna ni los resultados de evaluación.

La relevancia de esta ficha radica en que ofrece versiones cuantizadas listas para descargar (desde Q2_K de 11,3 GB hasta Q8_0 de 29,1 GB), lo que permite ejecutar un modelo de 27B en hardware de consumo con pérdida de calidad controlada. El repositorio acumula 1.983 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado; la model card no especifica transformer, MoE ni híbrida) |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además mmproj-Q8_0 y mmproj-f16 (suplemento multimodal) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones estáticas); el modelo base está en bf16/safetensors |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base en la documentación proporcionada. Los tags del repositorio mencionan MTP (multi-token prediction) y decodificación especulativa, lo que sugiere que el modelo incorpora mecanismos de predicción de múltiples tokens para acelerar la generación. También aparecen etiquetas relacionadas con GRPO y async-GRPO, lo que indica que el modelo base pudo haber sido ajustado mediante aprendizaje por refuerzo con verificación (RLVR) sobre entornos de tareas, y con LoRA como técnica de adaptación.

El entrenamiento declarado se apoya en cuatro datasets orientados a agentes y evaluación de terminal: harness-hub/scale800-harbor, harness-hub/harness-adapters, harness-hub/termgrade-train-harbor y ai-and/termgrade-environments. No se especifica el número de tokens de entrenamiento, la composición exacta del corpus ni si hubo fases de RLHF o DPO adicionales. El repositorio de mradermacher es únicamente una conversión a GGUF: no aporta información nueva sobre el entrenamiento, solo sobre el empaquetado y las cuantizaciones.

## Capacidades

- Generación de texto conversacional en inglés, según el campo language de la model card.
- Soporte declarado para agentes y razonamiento multi-paso (tags agents, harbor, openenv).
- Tool calling y function calling, según los tags hermes y opencode.
- Integración con entornos de ejecución de tareas y terminal (termgrade, harness-adapter).
- Decodificación especulativa mediante MTP, orientada a reducir la latencia de generación.
- Posible soporte multimodal: el repositorio incluye archivos mmproj (Q8_0 y f16) que actúan como suplemento multimodal para llama.cpp, aunque la model card no detalla qué modalidades cubre.
- Ajuste mediante GRPO/async-GRPO y LoRA, según los tags del repositorio.
- No se documentan capacidades específicas de matemáticas, visión o audio más allá de la mención genérica a mmproj.

## Casos de uso

- Agentes autónomos de terminal: el modelo está etiquetado con termgrade y harness-adapter, por lo que encaja en pipelines donde un agente ejecuta comandos, interpreta la salida y corrige errores en bucle.
- Automatización de tareas de desarrollo con tool calling: puede conectarse a herramientas externas (editores, gestores de repositorios, shells) mediante function calling, integrándose en flujos tipo opencode.
- Evaluación de entornos de agente: los datasets de entrenamiento (scale800-harbor, termgrade-environments) sugieren que el modelo sirve como referencia para probar harness de agentes y comparar políticas.
- Asistente conversacional con contexto de sesión: al ser un modelo de 27B, permite conversaciones multi-turno con mayor coherencia que modelos de 7B-8B, aunque la longitud de contexto no está documentada.
- Despliegue local en estación de trabajo: las cuantizaciones Q4_K_M (17,1 GB) y Q5_K_M (19,7 GB) permiten ejecutarlo en GPUs de consumo de 24 GB (RTX 3090/4090) con llama.cpp u Ollama.
- Prototipado de pipelines de decodificación especulativa: la inclusión de MTP permite experimentar con técnicas de aceleración en entornos de investigación.
- Generación de código asistida en local: con Q8_0 (29,1 GB) en una GPU de 32 GB o con Q4_K_M en 24 GB, se puede usar como copiloto de código sin depender de la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repositorio de mradermacher no incluye métricas de MMLU, HumanEval, GSM8K ni de tareas de agente, y tampoco se han encontrado en la información proporcionada datos del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia (según cuantización, sin contar overhead de contexto):
  - Q2_K: ~11,3 GB
  - Q3_K_S: ~12,4 GB
  - Q3_K_M: ~13,8 GB
  - Q3_K_L: ~15,0 GB
  - IQ4_XS: ~15,8 GB
  - Q4_K_S: ~15,9 GB
  - Q4_K_M: ~17,1 GB
  - Q5_K_S: ~19,1 GB
  - Q5_K_M: ~19,7 GB
  - Q6_K: ~22,5 GB
  - Q8_0: ~29,1 GB
  - mmproj-Q8_0: ~0,7 GB; mmproj-f16: ~1,0 GB (adicionales si se usa el modo multimodal)
- GPU recomendadas:
  - RTX 4090 / RTX 3090 (24 GB): Q4_K_M y Q5_K_M caben con margen ajustado; Q6_K requiere gestión cuidadosa del contexto.
  - RTX 5090 / A6000 (32 GB): Q8_0 y Q6_K con contexto amplio.
  - A100 40/80 GB y H100: despliegue de mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, desde Q2_K (11,3 GB) hasta Q6_K (22,5 GB) en tarjetas de 16-24 GB; Q8_0 necesita 32 GB o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-inference (para el modelo base en bf16, no para GGUF), y servidores compatibles con la API de OpenAI mediante llama.cpp.
- Latencia y throughput estimados: no disponibles. La presencia de MTP y decodificación especulativa sugiere mejoras de latencia frente a decodificación autoregresiva estándar, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-super-adapter-bf16-GGUF (este) | ~27,3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones estáticas; orientado a agentes y tool calling |
| Qwen2.5-32B-Instruct (referencia de la familia Qwen) | ~32,8B | 128k (según documentación pública de Qwen) | Apache 2.0 | safetensors, GGUF | Modelo generalista con contexto largo documentado |
| Gemma 2 27B | ~27B | 8k (según documentación pública de Google) | Gemma license | safetensors, GGUF | Tamaño comparable, licencia más restrictiva |
| Mistral Small 24B | ~24B | 32k (según documentación pública de Mistral) | Apache 2.0 | safetensors, GGUF | Alternativa europea con licencia permisiva |

La comparación se ofrece como referencia de categoría; no se dispone de datos de rendimiento del modelo de esta ficha para establecer una comparación cuantitativa. Los datos de contexto y parámetros de los modelos alternativos provienen de su documentación pública y pueden variar según la versión.

## Limitaciones y advertencias

- La información pública es muy escasa: no se documentan arquitectura, contexto, composición del dataset ni resultados de evaluación, lo que dificulta validar su calidad antes de desplegarlo.
- El modelo está declarado únicamente en inglés (language: en); el rendimiento en castellano no está verificado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de 27B, especialmente en tareas de agente donde el modelo debe ejecutar acciones reales; se recomienda supervisión humana en producción.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_S) degradan la calidad; la propia model card marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rápidas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datasets de entrenamiento (harness-hub, ai-and) por si imponen restricciones adicionales.
- El repositorio incluye archivos mmproj para uso multimodal, pero la model card no documenta qué modalidades ni con qué calidad; no debe asumirse soporte de visión robusto.
- No se especifica la longitud de contexto soportada; planificar despliegues con ventanas largas requiere validación empírica.
- El modelo base es un adaptador derivado (super-adapter); su comportamiento puede diferir del de un Qwen3.8 estándar y no está claro qué pesos base subyacen.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/Qwen3.8-27B-super-adapter-bf16-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/Qwen3.8-27B-super-adapter-bf16
- Cuantizaciones imatrix/weighted: https://huggingface.co/mradermacher/Qwen3.8-27B-super-adapter-bf16-i1-GGUF
- Página de descarga del cuantizador: https://hf.tst.eu/model#Qwen3.8-27B-super-adapter-bf16-GGUF
- FAQ y solicitudes de cuantización: https://huggingface.co/mradermacher/model_requests
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Comparativa de tipos de cuantización (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Dataset harness-hub/scale800-harbor: https://huggingface.co/datasets/harness-hub/scale800-harbor
- Dataset harness-hub/harness-adapters: https://huggingface.co/datasets/harness-hub/harness-adapters
- Dataset harness-hub/termgrade-train-harbor: https://huggingface.co/datasets/harness-hub/termgrade-train-harbor
- Dataset ai-and/termgrade-environments: https://huggingface.co/datasets/ai-and/termgrade-environments
