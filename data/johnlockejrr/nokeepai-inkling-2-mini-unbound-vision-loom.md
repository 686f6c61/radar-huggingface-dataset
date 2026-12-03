# johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-vision-loom

## Resumen

nokeepai-Inkling-2-Mini-Unbound-vision-loom es un paquete de inferencia multimodal publicado por el usuario johnlockejrr que empaqueta el modelo de lenguaje nokeepai/Inkling-2-Mini-Unbound junto con un codificador visual (mmproj-F16.gguf) para su uso con el runtime hrx-loom 0.3.0 sobre hardware AMD Strix Halo. No se trata de un modelo entrenado desde cero, sino de una distribución cuantizada y adaptada del modelo base, con pesos de texto en formato GGUF (UD-Q4_K_XL) y un proyector de visión separado.

El paquete resuelve un problema de despliegue: permite ejecutar un modelo multimodal con capacidades de visión sobre aceleradores AMD integrados mediante el stack loom, incluyendo decodificación especulativa (drafter) y un modo de razonamiento configurable (thinking-effort). Está pensado para entornos donde no se dispone de GPUs NVIDIA y se quiere aprovechar el hardware Strix Halo.

La relevancia actual radica en su carácter de distribución de nicho: combina cuantización GGUF, visión multimodal y un servidor compatible con la API de OpenAI (chat/completions con partes image_url). La información pública sobre el modelo base (parámetros, contexto, datos de entrenamiento) no está disponible en la ficha proporcionada, por lo que muchos datos técnicos deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini-Unbound; vision: CLS ViT con pad-align y patch-outer merge 2x2, proyector GELU-ERF) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (pesos de texto); mmproj-F16.gguf (proyector de vision en FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (texto + mmproj), paquete loom (model.json) |

## Arquitectura y entrenamiento

El paquete distribuye los pesos del modelo base nokeepai/Inkling-2-Mini-Unbound en formato GGUF cuantizado a UD-Q4_K_XL, junto con un codificador visual separado (mmproj-F16.gguf). La ruta de imagen emplea un ViT de tipo CLS con pad-align, un merge de parches 2x2 compatible con la función build_patch_merge_permute de llama.cpp y un proyector GELU-ERF. El chat integra bloques por parte `<|content_image|>` e inyección de esfuerzo de razonamiento (thinking-effort).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base pasó por RLHF o DPO. El paquete incluye un drafter para decodificación especulativa (tag speculative-decoding y dflash), lo que sugiere que el modelo base está preparado para acelerar la generación mediante un modelo borrador. Tampoco se documentan innovaciones de atención lineal ni arquitecturas híbridas; la información disponible se limita al pipeline de visión y al empaquetado para el runtime loom.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Procesamiento de imágenes: acepta partes `image_url` en estilo OpenAI y las procesa mediante el codificador visual inkling2v.
- Razonamiento configurable: admite `chat_template_kwargs.reasoning_effort` (por ejemplo, "none" para respuestas cortas), lo que implica un modo de pensamiento ajustable.
- Decodificación especulativa con drafter incluido en el paquete, orientada a reducir latencia.
- Integración con el servidor loom-serve y el runtime hrx-loom 0.3.0.
- Soporte de cuantización GGUF para despliegue en hardware AMD Strix Halo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente en la información disponible.

## Casos de uso

- Asistente conversacional con imágenes sobre hardware AMD Strix Halo: el paquete permite servir un endpoint compatible con OpenAI que acepta imágenes y texto, adecuado para prototipos locales sin GPU NVIDIA.
- Análisis de capturas de pantalla o documentos escaneados: gracias al codificador visual y al procesamiento por partes `<|content_image|>`, se pueden enviar imágenes junto con preguntas de texto para extraer información.
- Despliegue en estaciones de trabajo con acelerador integrado: el formato GGUF UD-Q4_K_XL y el runtime loom permiten ejecutar el modelo en un único dispositivo AMD, reduciendo los requisitos de memoria frente a pesos en FP16.
- Respuestas de baja latencia en producción: el drafter de decodificación especulativa y la opción `reasoning_effort: "none"` permiten obtener respuestas cortas con menor coste computacional.
- Evaluación de modelos multimodales en entornos de investigación: al ser un paquete reproducible con `loom-fetch`, facilita la comparación de resultados entre configuraciones de cuantización y hardware.
- Integración en pipelines de chat internos: el servidor expone una API compatible con OpenAI, lo que simplifica la conexión con clientes y frameworks existentes sin reescribir integraciones.
- Prototipado de asistentes con razonamiento ajustable: la inyección de thinking-effort permite alternar entre modos rápidos y modos con mayor profundidad de razonamiento según la tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (acelerador integrado), según los tags `strix-halo` y las instrucciones de despliegue.
- VRAM estimada: no disponible. El tamaño del repositorio figura como 0.0 GB, lo que no permite estimar el consumo real de memoria.
- GPU recomendadas: AMD Strix Halo; no se documentan requisitos para A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el paquete está orientado a AMD Strix Halo.
- Despliegue: hrx-loom 0.3.0 mediante `pipx install "hrx-loom[hf]>=0.3.0"`, `loom-fetch` y `loom-serve` con `--device=amdgpu://` y `--pool_backing=fixed`.
- Restricción operativa: el autor indica servir con un único servidor ligado a GPU en Strix Halo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones del modelo base que permitan una comparación rigurosa con alternativas de la misma categoría.

## Limitaciones y advertencias

- El paquete tiene la marca `inference: false` en su model card, lo que indica que no está pensado para inferencia directa a través de la librería estándar de Hugging Face, sino mediante el runtime loom.
- Requiere el stack hrx-loom 0.3.0 y hardware AMD Strix Halo; no se garantiza su funcionamiento en otras plataformas.
- El tamaño del repositorio se muestra como 0.0 GB, lo que puede indicar que los pesos se resuelven desde el repositorio base o que la información está incompleta.
- No se documentan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el modelo ni sobre el paquete de despliegue.
- El proyecto parece mantenido por un autor individual en su tiempo libre; no hay garantías de soporte continuado.
- La cuantización UD-Q4_K_XL puede degradar la calidad respecto a los pesos originales, especialmente en tareas de visión o razonamiento complejo.
- No se dispone de información sobre el modelo base (parámetros, contexto, datos de entrenamiento), lo que dificulta evaluar su idoneidad para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-vision-loom
- Modelo base GGUF: https://huggingface.co/johnlockejrr/nokeepai-Inkling-2-Mini-Unbound-GGUF
- Modelo original: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
- Apoyo al autor: https://ko-fi.com/johnlockejrr
