# DevQuasar/ibm-granite.granite-4.2-3b-RKNN

## Resumen

Este repositorio contiene una conversión del modelo `ibm-granite/granite-4.2-3b` de IBM al formato RKNN3, realizada por DevQuasar, para ejecutarlo sobre los coprocesadores NPU Rockchip RK182x (probado en RK1828). No es un checkpoint genérico en GGUF o safetensors: solo funciona con el runtime RKNN3 de Rockchip (`rkllm3-server` o `rknn3_llm_cli`) y no puede cargarse en vLLM, llama.cpp, Ollama ni frameworks convencionales de GPU.

El modelo base es un decoder-only denso de 3.000 millones de parámetros, con 40 capas, orientado a razonamiento y conversación. La conversión emplea cuantización W4A16 (grupo de 32) con caché KV en Int4_to_F16, y reduce la ventana de contexto de los 131.072 tokens del modelo original a 65.536 tokens para ajustarse a la memoria de la tarjeta RK1828. El interés de esta ficha radica en que permite ejecutar un LLM de 3B con contexto largo y modo de razonamiento sobre hardware edge de bajo consumo, fuera del ecosistema habitual CUDA.

El repositorio ocupa 2,6 GB y se distribuye en cinco ficheros complementarios (`.rknn`, `.weight`, `.embed.bin`, `.tokenizer.gguf` y `config.json`) que deben mantenerse en el mismo directorio. La información disponible sobre licencia, idiomas soportados y benchmarks es muy limitada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (GraniteForCausalLM), 40 capas |
| Parámetros totales | 3B (modelo base `ibm-granite/granite-4.2-3b`) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en esta conversión (el modelo base soporta hasta 131.072) |
| Tipos de cuantización | W4A16, normal, group32; caché KV Int4_to_F16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | RKNN3 propietario (`.rknn` compilado + `.weight` + `.embed.bin` FP16 + `.tokenizer.gguf`) |
| Toolkit de conversión | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 1 tarjeta, 8 núcleos NPU |
| Runtime probado | RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`) |
| Plantilla de chat | Granite 4.2 (`<|im_start|>` / `<|im_end|>`, etiquetas think) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only denso con 40 capas y 3.000 millones de parámetros, identificado en la model card como `GraniteForCausalLM`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los detalla y solo referencia al modelo base.

La innovación técnica de este repositorio no está en el entrenamiento, sino en la conversión: compilación del grafo a RKNN3 para los 8 núcleos NPU del RK1828, cuantización W4A16 con grupos de 32, embeddings en FP16 y caché KV en Int4_to_F16. La cuantización W4A16 es con pérdida, por lo que los autores advierten de que las salidas pueden diferir ligeramente del modelo original. El modelo base es de razonamiento: la plantilla de chat inicia el turno del asistente con etiquetas think y el modelo emite una cadena de pensamiento antes de la respuesta final; con `rkllm3-server` puede activarse `--reasoning-format deepseek` para separar el razonamiento en `message.reasoning_content`.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Granite 4.2.
- Modo de razonamiento explícito mediante etiquetas think, con cadena de pensamiento antes de la respuesta final.
- Razonamiento y resolución de problemas de varios pasos (capacidad declarada del modelo base).
- Generación de código y matemáticas (capacidad esperada del modelo base; no verificada en esta conversión).
- Contexto largo de hasta 65.536 tokens, adecuado para documentos extensos y conversaciones largas.
- API compatible con OpenAI mediante `rkllm3-server` (endpoint `/v1/chat/completions`).
- Ejecución en NPU Rockchip RK182x con 8 núcleos por tarjeta.
- No se declara soporte de tool calling, function calling, visión, audio ni agentes en la información disponible.

## Casos de uso

- Asistente conversacional en edge: desplegar un chatbot local sobre un dispositivo con NPU RK1828 usando `rkllm3-server` como API compatible con OpenAI, sin depender de GPU ni de la nube, con contexto de 65.536 tokens para mantener conversaciones largas.
- Procesamiento de documentos extensos en dispositivo: resumir o responder preguntas sobre contratos, informes o manuales de decenas de miles de tokens directamente en el hardware edge, aprovechando la ventana de 65.536 tokens.
- Razonamiento con traza auditable: activar `--reasoning-format deepseek` para separar la cadena de pensamiento en `reasoning_content` y registrar el razonamiento del modelo en aplicaciones donde se requiere trazabilidad.
- Automatización industrial o de laboratorio: integrar el modelo en equipos con SoC Rockchip para tareas de clasificación de texto, extracción de entidades o generación de informes locales donde no hay conectividad o se exige privacidad de datos.
- Prototipado de agentes en hardware de bajo consumo: usar el endpoint OpenAI-compatible para conectar frameworks de orquestación existentes y validar flujos multi-paso en un dispositivo RK1828 antes de escalar a GPU.
- Evaluación comparativa de cuantización: medir la degradación de calidad de W4A16 group32 frente al modelo base `granite-4.2-3b` en FP16/BF16 para decidir si la pérdida es aceptable en producción.
- Educación e investigación en NPU: estudiar el rendimiento de LLMs de 3B sobre aceleradores Rockchip, comparando latencia y throughput con implementaciones en CPU o GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: módulo NPU Rockchip RK182x, probado en RK1828; 1 tarjeta con 8 núcleos NPU.
- No funciona en GPU NVIDIA, AMD ni en CPU genérica: el formato `.rknn` solo se ejecuta con el runtime RKNN3.
- Runtime: RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`, que incluye `librknn3_api`, `rkllm3-server` y `rknn3_llm_cli`).
- Toolkit de conversión: RKNN3 Toolkit 1.1.0 (combinación verificada contra el runtime 1.2.0).
- Tamaño del repositorio: 2,6 GB, repartidos entre modelo compilado, pesos cuantizados, embeddings FP16, tokenizador y configuración.
- Memoria: la ventana de contexto se limita a 65.536 tokens precisamente por la memoria de la tarjeta RK1828; no se dispone de cifras exactas de VRAM o memoria NPU consumida.
- Despliegue: `rkllm3-server` (API OpenAI-compatible) o `rknn3_llm_cli` (CLI). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/ibm-granite.granite-4.2-3b-RKNN (este) | 3B denso | 65.536 | RKNN3 / NPU Rockchip RK182x | No disponible | Hugging Face (0 descargas) |
| ibm-granite/granite-4.2-3b (base) | 3B denso | 131.072 | Safetensors / GPU, CPU | No disponible en esta ficha | Hugging Face |
| Conversiones GGUF de Granite 4.2 3B | 3B denso | Hasta 131.072 según build | GGUF / llama.cpp, Ollama | Según el conversor | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks ni de especificaciones de alternativas en la información proporcionada. La diferencia clave frente a las conversiones GGUF es la plataforma de ejecución: RKNN3 solo corre en NPU Rockchip, mientras que GGUF corre en CPU y GPU convencionales.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir del modelo original y la calidad puede degradarse en tareas sensibles.
- El contexto se reduce de 131.072 a 65.536 tokens respecto al modelo base, por limitaciones de memoria de la tarjeta RK1828.
- Solo se ejecuta en NPU Rockchip RK182x con el runtime RKNN3; no es portable a GPU, CPU ni a frameworks estándar.
- Los cinco ficheros del repositorio deben permanecer en el mismo directorio: las herramientas derivan los nombres de los ficheros complementarios a partir del nombre base `.rknn`.
- La licencia no está declarada en la información disponible; antes de uso comercial debe verificarse la licencia del modelo base `ibm-granite/granite-4.2-3b` y los términos del SDK RKNN3 de Rockchip.
- Los idiomas soportados no están declarados en la información disponible.
- El modelo emite etiquetas think por defecto; en producción conviene configurar `--reasoning-format deepseek` o gestionar el parseo de la cadena de pensamiento para no mezclarla con la respuesta final.
- Riesgo de alucinación inherente a modelos de 3B; no se han publicado evaluaciones de fiabilidad en esta conversión.
- El repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de funcionamiento más allá de la prueba declarada en RK1828 con runtime 1.2.0.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/ibm-granite.granite-4.2-3b-RKNN
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-3b
- Sitio del conversor: https://devquasar.com
- Repositorio del conversor: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
