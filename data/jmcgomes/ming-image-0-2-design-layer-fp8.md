# jmcgomes/Ming-Image-0.2-Design-Layer-fp8

## Resumen

Ming-Image-0.2-Design-Layer-fp8 es una compilación cuantizada en FP8 del modelo inclusionAI/Ming-Image-0.2-Design-Layer, publicada por el usuario jmcgomes. Se trata de un modelo de difusión multimodal (image-text-to-image) con arquitectura híbrida DiT + MLLM, orientado a tareas de descomposición por capas y rigging de personajes. El objetivo de esta versión es reducir el peso del modelo original (que se distribuye en fp32) para que pueda ejecutarse en GPUs de 24 GB de VRAM, manteniendo la fidelidad de los resultados.

El modelo base pertenece a la familia Ming-Image de inclusionAI y emplea un transformer de difusión (DiT) de 30 bloques principales junto con un modelo de lenguaje multimodal (MLLM) con capas MoE de 256 expertos enrutados. Esta build fp8 cuantiza las capas de atención y FFN del DiT y los expertos enrutados del MLLM, dejando el resto de tensores en bf16.

Es relevante ahora porque permite desplegar un pipeline de generación y descomposición de imágenes con requisitos de hardware notablemente menores que el original, con una licencia MIT permisiva y una penalización de cuantización declarada de solo el 2,6-2,7 % relativo por tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (30 bloques principales) + MLLM con MoE (256 expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) con escalas per-tensor y per-row; NF4 (bitsandbytes, block 64, sin doble cuantizacion) para los expertos del MLLM |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (diffusers) |

## Arquitectura y entrenamiento

La arquitectura combina un transformer de difusión (DiT) con un modelo de lenguaje multimodal (MLLM). El DiT consta de 30 bloques principales en los que las capas Lineales de atención y FFN se han convertido a float8_e4m3fn con una escala por tensor (`<module>._wscale`); el resto de tensores del DiT permanecen en bf16 (el original los distribuye en fp32). El MLLM contiene capas MoE con 256 expertos enrutados, apilados en `<layer>.mlp.grouped.{gu,dn}` en float8_e4m3fn con escalas bf16 por fila (`{gu,dn}_s`).

El modelo base incluye además un conector, un MLP, un VAE, un scheduler, configuraciones y tokenizador que se mantienen sin cambios respecto al original. La build ofrece dos variantes del MLLM: una en FP8 (17,4 GiB) y otra con los expertos enrutados en NF4 (11,2 GiB en total), que se desquantiza por capa en la GPU. Según el autor, en 17 descomposiciones de rigging de personajes ambas variantes dieron los mismos resultados. El error de desquantización por tensor cuantizado se sitúa en el 2,6-2,7 % relativo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de imágenes condicionada por texto e imagen (pipeline image-text-to-image).
- Descomposición por capas (layer-decomposition) de imágenes.
- Rigging de personajes a partir de descomposiciones.
- Procesamiento multimodal mediante el MLLM integrado.
- No se dispone de información sobre soporte de tool calling, agentes, modo thinking, audio u otras capacidades especiales.

## Casos de uso

- Rigging de personajes para animación: el modelo descompone una ilustración en capas separadas (cuerpo, accesorios, etc.) que pueden riggearse en un pipeline de animación 2D; el autor reporta 17 descomposiciones de este tipo como caso de validación.
- Generación de assets para videojuegos: a partir de un prompt de texto e imagen de referencia se generan variantes de personajes que luego se descomponen en capas para su integración en motores 2D.
- Previsualización de diseño gráfico: el pipeline image-text-to-image permite iterar sobre bocetos y referencias para producir composiciones por capas editables.
- Despliegue en estaciones de trabajo con GPU de 24 GB: la cuantización FP8/NF4 permite ejecutar el pipeline completo en hardware de consumo profesional, sin necesidad de clústeres multi-GPU.
- Prototipado de herramientas de edición por capas: la salida descompuesta facilita la integración en editores que requieren capas separadas (por ejemplo, para recolorear o mover elementos).
- Investigación en cuantización de modelos de difusión: la build sirve como referencia para evaluar el impacto de FP8 y NF4 en la calidad de descomposición, con métricas declaradas de error relativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta que, en 17 descomposiciones de rigging de personajes, la variante NF4 del MLLM produjo los mismos resultados que la variante FP8, y que el error de desquantización por tensor es del 2,6-2,7 % relativo.

## Requisitos de hardware

- VRAM estimada: el autor indica que la build está dimensionada para GPUs de 24 GB.
- Componentes: DiT FP8 de 6,5 GiB; MLLM FP8 de 17,4 GiB o MLLM NF4 de 11,2 GiB (elegir uno).
- GPU recomendadas: no disponible de forma explícita; por el tamaño declarado, encaja en GPUs de 24 GB como la RTX 4090.
- Cabe en GPU de consumo: sí, según el autor, en GPUs de 24 GB.
- Opciones de despliegue: diffusers (librería declarada), con código de inferencia original en inclusionAI/Ming-Image. Requiere un loader específico que soporte el layout de expertos apilados (MoE con `bmm`) y la capa Linear FP8 del DiT; no es un formato estándar de transformers o diffusers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ming-Image-0.2-Design-Layer-fp8 (este) | no disponible | no disponible | MIT | safetensors FP8/NF4 | Build cuantizada para 24 GB |
| inclusionAI/Ming-Image-0.2-Design-Layer | no disponible | no disponible | MIT | safetensors (fp32) | Modelo base original, mayor peso |
| jmcgomes/Ming-Image-0.2-Design-fp8 | no disponible | no disponible | MIT | safetensors FP8 | Variante fp8 del modelo Design (sin layer-decomposition); MLLM idéntico |

No se dispone de datos de benchmarks para comparar el rendimiento entre estas variantes.

## Limitaciones y advertencias

- El layout de expertos no es un formato estándar de transformers ni diffusers; requiere un loader específico (MoE con expertos apilados y `bmm`, más una Linear FP8 para el DiT). No funcionará con pipelines genéricos sin adaptación.
- La cuantización introduce un error de desquantización del 2,6-2,7 % relativo por tensor cuantizado; puede afectar a la fidelidad en tareas sensibles.
- El repositorio omite los shards originales de `mllm/` y `transformer/` (solo conserva configs e índices), por lo que no sirve como sustituto completo del modelo base para fine-tuning.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas.
- Licencia MIT: permite uso comercial, pero se recomienda conservar el aviso de licencia original.
- Verificar la revisión del modelo base (`8cee63bf56703672f8a3a3b0a92fb34b9424d1ec`) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/jmcgomes/Ming-Image-0.2-Design-Layer-fp8
- Modelo base: https://huggingface.co/inclusionAI/Ming-Image-0.2-Design-Layer
- Variante fp8 del modelo Design: https://huggingface.co/jmcgomes/Ming-Image-0.2-Design-fp8
- Código de inferencia original: https://github.com/inclusionAI/Ming-Image
