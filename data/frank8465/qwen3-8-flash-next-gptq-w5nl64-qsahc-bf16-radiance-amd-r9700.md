# frank8465/Qwen3.8-Flash-Next-GPTQ-W5NL64-QSAHC-BF16-Radiance-AMD-R9700

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguage de tipo mezcla de expertos (MoE) desarrollado por el equipo de Qwen (Alibaba). Esta ficha documenta la cuantización publicada por frank8465, que convierte el checkpoint BF16 oficial (335,3 GiB) en un contenedor de 176,94 GiB para el motor radiance en GPUs AMD RDNA4 (`gfx1201`).

La receta mantiene en bf16 las proyecciones de atención QSA, los mezcladores de hiperconexión, la tabla de n-gramas del camino PLE (95,37 GiB) y 32 expertos protegidos, mientras que los pesos de los 512 expertos enrutados de las 49 capas (48 de tronco y 1 bloque MTP) se codifican con GPTQ a 5 bits en ambas proyecciones (`w5nl64a8h`). El resultado pesa 0,53× del original (1,90× más pequeño) y se sirve en producción sobre 2× Radeon AI PRO R9700 con una ventana de 200.000 tokens.

Es relevante porque demuestra que un modelo MoE de 335 GiB puede desplegarse en un único nodo con dos GPU profesionales AMD de 32 GB ajustadas al formato propietario `.rad`, sacrificando precisión solo donde el error no se amplifica (los expertos) y conservando exactitud en las decisiones de enrutado y atención.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen4exp` (MoE), 48 capas de tronco + 1 capa MTP de borrado, atención QSA |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos (ventana servida en producción: 200.000 tokens) |
| Tipos de cuantizacion | GPTQ W5NL (u5, 32 niveles no lineales, grupo 64, Hadamard 128, cd=3); int8 grupo 128 en expert compartido, gates delta-net y `lm_head`; fp8_e4m3 en MTP; bf16 en QSA, hiperconexiones, PLE, emb y 32 expertos protegidos |
| Idiomas soportados | inglés (según la model card); el modelo base no declara otros idiomas |
| Licencia | `qwen-community-1.0` (licencia comunitaria Qwen) |
| Formato de pesos | `.rad` (contenedor propietario de radiance); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base sigue la arquitectura `qwen4exp` con 48 capas de tronco y una capa MTP (*multi-token prediction*) usada como borrador para decodificación especulativa. Cada una de las 49 capas contiene 512 expertos enrutados (25.088 filas de expertos por proyección), lo que da un total de 50.112 filas de expertos retienen cuantificación en esta versión. El bloque incorpora atención QSA, hiperconexiones, *delta-net gates* (`ssm_inz`/`ssm_out`), *per-layer-embeddings* (PLE) con una tabla de n-gramas de 95,37 GiB y una torre de visión de 0,84 GiB incluida dentro del contenedor.

La cuantización emplea GPTQ con descenso de coordenadas (`cd=3`) para las filas del tronco y RTN para las 1.024 filas del bloque MTP. Los 32 expertos protegidos (64 filas de peso) se derivan por heurística y se mantienen en bf16. La calibración se realizó con el dataset publicado por gostar77 (`gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams`), que aportó 1.006.978.080 filas enrutadas. No hay información disponible sobre datos de entrenamiento, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto en inglés con ventana extensa (262.144 tokens nativos).
- Vision: la torre de visión forma parte del contenedor, por lo que admite entrada de imagen.
- Razonamiento multi-paso y uso de herramientas según el modelo base (no detallado en la model card).
- Decodificación especulativa mediante la capa MTP incluida como borrador.
- Múltiples slots de servicio en paralelo (4 × 200.000 tokens con KV en fp8 en la configuración de prueba).
- Despliegue en track AMD RDNA4 (ROCM, `gfx1201`) con paralelismo tensorial TP=2 (`--tp-wire exact`).

## Casos de uso

- **Asistente de documentos extensos**: la ventana nativa de 262.144 tokens y la configuración de producción con 4 slots de 200.000 tokens permiten procesar libros o expedientes enteros sin troceado, con menor pérdida de coherencia entre fragmentos.
- **Despliegue on-premise en servidores AMD**: el tamaño reducido (176,94 GiB) y el formato `.rad` permiten servirlo en un nodo con 2 GPU Radeon AI PRO R9700 (32 GB) sin depender de CUDA.
- **Generación con imagen**: la torre de visión embebida permite describir, resumir o extraer información de capturas y diagramas dentro del mismo flujo de texto.
- **Servicio con KV cache cuantizado en fp8**: útil cuando hay que atender muchos usuarios concurrentes con contexto largo sin duplicar memoria.
- **Pipeline de decodificación especulativa**: el borrador MTP incluido acelera la generación frente a decodificación autoregresiva estándar, adecuado para APIs de baja latencia.
- **Investigación sobre cuantización selectiva**: las decisiones de mantener bf16 en QSA, hiperconexiones y PLE mientras se comprime solo la masa de expertos sirven como referencia para estudios de ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 176,94 GiB de pesos en disco y en memoria; cada slot de 200.000 tokens con KV en fp8 añade memoria adicional (no cuantificada en la model card).
- Configuración probada: 2× Radeon AI PRO R9700 (32 GB), TP=2, 4 slots de 200.000 tokens.
- GPUs recomendadas: Radeon AI PRO R9700 en configuración conjunta; no cabe en una sola GPU consumer.
- No hay datos de latencia ni throughput.
- Motor de despliegue: exclusivamente `radiance` (versión 1.17.0, commit `c2acbaa373c89272ec47a22befa1cf04d2ddf1de51c2baf534f5273e517f7100`); no compatible con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño | Contexto | Licencia |
|---|---|---|---|---|
| Esta versión (frank8465) | `.rad` (GPTQ W5NL + bf16 selectivo) | 176,94 GiB | 262.144 | qwen-community-1.0 |
| Qwen/Qwen3.8-Flash-Next BF16 | safetensors | 335,3 GiB | 262.144 | qwen-community-1.0 |
| Versión radiance rungs de gostar77 | `.rad` (u5 solo en `down`) | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una cuantización a 5 bits de los expertos: menor fidelidad numérica frente al BF16 original, aunque las partes críticas se conservan en bf16.
- La model card declara únicamente inglés; no hay evidencia de calidad multilingüe.
- La licencia `qwen-community-1.0` impone restricciones comunitarias para uso comercial; conviene revisar el archivo de licencia antes de producción.
- Es un formato propietario `.rad`: no se puede cargar en herramientas estándar como vLLM, llama.cpp o Ollama, y vincula el despliegue al motor radiance en todas sus versiones.
- Requiere hardware AMD RDNA4 (`gfx1201`) para las rutas optimizadas; no se documenta soporte para otras arquitecturas.
- El proceso de selección de los 32 expertos protegidos es heurístico y no se especifica un método exhaustivo de derivación.

## Enlaces

- Hugging Face: https://huggingface.co/frank8465/Qwen3.8-Flash-Next-GPTQ-W5NL64-QSAHC-BF16-Radiance-AMD-R9700
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/blob/main/LICENSE
- Motor radiance: https://github.com/StillDeadcode/radiance
- Dataset de calibración: https://huggingface.co/datasets/gostar77/qwen3.8-flash-next-radiance-q5-w5dn64-grams
