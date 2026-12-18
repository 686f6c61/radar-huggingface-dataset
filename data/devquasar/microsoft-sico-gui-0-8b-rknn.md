# DevQuasar/microsoft.Sico-GUI-0.8B-RKNN

## Resumen

Sico-GUI-0.8B-RKNN es la conversión al formato RKNN3 del modelo microsoft/Sico-GUI-0.8B, un VLM (vision-language model) de 0,8B parámetros orientado a la automatización de interfaces gráficas (GUI agents) en Android y móviles. Lo publica DevQuasar, que convierte checkpoints abiertos para que funcionen sobre aceleradores NPU de Rockchip, en este caso la familia RK182x (RK1828).

No se trata de un checkpoint genérico de safetensors ni de GGUF: los pesos están compilados para ejecutarse únicamente con el runtime RKNN3 de Rockchip (`rkllm3-server` o `rknn3_llm_cli`), por lo que no es portable a GPU de NVIDIA ni a CPU mediante llama.cpp. El interés actual del modelo radica en que permite ejecutar un agente visual de UI en hardware embebido de bajo consumo (una tarjeta RK1828 con 8 núcleos NPU), cuantizado en W4A16 con grupo de 32 y con una ventana de contexto de 16.384 tokens.

El modelo base combina un LLM híbrido de atención lineal y atención completa (estilo Qwen3.5-0.8B, 24 capas) con un codificador visual Qwen3.5-VL. La conversión mantiene el codificador de visión en la misma tarjeta que el LLM, con entrada de imagen a 384x384 y 144 tokens visuales por imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM híbrido de atención lineal y atención completa (Qwen3.5-0.8B, 24 capas) + codificador visual Qwen3.5-VL |
| Parametros totales | 0,8B (modelo base); el checkpoint RKNN no desglosa parámetros por componente |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | W4A16, normal, group size 32; KV cache en FP16; embeddings en FP16 |
| Idiomas soportados | no disponible (la model card no detalla idiomas; hereda los del modelo base) |
| Licencia | no disponible en la ficha de Hugging Face (el modelo base se cita como MIT en la model card) |
| Formato de pesos | RKNN3 (`.rknn` compilado + `.weight` cuantizado + `.embed.bin` + tokenizer `.gguf` + `config.json`) |

## Arquitectura y entrenamiento

El modelo base microsoft/Sico-GUI-0.8B emplea un LLM de 0,8B con arquitectura híbrida de atención lineal y atención completa (familia Qwen3.5, 24 capas) acoplado a un codificador visual Qwen3.5-VL. La conversión a RKNN3 se realizó con el RKNN3 Toolkit 1.1.0 para la plataforma RK1828 (familia RK182x), con una única tarjeta que aloja tanto el LLM como el codificador visual, 8 núcleos NPU y cuantización W4A16 con grupo de 32. El codificador visual se compila en modo pruned/pruned-preprocess, con entrada de 384x384, patch de 16 y merge espacial de 2, lo que produce 144 tokens de imagen por captura.

