# adpretko/celerity-504m-8k-103b-ld0p2-ild

## Resumen

Celerity 504M 8K es un checkpoint de investigación publicado por el usuario adpretko en Hugging Face, correspondiente a un experimento propio (`cp_504_msl8k_103b/ld_0.2_ild_cbcore2.6.0`) que da nombre a la ficha. Por los identificadores del experimento y del repositorio, se trata de un modelo transformer de aproximadamente 504 millones de parámetros entrenado con una longitud máxima de secuencia de 8K tokens sobre un corpus de unos 103 mil millones de tokens.

El checkpoint publicado (`checkpoint_18608.mdl`) ha sido convertido a bfloat16 para inferencia y requiere cargarse con `trust_remote_code=True`, lo que indica que usa código de modelado personalizado (etiquetas `custom_code` en el repositorio junto a PyTorch). La model card es mínima: no documenta arquitectura detallada, licencia, idiomas ni benchmarks.

Es relevante para desarrolladores e investigadores únicamente como referencia técnica de un entrenamiento experimental reproducible (la card remite a `training_provenance.json` para trazabilidad): el repositorio no presenta descargas ni likes, no tiene licencia declarada y no aporta datos de rendimiento, por lo que no es un candidato viable para producción sin verificación adicional.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de tipo "celerity" (tag `celerity`, `custom_code`); detalles internos no disponibles |
| Parámetros totales | 504M (según el identificador del modelo) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 8K tokens (según el identificador del modelo) |
| Tipos de cuantización | no disponible en el repositorio; el checkpoint publicado está en bfloat16 |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | checkpoint propio (`.mdl`) convertido a bfloat16; carga mediante código remoto de PyTorch (`trust_remote_code=True`); sin GGUF ni safetensors documentados |

## Arquitectura y entrenamiento

El modelo se describe únicamente mediante identificadores: `cp_504_msl8k_103b/ld_0.2_ild_cbcore2.6.0`. De ellos se desprende un entrenamiento con longitud máxima de secuencia de 8K, un presupuesto de datos de aproximadamente 103 mil millones de tokens y ajustes de regularización por dropout (LD 0.2_ild, donde los valores ILD indican probabilidades máximas de dropout según la card). La arquitectura "celerity" es un diseño propio del autor con código personalizado; no se proporciona información sobre tipo de atención, normalización, tokenizador ni composición del dataset.

No consta información sobre uso de RLHF, DPO u otras fases de ajuste, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Para detalle del proceso de entrenamiento y del dataset corregido, la card remite al archivo `training_provenance.json` incluido en el repositorio.

## Capacidades

- Generación de texto autoregresiva, por defecto en el párrafo de capacidades descrito por el identificador del modelo (no documentada explícitamente en la card).
- Capacidad de procesar contextos de hasta 8K tokens, según el identificador del experimento.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Capacidades especiales (modo think, visión, audio): no disponibles.

## Casos de uso

- Experimentación en investigación: reproducir el entrenamiento o evaluar el checkpoint en tareas aisladas con `model.eval()` y `trust_remote_code=True`, útil como referencia de un diseño de transformer propio ("celerity").
- Evaluación de modelos de 500M parámetros en CPU/GPU de gama media: su tamaño permite explorar la curva de escalado con un presupuesto de 103B tokens frente a modelos de la misma escala.
- Servir como base para fine-tuning experimental en dominio propio, siempre que se verifique previamente la licencia (no disponible) y las condiciones de uso.
- Maquetado de prototipos de pipelines de inferencia con código remoto (custom_code), como prueba de integración de checkpoints `.mdl` convertidos a bfloat16.
- Estudio de regularización por dropout (LD 0.2_ild) comparando checkpoints intermedios del autor, si están publicados.
- No se recomienda su uso en aplicaciones de atención al cliente, código en producción, generación de contenido o cualquier flujo crítico: no hay benchmarks, licencia ni idiomas declarados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1 GB de pesos (504M parámetros × 2 bytes) más memoria de activaciones y clave-valor; con contexto de 8K la caché KV puede añadir varios cientos de MB. Valor orientativo, no disponible en la card.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con 4-8 GB de VRAM es suficiente para inferencia en bfloat16 o fp16.
- Caben en GPU de consumo: sí, cabe en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, e incluso en GPU de gama baja con 8 GB si se limita el contexto; no hay cuantizaciones documentadas.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `model.eval()`; el formato `.mdl` personalizado y la ausencia de GGUF no permiten usar `llama.cpp` u Ollama directamente. vLLM y TGI no están confirmados para este código personalizado.
- Latencia y throughput: no disponibles.
- También puede ejecutarse en CPU, dado el tamaño, aunque la latencia será sustancialmente mayor y no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmark disponible | Comentario |
|---|---|---|---|---|---|
| Celerity 504M 8K (adpretko) | 504M | 8K | no disponible | no disponible | Checkpoint experimental con código remoto |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | La información disponible no permite comparar con modelos de la misma categoría |

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no haber corpus de entrenamiento detallado ni evaluación, el riesgo de sesgos es desconocido.
- Riesgo de alucinación: no evaluado; no hay benchmarks de precisión ni de factualidad.
- Limitaciones de contexto o idioma: el identificador indica 8K de contexto; los idiomas no están declarados, por lo que el comportamiento multilingüe no está verificado.
- Restricciones de licencia para uso comercial: licencia no disponible; no se puede asumir uso comercial permitido.
- Caveat para producción: requiere ejecutar código remoto (`trust_remote_code=True`) y el checkpoint está en un formato propio (`.mdl`), lo que supone riesgos de seguridad y de mantenimiento; el repositorio no tiene descargas ni likes y se creó y actualizó en la misma fecha (2026-12-30), lo que sugiere un artefacto de investigación no validado.
- No hay información de cuantizaciones (GGUF, GPTQ, AWQ) ni de integración con servidores estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adpretko/celerity-504m-8k-103b-ld0p2-ild
- Repositorio de código del autor: no disponible en la información proporcionada.
- Paper, blog, demo o repositorio adicional: no disponibles en la información proporcionada.
