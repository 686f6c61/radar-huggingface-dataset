# joshuaswarren/SelfForge-35B-Gen6-MLX-4bit

## Resumen

SelfForge-35B-Gen6-MLX-4bit es una cuantización en 4 bits para MLX del modelo SelfForge-35B-Gen6, publicada por el usuario joshuaswarren. Se trata de una conversión text-only del modelo base, que originalmente es un VLM (modelo de visión y lenguaje), en la que se ha eliminado la torre de visión para priorizar el uso textual. La cuantización emplea un tamaño de grupo de 64 y aproximadamente 4,5 bits por peso, lo que reduce el peso del repositorio a 31,3 GB.

El modelo base, SelfForge-35B-Gen6, está descrito por el autor como un "soup" WSD con pesos 0,80/0,20 y fue promovido tras obtener 47/50 en un conjunto canary, frente a 46/50 de la generación Gen-4, con una mejora de +0,0031 en OptBench-v4. La arquitectura subyacente es de tipo MoE (etiquetada como qwen4_moe), aunque no se proporcionan detalles sobre parámetros totales, parámetros activos ni longitud de contexto.

Su relevancia es limitada: se trata de una publicación con 0 descargas y 0 likes, sin model card extendida ni resultados de benchmarks públicos más allá de las métricas internas citadas. Resulta útil únicamente para quienes ya trabajen con el modelo base en el ecosistema MLX de Apple y necesiten una versión cuantizada para inferencia local en hardware Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (etiqueta qwen4_moe; ruta de ejecución qwen4_exp text-only) |
| Parámetros totales | no disponible (el nombre indica 35B, sin verificar) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4-bit, group size 64, ~4,5 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base SelfForge-35B-Gen6 emplea una arquitectura MoE identificada en las etiquetas como qwen4_moe. Según la model card, Gen-6 corresponde a un "soup" WSD con proporción de pesos 0,80/0,20, promovido tras alcanzar 47/50 en un conjunto canary (frente a 46/50 de Gen-4) y una mejora de +0,0031 en OptBench-v4. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La conversión a MLX 4-bit se realizó con mlx-lm siguiendo la ruta qwen4_exp text-only, descartando la torre de visión del modelo base (que es un VLM). La generación se verificó en CPU con `mlx_lm.generate` antes de la subida. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto en el ecosistema MLX (Apple Silicon).
- Ruta text-only: la torre de visión del modelo base ha sido eliminada, por lo que no hay capacidades de visión.
- Razonamiento y generación de código: el ejemplo de la model card muestra generación de una función fizzbuzz, aunque no hay evaluación pública de estas capacidades.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en formato MLX 4-bit, por lo que su uso principal es la ejecución local en Macs con chip Apple Silicon mediante mlx-lm, aprovechando la cuantización para reducir el consumo de memoria.
- Prototipado de generación de código en local: el ejemplo de la model card (`def fizzbuzz(n):`) indica que puede usarse para completar funciones sencillas en entornos de desarrollo locales sin conexión.
- Evaluación comparativa de "soups" de pesos: investigadores interesados en el efecto de la combinación de pesos WSD (0,80/0,20) pueden reproducir las métricas canary (47/50) y OptBench-v4 citadas por el autor.
- Experimentación con cuantización MLX: sirve como caso de estudio de conversión qwen4_moe a qwen4_exp text-only con group size 64 y ~4,5 bits por peso.
- Sustitución de un VLM por su variante text-only: escenarios donde el modelo base se usaba solo para texto y se quiere eliminar la sobrecarga de la torre de visión.
- Docencia y pruebas de pipelines MLX: útil para validar flujos de carga y generación con `mlx_lm.load` y `mlx_lm.generate` en entornos de laboratorio.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas internas del autor para el modelo base, no para esta cuantización:

| Métrica | SelfForge-35B-Gen6 | Referencia citada |
|---|---|---|
| Canary | 47/50 | Gen-4: 46/50 |
| OptBench-v4 | +0,0031 (respecto a la referencia) | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 31,3 GB en disco; la inferencia en MLX requiere cargar los pesos cuantizados en memoria unificada, por lo que se necesita un Mac con al menos ~32 GB de memoria unificada (estimación basada en el tamaño del repo, no verificada).
- GPU recomendadas: hardware Apple Silicon (series M1/M2/M3/M4); no aplica a GPUs NVIDIA/AMD porque el formato es MLX.
- Cabe en consumer GPU: no en GPUs convencionales; sí en Macs con memoria unificada de 32 GB o superior.
- Opciones de despliegue: mlx-lm (`mlx_lm.load` / `mlx_lm.generate`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SelfForge-35B-Gen6-MLX-4bit | 35B (según nombre, sin verificar) | no disponible | canary 47/50 (base) | Apache 2.0 | MLX 4-bit, 0 descargas |
| SelfForge-35B-Gen6 (base) | 35B (según nombre) | no disponible | canary 47/50, OptBench-v4 +0,0031 | Apache 2.0 | VLM completo, sin cuantizar |
| SelfForge-35B-Gen4 | no disponible | no disponible | canary 46/50 | no disponible | generación anterior |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sin datos de idiomas soportados: no se puede garantizar un rendimiento adecuado en castellano u otros idiomas.
- Sin benchmarks estándar públicos: las únicas métricas son internas (canary y OptBench-v4) y no permiten comparar con modelos de referencia.
- Cuantización 4-bit: la reducción a ~4,5 bits por peso puede degradar la calidad respecto al modelo base; no se documenta la pérdida de precisión.
- Sin torre de visión: el modelo no puede procesar imágenes aunque el base sea un VLM.
- Repositorio sin tracción: 0 descargas y 0 likes, sin validación comunitaria.
- Model card mínima: no se detallan sesgos, riesgos de alucinación ni restricciones de uso en producción.
- Licencia Apache 2.0: permite uso comercial, pero el autor no documenta condiciones adicionales.
- Dependencia exclusiva de MLX: no es portable a otros runtimes sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6-MLX-4bit
- Modelo base: https://huggingface.co/joshuaswarren/SelfForge-35B-Gen6
- Repositorio mlx-lm: no disponible en la información proporcionada
- Paper, blog o demo: no disponible
