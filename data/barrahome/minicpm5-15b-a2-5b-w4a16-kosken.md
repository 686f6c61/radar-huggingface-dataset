# BarraHome/MiniCPM5-15B-A2.5B-W4A16-Kosken

## Resumen

MiniCPM5-15B-A2.5B-W4A16-Kosken es una cuantización del modelo MiniCPM5-15B-A2.5B de OpenBMB realizada por BarraHome, publicada el 29 de diciembre de 2026. Se trata de un checkpoint en formato compressed-tensors `pack-quantized` pensado para ejecutarse en vLLM sobre GPU AMD RDNA4 (arquitectura gfx1201, probado en una Radeon AI PRO R9700). El modelo está etiquetado como MoE (mezcla de expertos) de 15.000 millones de parámetros totales, con 2500 millones activos por token según el nombre del modelo base.

Su relevancia radica en la reducción de huella de memoria: el checkpoint original en BF16 ocupa 30,0 GB y esta versión 8,7 GB (8,27 GiB de pesos en memoria de GPU), lo que permite ejecutar un modelo MoE de 15B en una GPU consumer de AMD con kernels específicos y decodificación especulativa. La degradación medida es mínima (+1,5 % de NLL medio por token sobre 26.956 tokens de evaluación), con dos parches y kernels propios de RDNA4 que el autor distribuye en una imagen Docker de vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en transformer; 27 capas con 160 expertos enrutados por capa, expertos compartidos y MLP denso en la capa 0 |
| Parametros totales | No disponible en la ficha (el ID indica 15B; el recuento de parámetros no está verificado) |
| Parametros activos | No disponible en la ficha (el ID indica 2.5B) |
| Longitud de contexto | 131.072 tokens (valor de `--max-model-len` usado en el despliegue de referencia) |
| Tipos de cuantizacion | W4A16: expertos enrutados INT4 (grupo 128, simétrico, AutoRound con 200 iteraciones); atención, expertos compartidos, MLP denso y `lm_head` en INT8 por canal |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B, una arquitectura MoE de 27 capas con 160 expertos enrutados por capa, expertos compartidos, un MLP denso en la capa 0 y `lm_head` separado. Los routers, las normalizaciones y el embedding se conservan tal cual del original. La cuantización emplea AutoRound 0.17.0 con `transformers 5.27.0` sobre el original BF16, con un conjunto de calibración de 128 muestras de 2048 tokens extraídas de `NeelNanda/pile-10k` y 200 iteraciones; el proceso tardó 55 minutos en una R9700. Se ejecutó con `CT_ENFORCE_EAGER=1` porque compressed-tensors 0.20.1 selecciona un kernel Triton solo para CUDA en ROCm, y un script posterior verificó cada peso contra el original y corrigió el nombre del `lm_head` en la configuración de cuantización.

Los expertos enrutados se cuantizan a INT4 con grupo 128 simétrico, mientras que las proyecciones de atención q/k/v/o, los expertos compartidos, el MLP denso de la capa 0 y el `lm_head` se mantienen en INT8 por canal para conservar precisión en las partes que cada token lee. Sobre gfx1201, los expertos enrutados se ejecutan con el kernel HIP `kosken_rdna4`, y las capas INT8 con `RDNAW8A16LinearKernel`. El autor no documenta en la ficha el entrenamiento original del modelo base (tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO).

## Capacidades

- Generación de texto conversacional con ventana de contexto de 131.072 tokens.
- Soporte de tool calling / function calling, con parser `minicpm5` y `--enable-auto-tool-choice` en vLLM (probado solo en tests cortos).
- Soporte de modo razonamiento mediante parser `qwen3` (`--reasoning-parser qwen3`) en la configuración de servicio.
- Inferencia multi-turno en inglés y chino.
- Cuantización W4A16 con `lm_head` en INT8, orientada a mantener la calidad en tareas de generación.
- Despliegue con decodificación especulativa DSpark usando el draft model openbmb/MiniCPM5-15B-A2.5B-DSpark con 2 tokens especulativos.
- Compatibilidad con vLLM en ROCm/RDNA4 mediante la imagen Docker proporcionada.

## Casos de uso

- Atención al cliente en inglés y chino: el contexto de 131.072 tokens permite mantener conversaciones multi-turno largas con historial extenso; la ventana de contexto permite incluir bases de conocimiento o transcripciones de sesiones prolongadas.
- Servicio de chat con múltiples usuarios concurrentes en una GPU consumer AMD: con la imagen de referencia se obtienen 755 tok/s totales con 8 usuarios y 1060 tok/s con 16, lo que resulta adecuado para prototipos y despliegues de baja concurrencia sobre RDNA4.
- Razonamiento en modo thinking: al habilitar el parser `qwen3` se puede integrar en escenarios donde el modelo debe razonar antes de responder en inglés o chino.
- Agentes con tool calling: el soporte de function calling permite conectar el modelo a APIs externas y orquestar pasos; el autor advierte que solo se probó en tests cortos, por lo que conviene validar antes de producción.
- Generación asistida por prueba especulativa en vLLM: con el draft model DSpark se obtienen 212 tok/s por usuario frente a los 86-90 tok/s con los kernels MoE stock, lo que permite reducir latencia percibida en aplicaciones interactivas.
- Evaluación de inferencia cuantizada para investigación: el checkpoint permite comparar la degradación de NLL (+1,5 % medio) frente al original BF16 en textos de inglés, español, Go y Python, útil para estudiar el impacto de la cuantización W4A16 en MoE.
- Despliegue en entornos ROCm de gama media-alta: si se dispone de una GPU RDNA4, este checkpoint se ejecuta íntegramente en memoria (8,27 GiB) y evita el desbordamiento a RAM que sufre el original en BF16.

