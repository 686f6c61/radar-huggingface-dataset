# jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web

## Resumen

`jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web` es un paquete `.task` listo para ejecutarse en navegador, derivado de Gemma 3 270M IT QAT de Google DeepMind y distribuido por el usuario `jmu1234567890`. Se trata de un artefacto de conversión y cuantización, no de un modelo entrenado desde cero: parte del checkpoint abliterado de Chris Swanson, que a su vez procede del modelo QAT sin cuantizar de Unsloth, y lo empaqueta para MediaPipe LLM Inference (`@mediapipe/tasks-genai`) con inferencia en WebGPU.

Resuelve un problema muy concreto: llevar un modelo de 270 millones de parámetros al cliente, sin servidor ni API, dentro de Chrome. El autor aplicó una técnica de reescalado del flujo residual (`s = 1/32`) para evitar los desbordamientos a `NaN` que el `bfloat16` original provoca al ejecutarse en `float16` por defecto en WebGPU, manteniendo una diferencia media absoluta de logits de `1,4e-4` frente a FP32. El resultado es un archivo de 289.654.876 bytes (276,24 MiB) con contexto máximo de 4096 tokens.

El modelo es relevante para casos de privacidad estricta y despliegue offline, pero no para tareas de razonamiento complejo: 270M parámetros y la ablación de salvaguardas limitan mucho su fiabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3), convertido a grafo LiteRT/MediaPipe `.task` |
| Parametros totales | 270 millones (Gemma 3 270M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (`kv_cache_max_len=4096`, caché KV transpuesta) |
| Tipos de cuantizacion | `dynamic_int8` (Q8): pesos INT8 de rango dinámico, activaciones FP32/FP16 |
| Idiomas soportados | No disponible en la model card (el modelo base Gemma 3 es multilingüe) |
| Licencia | Gemma (`license: gemma`) |
| Formato de pesos | `.task` (bundle MediaPipe/LiteRT con `TF_LITE_PREFILL_DECODE`, tokenizador y metadatos) |

Datos adicionales del artefacto: hash SHA-256 `33c72b7138922b50c7764a87f875fa29c3ccf445b9252151a9387e3508b3f4a`, firmas de prefill `prefill_128`, `prefill_512` y `decode`, tokenizador SentencePiece embebido con 262.144 entradas de vocabulario, `start_token="<bos>"`, `stop_tokens=["<eos>", "<end_of_turn>"]` y `stop_token_ids=[1, 106]`.

## Arquitectura y entrenamiento

La cadena de linaje es íntegramente derivada. El origen es `google/gemma-3-270m-it-qat-q4_0-unquantized`, el modelo Gemma 3 de 270M entrenado con *quantization-aware training* de Google DeepMind; Unsloth publicó la réplica `unsloth/gemma-3-270m-it-qat`; Chris Swanson generó el checkpoint abliterado `chrisswanson/gemma-3-270m-it-qat-abliterated` usando Heretic v1.0.1; y este repositorio aplica la conversión final con `litert-torch` 0.12.0. La abliteración elimina direcciones de activación asociadas a los rechazos del ajuste de instrucciones, de modo que el modelo no aplica la política de uso prohibido de Gemma a nivel de pesos.

La innovación técnica de este artefacto no está en el entrenamiento sino en la ingeniería de conversión. Los checkpoints de Gemma 3 viven en `bfloat16` y el flujo residual del 270M alcanza unos `97.700` en la capa 14, muy por encima del máximo de IEEE 754 `float16` (65.504), lo que produce `NaN` con la precisión por defecto de WebGPU (`CalculationsPrecision::F16`). Para evitarlo se aplica un reescalado exacto e invariante a escala de RMSNorm (`s = 1/32 = 0,03125`) sobre `embedding_scale` y las escalas `(1 + w)` de `post_attention_layernorm` y `post_feedforward_layernorm` de cada capa. Como todas las normalizaciones posteriores son invariantes a escala, los logits se conservan (diferencia media absoluta `1,4e-4` frente a FP32 sin escalar) mientras el pico intermedio baja a unos `3.053`, permitiendo ejecución en FP16 por defecto con `forceF32: false`.

## Capacidades

- Generación de texto en conversación de un solo turno y multiturno mediante plantilla `<start_of_turn>`: el bundle incrusta `prompt_template` y `prompt_templates` de Gemma 3 en `METADATA`.
- Comprensión y respuesta en instrucciones del ajuste IT heredado de Gemma 3 270M.
- Ejecución completamente local en el navegador mediante WebGPU con `@mediapipe/tasks-genai` 0.10.30, sin llamadas de red ni servidor.
- Carga de prompts largos: usa `prefill_512` cuando el texto de entrada es extenso; el autor verificó una consulta de recuperación de 355 tokens.
- Multilingüismo heredado del modelo base: no documentado en este repositorio, pero el tokenizador de 262.144 entradas da cobertura amplia.
- No dispone de tool calling, function calling, agente, visión, audio ni modo de razonamiento explícito en esta conversión: el pipeline es `text-generation` puro.

## Casos de uso

- Asistente de escritorio integrado en una aplicación web: el modelo puede atender preguntas cortas dentro de la página, con la caché KV de 4096 tokens, sin enviar datos del usuario a ningún servidor.
- Procesamiento de textos sensibles en el cliente: informes médicos, currículos o mensajes privados que nunca deben salir del dispositivo pueden resumirse o reformularse con una carga de `~2,7 s` en Chrome.
- Autocompletado y generación de borradores en editores web: la ventana de 4096 tokens permite mantener el historial de la sesión, y el coste nulo de infraestructura lo hace viable en productos con muchos usuarios gratuitos.
- Demostraciones educativas de inferencia LLM en el navegador: sirve para explicar cuantización INT8, paletización de KV y WebGPU en talleres, dado que el paquete es un único archivo `.task` descargable.
- Jugabilidad y narrativa generativa en páginas web: diálogos de personajes en juegos HTML5 o ficción interactiva, donde la latencia baja (217 ms para un haiku en Apple Silicon con Metal 3) mantiene la sensación de tiempo real.
- Redacción de prompts de un modelo mayor: por su tamaño y coste, puede generar variaciones de instrucciones o plantillas de forma local antes de llamar a un modelo de la nube.
- Filtrado previo en entornos offline: clasificación o reescritura de mensajes en aplicaciones PWA que funcionan sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio solo documenta verificaciones funcionales del autor: carga en unos 2,7 s en Chrome headless con WebGPU sobre Apple Silicon (Metal 3), generación de un haiku en 217 ms con `topK: 1, temperature: 0` (coincidente byte a byte con la ejecución en CPU con `ai-edge-litert`) y respuesta correcta a una consulta de recuperación de 355 tokens en 159 ms.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 276,24 MiB y el peso Q8 se sitúa en torno a 270 MB; con caché KV para 4096 tokens y overhead de WebGPU, el consumo reside en unos 400-600 MB de memoria de GPU compartida.
- GPU recomendadas: cualquier adaptador WebGPU con soporte FP16. Verificado en Apple Silicon (Metal 3); en GPU dedicada son apropiadas RTX 3060/4060 o superiores. La política por defecto `forceF32: false` usa FP16 nativo.
- Cabe en GPU de consumo: sí, en prácticamente cualquier iGPU o GPU discreta con WebGPU, y también en móviles con Chrome y WebGPU activado.
- Opciones de despliegue: `@mediapipe/tasks-genai` (JavaScript, WebGPU/WASM), y en servidor o escritorio mediante `ai-edge-litert`. No está disponible como GGUF para llama.cpp ni como formato vLLM/TGI.
- Latencia y throughput: 217 ms para una generación corta y 159 ms para un prefill de 355 tokens en Apple Silicon; el autor no publica cifras de tokens por segundo ni medidas en otras plataformas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (`jmu1234567890/...-litert-web`) | 270M | 4096 | `.task` Q8 | Gemma | Abliterado, solo navegador vía MediaPipe |
| `chrisswanson/gemma-3-270m-it-qat-abliterated` | 270M | 4096 | safetensors | Gemma | Checkpoint de origen, requiere backend PyTorch/Transformers |
| `unsloth/gemma-3-270m-it-qat` | 270M | 4096 | safetensors | Gemma | Versión sin abliterar del QAT de Google |
| `google/gemma-3-270m-it-qat-q4_0-unquantized` | 270M | 4096 | safetensors | Gemma | Original con salvaguardas intactas y cuantización Q4_0 integrada |

El repositorio de este modelo es el único de la comparativa ejecutable directamente en el navegador con `@mediapipe/tasks-genai`; las otras tres versiones necesitan un entorno de servidor o de escritorio con un runtime de inferencia generalista.

## Limitaciones y advertencias

- La abliteración elimina los mecanismos de rechazo, por lo que el modelo puede producir contenido que viola la política de uso prohibido de Gemma; usar en producción con estos pesos exige filtros externos.
- Con 270M parámetros la tasa de alucinación es alta y falla en tareas de razonamiento aritmético complejo o de varios pasos; el ejemplo del autor muestra un error al aludir a un dato no preguntado ("floor 3").
- La ventana de 4096 tokens se comparte entre prompt y generación; prompts largos reducen el espacio disponible para la respuesta.
- `@mediapipe/tasks-genai` 0.10.30 en web ignora las plantillas incrustadas en `METADATA` (`MakeSessionForPredict` las limpia), así que la aplicación debe añadir los delimitadores `<start_of_turn>user\n...<end_of_turn>\n<start_of_turn>model\n` manualmente; de lo contrario la calidad degrada notablemente.
- Los pesos están cuantizados a INT8 dinámico: esperar pérdida de precisión frente al checkpoint en FP32 y decisiones algo más erráticas en tareas finas.
- La licencia Gemma incluye condiciones de uso y obligaciones de atribución; es obligatorio respetar los términos y la política de uso prohibido de Google pese a la ablación.
- La model card no documenta los idiomas soportados ni sesgos concretos; la evaluación de sesgo y de cobertura lingüística debe realizarse por cuenta del integrador.
- El soporte de WebGPU varía entre navegadores y dispositivos; en Android y Linux puede requerir flags o versiones recientes de Chrome.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jmu1234567890/gemma-3-270m-it-qat-abliterated-litert-web
- Checkpoint base abliterado: https://huggingface.co/chrisswanson/gemma-3-270m-it-qat-abliterated
- Réplica QAT de Unsloth: https://huggingface.co/unsloth/gemma-3-270m-it-qat
- Modelo original de Google: https://huggingface.co/google/gemma-3-270m-it-qat-q4_0-unquantized
- Paper de Gemma 3: https://arxiv.org/abs/2503.19786
- Paquete npm `@mediapipe/tasks-genai`: https://www.npmjs.com/package/@mediapipe/tasks-genai
- Repositorio `litert-torch`: https://github.com/google-ai-edge/litert-torch
- Repositorio Heretic: https://github.com/p-e-w/heretic
- Demostración web oficial del autor referenciada: https://github.com/tylermullen/Gemma3
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
