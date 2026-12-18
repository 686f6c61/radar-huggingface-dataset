# DevQuasar/allenai.molmoweb2_2B-RKNN

## Resumen

DevQuasar/allenai.molmoweb2_2B-RKNN es una conversión cuantizada a RKNN del modelo multimodal allenai/molmoweb2_2B, preparada para ejecutarse sobre los coprocesadores NPU Rockchip RK182x (familia RK1828) mediante el SDK RKNN3. No se trata de un checkpoint genérico en safetensors o GGUF: los ficheros `.rknn` y `.weight` solo funcionan con el runtime RKNN3 de Rockchip (`rkllm3-server` y las demos del model-zoo), lo que lo convierte en un artefacto de despliegue específico para hardware de borde.

El modelo base combina un LLM híbrido de atención lineal y atención completa tipo Qwen3.5-2B (24 capas, dimensión oculta 2048) con un codificador visual Qwen3.5-VL, y se distribuye en una única tarjeta RK1828 con 8 núcleos NPU. La conversión aplica cuantización W4A16 con grupo de 32 y mantiene una ventana de contexto de 16 384 tokens con caché KV en FP16.

Su relevancia radica en que permite ejecutar un VLM conversacional de 2B parámetros íntegramente en NPU Rockchip, sin GPU, con una API compatible con OpenAI servida localmente por `rkllm3-server`. Es un caso claro de inferencia multimodal en dispositivos embebidos con presupuesto de memoria y consumo muy restringidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM híbrido de atención lineal y atención completa (Qwen3.5-2B) + codificador visual Qwen3.5-VL; 24 capas, dimensión oculta 2048 |
| Parametros totales | 2B (según nombre del modelo base); desglose exacto no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16 384 tokens |
| Tipos de cuantizacion | W4A16, normal, grupo 32; embeddings en FP16; caché KV en FP16 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | RKNN (`.rknn` compilado + `.weight` cuantizado + `.embed.bin` FP16 + tokenizer en GGUF) |
| Plataforma objetivo | Rockchip RK1828 (familia RK182x), 8 núcleos NPU por tarjeta, 1 tarjeta |
| Toolkit de conversión | RKNN3 Toolkit 1.1.0 |
| Runtime probado | RKNN3 runtime 1.2.0 sobre RK1828 |
| Entrada de visión | 384x384 (patch 16, merge espacial 2), marcadores `vision_start` / `image_pad` / `vision_end` |
| Tokenizer | Plantilla de chat Qwen3.5 (`im_start` / `im_end`) |

## Arquitectura y entrenamiento

El modelo base allenai/molmoweb2_2B emplea un LLM híbrido que alterna capas de atención lineal con capas de atención completa, siguiendo el diseño de Qwen3.5-2B, junto con un codificador visual Qwen3.5-VL. La conversión a RKNN mantiene esta arquitectura pero compila el grafo para los 8 núcleos NPU del RK1828 y separa el modelo en dos componentes: el LLM de texto (`MolmoWeb2-2B-llm.rknn`) y el codificador visual en modo prune (`MolmoWeb2-2B-vision.rknn`), ambos con sus ficheros de pesos cuantizados asociados.

La cuantización aplicada es W4A16 con grupo de 32, un esquema agresivo que reduce el peso en memoria a costa de cierta pérdida de fidelidad: la propia model card advierte de que los resultados pueden diferir ligeramente respecto al modelo original. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat Qwen3.5.
- Comprensión de imágenes (image-text-to-text) con entradas de 384x384 píxeles.
- Razonamiento y respuesta a preguntas sobre el contenido visual.
- Integración con API compatible con OpenAI mediante `rkllm3-server` (endpoint `/v1/chat/completions`).
- Ejecución local en NPU Rockchip sin GPU ni aceleración externa.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, agentes o modo de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en dispositivos de borde: el modelo puede procesar imágenes de 384x384 y responder preguntas sobre ellas en un RK1828, adecuado para cámaras industriales, inspección de producto o kioscos interactivos donde no hay GPU disponible.
- Atención al cliente con soporte de imagen: gracias a la ventana de 16 384 tokens y a la API compatible con OpenAI, se puede desplegar un chatbot que reciba capturas o fotos del usuario y mantenga conversaciones multi-turno con contexto largo.
- Clasificación y descripción automática de imágenes en flujos de trabajo documentales: digitalización de formularios, tickets o etiquetas con un VLM de 2B ejecutándose íntegramente en NPU.
- Automatización de accesibilidad: generación de descripciones textuales de imágenes para aplicaciones de lectura asistida en hardware embebido de bajo consumo.
- Prototipado de aplicaciones multimodales en placas Rockchip: el soporte de `rkllm3-server` con `--model2` para el codificador visual permite integrar el modelo en demos del model-zoo y validar pipelines de visión-lenguaje antes de portar a producción.
- Inferencia privada en local: al ejecutarse en un módulo NPU sin conexión a servicios en la nube, es adecuado para escenarios con requisitos de privacidad o conectividad intermitente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware obligatorio: un módulo NPU Rockchip RK1828 (familia RK182x); el LLM y el codificador visual se ejecutan en la misma tarjeta.
- Memoria: el repositorio ocupa 2,5 GB; el modelo se distribuye en cuantización W4A16 con embeddings FP16 y caché KV en FP16, pero no se especifica el consumo exacto de VRAM/NPU memory.
- GPU: no aplica; el artefacto no está pensado para GPU ni para runtime CUDA/ROCm.
- Despliegue: exclusivamente mediante RKNN3 runtime 1.2.0 (`rknn3-rk182x-m2`, con `librknn3_api`, `rkllm3_server` y `rknn3_llm_cli`). No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Plataforma |
|---|---|---|---|---|---|
| DevQuasar/allenai.molmoweb2_2B-RKNN | 2B | 16 384 | Texto + imagen | No disponible | NPU Rockchip RK1828 (RKNN3) |
| allenai/molmoweb2_2B (base) | 2B | No disponible | Texto + imagen | No disponible | GPU/CPU genérica |
| Qwen3.5-2B (LLM base) | 2B | No disponible | Texto | No disponible | GPU/CPU genérica |
| Qwen3.5-VL (encoder base) | No disponible | No disponible | Visión | No disponible | GPU/CPU genérica |

La comparativa se limita a los componentes declarados en la model card; no se dispone de datos de rendimiento ni de licencias del modelo base ni de los modelos Qwen3.5 de referencia en la información proporcionada.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: los autores advierten de que las salidas pueden diferir ligeramente respecto al modelo original.
- El artefacto solo funciona con el runtime RKNN3 de Rockchip sobre RK182x; no es portable a otras plataformas ni a formatos estándar como safetensors o GGUF.
- La resolución de entrada visual está fijada en 384x384, lo que limita el detalle perceptible en imágenes de alta resolución.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados.
- No se han publicado benchmarks ni métricas de latencia o throughput.
- Todos los ficheros (`.rknn`, `.weight`, `.embed.bin`, tokenizer y `config.json`) deben mantenerse en el mismo directorio, ya que las herramientas derivan los nombres de los ficheros asociados a partir del nombre base del `.rknn`.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/DevQuasar/allenai.molmoweb2_2B-RKNN
- Modelo base: https://huggingface.co/allenai/molmoweb2_2B
- Sitio del autor: https://devquasar.com
- Repositorio del autor (logo y recursos): https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
