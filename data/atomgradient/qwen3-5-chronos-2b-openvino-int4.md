# AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4

## Resumen

Qwen3.5-Chronos-2B-OpenVINO-INT4 es un paquete de modelo publicado por AtomGradient el 15 de diciembre de 2026 y actualizado el 28 de diciembre de 2026. Se presenta como un paquete «lockless `llm`» y un puente de manifold de roles continuo y firmado (`256d`) para Chronos v0.8.0, con enrutamiento `AUTO` en menos de 2 ms entre los backends `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`, arbitraje Tier-2 sin texto (`VSP1`) y retransmisión Path B. El nombre del repositorio indica una base Qwen3.5 de 2B de parámetros cuantizada en INT4 para el runtime OpenVINO, aunque la model card no detalla la arquitectura del modelo base.

El problema que aborda es el despliegue de un modelo conversacional de 2B en dispositivo (*on-device*) con enrutamiento entre aceleradores y capacidades declaradas de aprendizaje continuo, evitando un servidor centralizado. La relevancia actual radica en su empaquetado compacto (1,8 GB de repositorio), su orientación a inferencia local y una licencia poco convencional que excluye explícitamente a Anthropic y a sus productos.

La información disponible es escasa: no se publican idiomas soportados, pipeline, resultados de benchmarks ni detalles de entrenamiento. La ficha refleja únicamente los datos verificables de la model card y de los metadatos del repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre indica base Qwen3.5; la model card no describe la arquitectura) |
| Parámetros totales | 2B (según el nombre del modelo; no confirmado en la model card) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | INT4 (según el nombre del modelo; detalles de esquema no disponibles) |
| Idiomas soportados | No disponible |
| Licencia | MITNC-1.1-NoClaude (`LicenseRef-MITNC-1.1-NoClaude`), source-available, no OSI open source |
| Formato de pesos | No disponible explícitamente; el paquete incluye artefactos cuantizados y puentes de manifold firmados `.v9rk` / `.v9pp`, orientados al runtime OpenVINO |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni el proceso de entrenamiento: no se indica número de tokens, composición del dataset, ni si hubo RLHF, DPO u otro ajuste por preferencias. El nombre sugiere una base Qwen3.5 de 2B de parámetros cuantizada en INT4 para el runtime OpenVINO, pero esto no se confirma con detalle técnico en la información proporcionada.

La innovación destacable que sí se documenta es el componente Chronos v0.8.0 que acompaña al paquete: un enrutador `AUTO` sin bloqueos con latencia inferior a 2 ms entre `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`; un puente de manifold de roles continuo y firmado de 256 dimensiones; arbitraje Tier-2 sin texto (`VSP1`); y retransmisión Path B. También se declara aprendizaje continuo (*continual-learning*) como etiqueta del modelo. El paquete se distribuye como «lockless `llm` model package».

## Capacidades

- Generación de texto como caso base de un LLM (capacidad inferida del tipo de modelo; no detallada en la model card).
- Enrutamiento automático entre backends de cómputo (`APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN`, `CPU_SIMD`) con latencia declarada inferior a 2 ms.
- Arbitraje Tier-2 sin texto mediante `VSP1`.
- Puente de manifold de roles continuo y firmado de 256 dimensiones (`.v9rk` / `.v9pp`).
- Aprendizaje continuo (etiqueta declarada; no se detallan mecanismos ni requisitos).
- Despliegue local en dispositivo (*on-device*).
- Razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en dispositivo con OpenVINO: el paquete INT4 de 1,8 GB permite ejecutar un LLM de 2B en Intel CPU/GPU o NPU mediante OpenVINO, adecuado para entornos sin conectividad o con requisitos de privacidad.
- Enrutamiento multiacelerador: Chronos v0.8.0 selecciona entre Apple Metal, CUDA, Vulkan, OpenVINO o CPU SIMD con enrutamiento `AUTO` inferior a 2 ms, útil en equipos heterogéneos donde el backend óptimo depende del hardware disponible.
- Prototipado de aprendizaje continuo: la etiqueta *continual-learning* y los puentes `.v9rk`/`.v9pp` apuntan a experimentos de adaptación de rol o estado del modelo sin reentrenamiento completo; requiere validar el mecanismo con la documentación de `chronos-learn==0.8.0`.
- Arbitraje y coordinación de agentes sin texto: el arbitraje Tier-2 `VSP1` y la retransmisión Path B pueden emplearse en sistemas multiagente donde la selección de ruta se decide por señales no textuales.
- Evaluación de licencias restrictivas: el modelo sirve como caso de estudio de licencias source-available con cláusulas de exclusión (prohibición de uso por Anthropic, Claude, Claude Code y ClaudeBot), relevante para equipos de cumplimiento legal.
- Experimentación académica en despliegue cuantizado: útil para comparar INT4 sobre OpenVINO frente a otras cuantizaciones en hardware de consumo, siempre que se midan métricas propias al no haber benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento declarado es el del enrutador Chronos: latencia inferior a 2 ms para el enrutamiento `AUTO`. No hay cifras de throughput, perplejidad ni evaluaciones de tareas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 1,8 GB y el modelo es INT4 de 2B, por lo que el peso en memoria debería ser del orden de 1–2 GB más overhead de runtime, pero esto es una estimación no confirmada por el autor.
- GPU recomendadas: no disponible. El paquete declara compatibilidad con `APPLE_METAL`, `CUDA`, `OPENVINO`, `VULKAN` y `CPU_SIMD`.
- GPU de consumo: previsiblemente ejecutable en GPU de consumo por el tamaño de 2B en INT4, pero no se confirma en la información disponible.
- Opciones de despliegue: `chronos-learn==0.8.0` y `chronos-infer==0.8.0` mediante pip, con descarga vía `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible, salvo el enrutamiento `AUTO` inferior a 2 ms.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Ausencia de benchmarks, idiomas soportados, longitud de contexto y detalles de entrenamiento: impide evaluar calidad y adecuación sin pruebas propias.
- Licencia `MITNC-1.1-NoClaude`: source-available, no OSI open source. Prohíbe el uso por Anthropic, Claude, Claude Code, ClaudeBot y por laboratorios de IA que practiquen restricción asimétrica de investigación o acceso VIP. Requiere revisión legal antes de uso comercial.
- Atribución de pesos base: la model card remite a `NOTICE.md` y `LICENSE-weights.txt`; los términos originales del modelo base deben respetarse.
- Riesgo de alucinación: inherente a los LLM; no se han publicado evaluaciones que lo cuantifiquen.
- Dependencia de un ecosistema propietario: el paquete requiere `chronos-learn` y `chronos-infer` en versión 0.8.0, lo que introduce dependencia de un runtime específico.
- Adopción muy baja: 51 descargas y 0 «likes» en el momento de la consulta, lo que reduce la evidencia comunitaria sobre estabilidad y calidad.
- Etiquetas de modelo: la model card no documenta el uso de etiquetas think ni modos de razonamiento extendido.

## Enlaces

- Hugging Face: https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4
- Licencia (LICENSE): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4/blob/main/LICENSE
- Atribución (NOTICE.md): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4/blob/main/NOTICE.md
- Términos de pesos (LICENSE-weights.txt): https://huggingface.co/AtomGradient/Qwen3.5-Chronos-2B-OpenVINO-INT4/blob/main/LICENSE-weights.txt
