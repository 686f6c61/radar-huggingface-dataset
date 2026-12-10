# Mochgolf/Qwen4-35B-A3B-W4A16-AutoRound-G128-INT8PLE-BF16MTP-SGLang

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-G128-INT8PLE-BF16MTP-SGLang es un checkpoint experimental de cuantización del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario Mochgolf. No se trata de un modelo entrenado desde cero, sino de una exportación cuantizada en formato W4A16 (pesos de 4 bits, activaciones de 16 bits) mediante AutoRound con tamaño de grupo 128 y empaquetado GPTQ, pensada específicamente para su despliegue en SGLang con el plugin QSA HiSparse.

La relevancia de esta ficha reside en su carácter de artefacto de infraestructura: demuestra cómo comprimir un modelo MoE de gran tamaño (35B nominales, 29.080.658.067 parámetros reales en safetensors) para servirlo en dos GPUs de consumo (RTX 4090) manteniendo un contexto declarado de 262.144 tokens y decodificación especulativa EAGLE con MTP. El repo ocupa 53,2 GB, con shards que suman 42,66 GiB, e incorpora tablas de embeddings PLE en INT8 con escala por fila.

Es un modelo de nicho, con 50 descargas y 0 likes en el momento de la consulta, orientado a investigadores y desarrolladores que necesiten reproducir un stack de serving muy concreto (versiones fijadas de SGLang, Torch, FlashInfer y Triton). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atención lineal (linear-attn-backend triton) y estado SSM (mamba-ssm-dtype float32); ruta de configuración `Qwen4ExpForConditionalGeneration` en SGLang |
| Parametros totales | 29.080.658.067 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según el sufijo A3B del nombre; no verificado en la información disponible) |
| Longitud de contexto | 262.144 tokens (configurado en el comando de serving con `--context-length 262144`) |
| Tipos de cuantizacion | W4A16 simétrico AutoRound, group size 128, empaquetado GPTQ para proyecciones de expertos; PLE en INT8 con una escala por fila; MTP en BF16; KV cache en fp8_e4m3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards y un índice) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) que incorpora atención lineal y componentes de estado SSM (mamba), a juzgar por los parámetros de serving (`--linear-attn-backend triton`, `--mamba-ssm-dtype float32`, `--mamba-radix-cache-strategy extra_buffer`, `--max-mamba-cache-size 40`). Esta exportación no reentrena el modelo: modifica el empaquetado de pesos de los expertos, el almacenamiento de las tablas PLE y la configuración del checkpoint. La calibración de AutoRound se realizó con la versión 0.15.1 sobre una muestra de `NeelNanda/pile-10k`. Los 31 tensores MTP en BF16 provienen de la actualización oficial 1207 del modelo base, mientras que los pesos objetivo, las tablas PLE con escala por fila y el tokenizer conservan la exportación original.

La innovación técnica principal es la combinación de cuantización W4A16 con decodificación especulativa EAGLE sobre un draft model MTP servido desde el mismo directorio. El launcher fija versiones exactas (SGLang en el commit `582168dd`, plugin QSA HiSparse en `3e3b749d`, Torch 2.14.1, sglang-kernel 0.4.10, FlashInfer 0.7.2, Triton 3.8.0), lo que indica que el checkpoint depende de kernels personalizados y no es portable a stacks genéricos sin ese plugin.

## Capacidades

- Generación de texto con contexto largo: el perfil validado soporta 262.144 tokens de contexto y el smoke test procesó 128.345 tokens renderizados en una sola petición.
- Razonamiento con parser dedicado: el serving configura `--reasoning-parser qwen3`, lo que implica soporte de modo de razonamiento con etiquetas think.
- Tool calling y function calling: parser `qwen3_coder`; el smoke test reporta 2/2 casos de function calling automático con tres objetos JSON de argumentos coincidentes y ejecución de funciones Python locales.
- Decodificación especulativa: algoritmo EAGLE con 2 pasos, top-k 1 y 3 tokens draft, usando el propio checkpoint como draft model (MTP en BF16 sin cuantizar).
- Procesamiento de imágenes: el autor menciona una prueba de reconocimiento de color de imagen con 324 tokens de imagen por imagen, lo que sugiere capacidad multimodal en el modelo base.
- Capacidades multilingües: no disponible (el campo de idiomas no está poblado en la model card ni en los tags).
- Agentes multi-paso: validado con una conversación de herramientas DSH de 127.748 tokens de prompt.

## Casos de uso

- Serving de contexto largo en hardware de consumo: el perfil medido usa dos RTX 4090 de 49.140 MiB cada una con offload de PLE a host, lo que permite desplegar un modelo de ~29B parámetros reales con 256K de contexto en estaciones de trabajo de dos GPUs, algo inviable con el modelo en BF16.
- Agentes con tool calling en producción: el parser `qwen3_coder` y la validación de function calling automático permiten integrar el modelo en pipelines de agentes que emiten llamadas JSON estructuradas a APIs internas, con resultados verificados en el smoke test.
- Análisis de documentos extensos: con 262.144 tokens de contexto y un prefill medido de ~8,5 segundos para 127K tokens, es adecuado para resumir o consultar contratos, informes o bases de código completas en una sola pasada.
- Investigación en cuantización: sirve como referencia reproducible de un pipeline AutoRound W4A16 con group size 128 y PLE INT8, útil para comparar calidad y latencia frente a otras recetas de cuantización sobre el mismo modelo base.
- Evaluación de decodificación especulativa: el checkpoint incluye datos de aceptación de draft (62,0% a 73,7%) y tasas de decodificación (216,61 a 239,76 tokens/s), lo que lo convierte en un banco de pruebas para estudiar EAGLE con MTP en MoE.
- Prototipado de asistentes multimodales: la prueba de reconocimiento de color con 324 tokens por imagen indica que puede procesar entradas visuales en flujos de preguntas y respuestas sobre capturas o documentos escaneados.
- Despliegue con SGLang en entornos aislados: para equipos que ya operan SGLang y necesitan un checkpoint de bajo peso con métricas habilitadas (`--enable-metrics`, `--enable-cache-report`) en un clúster pequeño.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de serving del autor, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no se reportan).

