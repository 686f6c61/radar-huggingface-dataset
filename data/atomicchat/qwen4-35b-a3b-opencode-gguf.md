# AtomicChat/Qwen4-35B-A3B-OpenCode-GGUF

## Resumen

Qwen4-35B-A3B-OpenCode-GGUF es una distribución cuantizada en formato GGUF del modelo base Qwen/Qwen4-35B-A3B, publicada por el equipo de Atomic Chat. Se trata de un modelo de arquitectura Mixture of Experts (MoE) al que se le ha fusionado un adaptador LoRA denominado OpenCode, entrenado específicamente para mejorar el comportamiento en tareas de programación agéntica dentro del entorno OpenCode. El resultado es un único archivo autónomo que incluye pesos, tokenizador y plantilla de chat, listo para inferencia local con llama.cpp.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo base de gran tamaño con activación dispersa (35B nominales, aunque el checkpoint real en safetensors suma 56.376.690.560 parámetros), una cuantización medida AD-IQ4_XS, y una fusión quirúrgica del adaptador que preserva las proyecciones modificadas en FP32 para evitar una doble cuantización. El adaptador solo toca las proyecciones query y value de la capa 39, lo que da una idea del alcance tan localizado del ajuste.

El paquete está pensado para desarrolladores que quieran ejecutar un asistente de código de gama alta en hardware propio o en servidores sin GPU dedicada, ya que el equipo documenta una prueba de humo funcional en CPU. La licencia apache-2.0 facilita su uso comercial, aunque conviene revisar las condiciones del modelo base original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts (MoE), según etiquetas del repositorio |
| Parámetros totales | 56.376.690.560 (checkpoint safetensors); el nombre comercial indica 35B |
| Parámetros activos | no disponible (el nombre "A3B" sugiere ~3B activos, sin confirmación en la información) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 1024` solo como prueba de arranque) |
| Tipos de cuantización | AD-IQ4_XS (base medida); proyecciones `blk.39.attn_q` y `blk.39.attn_v` en FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (archivo principal de 35.482.583.328 bytes); safetensors para el adaptador PEFT |
| Tamaño del repositorio | 35,5 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (revisión `849378c8db0d4537b7c6731738147378729d8920`) |
| Librería | gguf / llama.cpp |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos cuya nomenclatura indica aproximadamente 35.000 millones de parámetros con unos 3.000 millones activos por token, aunque el checkpoint real medido en safetensors arroja 56.376.690.560 parámetros totales, discrepancia que la información disponible no resuelve. Sobre esta base se aplicó una cuantización AD-IQ4_XS "medida", es decir, calibrada con una matriz de importancia (imatrix, según las etiquetas del repositorio) para minimizar la pérdida de calidad en las capas más sensibles.

El adaptador OpenCode se entrenó en dos fases: primero con supervisión (supervised training) y después con rollouts nativos de OpenCode, probablemente mediante aprendizaje por refuerzo, ya que la model card menciona un "RL parent" y un "supervised predecessor". El adaptador consta de cuatro tensores FP16 que apuntan exclusivamente a las proyecciones query y value de la capa 39 (indexación desde cero). La fusión se realizó decodificando la matriz base Q8_0, calculando `W + (16/8) × B × A` en FP64 y redondeando una sola vez a FP32, de modo que las proyecciones fusionadas quedan en FP32 en lugar de volver a cuantizarse a Q8_0. Esto añade 52.363.264 bytes al archivo y mantiene el error de redondeo máximo en 4,24e-08 para la proyección `attn_q`. El resultado es un GGUF autónomo que no requiere cargar el adaptador por separado; hacerlo aplicaría los pesos dos veces.

## Capacidades

- Generación de texto conversacional y finalización de instrucciones, con plantilla de chat incluida en el GGUF.
- Programación agéntica: el adaptador OpenCode está entrenado para flujos de trabajo de edición de código, ejecución de herramientas y resolución de tareas dentro del entorno OpenCode.
- Modo de razonamiento conmutables: la plantilla admite `chat_template_kwargs` con `enable_thinking`, lo que permite activar o desactivar las etiquetas think.
- Compatibilidad con endpoints estilo OpenAI (`/v1/chat/completions`) a través de `llama-server`, con alias de modelo configurable.
- Soporte de decodificación con plantilla Jinja (`--jinja`), necesaria para aplicar correctamente la plantilla de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling y function calling: no confirmado explícitamente en la información disponible, aunque el enfoque OpenCode sugiere uso con herramientas.

## Casos de uso

- Asistente de código en local para desarrolladores individuales: el GGUF de 35,5 GB cabe en una GPU de consumo con 24 GB o más si se ajusta el offload de capas, o puede ejecutarse íntegramente en CPU con `-ngl 0`, permitiendo autocompletado y refactorización sin enviar código a servicios externos.
- Automatización de tareas de mantenimiento en repositorios: gracias al adaptador OpenCode, el modelo puede encadenar pasos de lectura, edición y verificación sobre un proyecto, reduciendo el número de tokens de salida necesarios (la model card reporta un 26,9% menos de tokens en una tarea SQLite concreta).
- Integración en pipelines de CI/CD: mediante `llama-server` expuesto como endpoint compatible con OpenAI, se puede invocar desde scripts de revisión de código o generación de parches antes de fusionar una rama.
- Prototipado de agentes autónomos: la ventana de contexto y el modo thinking permiten mantener estado de conversación multi-turno en tareas de depuración iterativa, aunque la longitud exacta de contexto no está documentada.
- Evaluación comparativa de adaptadores: al publicarse también el adaptador en formato GGUF y PEFT, un equipo puede reproducir los experimentos de la model card cargando el adaptador sobre la base original con `--lora adapter/adapter.gguf`.
- Despliegue en entornos sin GPU: la prueba de humo documentada en CPU con `CUDA_VISIBLE_DEVICES=''` demuestra que el modelo arranca y responde en hardware modesto, útil para estaciones de trabajo sin acelerador.
- Investigación sobre cuantización selectiva: el enfoque de mantener ciertas proyecciones en FP32 tras fusionar un LoRA es un caso de estudio reproducible para quienes trabajan en técnicas de merge sin pérdida.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo reporta métricas internas de eficiencia en tokens de salida:

| Métrica | Resultado |
|---|---|
| Tarea SQLite seleccionada, 3 semillas | Base y base+LoRA pasan las 3 semillas |
| Tokens de salida totales en esa tarea | 10.935 → 7.991 (−26,9%) con LoRA externo |
| Comparación con el padre RL (8 pares resueltos conjuntamente) | −15,7% tokens de salida |
| Comparación con el predecesor supervisado (8 pares) | −13,1% tokens de salida |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo GGUF pesa 35,5 GB; con overhead de contexto y caché KV, se recomienda al menos 40 GB de VRAM para carga completa en GPU, o 24 GB con offload parcial de capas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB, con offload parcial). En GPUs de 16 GB o menos será necesario descargar capas a CPU.
- CPU: la model card documenta un arranque funcional con `-ngl 0 -t 4` y contexto de 1024 tokens, por lo que es viable en CPU aunque con latencia alta.
- Opciones de despliegue: llama.cpp (`llama-server`) es el soporte oficial, con build Linux en el commit `c1ba741d4b2f9f4a05b3689f21ccfd74c59e3b06`. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card solo indica que la configuración de CPU se usó para una prueba de humo, no para medición de rendimiento.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos en la información proporcionada. La comparación se limita a los elementos documentados:

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-OpenCode (este) | 56,4B totales (nominal 35B-A3B) | no disponible | apache-2.0 | GGUF + safetensors (adaptador) | LoRA OpenCode fusionado, cuantización AD-IQ4_XS |
| Qwen/Qwen4-35B-A3B (base) | 56,4B totales | no disponible | apache-2.0 | safetensors | Sin adaptador; requiere cargar LoRA por separado |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | No hay datos en la información disponible |

## Limitaciones y advertencias

- El adaptador solo modifica las proyecciones query y value de la capa 39; su efecto es muy localizado y puede no generalizar a tareas fuera del dominio OpenCode.
- Cargar el adaptador por separado sobre el GGUF fusionado aplicaría los pesos dos veces y degradaría la salida; hay que elegir un único modo de uso.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni filtros de seguridad.
- Riesgo de alucinación inherente a los modelos generativos; no hay evaluación publicada de factualidad.
- La longitud de contexto no está especificada; el ejemplo de la model card usa 1024 tokens solo para la prueba de arranque, no como máximo.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- La licencia apache-2.0 aplica a este artefacto, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El repositorio requiere autenticación mientras sea privado, según indica la propia model card.
- El build de llama.cpp recomendado es un commit concreto; versiones distintas pueden no cargar el archivo correctamente.
- Los benchmarks reportados miden eficiencia en tokens, no calidad; no hay evidencia publicada de mejora en precisión de código.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-OpenCode-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA con detalles de evaluación: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-OpenCode-LoRA-Step6
- Repositorio de Atomic Chat en GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- Sitio de Atomic Chat: https://atomic.chat/
- Discord del proyecto: https://discord.gg/8wGSsvmg4V
- Cuenta de X: https://x.com/atomic_chat_hq
