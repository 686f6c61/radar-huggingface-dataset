# mu2solutions/Molmo2-8B-GGUF

## Resumen

Molmo2-8B es un modelo multimodal abierto desarrollado por el Allen Institute for AI (Ai2) que combina un codificador visual SigLIP con un backbone de texto Qwen3-8B de 8.190.817.280 parámetros. La arquitectura emplea un proyector de cross-attention con pooling que conecta ambos componentes, y se distribuye bajo licencia Apache 2.0. El modelo está disenado para tareas de image-text-to-text, es decir, generación de texto condicionada por imágenes.

La ficha que nos ocupa, sin embargo, no es el modelo original sino una conversión a formato GGUF publicada por Mu2 Solutions para su uso con llama.cpp. Esta conversión reviste interés práctico porque permite ejecutar el modelo en hardware de consumo mediante cuantización, pero arrastra una limitación crítica documentada por el propio autor: la generación visual sobre la variante de 8B no funciona correctamente, mientras que el texto sí está verificado.

El contexto de relevancia es doble. Por un lado, Molmo2 representa el esfuerzo de Ai2 por mantener un ecosistema multimodal plenamente abierto frente a alternativas propietarias. Por otro, esta conversión concreta ilustra los problemas de integración cuando el soporte de una arquitectura aún no ha llegado al repositorio upstream de llama.cpp, obligando a usar un fork experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision encoder) + proyector de cross-attention con pooling + backbone de texto Qwen3 (arquitectura `qwen3`) |
| Parametros totales | 8.190.817.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (rope freq base 1.000.000) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (texto); proyector mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); MIT (runtime y conversor del fork) |
| Formato de pesos | GGUF (texto y mmproj separados) |

## Arquitectura y entrenamiento

El modelo original Molmo2-8B de Ai2 sigue una arquitectura multimodal compuesta por tres piezas: un codificador visual SigLIP ViT, un proyector SwiGLU con cross-attention y pooling, y un modelo de lenguaje Qwen3-8B como backbone de texto. El proyector tiene una `projection_dim` de 4096 y el mmproj contiene 315 tensores. El backbone de texto emplea la arquitectura `qwen3` con rope freq base de 1.000.000, dato leído del `config.json` original y verificado contra la publicación de Ai2.

La conversión a GGUF se realizó desde la revisión `e28fa28597e5` del modelo fuente (congelada el 2026-01-23), usando el conversor HF-to-GGUF de llama.cpp junto con el conversor de visión Molmo2 de Mu2 en el commit `c3d25ece9`. La plantilla de chat se incrustó desde el repositorio fuente. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto: verificada a través del endpoint de completado de `llama-server`; el prompt "The capital of France is" devuelve " Paris. The capital of France is Paris. The capital of France is Paris."
- Procesamiento de imágenes: el grafo de codificación visual se ejecuta hasta completarse, pero la generación visual sobre esta variante de 8B está rota (emite tokens de relleno en lugar de describir la imagen).
- Conversación multi-turno: la model card indica que el repositorio es conversacional y la plantilla de chat está incrustada.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, audio): no disponible en la información proporcionada.

## Casos de uso

