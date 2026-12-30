# kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit

## Resumen

Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit es una conversión a formato MLX en 8 bits de un ajuste fino del modelo base Qwen/Qwen4-35B-A3B, un Mixture-of-Experts (MoE) de 35.000 millones de parámetros totales con 3.000 millones activos por token. El ajuste original, publicado por banyohavlusu23 en formato GGUF, destila trazas de codificación y depuración de "Fable-5" (dataset DSFFGFG456/fable-5-coding-and-debugging-traces) mediante un LoRA nativo en BF16 de una época (r=32, α=32) fusionado en los pesos base.

La relevancia de esta variante reside en el formato: al convertir los pesos a MLX cuantizado a 8 bits (group_size=64, mode=affine, 8,503 bits efectivos por peso), el modelo puede ejecutarse en Apple Silicon mediante `mlx-lm` con un backend compatible con la API de OpenAI. El modelo está orientado a tareas de generación y depuración de código, con licencia Apache 2.0 heredada del modelo base y del ajuste fino.

Con apenas 98 descargas y 0 likes en el momento de la consulta, se trata de una variante muy reciente (creada el 26 de diciembre de 2026) y de nicho, pensada para desarrolladores que trabajan en macOS con chips Apple y necesitan un modelo de código local de 35B-A3B sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (transformer con mezcla de expertos, atención + GatedDeltaNet + experto compartido) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (group_size=64, bits=8, mode=affine; 8,503 bits por peso efectivos) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (`.safetensors` cuantizado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE de 35B parámetros totales con 3B activos por token, combinando mecanismos de atención con GatedDeltaNet y un experto compartido. Esta configuración permite un coste de inferencia cercano al de un modelo de 3B pese a la capacidad representacional de 35B, lo que facilita su despliegue en hardware con memoria limitada.

El ajuste fino se realizó con un LoRA nativo en BF16 de una sola época, con rango r=32 y alpha=32, sobre el dataset de trazas de codificación y depuración de Fable-5. Los pesos del LoRA se fusionaron en los pesos base antes de la conversión. La conversión a MLX solo modifica la serialización (de safetensors BF16 a safetensors MLX cuantizados); no se reentrenaron ni modificaron los pesos más allá de la fusión del LoRA del autor original. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto orientada a código y depuración, según el dataset de destilación utilizado.
- Razonamiento de varios pasos implícito en tareas de programación (el ajuste se basa en trazas de codificación y depuración).
- Ejecución local en Apple Silicon mediante MLX, con backend compatible con la API OpenAI (`mlx_lm.server`).
- Soporte de generación de texto estándar vía `mlx-lm` (load/generate).
- No se documentan capacidades de visión, audio, tool calling, function calling ni modo thinking en la información disponible.
- Capacidad multilingüe limitada al inglés según el campo de idiomas del repositorio.

## Casos de uso

- **Asistente de codificación en macOS**: el modelo puede ejecutarse localmente en Apple Silicon con `mlx-lm` y ofrecer generación y depuración de código sin depender de servicios en la nube, aprovechando que solo 3B parámetros están activos por token.
- **Servidor local compatible con OpenAI**: mediante `mlx_lm.server`, se puede exponer el modelo como endpoint compatible con la API de OpenAI para integrarlo en herramientas de desarrollo que ya hablan ese protocolo.
- **Autocompletado y generación de funciones**: el ajuste sobre trazas de codificación lo hace adecuado para tareas puntuales como escribir funciones (por ejemplo, invertir una cadena en Python) y corregir errores en fragmentos de código.
- **Depuración asistida en editores**: integrar el modelo como backend local en un plugin de editor para explicar errores y proponer correcciones sobre código en inglés.
- **Prototipado en entornos con memoria restringida**: al ser MoE con 3B activos y cuantización de 8 bits, permite experimentar con un modelo de 35B en equipos Apple de gama alta sin GPU NVIDIA.
- **Evaluación de ajustes destilados**: útil para investigadores que quieran comparar el comportamiento del ajuste Fable-5 en formato MLX frente a la versión GGUF original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 59,0 GB en disco en formato MLX 8 bits (8,503 bits por peso); el modelo no infiere el tamaño de pesos a partir del recuento de parámetros, pero el tamaño del repo es el dato disponible.
- GPU recomendadas: hardware Apple Silicon (la librería es MLX, específica de Apple); no se documentan GPU NVIDIA.
- Cabe en consumer GPU: no aplica para CUDA; se orienta a equipos Apple Silicon con memoria unificada suficiente para alojar los 59,0 GB del checkpoint.
- Opciones de despliegue: `mlx-lm` desde git `main` (incluye el módulo `qwen4_exp`) y `mlx_lm.server` como servidor compatible con OpenAI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit | 35B totales / 3B activos | no disponible | MLX safetensors 8-bit | Apache 2.0 | Hugging Face (98 descargas) |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit | 35B totales / 3B activos | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF | 35B totales / 3B activos | no disponible | GGUF | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Riesgo de alucinación: no hay benchmarks ni evaluaciones publicadas que cuantifiquen la fiabilidad; el ajuste se basa en un dataset específico de trazas de codificación, lo que puede reducir la generalización fuera de ese dominio.
- Limitaciones de idioma: el modelo declara únicamente inglés (`en`); no hay evidencia de soporte multilingüe.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base y del ajuste original de forma independiente.
- Caveats para producción: requiere `mlx-lm` desde git `main` (no una versión estable), lo que implica riesgo de cambios de API; el modelo está atado a Apple Silicon y no es desplegable en CUDA sin reconversión; la longitud de contexto no está documentada; el repositorio es muy reciente (diciembre de 2026) y con pocas descargas, por lo que no hay validación comunitaria.
- La conversión solo cambia el formato de serialización; cualquier problema del ajuste original se hereda.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit
- Variante 4-bit: https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-4bit
- Ajuste fino original (GGUF): https://huggingface.co/banyohavlusu23/Qwen4-35B-A3B-Fable-5-Coding-Distilled-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Perfil del autor original: https://huggingface.co/banyohavlusu23
- Perfil de Qwen: https://huggingface.co/Qwen
- Dataset de destilación: https://huggingface.co/datasets/DSFFGFG456/fable-5-coding-and-debugging-traces
- Documentación de construcción (BUILD.md): https://huggingface.co/kane-mar/Qwen4-35B-A3B-Fable-5-Coding-Distilled-MLX-8bit/blob/main/BUILD.md
