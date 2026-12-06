# 0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-oQ6e-mtp

## Resumen

Loop4-HC v3.0 es un paquete MLX para Apple Silicon que combina los pesos cuantizados del modelo Qwen4-35B-A3B (publicados por mlx-community en formato oQ6e-mtp) con un sidecar de pesos BF16/FP32 de 34,82 MB denominado Depth-AttnRes, que implementa una recurrencia de profundidad sobre el transformer base. El autor es 0xBakeer y el modelo se distribuye bajo licencia Apache-2.0. El objetivo es habilitar un transformer "looped" (con pasadas recurrentes sobre el mismo bloque de capas) sin reentrenar ni fusionar los pesos base: el sidecar se ejecuta por separado y modula el flujo residual entre pasadas.

El modelo base Qwen4-35B-A3B es un MoE de la familia Qwen4 con 56.823.261.843 parametros totales, del que solo una fraccion (los expertos enrutados activos, denotados "A3B") se computa por token. Este bundle preserva los shards originales bit a bit y anade metadatos no disruptivos en `config.json` para que herramientas MLX estandar lo carguen como un Qwen4-35B-A3B normal, mientras que runners "loop-aware" pueden activar la recurrencia de profundidad.

Su relevancia actual radica en que propone una via de "test-time compute" estructural (pasadas recurrentes T=1, T=2, T=3) como alternativa al escalado de tokens de razonamiento, con la promesa de mayor precision con menos tokens de pensamiento. Es, sin embargo, un artefacto experimental de nicho: cero descargas, cero likes y dependencia de codigo propietario incluido en el repo (`loop4hc-mlx`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-MoE) con recurrencia de profundidad Depth-AttnRes (sidecar looped-transformer); mezcladores QSA KV+indexer, Gated DeltaNet y HyperConnection |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (la nomenclatura "A3B" sugiere ~3B activos, no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine en expertos enrutados (grupo g64), 6-bit PLE (g32), 8-bit en atencion, Gated DeltaNet, HyperConnection, expertos compartidos y `lm_head`; routers MoE sin cuantizar; sidecar en BF16 y FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), repo de 48,8 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de tipo Qwen4 con atencion QSA (con KV cache e indexer), capas Gated DeltaNet (un mecanismo de estado lineal hibrido) y HyperConnection como mezcladores. Sobre ese esqueleto, el autor anade un sidecar Depth-AttnRes de 76 tensores puente (`WorkspaceEntry` + `CrossPassMixer` en las capas L15, L19, L23 y L27 + `LoopCD-Hidden`) que se ejecuta en FP32 sobre Metal y se castea de vuelta al dtype del flujo residual. Con `num_passes=3` el modelo virtual pasa de 40 a `40 + (T-1)*16 = 72` capas virtuales y 72 slots de cache KV aislados por pasada.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento del modelo base ni si hubo RLHF/DPO. El sidecar se describe como "zero-LoRA" (gates inicializadas a cero), lo que implica que en T=1 el comportamiento es identico al stock (diferencia maxima de logits 0.000000 frente a `mlx-lm`). La innovacion tecnica principal es la recurrencia de profundidad con aislamiento de caches por pasada y soporte de "Prompt-Split" (prefill T=1 con fork copy-on-write del estado, luego decode T=3), ademas de la preservacion bit a bit de los pesos cuantizados originales.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de "thinking" implicito en el modelo base Qwen4 (etiquetas think).
- Procesamiento image-text-to-text (pipeline declarado `image-text-to-text`), lo que implica capacidad multimodal de entrada.
- Razonamiento matematico y resolucion de ecuaciones (los ejemplos de la model card son aritmetica y algebra).
- Recurrencia de profundidad configurable (T=1 paridad exacta con el stock, T=2/T=3 activan el nucleo Depth-AttnRes).
- Soporte de chat con plantilla tipo ChatML (`<|im_start|>` / `<|im_end|>`).
- Integracion con `mlx_lm.generate` mediante el adaptador `loop4hc_mlx.load`.
- Tool calling y function calling: no disponible en la informacion.
- Capacidades de agente multi-paso: no disponible en la informacion.
- Idiomas: no disponible en la informacion.

## Casos de uso

