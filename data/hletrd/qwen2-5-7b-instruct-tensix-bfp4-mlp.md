# hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

`hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP` es una cuantización del modelo Qwen2.5-7B-Instruct de Alibaba, empaquetada en tiles Tensix para su ejecución en aceleradores NPU de Tenstorrent (Wormhole y Blackhole). El trabajo lo publica el usuario `hletrd` y procede del proyecto Xylolabs `tensix-bfp-gptq`, un pipeline de cuantización en formato block floating point (BFP) orientado a la pila software `tt-metal`/`ttnn`/`tt-forge`.

La variante BFP4 (carpeta `bfp4-packed/`) aplica `bfloat4_b` a las capas MLP, `bfloat8_b` a la atención y deja el resto en `bf16`, reduciendo el peso empaquetado a 6,269 GB con una divergencia media KL de 0,0470 frente a BF16. La variante BFP8 (`bfp8-packed/`) mantiene atención y MLP en `bfloat8_b` con 9,121 GB y KL de 0,00158.

Es relevante porque demuestra la viabilidad de ejecutar un LLM de 7B en hardware NPU no convencional con cuantización de bloque de 4 bits en las capas de mayor coste, manteniendo coherencia de capa (PCC ≥ 0,999817) y una tasa de coincidencia greedy de 31/32 tokens frente a transformers. El modelo hereda la licencia Apache 2.0 del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en formato block floating point Tensix |
| Parametros totales | 7B (modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | `bfloat4_b` (MLP en BFP4), `bfloat8_b` (atención en BFP4 / atención y MLP en BFP8), `bf16` para el resto |
| Idiomas soportados | Inglés (`language: [en]` en la model card); el KL se evaluó también sobre texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en tiles Tensix (`bfp4-packed/`, `bfp8-packed/`); tamaño del repo 13,2 GB |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct es un transformer decoder-only denso de aproximadamente 7.000 millones de parámetros, entrenado por Alibaba con instrucciones y ajuste por preferencias. Esta versión no se reentrena: se cuantiza el checkpoint base mediante el pipeline `tensix-bfp-gptq` de Xylolabs, que aplica cuantización de bloque (block floating point) sobre los pesos y los empaqueta en el layout de tiles nativo de Tensix para `tt-metal`/`ttnn`.

La innovación técnica principal es el uso de `bfloat4_b` específicamente en las capas MLP (las de mayor número de parámetros) combinado con `bfloat8_b` en la atención, reduciendo el peso empaquetado a 6,269 GB con una pérdida de fidelidad controlada (KL media de 0,0470 sobre 16.104 posiciones de WikiText-2 y Wikipedia en coreano). La variante BFP8 es más conservadora (KL 0,00158) a costa de 9,121 GB. El modelo se ejecuta con `tensix-runner` y `tensix-kernels` sobre TT-NN 0.83.0.

## Capacidades

- Generación de texto en inglés (idioma declarado en la model card).
- Razonamiento y respuesta a instrucciones heredados de Qwen2.5-7B-Instruct.
- Generación de código y matemáticas (capacidades del base Qwen2.5-Instruct).
- Ejecución en NPU Tenstorrent Wormhole y Blackhole mediante `tensix-runner`.
- Desempaquetado a BF16 con `tensix-bfp-gptq` para inspección o reutilización.
- Soporte de tool calling y agentes: no disponible de forma explícita en la información proporcionada; depende del checkpoint base.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el KL se midió también en coreano.

## Casos de uso

- Inferencia de bajo consumo en NPU Tenstorrent: despliegue del modelo en TT-QuietBox 2 (Blackhole) con 57,32 tok/s en decode tg128 y 1,305 J/token en BFP4, adecuado para entornos con presupuesto energético estricto.
- Servicio de chat y asistencia en inglés: el modelo responde instrucciones conversacionales con la calidad del base Qwen2.5-7B-Instruct, ejecutándose sobre hardware NPU en lugar de GPU.
- Evaluación de cuantización BFP4 en producción: útil para medir el impacto real de `bfloat4_b` en MLP frente a BFP8 usando el KL publicado y la coincidencia greedy (31/32 vs 32/32).
- Prototipado en `tt-metal`/`ttnn`: referencia funcional para desarrolladores que integran LLMs en la pila Tensix con `tt-forge`.
- Investigación en formatos block floating point: banco de pruebas reproducible para comparar precisión y throughput entre BFP4 y BFP8 en el mismo modelo.
- Despliegue edge con restricciones de memoria: la variante BFP4 de 6,269 GB permite cargar el modelo en NPU con menos memoria que la BFP8 (9,121 GB) o el BF16 original.
- Generación de texto batch-1 de baja latencia: prefill pp512 de 4.277,98 tok/s en BFP4 con un solo chip Blackhole.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con límite de 180 W, batch 1, decode trazado sin MTP):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energía (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| `bfp8-packed/` | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |

Fidelidad respecto a BF16:

| Carpeta | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| Xylolabs BFP4 | MLP `bfloat4_b`; atención `bfloat8_b`; resto `bf16` | 6,269 | 0,0470 |
| Xylolabs BFP8 | Atención y MLP `bfloat8_b`; resto `bf16` | 9,121 | 0,00158 |

El KL se calcula sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano. La coincidencia greedy-32 frente a transformers es de 31+1/32 en BFP4 y 32/32 en BFP8, con PCC por capa ≥ 0,999817. No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole y Blackhole (TT-QuietBox 2 con chip p300c). No está pensado para GPU convencional.
- Memoria: 6,269 GB empaquetados en BFP4 y 9,121 GB en BFP8, más overhead de runtime `tt-metal`.
- GPU recomendadas: no aplica; el formato empaquetado Tensix no es directamente ejecutable en CUDA. Para uso en GPU habría que desempaquetar a BF16 con `tensix-bfp-gptq` y desplegar el checkpoint Qwen2.5-7B-Instruct original.
- Despliegue: `tensix-runner` (commit `ce67aea`) con `tensix-kernels` (`02d7470`) sobre TT-NN 0.83.0.
- Latencia y throughput: prefill 4.277,98 tok/s y decode 57,32 tok/s (BFP4) en un chip Blackhole a 75,6 W; 44,58 tok/s en BFP8 a 68,0 W.
- No cabe en GPU consumer en formato nativo; el modelo base BF16 sí cabría en GPUs de 16-24 GB tras desempaquetar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Hardware objetivo | Licencia | Formato |
|---|---|---|---|---|---|
| `hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP` | 7B | No disponible | Tenstorrent Tensix (Wormhole/Blackhole) | Apache 2.0 | safetensors Tensix BFP4/BFP8 |
| `Qwen/Qwen2.5-7B-Instruct` (base) | 7B | No disponible en la información | GPU/CPU genérica | Apache 2.0 | safetensors BF16 |
| `Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix` | 7B | No disponible | Tenstorrent Tensix | Apache 2.0 | safetensors Tensix (referencia del pipeline) |

El modelo de `hletrd` reproduce el paquete de Xylolabs con foco en la variante BFP4-MLP; frente al base Qwen2.5-7B-Instruct reduce el peso a 6,269 GB a costa de un KL medio de 0,0470, y frente a la variante BFP8 gana un 28,6 % en decode tg128 (57,32 vs 44,58 tok/s) con mayor divergencia numérica.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado; el rendimiento en otros idiomas no está garantizado pese a que el KL se midió en coreano.
- La cuantización BFP4 introduce divergencia (KL 0,0470) y errores ocasionales en generación greedy (31/32 tokens coincidentes con transformers); no es apta para tareas que exijan fidelidad numérica estricta.
- Riesgo de alucinación heredado del base Qwen2.5-7B-Instruct; no se ha evaluado específicamente tras la cuantización.
- El formato empaquetado Tensix no es portable a GPU/CPU sin desempaquetar a BF16 con `tensix-bfp-gptq`.
- Dependencia de versiones concretas de `tensix-runner`, `tensix-kernels` y TT-NN 0.83.0; cambios de versión pueden romper la compatibilidad.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; las marcas Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse (existe `NOTICE`).
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paquete de referencia Xylolabs: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio del modelo
