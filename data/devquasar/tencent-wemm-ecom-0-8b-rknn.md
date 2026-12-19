# DevQuasar/tencent.WeMM-Ecom-0.8B-RKNN

## Resumen

WeMM-Ecom-0.8B-RKNN es la conversion al formato RKNN3 del modelo multimodal tencent/WeMM-Ecom-0.8B, realizada por DevQuasar para ejecutarse sobre coprocesadores NPU Rockchip RK182x (familia RK1828). El modelo original combina un LLM hibrido de atencion lineal y atencion completa basado en Qwen3.5-0.8B (24 capas, dimension oculta 1024) con un codificador de vision Qwen3.5-VL, lo que le permite procesar entradas de imagen y texto de forma conversacional.

El paquete no es un checkpoint generico en GGUF o safetensors: los ficheros `.rknn` y `.weight` solo funcionan con el runtime RKNN3 de Rockchip (herramientas `rkllm3-server` y `rknn3_llm_cli`). La conversion se ha compilado con el RKNN3 Toolkit 1.1.0 para la plataforma RK1828, con cuantizacion W4A16 (grupo 32), 8 nucleos NPU por tarjeta y una longitud de contexto de 16384 tokens.

Su relevancia radica en que permite desplegar un VLM de 0.8B parametros en hardware de borde de Rockchip, con API compatible con OpenAI a traves de `rkllm3-server`, lo que facilita integrar capacidades de vision y lenguaje en dispositivos empotrados sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM hibrido de atencion lineal y atencion completa (Qwen3.5-0.8B, 24 capas, hidden 1024) + codificador de vision Qwen3.5-VL (patch 16, spatial merge 2) |
| Parametros totales | 0.8B (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 16384 tokens |
| Tipos de cuantizacion | W4A16, normal, group32 (KV cache en Float16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | RKNN3 (`.rknn` + `.weight`), embeddings en `.embed.bin` (FP16), tokenizer en `.tokenizer.gguf` |

## Arquitectura y entrenamiento

El modelo base es un VLM que empareja un LLM Qwen3.5-0.8B de arquitectura hibrida (combinacion de atencion lineal y atencion completa) con 24 capas y dimension oculta 1024, junto a un codificador de vision Qwen3.5-VL que procesa imagenes de 384x384 con patch de 16 y fusion espacial de factor 2. La entrada de imagen se delimita mediante los marcadores `<|vision_start|>`, `<|image_pad|>` y `<|vision_end|>`, y el chat utiliza la plantilla de Qwen3.5 con `<|im_start|>` y `<|im_end|>`.

La version RKNN3 ha sido compilada con el RKNN3 Toolkit 1.1.0 para la plataforma RK1828, con una unica tarjeta que aloja tanto el LLM como el codificador de vision (8 nucleos NPU por tarjeta). La cuantizacion aplicada es W4A16 con grupo 32, lo que reduce el peso del modelo a aproximadamente 1.1 GB en el repositorio. El codificador de vision se compila en modo prune. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat con plantilla Qwen3.5.
- Comprension de imagenes y texto (image-text-to-text) con resolucion de entrada de 384x384.
- Razonamiento multimodal basico: descripcion de imagenes, respuesta a preguntas sobre contenido visual.
- Soporte de conversaciones multi-turno con ventana de contexto de 16384 tokens.
- Capacidad de procesamiento en hardware de borde mediante NPU Rockchip RK1828.
- Exposicion mediante API compatible con OpenAI a traves de `rkllm3-server` (endpoint `/v1/chat/completions`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Inspeccion visual en dispositivos empotrados: el modelo puede procesar imagenes de 384x384 en un RK1828 y responder preguntas sobre su contenido, adecuado para camaras de vigilancia, control de calidad en linea de produccion o lectura de etiquetas en terminales de borde.
- Asistente conversacional local con vision: integrado via `rkllm3-server` con API compatible con OpenAI, permite construir asistentes que combinan texto e imagen sin depender de la nube, aprovechando los 16384 tokens de contexto para conversaciones largas.
- Clasificacion y descripcion de productos en comercio electronico: el modelo base (WeMM-Ecom) esta orientado a tareas de comercio, por lo que puede generar descripciones de producto a partir de imagenes y texto en un dispositivo de bajo consumo.
- Automatizacion de atención al cliente en kioscos o terminales: con la API OpenAI-compatible, se puede desplegar un chatbot multimodal que atienda consultas con imagenes (por ejemplo, capturas de tickets o productos) en hardware Rockchip.
- Prototipado de VLM en borde para investigacion: permite validar pipelines de vision-lenguaje en NPU Rockchip sin necesidad de GPU, usando el runtime RKNN3 y el modelo-zoo de Rockchip.
- Procesamiento de documentos con imagenes en entornos con requisitos de privacidad: al ejecutarse localmente en un RK1828, los datos visuales no salen del dispositivo, lo que resulta adecuado para entornos sanitarios, industriales o administrativos con restricciones de confidencialidad.
- Integracion en pipelines de automatizacion industrial: el modelo puede recibir imagenes de camaras y generar respuestas textuales para sistemas de control, con la latencia propia de una NPU de borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- NPU: un modulo Rockchip RK1828 (familia RK182x); el LLM y el codificador de vision se ejecutan en la misma tarjeta.
- Runtime: RKNN3 runtime 1.2.0 (paquete `rknn3-rk182x-m2`: `librknn3_api`, `rkllm3_server`, `rknn3_llm_cli`), compilado con el toolkit 1.1.0.
- Nucleos NPU: 8 por tarjeta.
- VRAM: no aplica (no es una GPU); el modelo cuantizado W4A16 ocupa aproximadamente 1.1 GB en el repositorio.
- GPU recomendadas: no aplica; el modelo no esta pensado para GPU, solo para NPU Rockchip RK182x.
- Cabe en GPU consumer: no, el formato RKNN3 no es compatible con GPUs.
- Opciones de despliegue: `rkllm3-server` (API compatible con OpenAI, solo texto o con entrada de imagen) y `rknn3_llm_cli`; no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Ecom-0.8B-RKNN (este) | 0.8B | 16384 | RKNN3 / NPU Rockchip RK1828 | no disponible | Hugging Face (DevQuasar) |
| tencent/WeMM-Ecom-0.8B (base) | 0.8B | no disponible | Safetensors / GPU | no disponible | Hugging Face (tencent) |
| Qwen3.5-0.8B (LLM base) | 0.8B | no disponible | Safetensors, GGUF / GPU, CPU | no disponible | Hugging Face |
| Qwen3.5-VL (codificador de vision) | no disponible | no disponible | Safetensors / GPU | no disponible | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion W4A16 es con perdida: las salidas pueden diferir ligeramente del modelo original.
- El modelo solo funciona con el runtime RKNN3 de Rockchip; no es un checkpoint generico y no puede cargarse en vLLM, llama.cpp, Ollama ni TGI.
- Requiere hardware especifico (RK1828 / familia RK182x) y el runtime RKNN3 1.2.0; la combinacion toolkit 1.1.0 + runtime 1.2.0 es la verificada.
- Todos los ficheros (`.rknn`, `.weight`, `.embed.bin`, `.tokenizer.gguf`, `config.json`) deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros companeros a partir del nombre base del `.rknn`.
- La resolucion de entrada de vision esta fijada en 384x384, lo que limita el detalle de imagenes de alta resolucion.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no estan disponibles en la informacion proporcionada.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversion reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/tencent.WeMM-Ecom-0.8B-RKNN
- Modelo base: https://huggingface.co/tencent/WeMM-Ecom-0.8B
- Sitio del autor de la conversion: https://devquasar.com
- Repositorio del autor: https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
