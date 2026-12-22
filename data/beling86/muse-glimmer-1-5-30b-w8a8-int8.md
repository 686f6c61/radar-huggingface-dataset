# Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8

## Resumen

Muse-Glimmer-1.5-30B-W8A8-INT8 es una cuantizacion hibrida de precision mixta en formato `compressed-tensors` del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario Beling86. El checkpoint combina capas lineales W8A8 (pesos y activaciones en INT8) con capas W8A16 (solo pesos en INT8, activaciones en BF16), y se ha disenado de forma explicita para servir el modelo en una unica GPU Ampere SM80 de 64 GiB (NVIDIA CMP 170HX) junto con un drafter de decodificacion especulativa DFlash-2.

El modelo es solo de texto: la torre de vision del modelo base se ha eliminado del checkpoint, que ocupa 28,459 GiB repartidos en 7 shards de hasta 4,50 GiB. La cuantizacion busca preservar la fidelidad respecto al profesor BF16 (KL media de 0,021114 sobre 40.932 posiciones y acuerdo top-1 del 96,99 %) mientras libera suficiente HBM2e para una cache KV en FP8 y el modelo auxiliar de especulacion.

Su relevancia practica radica en que demuestra una receta reproducible de cuantizacion INT8 hibrida con SmoothQuant y GPTQ secuencial para hardware SM80 sin soporte nativo de FP8, un escenario habitual en despliegues con GPUs de mineria reconvertidas o aceleradores Ampere de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Muse-Glimmer-1.5-30B); cuantizacion `compressed-tensors` mixed-precision |
| Parametros totales | No disponible (el recuento de parametros del repo esta sin verificar; el identificador indica 30B pero no se confirma) |
| Parametros activos | No disponible (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible en la model card; se mencionan secuencias de evaluacion de hasta 4096 tokens y 13 capas globales NoPE |
| Tipos de cuantizacion | INT8 hibrido: W8A8 (312 lineales, `CutlassInt8ScaledMMLinearKernel`) + W8A16 (104 lineales, `MarlinLinearKernel`); BF16 preservado en `embed_tokens`, `lm_head` y RMSNorms |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`compressed-tensors`, 7 shards, <= 4,50 GiB cada uno); tamano del repo 30,6 GB |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base `meta-models/Muse-Glimmer-1.5-30B`, no un modelo entrenado desde cero. La receta emplea calibracion con 163.840 tokens (64x2048 + 4x8192) procedentes de 5 dominios, usando la plantilla de chat nativa y sin solapamiento con el conjunto de evaluacion. Se aplican cuatro pliegues exactos de SmoothQuant con `alpha=0.5` y `scale_pow=0.85`: `input_layernorm` hacia `q,k,v` y `attn-gate`; `pre_feedforward_layernorm` hacia `gate,up`; `v_proj` hacia `o_proj` (compartido entre 16 cabezas Q por grupo KV); y `up_proj` hacia `down_proj`. El redondeo se realiza con GPTQ secuencial mediante Cholesky en Triton fusionado (`block_size=128`, `damp_frac=0.01`).

La particion de precision es deliberada: las proyecciones `q_proj`, `k_proj`, `v_proj`, `self_attn.gate_proj`, `mlp.gate_proj` y `mlp.up_proj` (312 lineales, 72,3 % del total) usan W8A8 con pesos simetricos por canal y activaciones dinamicas simetricas por token; `mlp.down_proj` y `self_attn.o_proj` (104 lineales, 27,7 %) usan W8A16 con pesos INT8 por canal, lo que segun el autor elimina aproximadamente el 93 % del error de cuantizacion de activaciones sin coste adicional de VRAM. La torre de vision se ha eliminado. El modelo se acompana de un drafter DFlash-2 cuantizado (`Muse-Glimmer-1.5-30B-DFlash2-W4W8`, 2,089 GiB) evaluado sobre los taps `[1, 13, 25, 37, 49]` del target cuantizado, con `al_greedy = 3,348` frente a 3,391 en BF16.

## Capacidades

- Generacion de texto en el modelo base; el checkpoint es solo de texto y no incluye vision.
- Razonamiento y generacion de codigo: la evaluacion de fidelidad cubre dominios de razonamiento, prosa, codigo, chat y secuencias largas de 4096 tokens.
- Decodificacion especulativa mediante el drafter DFlash-2 emparejado, con aceptacion media de 3,348 tokens por paso en modo greedy.
- Servido optimizado en vLLM con kernels `CutlassInt8ScaledMMLinearKernel` y `MarlinLinearKernel` para SM80.
- Soporte de contexto largo en el modelo base (se evaluan secuencias de 4096 tokens; la longitud maxima no se especifica).
- Capacidades de tool calling, agentes, vision, audio o modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Servido de inferencia en GPU Ampere SM80 de 64 GiB: el checkpoint de 28,459 GiB deja mas de 30 GiB de HBM2e para cache KV en FP8 (aproximadamente 4,6 millones de tokens a 6,5 KiB/token en 13 capas globales NoPE) y el drafter DFlash-2, lo que permite atender lotes concurrentes con contextos largos en una sola GPU.
- Despliegue con vLLM en hardware sin FP8: al usar kernels INT8 especificos para SM80 (Cutlass y Marlin) en lugar de FP8, el modelo es adecuado para infraestructura Ampere de gama profesional o aceleradores reconvertidos donde FP8 no esta disponible.
- Generacion de codigo asistida con baja latencia: la decodificacion especulativa con DFlash-2 reduce el numero de pasos de decodificacion, util en autocompletado o generacion de codigo interactiva donde la latencia por token es critica.
- Procesamiento de documentos largos: la ventana de cache KV resultante permite cargar contextos de cientos de miles de tokens en una sola GPU, adecuado para analisis de contratos, informes o bases de codigo extensas.
- Evaluacion comparativa de tecnicas de cuantizacion: el checkpoint incluye metricas detalladas de divergencia KL por dominio, lo que lo convierte en una referencia practica para reproducir recetas W8A8/W8A16 con SmoothQuant y GPTQ.
- Chat multi-turno en produccion: el dominio de chat presenta la mayor divergencia respecto al profesor (KL media 0,05119, P99 1,2277), por lo que es el escenario donde mas conviene validar la calidad antes de desplegar.
- Servido en pipelines de investigacion con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su integracion en entornos academicos y comerciales.