El pipeline de visión utiliza los tokens especiales `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y el tokenizador sigue la plantilla de chat de Qwen3.5 (`<|im_start|>` / `<|im_end|>`) con soporte de etiquetas think para el bloque opcional de razonamiento previo a la respuesta. La cuantización W4A16 es con pérdida: la propia model card advierte de que las salidas pueden diferir ligeramente respecto al modelo original. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento opcional previo a la respuesta (bloque think, activable o no según la plantilla de chat).
- Comprensión de imágenes (image-text-to-text) con resolución de entrada fija de 384x384 y 144 tokens visuales por imagen.
- Actuación como agente de GUI en Android y móviles: interpretación de capturas de pantalla para localizar elementos y emitir acciones de interfaz.
- Conversación multi-turno con ventana de 16.384 tokens, adecuada para mantener el historial de interacciones de UI.
- Compatibilidad con API compatible OpenAI a través de `rkllm3-server` (endpoints `/v1/chat/completions`), con entrada de imagen en base64.
- Soporte de tool calling y razonamiento multi-paso: no disponible de forma explícita en la información proporcionada.
- Capacidades multilingües: no disponible; no se detallan idiomas en la model card.
- Capacidades de audio: no disponibles.

## Casos de uso

- Automatización de pruebas de UI en Android: el modelo recibe capturas de pantalla de la aplicación bajo test, identifica el elemento objetivo y sugiere la acción (tap, scroll, input); encaja en pipelines de QA móvil porque funciona en una NPU embebida de bajo consumo sin depender de la nube.
- Agente de accesibilidad en dispositivo: integrado en un terminal o dispositivo con RK1828, interpreta la pantalla y guía al usuario con instrucciones paso a paso, aprovechando los 16.384 tokens de contexto para mantener el estado de la tarea.
- Asistente de navegación móvil para usuarios mayores: describe el contenido de la pantalla y sugiere el siguiente toque, con la ventaja de ejecutarse localmente y no enviar capturas a servidores externos.
- RPA (automatización robótica de procesos) en kioscos y dispositivos industriales con pantalla táctil: el modelo analiza la interfaz y genera secuencias de acciones para flujos repetitivos, con latencia local y sin coste de API.
- Prototipado de agentes GUI en hardware embebido: desarrolladores que quieran validar flujos de agente visual sobre Rockchip antes de portar a producción, usando `rkllm3-server` con la API compatible con OpenAI.
- Monitorización visual de aplicaciones: el modelo puede describir el estado de una pantalla en una frase (por ejemplo, "hay un diálogo de error con dos botones") para sistemas de telemetría o alertas en dispositivos sin GPU.
- Evaluación de modelos de agente GUI en entornos de bajo presupuesto energético: útil para comparar el rendimiento de Sico-GUI-0.8B en NPU frente a versiones en GPU, midiendo la degradación introducida por W4A16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni evaluaciones específicas de agentes GUI, ni comparativas con el modelo base sin cuantizar.

## Requisitos de hardware

- NPU: una tarjeta Rockchip RK1828 (familia RK182x) con 8 núcleos NPU; LLM y codificador visual se ejecutan en la misma tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (paquete `rknn3-rk182x-m2`, que incluye `librknn3_api`, `rkllm3_server` y `rknn3_llm_cli`); el modelo se compiló con el toolkit 1.1.0 y esa combinación está verificada contra el runtime 1.2.0.
- VRAM: no aplica; el despliegue es sobre NPU, no sobre GPU. El repositorio ocupa 1,1 GB en disco.
- GPU recomendadas: no disponible; el checkpoint no es ejecutable en GPU NVIDIA, AMD ni en CPU mediante llama.cpp, vLLM, TGI u Ollama.
- Opciones de despliegue: `rkllm3-server` (API compatible con OpenAI, con o sin entrada de imagen) y `rknn3_llm_cli`; también los demos del RKNN3 model-zoo.
- Latencia y throughput: no disponibles en la información proporcionada.
- Mantener todos los ficheros (`.rknn`, `.weight`, `.embed.bin`, tokenizer `.gguf` y `config.json`) en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros compañeros a partir del nombre base del `.rknn`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sico-GUI-0.8B-RKNN (este) | 0,8B | 16.384 | RKNN3, NPU Rockchip RK1828 | no disponible en la ficha (base citado como MIT) | Hugging Face, 0 descargas y 0 likes en el momento de la consulta |
| microsoft/Sico-GUI-0.8B | 0,8B | no disponible | safetensors (checkpoint original) | MIT según la model card del conversor | Hugging Face |
| Otros VLM de ~0,8B para GUI (p. ej. variantes de Qwen2.5-VL-3B o similares) | 3B o superior | variable | safetensors / GGUF | variable según familia | Hugging Face |

La comparativa con alternativas concretas de la misma categoría (VLM de menos de 1B para agentes GUI en NPU Rockchip) no está disponible en la información proporcionada. Frente al checkpoint original, la versión RKNN añade portabilidad a NPU a cambio de una cuantización W4A16 con pérdida y de la dependencia exclusiva del runtime RKNN3.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: la model card advierte de que las salidas pueden diferir ligeramente respecto al modelo original, lo que puede afectar a la precisión en la localización de elementos de UI.
- El checkpoint solo se ejecuta con el runtime RKNN3 de Rockchip (`rkllm3-server` / `rknn3_llm_cli`); no es un GGUF ni un safetensors genérico y no funciona en GPU ni en CPU.
- Requiere hardware específico: una tarjeta RK1828 (RK182x) con 8 núcleos NPU y el runtime 1.2.0; la combinación toolkit 1.1.0 + runtime 1.2.0 es la verificada.
- Resolución de imagen fija de 384x384 con 144 tokens visuales: puede perder detalle en pantallas de alta densidad o con texto pequeño, relevante en tareas de agente GUI.
- Licencia: la ficha de Hugging Face no indica licencia; la model card del conversor cita MIT para el modelo base, pero conviene verificar los términos del checkpoint RKNN antes de uso comercial.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingüe más allá de lo que soporte el modelo base.
- Riesgo de alucinación en la descripción de pantallas y en la elección de acciones de UI; en producción conviene validar las acciones antes de ejecutarlas.
- Sesgos conocidos: no disponibles en la información proporcionada.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/microsoft.Sico-GUI-0.8B-RKNN
- Modelo base: https://huggingface.co/microsoft/Sico-GUI-0.8B
- Web del conversor: https://devquasar.com
- Repositorio del conversor (logo y recursos): https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