- Razonamiento matematico asistido en local: el modelo resuelve ecuaciones y aritmetica con formato `\boxed{}`, adecuado para entornos de escritorio Apple Silicon sin GPU dedicada, usando T=3 para forzar mas computo por token.
- Prototipado de investigacion sobre recurrencia de profundidad: sirve como banco de pruebas para comparar T=1, T=2 y T=3 sobre el mismo checkpoint sin reentrenar, gracias a la paridad exacta en T=1.
- Evaluacion de eficiencia de tokens de pensamiento: la model card incluye graficas de "menos pensamiento, mayor precision", por lo que es util para medir si la recurrencia reduce la longitud de la cadena de razonamiento en tareas de QA.
- Procesamiento de documentos con imagen y texto en local: el pipeline image-text-to-text permite extraer y razonar sobre capturas, diagramas o formularios en un Mac con memoria unificada suficiente.
- Desarrollo y depuracion de runners MLX personalizados: el repo incluye `loop4hc-mlx` como runner independiente, util para quienes construyen tooling de inferencia sobre Metal.
- Experimentos de "test-time compute" sin nube: al ejecutarse en Apple Silicon con cuantizacion 6/8-bit, permite iterar sobre estrategias de escalado en inferencia sin coste de GPU remota.
- Chat multi-turno con contexto largo: no confirmado por falta de dato de longitud de contexto; solo recomendable si se valida empiricamente.

## Benchmarks y rendimiento

La model card referencia cuatro imagenes de evaluacion (multi-benchmark T1/T2/T3, comparativa de 8 suites frente a Qwen4-35B-A3B FP8 en vLLM, compresion de tokens de pensamiento y "thinking budget frontier"), pero no se incluyen los valores numericos en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Loop4-HC v3.0 | Qwen4-35B-A3B (FP8, vLLM) |
|---|---|---|
| Multi-suite (valores) | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 48,8 GB; la model card indica 45,38 GiB en carga completa y 28,7 GiB con offload de n-gramas a SSD. Se recomienda un Mac con al menos 64 GB de memoria unificada para T=3 sin offload.
- GPU recomendadas: exclusivamente Apple Silicon (Metal). Verificado en Apple Silicon segun la model card; no hay soporte CUDA documentado para este bundle.
- Cabe en consumer GPU (NVIDIA): no, el formato es MLX y no se distribuyen pesos GGUF ni safetensors estandar listos para CUDA.
- Despliegue: `mlx-lm` (rama main con soporte qwen4_exp/qwen4_moe), runner `loop4hc-mlx` incluido, y API `Loop4HCMlxRunner`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI con este bundle.
- Latencia y throughput: no disponible. La recurrencia T=3 multiplica el coste de computo por pasada sobre 72 capas virtuales frente a 40.
- Requiere `--trust-remote-code` por el tokenizer personalizado de los repos oQ*e-mtp.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Loop4-HC v3.0 (este) | 56,8B totales (MoE) | no disponible | Apache-2.0 | MLX safetensors | HF, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | no disponible | safetensors | HF oficial |
| mlx-community/Qwen4-35B-A3B-oQ6e-mtp | 56,8B totales (MoE) | no disponible | no disponible | MLX safetensors | HF, comunidad |

La diferencia frente a las dos alternativas es exclusivamente el sidecar de recurrencia y el runner; los pesos base son identicos bit a bit. No se dispone de datos de rendimiento comparativo numerico.

## Limitaciones y advertencias

- Artefacto experimental con cero descargas y cero likes: no hay validacion independiente de la comunidad.
- Dependencia de codigo incluido en el repo (`loop4hc-mlx`) y de `--trust-remote-code`; auditar antes de usar en produccion.
- Solo Apple Silicon: no hay ruta de despliegue CUDA, y por tanto no es apto para servidores GPU convencionales.
- La recurrencia T=3 aumenta el coste de inferencia (72 capas virtuales frente a 40) y la gestion de 72 slots de cache KV; el beneficio de precision no esta cuantificado en la informacion disponible.
- Longitud de contexto e idiomas no documentados: no asumir soporte multilingue ni ventanas largas sin verificar.
- Riesgo de alucinacion inherente al modelo base Qwen4, no mitigado por el sidecar.
- Sesgos: no documentados en la informacion disponible.
- La licencia Apache-2.0 se declara para el sidecar y el runner; conviene verificar la licencia de los pesos base Qwen4-35B-A3B antes de uso comercial.
- Fecha de creacion 2026-12-05: verificar que el ecosistema MLX y `mlx-lm` soportan la version requerida (>=0.30.0).

## Enlaces

- Hugging Face: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B-MLX-oQ6e-mtp
- Modelo base cuantizado: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo intermedio del autor: https://huggingface.co/0xBakeer/Loop4-HC-v3.0-Qwen4-35B-A3B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Paper, blog o demo adicionales: no disponible en la informacion proporcionada.
