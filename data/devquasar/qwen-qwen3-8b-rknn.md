# DevQuasar/Qwen.Qwen3-8B-RKNN

## Resumen

DevQuasar/Qwen.Qwen3-8B-RKNN es una conversión del modelo Qwen/Qwen3-8B de Alibaba para ejecutarse sobre aceleradores NPU de Rockchip de la familia RK182x (RK1828). No se trata de un checkpoint genérico en safetensors o GGUF: el repositorio contiene artefactos compilados con el toolkit RKNN3 1.1.0 que solo funcionan con el runtime de Rockchip (`rkllm3-server`), por lo que su utilidad está restringida a hardware específico de borde.

El modelo base es un transformer decoder-only denso de 8.000 millones de parámetros, 36 capas, dimensión oculta 4096 y 32 cabezas de atención con 8 cabezas KV, con un vocabulario de 151.936 tokens. La conversión aplica cuantización W4A16 (pesos en 4 bits, activaciones en 16 bits) con grupo de 32 y divide el modelo en dos etapas de 18 capas cada una para repartirlas entre dos tarjetas RK1828, elevando la ventana de contexto de 6.144 tokens (una tarjeta) a 32.768 tokens (dos tarjetas).

Su relevancia es acotada pero concreta: permite desplegar un LLM de 8B con razonamiento y modo thinking sobre NPUs de bajo consumo en lugar de GPUs, algo relevante para integradores de sistemas embebidos, robótica o dispositivos industriales con Rockchip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3ForCausalLM), 36 capas, hidden 4096, 32 cabezas / 8 KV |
| Parametros totales | 8B (modelo base Qwen3-8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (configuración de 2 tarjetas); 6.144 tokens con 1 tarjeta |
| Tipos de cuantizacion | W4A16, normal, group32; KV cache Int4_to_F16 |
| Idiomas soportados | No disponible (no se detalla en la información proporcionada) |
| Licencia | No disponible |
| Formato de pesos | Artefactos RKNN3 (`.rknn`, `.weight`, `.safetensors` para rope cache, `.embed.bin`, `.tokenizer.gguf`) |
| Toolkit de conversion | RKNN3 Toolkit 1.1.0 |
| Plataforma objetivo | Rockchip RK1828 / RK182x, 2 tarjetas, 8 núcleos NPU por tarjeta |
| Runtime | RKNN3 runtime 1.2.0 (`rkllm3-server`, `rknn3-rk182x-m2`) |
| Tamano del repo | 5,9 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-8B: un transformer decoder-only denso de 36 capas con dimensión oculta 4096, 32 cabezas de atención y 8 cabezas KV (GQA), y un vocabulario de 151.936 tokens. La conversión no modifica la arquitectura, sino que compila el grafo y cuantiza los pesos para el NPU de Rockchip mediante RKNN3 Toolkit 1.1.0.

El despliegue se hace mediante un pipeline split en dos etapas: la etapa 0 contiene las capas 0-17 y la etapa 1 las capas 18-35 más la normalización final y la cabeza LM. Cada etapa incluye su propio archivo `.rknn`, pesos `.weight` y una caché de RoPE externa en `.safetensors` almacenada en host. La cuantización W4A16 es con pérdida, por lo que las salidas pueden diferir ligeramente respecto al modelo original. No se proporcionan detalles sobre datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF/DPO en la información disponible.

## Capacidades

- Generación de texto conversacional con plantilla de chat de Qwen3 (`<|im_start|>` / `<|im_end|>`).
- Modo thinking con etiquetas think, configurable en el servidor (`--reasoning-format deepseek` mueve el texto de razonamiento a `message.reasoning_content`; `--reasoning off` lo desactiva).
- Razonamiento multi-paso y matemáticas (heredado del modelo base Qwen3-8B).
- Generación de código y tareas de programación (heredado del modelo base).
- API compatible con OpenAI a través de `rkllm3-server`, con endpoint `/v1/chat/completions`.
- Soporte de contexto largo de hasta 32.768 tokens en configuración de dos tarjetas.
- Capacidades multilingües: no detalladas en la información proporcionada.
- Tool calling / function calling: no se documenta explícitamente en la información disponible.

## Casos de uso

- Despliegue en dispositivos de borde con NPU Rockchip: integración de un LLM de 8B en equipos industriales, gateways o sistemas embebidos que incorporan dos módulos RK1828, evitando el uso de GPU dedicada.
- Asistentes conversacionales locales en hardware de bajo consumo: el modelo expone una API compatible con OpenAI vía `rkllm3-server`, lo que permite conectar clientes existentes (por ejemplo, interfaces de chat o SDKs que hablan el protocolo OpenAI) sin adaptar el cliente.
- Procesamiento de documentos largos en el dispositivo: la ventana de 32.768 tokens con la configuración de dos tarjetas permite resumir o analizar informes, contratos o registros de cierta extensión sin recortar el contexto.
- Razonamiento asistido con modo thinking en entornos aislados: para tareas de análisis técnico o diagnóstico donde se quiere el trazo de razonamiento separado en `reasoning_content` y no hay conectividad a la nube.
- Generación de código en herramientas internas de desarrollo: al heredar las capacidades de Qwen3-8B, puede usarse para autocompletado o explicación de fragmentos en entornos de desarrollo con hardware Rockchip.
- Prototipado y evaluación de pipelines de IA en borde: útil para equipos que quieren medir latencia y calidad de un LLM de 8B sobre NPU antes de decidir una arquitectura de despliegue en producción.
- Educación e investigación en sistemas embebidos: permite estudiar el particionado en capas, la cuantización W4A16 y el uso de caché de RoPE externa en un caso real documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Dos módulos NPU Rockchip RK1828 (familia RK182x) obligatorios para la configuración de contexto 32.768; una sola tarjeta limita el contexto a 6.144 tokens.
- 8 núcleos NPU por tarjeta; el pipeline reparte 18 capas en cada etapa.
- Runtime RKNN3 1.2.0 (`rknn3-rk182x-m2`), que incluye `librknn3_api` y `rkllm3-server`.
- No es ejecutable en GPU convencional (A100, H100, RTX 4090) ni en consumer GPU: los artefactos `.rknn` solo corren en el runtime de Rockchip.
- No compatible con vLLM, llama.cpp, Ollama ni TGI; el único servidor documentado es `rkllm3-server`.
- Tamaño del repositorio: 5,9 GB, distribuido en dos etapas `.rknn`/`.weight`, dos cachés de RoPE `.safetensors`, tabla de embeddings FP16 (`.embed.bin`) y tokenizer en `.gguf`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DevQuasar/Qwen.Qwen3-8B-RKNN | 8B | 32.768 (2 tarjetas RK1828) | RKNN3, `rkllm3-server` | No disponible | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen3-8B (base) | 8B | No especificado aquí | Safetensors / transformers | No disponible en la información | Hugging Face |
| Conversiones GGUF de Qwen3-8B | 8B | Según runtime | GGUF / llama.cpp, Ollama | No disponible | Ampliamente disponible |

La comparativa se limita a estos tres casos porque la información proporcionada no incluye otros modelos de la misma categoría (LLM de 8B compilados para NPU Rockchip). Frente al modelo base y a las conversiones GGUF, la diferencia clave es el runtime: RKNN solo funciona en hardware Rockchip, mientras que safetensors y GGUF son portables entre GPUs y CPUs.

## Limitaciones y advertencias

- La cuantización W4A16 es con pérdida: las salidas pueden diferir ligeramente respecto al modelo original Qwen3-8B.
- Dependencia total de hardware Rockchip RK182x y del runtime RKNN3 1.2.0; no se puede ejecutar en GPU ni CPU estándar.
- Requiere dos tarjetas RK1828 para alcanzar los 32.768 tokens de contexto; con una sola, el límite baja a 6.144 tokens.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La licencia no está disponible en la información proporcionada, por lo que no se puede confirmar si el uso comercial está permitido; conviene verificar la licencia del modelo base Qwen3-8B antes de desplegar.
- Los idiomas soportados no están documentados en la información disponible.
- No se documenta soporte explícito de tool calling ni de function calling en la información proporcionada.
- El servidor `rkllm3-server` es el único runtime documentado; no hay integración con ecosistemas estándar como vLLM, llama.cpp u Ollama.
- Los archivos `.weight` deben colocarse junto a su `.rknn` correspondiente y hay que pasar `--stage-count 2` y la caché de RoPE `_seg0.safetensors`; una configuración incorrecta impide el arranque.
- Riesgo de alucinación: inherente a los LLM de 8B; no hay datos de benchmarks que permitan cuantificarlo en esta conversión.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DevQuasar/Qwen.Qwen3-8B-RKNN
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Sitio del autor: https://devquasar.com
- Repositorio del autor (logo y recursos): https://github.com/csabakecskemeti/devquasar
- Apoyo al autor: https://ko-fi.com/L4L416YX7C
