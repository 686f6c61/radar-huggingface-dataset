# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-oQ4e-mtp

## Resumen

Loop4-HC v3.0 es un paquete MLX para Apple Silicon que combina los pesos cuantizados de Qwen4-35B-A3B (un modelo MoE con capacidades image-text-to-text) con un sidecar de investigación denominado Loop4-HC v3.0, que implementa un mecanismo de recurrencia de profundidad sobre la red base. Lo desarrolla el usuario 0xBakeer y se distribuye bajo licencia Apache-2.0. El modelo base Qwen4-35B-A3B procede de Qwen y ha sido cuantizado por mlx-community en formato oQ4e-mtp.

La propuesta técnica del bundle es permitir que los runners MLX ejecuten el modelo base sin modificaciones (paridad exacta a T=1) y, opcionalmente, aplicar de 2 a 3 pasadas de recurrencia (Depth-AttnRes) sobre el núcleo del transformer para mejorar el razonamiento a costa de más cómputo. El sidecar ocupa solo 34,82 MB en BF16 (69,64 MB en FP32) y contiene 76 tensores puente que se ejecutan en FP32 sobre Metal y se castean de vuelta al dtype del residual stream.

El paquete incluye un runner propio (`loop4hc-mlx`) verificado en Apple Silicon, con soporte para cachés KV aisladas por pasada y dos modos de ejecución: Uniform T=3 y Prompt-Split T=3. Está pensado para desarrolladores que quieran experimentar con recurrencia de profundidad sobre un MoE de 35B en hardware de Apple, sin reentrenar ni fusionar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con recurrencia de profundidad opcional (Depth-AttnRes); model_type `qwen4_moe`, arquitectura `Qwen4MoeForConditionalGeneration` |
| Parametros totales | 56.823.261.843 (según safetensors); nomenclatura comercial 35B-A3B |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, no confirmado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mezcla 4-bit/6-bit/8-bit: expertos enrutados 4-bit affine (g64), PLE 4-bit (g32), lm_head 6-bit (g64), atención/Gated DeltaNet/HyperConnection/shared experts 8-bit; routers MoE sin cuantizar; sidecar en BF16/FP32 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 35,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE (Qwen4-35B-A3B) con atención, mezcladores Gated DeltaNet, HyperConnection y expertos compartidos, además de una rama de visión que justifica el pipeline image-text-to-text. La cuantización oQ4e-mtp es mixta: expertos enrutados en 4-bit affine con grupo 64, PLE en 4-bit con grupo 32, lm_head en 6-bit y las capas más sensibles (atención, DeltaNet, HyperConnection, expertos compartidos) en 8-bit, dejando los routers MoE sin cuantizar.

Sobre esa base, el sidecar Loop4-HC v3.0 añade un mecanismo de recurrencia de profundidad con 76 tensores puente (`WorkspaceEntry`, `CrossPassMixer` en las capas L15, 19, 23, 27 y `LoopCD-Hidden`) que se aplican en pasadas sucesivas sobre el núcleo del modelo. Los pesos base se preservan bit a bit del repo de mlx-community; el sidecar nunca se fusiona ni se cuantiza. No se detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; el sidecar parece entrenado con inicialización a cero (zero-init gates), ya que a T=1 la diferencia de logits frente al modelo original es 0.000000.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de recurrencia opcional (T=1, T=2 o T=3 pasadas) que incrementa la profundidad efectiva del cómputo.
- Procesamiento image-text-to-text (pipeline declarado), heredado del modelo base Qwen4-35B-A3B.
- Razonamiento matemático y resolución de ecuaciones (los ejemplos de la model card incluyen aritmética y álgebra).
- Capacidades de código y tool calling: no confirmadas explícitamente en la información disponible, aunque plausibles por herencia del modelo base.
- Soporte multilingüe: no disponible.
- Modo "thinking" con presupuesto de tokens: la model card incluye gráficas de "Thinking Budget Frontier" y "Less Thinking, Higher Accuracy", lo que sugiere control del esfuerzo de razonamiento.
- Ejecución nativa en Apple Silicon vía Metal con cachés KV aisladas por pasada (72 slots a T=3).

## Casos de uso