| Metrica | Valor medido | Condiciones |
|---|---|---|
| Decode rate (mediana, 2 pasos) | 239,76 tokens/s (vs. 216,61 en perfil previo) | 127.748 tokens de prompt, greedy, 512 tokens generados, 3 trials |
| Aceptacion de draft | 73,7% (vs. 62,0% en perfil previo) | Misma prueba, vocabulario draft compacto de 40.282 tokens |
| Prefill (mediana) | 8,502 s y 8,499 s | 127K tokens de prompt, sin aciertos de prefix cache |
| TTFT (smoke test original) | 9,29 s hasta primer token visible | 128.345 tokens de entrada, HTTP local incluido |
| Throughput de streaming | 163,31 tokens/s | Durante decode en streaming, perfil de un paso |
| Contexto máximo probado | 128.345 tokens renderizados, 834 generados | Parada natural, 12/12 filas sintéticas correctas |
| Tool calling | 2/2 casos, 3/3 objetos JSON correctos | Entradas cortas, funciones Python locales ejecutadas |

## Requisitos de hardware

- VRAM estimada: el perfil validado usa dos RTX 4090 con 49.140 MiB cada una (24 GB nominales por tarjeta, con memoria unificada reportada por el autor) y offload de las tablas PLE a host (`--ple-offload-embedding`). Los shards en disco suman 42,66 GiB, por lo que no cabe en una sola GPU de consumo de 24 GB sin offload adicional.
- GPUs recomendadas: el autor valida explícitamente dos RTX 4090 con arquitectura SM89 (flag `SGLANG_QSA_SM89_SKINNY_BF16=1`). Para mayor margen, A100 o H100 con tensor parallelism reducirían la presión de memoria, aunque no hay mediciones publicadas en esas GPUs.
- Consumer GPU: sí, en configuración de dos RTX 4090 con `--tp-size 2` y PLE en host. Una sola RTX 4090 no está validada.
- Despliegue: exclusivamente SGLang en el commit fijado, con el plugin QSA HiSparse en el commit indicado y las variables de entorno del launcher (`SGLANG_QSA_MODEL_COMPAT`, `SGLANG_QSA_HISPARSE_V3=p2-offload`, etc.). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 9,29 s para 128K tokens de entrada; decode de 163 a 240 tokens/s según perfil; prefill de ~8,5 s para 127K tokens. El primer arranque compila kernels CUDA, por lo que el tiempo hasta el primer servicio es mayor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Despliegue |
|---|---|---|---|---|---|
| Este checkpoint (Qwen4-35B-A3B W4A16) | 29,08B reales (35B-A3B nominal) | 262.144 | W4A16 AutoRound G128 + PLE INT8 + MTP BF16 | Apache 2.0 | SGLang + plugin QSA HiSparse (versiones fijadas) |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | no disponible en la informacion | BF16 | Apache 2.0 | SGLang, vLLM y otros stacks estándar |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks del modelo base ni de otras alternativas en la información proporcionada, por lo que no es posible comparar rendimiento de calidad.

## Limitaciones y advertencias

- Carácter experimental: el propio autor etiqueta el checkpoint como `experimental`; la salida greedy varió entre ejecuciones repetidas según la model card.
- Dependencia estricta de versiones: requiere SGLang en el commit `582168dd`, el plugin QSA HiSparse en `3e3b749d` y versiones concretas de Torch, FlashInfer y Triton. Cualquier actualización puede romper el serving.
- Sin soporte en stacks convencionales: no hay conversión a GGUF ni integración con vLLM, llama.cpp u Ollama documentada; el uso queda limitado a SGLang con el plugin.
- Rendimiento medido en una sola configuración: todas las cifras provienen de dos RTX 4090 con offload de PLE; no hay datos en A100, H100 ni en otras topologías.
- Idiomas no declarados: la model card no especifica cobertura lingüística, lo que impide garantizar calidad multilingüe.
- Riesgo de alucinación: no se reportan evaluaciones de fidelidad factual; al ser un modelo de 4 bits, la degradación frente al BF16 original no está cuantificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el checkpoint hereda las condiciones del modelo base Qwen4-35B-A3B; conviene revisar el LICENSE del repositorio y del upstream.
- Contexto efectivo: aunque se configura 262.144, la prueba más larga documentada es de ~128K tokens; el comportamiento más allá de esa longitud no está validado.
- Reproducibilidad: el launcher fija una semilla (`--random-seed 147342228`) y desactiva el warmup del servidor, pero la variabilidad de salida en greedy limita la reproducibilidad exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Mochgolf/Qwen4-35B-A3B-W4A16-AutoRound-G128-INT8PLE-BF16MTP-SGLang
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del modelo base usado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Actualización 1207 del modelo base (tensores MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- SGLang (commit fijado): https://github.com/sgl-project/sglang/commit/582168dd7c3821198c92766f0319b9e1c8c17bd3
- Plugin QSA HiSparse (commit fijado): https://github.com/mochgolf/qsa-hisparse/commit/3e3b749dbbfc89a2306c3b5957fa3c32f0c03983
- Instrucciones de instalación del plugin: https://github.com/mochgolf/qsa-hisparse/tree/3e3b749dbbfc89a2306c3b5957fa3c32f0c03983
- Dataset de calibración: https://huggingface.co/datasets/NeelNanda/pile-10k
