# hletrd/Cosmos3-Nano-Text-Tensix-BFP4

## Resumen

Cosmos3-Nano-Text-Tensix-BFP4 es una cuantización del backbone de texto de nvidia/Cosmos3-Nano, empaquetada en formato de tiles Tensix por hletrd (Xylolabs) para ejecutarse en NPUs de Tenstorrent (Wormhole y Blackhole). El modelo aplica cuantización en bloque (block floating point) con formato `bfloat4_b` en las capas de atención y MLP, manteniendo el resto en `bf16`, y se distribuye como pesos `safetensors` con metadatos de `tt-metal`, `ttnn` y `tt-forge`.

El problema que resuelve es la ejecución eficiente de un modelo de generación de texto de la familia Cosmos3 sobre hardware acelerador no convencional: los NPUs Tensix de Tenstorrent. La cuantización BFP4 reduce el tamaño empaquetado a 6,409 GB (frente a 9,881 GB de la variante BFP8), con una divergencia media de KL de 0,03028 frente al modelo base, lo que permite desplegar inferencia en dispositivos de bajo consumo (Blackhole p300c, 180 W TDP).

Es relevante ahora porque amplía el ecosistema de alternativas de inferencia fuera de las GPUs tradicionales y porque su licencia OpenMDW-1.1, heredada del modelo base, permite uso comercial bajo los términos indicados. El modelo base procede de un proyecto de NVIDIA cuya inicialización se atribuye a Qwen3-VL-8B según la documentación citada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (backbone de texto de Cosmos3-Nano, cuantizado en tiles Tensix) |
| Parametros totales | No disponible; el recuento de parámetros de la model card no está verificado y no debe inferirse del tamaño de pesos |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Block floating point: `bfloat4_b` (atención y MLP, BFP4) y `bfloat8_b` (variante BFP8); resto en `bf16` empaquetado como tiles Tensix |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (términos Apache 2.0 heredados de Qwen3-VL-8B, según el aviso del autor) |
| Formato de pesos | safetensors empaquetados en tiles Tensix (carpetas `text-bfp4-packed/` y `text-bfp8-packed/`); también hay empaquetado `bf16` |

## Arquitectura y entrenamiento

El modelo es una cuantización post-entrenamiento (GPTQ-style, según el nombre del repositorio `tensix-bfp-gptq`) del backbone de texto de nvidia/Cosmos3-Nano. No se trata de un entrenamiento nuevo: el autor toma el modelo base y aplica cuantización en bloque de punto flotante, usando `bfloat4_b` en las capas de atención y MLP y dejando el resto en `bf16`. Los pesos se empaquetan como tiles Tensix para su ejecución sobre `tt-metal`/`ttnn`, con soporte de `tt-forge`.

No se han proporcionado datos sobre el dataset de entrenamiento del modelo base, el número de tokens, la composición del corpus ni si hubo RLHF o DPO. La documentación traspasa al framework de inferencia (`tensix-runner`, `tensix-kernels v0.4.0`) detalles sobre decodificación trazada con `MTP off` y consistencia greedy (32/32 coincidencias con transformers en BFP4 y BFP8 TP4).

## Capacidades

- Generación de texto a partir del backbone de Cosmos3-Nano.
- Ejecución en hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `tsnn`/`tensix-runner`.
- Cuantización BFP4 con divergencia de KL media de 0,03028 frente al modelo base (16.272 posiciones, texto plano y con plantilla de chat).
- Variante BFP8 con divergencia de KL muy reducida (0,00078) para casos donde la fidelidad al modelo base es prioritaria.
- Paridad greedy verificada frente a transformers: 32/32 coincidencias en BFP4 y BFP8 TP4, con PCC mínima de 0,999987.
- Empaquetado `bf16` descomprimible con `tensix_bfp.packed unpack` para inspección o ejecución alternativa.
- Soporte multilingüe, tool calling, capacidades de agente o visión: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: ejecutar generación de texto sobre Wormhole o Blackhole usando `tensix-runner run` sobre `text-bfp4-packed/`, apto cuando no se dispone de GPUs CUDA y se quiere aprovechar hardware Tensix disponible.
- Inferencia de bajo consumo energético: la variante BFP4 consume entre 0,981 y 1,848 J/tok según número de chips (Blackhole p300c, 180 W TDP), como ejemplo de eficiencia energética frente a GPUs convencionales en entornos con restricciones de consumo.
- Servicio de texto en clústeres multi-chip: escalar de 1 a 2 o 4 chips Blackhole sube el throughput de generación de 80,96 a 126,35 tok/s en modo estable (BFP4), útil para servir peticiones con baja latencia por token.
- Validación de cuantización y reproducibilidad: comparar BFP4 frente a BFP8 con los datos de KL y PCC publicados para decidir qué variante desplegar y verificar que el comportamiento greedy coincide con transformers.
- Integración en flujos de inferencia de código abierto: usar `tensix-runner` y `tensix-kernels` dentro de pipelines propios donde se necesite un runner optimizado para tensix, con trazado (`--trace`) para depuración.
- Experimentación académica con cuantización en bloque: estudiar el impacto de `bfloat4_b`/`bfloat8_b` sobre un modelo real de Cosmos3-Nano y reproducir las métricas de KL sobre las 16.272 posiciones publicadas.
- Prototipado de un modelo de texto base antes de invertir en GPUs: descomprimir a `bf16` y reutilizar los pesos en entornos estándar mediante `tensix_bfp.packed unpack`.