## Benchmarks y rendimiento

Divergencia KL en FP32 sobre el vocabulario completo (202.048 tokens) frente al profesor BF16, evaluada en 24x1024 + 4x4096 posiciones (40.932 posiciones) de secuencias reservadas:

| Slice | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL (BF16: 7,184) |
|---|---:|---:|---:|---:|---:|
| Global | 0,021114 ± 0,001005 | 0,001014 | 0,3691 | 96,99 % | 7,181 |
| Razonamiento | 0,00292 | 0,00006 | 0,0324 | no disponible | no disponible |
| Prosa | 0,00398 | 0,00084 | 0,0717 | no disponible | no disponible |
| Secuencias largas (4096) | 0,01056 | 0,00303 | 0,1172 | no disponible | no disponible |
| Codigo | 0,02740 | 0,00017 | 0,5503 | no disponible | no disponible |
| Chat | 0,05119 | 0,00214 | 1,2277 | no disponible | no disponible |

Rendimiento del drafter DFlash-2 emparejado: `al_greedy = 3,348` frente a 3,391 en BF16, con un tamano de 2,089 GiB (reduccion del 59,5 % respecto a 5,16 GiB en BF16).

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: el checkpoint ocupa 28,459 GiB; con el drafter DFlash-2 (2,089 GiB) y cache KV en FP8 se recomienda una GPU de 64 GiB para dejar margen operativo y soportar contextos largos.
- GPU objetivo: NVIDIA CMP 170HX (Ampere SM80, 64 GiB de HBM2e), disenada explicitamente como plataforma de servido del checkpoint.
- Compatibilidad con consumer GPU: no disponible; el checkpoint esta orientado a SM80 con kernels Cutlass INT8 y Marlin, y su tamano de 28,459 GiB lo descarta en GPUs de consumo de 24 GiB o menos sin offload.
- Opciones de despliegue: vLLM con soporte de `compressed-tensors` mixed-precision y kernels SM80; el drafter DFlash-2 se usa como modelo especulativo emparejado. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; solo se reporta la aceptacion media del drafter (3,348 tokens por paso en greedy).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8 | No disponible (identificador: 30B) | No disponible (evaluado hasta 4096) | Safetensors, W8A8 + W8A16 INT8, 28,459 GiB | Apache 2.0 | Checkpoint cuantizado para SM80 con drafter DFlash-2 |
| meta-models/Muse-Glimmer-1.5-30B | No disponible (identificador: 30B) | No disponible | BF16 (modelo base, con torre de vision) | No disponible | Profesor de referencia; KL media 0,021114 frente a este checkpoint |
| Muse-Glimmer-1.5-30B-DFlash2-W4W8 | No disponible | No disponible | Drafter cuantizado W4W8, 2,089 GiB | No disponible | Modelo auxiliar de decodificacion especulativa emparejado |
| Otras cuantizaciones INT8 del modelo base | No disponible | No disponible | No disponible | No disponible | No se han encontrado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Divergencia superior en chat y codigo: la KL media en chat (0,05119) y codigo (0,02740) es notablemente mayor que en razonamiento (0,00292) o prosa (0,00398), con colas P99 de 1,2277 y 0,5503 respectivamente; conviene validar la calidad en esos dominios antes de produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad o tasas de alucinacion; la cuantizacion introduce desviaciones respecto al profesor BF16 que pueden amplificarse en generaciones largas.
- Sin vision: la torre de vision se ha eliminado, por lo que el checkpoint no puede procesar imagenes aunque el modelo base si pudiera.
- Idiomas: no se especifican los idiomas soportados; la evaluacion de fidelidad no desglosa por idioma.
- Contexto maximo: no se documenta la longitud de contexto soportada; las pruebas se limitan a secuencias de 4096 tokens.
- Restricciones de hardware: los kernels Cutlass INT8 y Marlin estan orientados a SM80; el comportamiento en otras arquitecturas (Hopper, Ada) no esta documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base podria tener condiciones adicionales no reflejadas en esta ficha.
- Madurez: el repositorio tiene 0 descargas y 0 likes y se creo el 22 de diciembre de 2026, por lo que no hay evidencia de uso en produccion ni validacion independiente.
- El recuento de parametros del repositorio esta sin verificar; no deben inferirse tamano de pesos ni requisitos de VRAM a partir del identificador 30B.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/Beling86/Muse-Glimmer-1.5-30B-DFlash2-W4W8 (referenciado en la model card; URL no confirmada en la informacion proporcionada)
