# brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v2-GGUF

## Resumen

Qwen4-35B-A3B-Coding-PQEP50-v2-GGUF es un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por el usuario brijksharma en Hugging Face. Se trata de una variante de tipo Mixture-of-Experts (MoE) podada al 50 % (de 256 a 128 expertos enrutados), con un backbone de 18,92 B de parámetros y 20,48 B adicionales de embeddings por capa (PLE) que pueden descargarse a CPU. El modelo está especializado en código: se ha afinado con LoRA en BF16 sobre un dataset de código verificado propio y refinado con DPO/RPO tras un bucle de verificación de ejecución en sandbox de Python.

El objetivo del proyecto es ofrecer un modelo de código de calidad competitiva que pueda ejecutarse en una GPU de 16 GB de VRAM mediante cuantización GGUF (concretamente `q4_0` para los PLE y `Q4_K_M`/`Q5_K_M`/`Q6_K`/`Q8_0` para el resto de pesos), manteniendo el backbone en BF16 puro sin degradación por cuantización. Es relevante ahora porque ilustra una tendencia de 2025-2026: modelos MoE de gran tamaño con técnicas agresivas de poda y offload selectivo para hacer viable su despliegue en hardware de consumo.

La información pública del repositorio es escasa: no se indican benchmarks cerrados ni el tamaño exacto de contexto nativo, aunque el ejemplo de lanzamiento recomienda `-c 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE de tipo transformer, podada al 50 % (128 expertos enrutados de 256), con embedding por capa (PLE) descargable a CPU |
| Parametros totales | 39,40 B (18,92 B backbone + 20,48 B PLE) |
| Parametros activos | No disponible (el identificador sugiere ~3 B activos en el modelo base, pero no se confirma para esta variante podada) |
| Longitud de contexto | No disponible (la configuración de ejemplo usa `-c 32768`) |
| Tipos de cuantizacion | GGUF: `Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`; `q4_0` específico para `per_layer_token_embd` (PLE) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer MoE del que se poda el 50 % de los expertos enrutados (256 → 128). La arquitectura resultante separa un backbone de 18,92 B de parámetros residente en GPU de 20,48 B de embeddings por capa (PLE), que se almacenan en `q4_0` (~11,52 GB) y pueden descargarse a CPU mediante la opción `-ot per_layer_token_embd=CPU` de `llama.cpp`.

El entrenamiento descrito en la model card tiene tres fases de refinamiento:
- **Stage 6.2 (Healing):** LoRA en BF16 puro (`r=32` en atención, DeltaNet y expertos compartidos; `r=16` en expertos MoE 3D) sobre el dataset `Qwen4-Coding-Verified-Dataset` (`sft_curated` v3), con 25 736 filas seleccionadas de 12 repositorios. También se desbloquean las puertas del router (`mlp.gate`). Se menciona uso de `grouped_mm` en Blackwell.
- **Stage 6.3 (Verify & Correct):** bucle de reparación basado en trazas de error en sandbox de Python, seguido de una ronda 2 de DPO/RPO en BF16 puro.
- **Stage 6.4 (Export):** fusión acumulada en FP32 (sin pérdida) a BF16, calibración con `imatrix` específica para código y generación de los distintos puntos GGUF, con `per_layer_token_embd=q4_0`.

El proyecto incluye un repositorio de código en GitHub (`kishorsharma/qwen-coding-model`) con la implementación de las distintas fases.

## Capacidades

- Generación de texto orientada a conversación (tag `conversational`).
- Generación y completado de código en Python con verificación de ejecución en sandbox, según el pipeline de entrenamiento.
- Razonamiento de múltiples pasos y refinamiento iterativo de soluciones basado en trazas de error, por el diseño del bucle Verify & Correct.
- Incompatibilidad conocida con el modo de cuantización de los PLE distinto de `q4_0` (se almacena específicamente como `q4_0` sin fallback).
- Compatibilidad declarada con endpoints (`endpoints_compatible`).
- No se indica soporte explícito de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso

- **Asistente de código en IDE para autocompletado y explicaciones:** el modelo está entrenado y calibrado específicamente para código, por lo que es adecuado como backend de un plugin de asistente en Python y lenguajes con gramática verificable.
- **Reparación automática de errores en pipelines de CI:** el bucle Verify & Correct del entrenamiento (sandbox + trazas de error) sugiere buen desempeño al recibir trazas de fallo y proponer parches verificables antes de abrir un PR.
- **Generación de tests unitarios y de regresión:** con contexto configurable hasta 32 768 tokens en el ejemplo de lanzamiento, se pueden pasar ficheros completos y obtener tests coherentes con el código circundante.
- **Migración y refactorización de código entre versiones de frameworks:** el modelo acepta bloques largos de código como entrada y su naturaleza conversational permite iterar sobre el resultado.
- **Despliegue en estaciones de trabajo con GPU de 16 GB:** el backbone en GPU y los PLE en CPU permiten ejecutar el modelo en una RTX 4090, RTX 4080 o RTX 5070 Ti, habilitando uso on-premise para equipos que no pueden usar servicios en la nube por confidencialidad de código.
- **Servidor interno de generación de código con `llama-server`:** el propio autor proporciona un comando de lanzamiento para servir la variante `Q5_K_M` exponiendo la API compatible con OpenAI en el puerto 8080.
- **Generación de documentación a partir de código:** con la ventana de 32 768 tokens del ejemplo se puede preparar documentación técnica por módulos completos.
- **Generación asistida de código en entornos con restricciones de licencia:** la licencia Apache 2.0 permite uso comercial sin obligaciones copyleft, facilitando su integración en productos propietarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica que "se añadirán en breve" los resultados de EvalPlus `HumanEval+`/`MBPP+` en held-out y de 23 comprobaciones BIM para 128K tokens.

## Requisitos de hardware

- **Inferencia con la configuración recomendada por el autor:** 16 GB de VRAM usando `Q5_K_M` con el backbone en GPU (`-ngl 99`) y los PLE en CPU (`-ot per_layer_token_embd=CPU`). La parte PLE en `q4_0` ocupa 11,52 GB.
- **GPU recomendadas:** por el tamaño de backbone (18,92 B) y las opciones de cuantización, encajan tarjetas de 16 GB o más como RTX 4090 / RTX 5070 Ti / RTX 4080, o GPUs de datacenter como A100 40/80 GB y H100 para mayores contextos y lotes.
- **Tamano del repositorio:** 107,2 GB en total, lo que refleja la existencia de múltiples variantes GGUF (`Q4_K_M`, `Q5_K_M`, `Q6_K`, `Q8_0`) que no se cargan simultáneamente.
- **Opciones de despliegue:** `llama.cpp` (la ruta documentada), `llama-server` y cualquier runtime GGUF compatible. La compatibilidad con vLLM, TGI o Ollama no se confirma en la información disponible.
- **Latencia y throughput:** no disponible. La única referencia es el flag `-fa on` (flash attention) del ejemplo de lanzamiento, que sugiere aceleración por atención flash en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v2-GGUF | 18,92 B backbone + 20,48 B PLE (39,40 B) | No disponible (ejemplo con `-c 32768`) | Código, GGUF optimizado para 16 GB VRAM | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen4-35B-A3B (base) | ~35 B | No disponible | Propósito general | Apache 2.0 | Hugging Face |
| brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF (predecesora) | Misma base | No disponible | Código, sin healing BF16 | Apache 2.0 | Hugging Face |

No se dispone de benchmarks comparativos para contrastar rendimiento con los modelos base y predecesor.

## Limitaciones y advertencias

- **Sin benchmarks publicados:** no hay resultados en HumanEval+, MBPP+, MMLU ni otros que verifiquen el rendimiento real más allá de la descripción del pipeline.
- **Modelo de muy reciente publicación con 0 descargas y 0 likes:** no ha sido validado por la comunidad, por lo que el comportamiento en producción no está contrastado.
- **Podado agresivo al 50 %:** la eliminación de 128 expertos puede degradar la cobertura de dominios o lenguajes, aunque el healing LoRA y el DPO/RPO buscan mitigarlo.
- **Idiomas no declarados:** no se especifican los idiomas soportados; la calibración `imatrix` está sesgada a código, por lo que el rendimiento en lenguaje natural en otros idiomas puede ser inferior.
- **Riesgo de alucinación en código:** los modelos de código suelen producir APIs inexistentes; el bucle Verify & Correct del entrenamiento mitiga este problema pero no lo elimina en inferencia sin verificación.
- **Dependencia de `q4_0` en PLE:** el modelo está exportado con `per_layer_token_embd=q4_0`; usar un tipo de cuantización distinto en `-ot` requiere servir con el modo de carga esperado, según la model card.
- **Restricciones de licencia:** Apache 2.0 permite uso comercial y modificación sin regalías, pero conviene conservar las notas de licencia y el aviso de cambios.
- **Contexto no confirmado:** aunque el ejemplo de lanzamiento usa `-c 32768`, no se documenta el contexto nativo máximo del modelo base, por lo que extensiones superiores no están garantizadas.
- **Modelo comunitario, no oficial de Qwen:** no se trata de un release del equipo de Qwen, lo que implica menor estabilidad y soporte.

## Enlaces

- Hugging Face: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Predecesor: https://huggingface.co/brijksharma/Qwen4-35B-A3B-Coding-PQEP50-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/brijksharma/Qwen4-Coding-Verified-Dataset
- Código del proyecto: https://github.com/kishorsharma/qwen-coding-model