- Generación de texto en local: el modelo puede usarse como LLM de texto de 8B parámetros en formato GGUF con `llama-server -m Molmo2-8B-text-Q4_K_M.gguf --jinja -c 8192`, adecuado para entornos sin GPU donde se prioriza la portabilidad sobre el rendimiento.
- Prototipado de pipelines multimodales: sirve para validar la integración de un codificador SigLIP con un backbone Qwen3 en llama.cpp, aunque la generación visual no funcione en esta variante de 8B.
- Investigación sobre conversión de modelos: el repositorio documenta el proceso completo de conversión (conversor, layout de tokens de imagen, verificación de tensores), lo que lo convierte en material de referencia para quien aborde conversiones similares.
- Evaluación de forks de llama.cpp: útil para equipos que necesiten probar el soporte experimental de Molmo2 antes de que llegue a upstream, comparando el comportamiento del 4B (funcional) frente al 8B (roto).
- Despliegue en hardware de consumo: con Q4_K_M (5,03 GB) el modelo de texto cabe en GPUs de gama media con suficiente VRAM, aunque el proyector debe ejecutarse en CPU por el fallo de Vulkan.
- Reproducción de fallos y depuración: el repositorio incluye documentación del crash de Vulkan en `clip_image_batch_encode` y del problema de generación visual, útil para quien depure integraciones de visión en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para texto: F16 requiere 16,4 GB; Q8_0 requiere 8,71 GB; Q4_K_M requiere 5,03 GB. El proyector mmproj F16 añade 943 MB.
- GPU recomendadas: no disponible en la información proporcionada. El autor verificó en una configuración CPU-only (Intel i3-2100, sin GPU).
- Cabe en GPU de consumo: Q4_K_M (5,03 GB) y Q8_0 (8,71 GB) son compatibles con GPUs de consumo con VRAM suficiente; F16 requiere GPUs de gama alta.
- Opciones de despliegue: `llama-server` y `llama-mtmd-cli` del fork `MuataSr/llama.cpp`, rama `molmo2-frozen-b11936` (basada en upstream build b11936). No hay soporte en upstream `ggml-org/llama.cpp` (verificado en v1.0.0, build 12359).
- Latencia: la codificación visual tarda aproximadamente 493.673 ms y 502.118 ms por vista de 378x378 en un i3-2100 sin F16C (unos 8 minutos). No hay datos de throughput de texto.
- Advertencia de offload: la ruta Vulkan está rota; el offload del codificador visual a una Intel Arc A770 provoca segfault en `GGML_OP_GET_ROWS` dentro de `clip_image_batch_encode`, por lo que debe usarse `--no-mmproj-offload`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Molmo2-8B (esta conversion) | 8.190.817.280 | no disponible | Rota en 8B | Apache 2.0 | GGUF | Experimental (fork) |
| Molmo2-4B (conversion de Mu2) | no disponible | no disponible | Funcional | Apache 2.0 | GGUF | Experimental (fork) |
| allenai/Molmo2-8B (original) | 8.190.817.280 | no disponible | no disponible | Apache 2.0 | safetensors | Disponible |

## Limitaciones y advertencias

- La generación visual está rota en esta variante de 8B: dado un prompt de descripción de imagen, el modelo emite "The image<im_patch><frame_start>" seguido de espacios en blanco hasta agotar el presupuesto de tokens (probado con 40 y 90 tokens). No describe la imagen.
- El fallo se ha aislado a la interfaz entre los embeddings de imagen y el modelo de texto, no a los pesos ni al formato del proyector. La plantilla de chat, los metadatos del tokenizer y del proyector son idénticos a los del 4B funcional.
- El proyector fue reemplazado el 2026-09-28: la versión anterior (943.332.544 bytes) usaba un layout fusionado `mm.pool.kv` y omitía `mm.image_patch_add`, por lo que el soporte actual lo rechaza al cargar. Es necesario descargar la versión nueva (943.346.336 bytes).
- El soporte de Molmo2 no está en upstream llama.cpp; requiere el fork experimental de Mu2. Esto implica riesgo de mantenimiento y falta de garantías de estabilidad.
- La ruta Vulkan está rota para el codificador visual (segfault en Intel Arc A770); hay que ejecutar con `--no-mmproj-offload`.
- La codificación visual es extremadamente lenta en CPU sin F16C (unos 8 minutos por vista de 378x378).
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible.
- Licencia: los pesos son Apache 2.0 sin restricciones adicionales; el runtime y el conversor del fork son MIT. No se documentan restricciones para uso comercial en los pesos.
- El repositorio no ha recibido ningún "like" y tiene 1.797 descargas, lo que sugiere una adopción limitada y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mu2solutions/Molmo2-8B-GGUF
- Modelo base: https://huggingface.co/allenai/Molmo2-8B
- Fork de llama.cpp: https://github.com/MuataSr/llama.cpp (rama `molmo2-frozen-b11936`)
- Documentación del crash de Vulkan: https://github.com/MuataSr/llama.cpp/blob/molmo2-v1/docs/molmo2-vulkan-vision-crash.md
- Notas de layout de tokens de imagen: https://github.com/MuataSr/llama.cpp/blob/upstream-b11936/docs/molmo2-image-token-layout.md
- Instrucciones de compilación del fork: `docs/build.md` dentro del árbol del fork