## Benchmarks y rendimiento

El autor no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Proporciona mediciones de NLL por token y de rendimiento en inferencia:

| Métrica | BF16 original | Este checkpoint |
|---|---|---|
| NLL medio por token (26.956 tokens, menor es mejor) | 1,4270 | 1,4486 (+1,5 %) |
| Inglés (5.671 tokens) | 2,3291 | 2,3534 |
| Español (6.406 tokens) | 2,2809 | 2,3199 |
| Código Go (8.154 tokens) | 0,7766 | 0,7902 |
| Código Python (6.725 tokens) | 0,6416 | 0,6541 |
| Tamaño en disco | 30,0 GB | 8,7 GB |

Rendimiento en una Radeon AI PRO R9700 con la imagen de referencia, benchmark de chat y DSpark con 2 tokens:

| Usuarios | Total output tok/s | Por usuario | Time to first token (p50) |
|---|---|---|---|
| 1 | 212 | 212 | 27 ms |
| 4 | 515 | 129 | 66 ms |
| 8 | 755 | 94 | 74 ms |
| 16 | 1060 | 66 | 96 ms |

Con los kernels MoE stock de vLLM, un solo usuario obtiene 86-90 tok/s. Los textos de NLL no pertenecen al conjunto de calibración. El original se ejecutó en Transformers 5.27.0 con parte de las capas en RAM del sistema porque no cabía en vLLM en esa GPU; el checkpoint cuantizado se ejecutó en vLLM y la NLL se midió con los kernels stock.

## Requisitos de hardware

- VRAM estimada para inferencia: 8,27 GiB de pesos en memoria de GPU; el despliegue de referencia usa `--gpu-memory-utilization 0.9` sobre una Radeon AI PRO R9700.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, plataforma de desarrollo y prueba). No probado en NVIDIA ni en otras GPU AMD.
- GPU consumer: apto para GPU consumer AMD RDNA4 (gfx1201) con la imagen Docker suministrada; los kernels y parches no se han probado en otros modelos de GPU.
- Opciones de despliegue: vLLM 0.36.0rc1.dev879 (nightly ROCm del 2026-12-26, commit 20a55df) con tres parches, en la imagen `ghcr.io/koskenai/vllm-openai-rocm-rdna4:v0.36.0rc1.post5013`. Kernels en `koskenai/kosken-rdna4-hip`, activos por defecto en la imagen (el log muestra `kosken_rdna4: HIP MoE on for MiniCPM5`). Las versiones sin parches cuelgan al arrancar por un problema del compilador Triton para AMD con la función `grouped_topk`; vllm-project/vllm#76953 lo corrige. `TORCH_COMPILE_DISABLE=1` también evita el cuelgue.
- Latencia y throughput estimados: con DSpark de 2 tokens, TTFT p50 de 27 ms con 1 usuario y 212 tok/s por usuario; con 16 usuarios, 66 tok/s por usuario y 1060 tok/s totales. Con kernels MoE stock, 86-90 tok/s con un usuario.
- Limitaciones de despliegue probadas: no se ha validado tensor parallelism ni paridad en NVIDIA u otras GPU AMD.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye mediciones comparativas de este checkpoint con otros modelos de la misma categoría.

La información interna disponible solo compara este checkpoint con su propio modelo base en BF16 (ver la tabla de NLL y tamaño en la sección de benchmarks).

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; proceden del modelo base MiniCPM5 de OpenBMB.
- Riesgo de alucinación: no documentado; el modelo base es un modelo de texto de 15B totales y 2.5B activos, por lo que el riesgo depende de la tarea.
- Idiomas: únicamente inglés y chino etiquetados. El autor midió NLL en español (2,3199 en este checkpoint) pero no anuncia soporte oficial en español.
- Restricciones de licencia: Apache-2.0, igual que el modelo base; permite uso comercial con las obligaciones de la licencia (atribución y aviso).
- Compatibilidad de kernels: el checkpoint requiere los kernels `kosken_rdna4` y la imagen vLLM con parches en RDNA4; las versiones sin parches cuelgan al inicio en gfx1201. No se ha probado en NVIDIA ni en otras AMD.
- Tool calling: solo funciona en tests cortos según el autor; no apto para producción sin validación adicional.
- Benchmarks de agentes: no probados.
- Contexto: 131.072 tokens es el valor usado en la configuración de servicio recomendada; no se documenta el máximo nativo del modelo base ni la calidad en contextos largos.
- Cuantización: la NLL aumenta un 1,5 % en promedio y varía por dominio (español +1,7 %, Go +1,75 %, Python +1,95 % aprox. sobre NLL). Puede degradarse en tareas sensibles a precisión numérica.
- Ejecución original en vLLM: el autor advierte que el original BF16 no cabía en vLLM en su GPU, lo que limita la comparabilidad de la NLL.

## Enlaces

- Modelo cuantizado en Hugging Face: https://huggingface.co/BarraHome/MiniCPM5-15B-A2.5B-W4A16-Kosken
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Draft model DSpark: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- Kernels RDNA4: https://github.com/koskenai/kosken-rdna4-hip
- PR de vLLM con el parche: https://github.com/vllm-project/vllm/pull/76953
- PR de compressed-tensors: https://github.com/vllm-project/compressed-tensors/pull/991
- Imagen Docker: `ghcr.io/koskenai/vllm-openai-rocm-rdna4:v0.36.0rc1.post5013`