- Razonamiento matemático asistido en local: el runner permite resolver problemas de álgebra y aritmética con T=3 sobre un Mac con suficiente memoria unificada, sin depender de la nube.
- Experimentación con recurrencia de profundidad: investigadores pueden comparar T=1 (paridad exacta con el modelo original) frente a T=2 y T=3 para estudiar el efecto del cómputo recurrente en precisión y latencia.
- Prototipado de asistentes multimodales en Apple Silicon: el pipeline image-text-to-text permite construir demos de descripción de imágenes o VQA en un portátil o Mac Studio.
- Evaluación de eficiencia de razonamiento: las gráficas de compresión de tokens permiten medir si el modelo mantiene precisión con menos tokens de "thinking", útil para optimizar coste en producción.
- Desarrollo de runners MLX personalizados: el paquete incluye el código del runner y del sidecar, sirviendo como referencia para implementar Depth-AttnRes en otros modelos MoE.
- Investigación sobre cuantización mixta: la combinación 4/6/8-bit con routers sin cuantizar es un caso de estudio para analizar el impacto de la precisión por capa en modelos MoE.
- Despliegue de inferencia privada: al ejecutarse íntegramente en local, es adecuado para escenarios con datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card incluye gráficas de benchmarks (evaluación multi-benchmark T1/T2/T3, comparación de 8 suites frente a Qwen4-35B-A3B FP8 en vLLM, compresión de tokens y frontera de presupuesto de thinking), pero no se proporcionan los valores numéricos en el texto disponible. Los únicos datos cuantitativos publicados son de paridad técnica:

| Metrica | Valor |
|---|---|
| Diferencia máxima de logits vs. mlx-lm stock a T=1 | 0.000000 |
| Diferencia máxima de logits a T=3 con gates a cero | 0.000000 |
| Diferencia máxima FP32 vs. referencia PyTorch (76 tensores) | 1.19e-06 |
| Slots de caché KV a T=3 | 72 (40 + (T-1)*16 capas virtuales) |

No se han publicado resultados numéricos de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- Memoria: el repo pesa 35,3 GB; los pesos en ejecución ocupan 32,80 GiB según la model card, reducibles a 20,9 GiB con offload de n-gram a SSD.
- Hardware: exclusivo de Apple Silicon (Metal). No es compatible con CUDA ni con GPUs NVIDIA/AMD.
- Equipos recomendados: Mac con memoria unificada de al menos 48 GB para T=1 y 64 GB o más para T=3 con contexto largo; Mac Studio o MacBook Pro de gama alta.
- Despliegue: runner propio `loop4hc-mlx` (instalable con pip) o integración en `mlx_lm.generate` mediante `loop4hc_mlx.load`. No compatible con vLLM, llama.cpp, Ollama ni TGI.
- Dependencias: `mlx>=0.30.0` y `mlx-lm` desde el repositorio principal de GitHub; requiere `--trust-remote-code` por el tokenizer personalizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Loop4-HC v3.0 Qwen4-35B-A3B (este) | 56,8B totales | no disponible | Apache-2.0 | MLX (Apple Silicon) | Recurrencia de profundidad opcional T=1/2/3 |
| Qwen/Qwen4-35B-A3B | 56,8B totales | no disponible | Apache-2.0 | Transformers, vLLM | Modelo base sin recurrencia |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | 56,8B totales | no disponible | Apache-2.0 | MLX | Cuantización base, sin sidecar |

No se dispone de datos de rendimiento comparativo numérico en la información proporcionada.

## Limitaciones y advertencias

- Exclusivo de Apple Silicon: no puede ejecutarse en GPUs NVIDIA, AMD ni en CPU convencional, lo que limita su uso en servidores estándar.
- El sidecar de recurrencia es un artefacto de investigación sin validación externa publicada; su calidad más allá de la paridad técnica no está contrastada de forma independiente.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero heredados del modelo base Qwen4-35B-A3B.
- Idiomas soportados no declarados; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Requiere `--trust-remote-code` por el tokenizer personalizado, lo que implica ejecutar código del repositorio.
- El modo T=3 multiplica el cómputo y la memoria de caché (72 slots), degradando el throughput frente a T=1.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo base conserva su propia licencia.
- Sin descargas ni likes en el momento de la consulta: ecosistema muy incipiente, sin comunidad de validación.

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-oQ4e-mtp
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sidecar sin cuantizar: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