## Benchmarks y rendimiento

Datos publicados por el autor (Tenstorrent Blackhole, p300c 180 W TDP, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Variante | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Estable (tok/s) | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Fidelidad de cuantización: KL media de 0,03028 (BFP4) y 0,00078 (BFP8) sobre 16.272 posiciones, en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Requiere hardware Tenstorrent Tensix: Wormhole o Blackhole (el documento cita TT-QuietBox 2 con Blackhole p300c).
- Tamaño de pesos empaquetados: 6,409 GB para `text-bfp4-packed/` y 9,881 GB para `text-bfp8-packed/`.
- No se proporcionan estimaciones de VRAM de GPU; la ejecución descrita es sobre NPUs Tensix, no sobre GPUs consumer.
- Configuración mínima documentada: 1 chip Blackhole p300c (180 W TDP), con soporte de tensor parallel a 2 y 4 chips mediante `FABRIC_1D_RING` en TP2/TP4.
- Despliegue: `tensix-runner` (repositorio `XylolabsInc/tensix-runner`) y `tensix-kernels` v0.4.0; requisito de compilación de kernels en la primera ejecución (más lenta).
- No se citan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput documentado: entre 51,16 y 126,35 tok/s en decodificación según variante y número de chips (ver tabla de benchmarks); latencia de preferencia no publicada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos3-Nano-Text-Tensix-BFP4 (este) | No disponible (recuento sin verificar) | No disponible | 84,71 tok/s estables, 0,981 J/tok (1 chip Blackhole) | OpenMDW-1.1 + Apache 2.0 heredado | Hugging Face, requerimiento de hardware Tensix |
| Cosmos3-Nano-Text-Tensix-BFP8 | No disponible | No disponible | 53,98 tok/s estables, 1,483 J/tok (1 chip) | OpenMDW-1.1 | Hugging Face |
| nvidia/Cosmos3-Nano (base) | No disponible | No disponible | No disponible | OpenMDW-1.1 | Hugging Face |
| Qwen3-VL-8B-Instruct (fuente de inicialización citada) | ~8B | No disponible | No disponible | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo depende de hardware Tenstorrent; no es directamente ejecutable en GPUs NVIDIA/AMD sin descomprimir y adaptar los pesos.
- La cuantización BFP4 introduce una divergencia medible (KL media 0,03028) frente al modelo base; si se requiere máxima fidelidad, la variante BFP8 reduce esta divergencia a 0,00078.
- La primera ejecución compila kernels y es significativamente más lenta; hay que prever este coste en producción.
- Se reporta un fallo puntual de coincidencia greedy en BFP8 1 chip/TP2 (31+1/32 posiciones), lo que puede afectar a casos sensibles a la reproducibilidad exacta.
- La model card advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- La licencia OpenMDW-1.1 lleva añadidos términos Apache 2.0 heredados de Qwen3-VL-8B; debe revisarse antes de uso comercial.
- No se informa de sesgos, idiomas soportados ni contexto máximo; estos datos deben obtenerse del modelo base.
- Es un proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent; las marcas Tensix, Wormhole y Blackhole pertenecen a Tenstorrent Inc.
- No se han publicado benchmarks de calidad estándar, por lo que el rendimiento en tareas reales (razonamiento, código) no está cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Cosmos3-Nano-Text-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante/receta Xylolabs: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantización (según nombre del proyecto): https://github.com/XylolabsInc/tensix-bfp-gptq
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Licencia heredada de Qwen3-VL-8B: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- Paper de Cosmos 3 (Tabla 2): https://arxiv.org/html/2606.02800v2#S2.T2
- Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
