# hletrd/Qwen2.5-7B-Instruct-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-BFP4-MLP es una version cuantizada del modelo Qwen/Qwen2.5-7B-Instruct, publicada por el usuario hletrd en Hugging Face (repo `hletrd/Qwen2.5-7B-Instruct-BFP4-MLP`) y empaquetada para los aceleradores NPU Tensix de Tenstorrent (Wormhole y Blackhole) mediante bloques de tiles Tensix. La cuantizacion emplea formato block-floating-point (BFP): el MLP usa `bfloat4_b`, la atencion usa `bfloat8_b` y el resto de pesos permanece en `bf16`, lo que reduce el repo a 13,2 GB.

Es relevante porque permite ejecutar un modelo de 7B de la familia Qwen2.5 sobre hardware alternativo a GPU (NPUs de Tenstorrent) con una precision de 4 bits en las capas de MLP y una perdida medida de KL media de 0,0470 frente a BF16 en 16.104 posiciones de texto en ingles y coreano. El modelo base es un transformer decoder-only instruct de Qwen, con licencia Apache 2.0.

La model card vinculada (que referencia el repo oficial `Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix`) indica que el uso previsto es el despliegue en TT-QuietBox 2 (Blackhole) con el runner `tensix-runner`, con datos de throughput y consumo energetico reportados por chip y configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen2.5-7B-Instruct), pesos empaquetados en tiles Tensix con cuantizacion block-floating-point (BFP) |
| Parametros totales | 7B (heredados del modelo base Qwen2.5-7B-Instruct) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | BFP4 (`bfp4-packed/`: MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16`); BFP8 (`bfp8-packed/`: atencion y MLP `bfloat8_b`, resto `bf16`) |
| Idiomas soportados | en (segun etiquetas del repo; evaluacion KL en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tiles Tensix empaquetados), con utilidad de desempaquetado a BF16 via `tensix-bfp-gptq` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion posterior al entrenamiento del Qwen2.5-7B-Instruct, un transformer decoder-only de 7.000 millones de parametros. La cuantizacion no sigue el esquema clasico entero de 4 u 8 bits, sino bloques de punto flotante (`bfloat4_b`, `bfloat8_b`) empaquetados en tiles Tensix, con una precision por carpeta: en `bfp4-packed/`, las capas de MLP se cuantizan a 4 bits, la atencion a 8 bits y el resto se mantiene en `bf16`; en `bfp8-packed/`, atencion y MLP van a 8 bits y el resto en `bf16`.

Segun la model card, la evaluacion usa la divergencia KL frente a BF16 sobre 16.104 posiciones en ingles (WikiText-2 test) y coreano (Wikipedia coreana): 0,0470 para BFP4 y 0,00158 para BFP8. La coincidencia greedy-32 respecto a transformers es `31+1/32` en BFP4 (1, 2 y 4 chips) y `32/32` en BFP8, con PCC minimo por capa >= 0,999813. No se describen datos de entrenamiento adicionales ni procesos de RLHF/DPO propios; los hereda del modelo base Qwen2.5-7B-Instruct.

## Capacidades

- Generacion de texto y conversacion instructiva, heredadas del modelo base Qwen2.5-7B-Instruct.
- Razonamiento, codigo y matematicas: capacidades esperables del modelo base (no se aportan benchmarks propios en la informacion disponible).
- Soporte de tool calling y function calling: heredado del modelo base (no listado de forma explicita en la informacion proporcionada).
- Soporte de agentes y razonamiento multi-paso: no listado explicitamente; depende del modelo base.
- Capacidades multilingues: las etiquetas del repo indican `en`, pero la evaluacion KL incluye texto en coreano; no se especifican mas idiomas.
- Capacidad especial: despliegue optimizado en NPU Tensix de Tenstorrent (Wormhole, Blackhole) mediante tiles empaquetados y el runner `tensix-runner`; empaquetado/desempaquetado con `tensix-bfp-gptq`.

## Casos de uso

- Inferencia en NPUs de Tenstorrent sin GPU: el modelo se ejecuta en Wormhole o Blackhole mediante `tensix-runner`, permitiendo servir un 7B instruct con un consumo de 75,6 W en 1 chip y un factor de energia de 1,305 J/token (configuracion BFP4, Blackhole p300c).
- Servicio de chat instruccional con bajo consumo energetico: con 57,32 tok/s en decodificacion (tg128, 1 chip) y 4.277,98 tok/s en prefill (pp512), resulta adecuado para asistentes de chat en entornos con restricciones termicas o de potencia.
- Escalado horizontal en TT-QuietBox 2: al emplear 4 chips BFP4 se alcanza 9.213,78 tok/s en pp512 y 99,10 tok/s en tg128, utilizable para cargas batch de generacion.
- Evaluacion comparativa de cuantizacion BFP frente a BF16: las carpetas `bfp4-packed/` y `bfp8-packed/` junto con el KL medio permiten medir el impacto de precision en un mismo modelo y hardware.
- Investigacion sobre block-floating-point en aceleradores dedicados: el repositorio expone el formato y las utilidades (`tensix-bfp-gptq`) para estudiar tolerancia a 4 bits en capas MLP.
- Prototipado offline con presupuesto de memoria reducido: la variante BFP4 empaquetada ocupa 6,269 GB y la BFP8 ocupa 9,121 GB, frente a los pesos completos del modelo base, lo que facilita almacenar y desplegar en nodos con poca memoria.
- Integracion en pipelines de generacion con `transformers` tras desempaquetar a BF16: el comando `python -m tensix_bfp.packed unpack ...` convierte la carpeta empaquetada en pesos BF16 utilizables fuera del runner Tensix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Se reportan metricas de fidelidad de la cuantizacion y de rendimiento en hardware Tenstorrent:

| Metrica | BFP4 (`bfp4-packed/`) | BFP8 (`bfp8-packed/`) |
|---|---:|---:|
| Tamano empaquetado (GB) | 6,269 | 9,121 |
| KL medio a BF16 (16.104 posiciones) | 0,0470 | 0,00158 |
| Greedy-32 coincidencia con transformers | 31+1/32 (1, 2 y 4 chips) | 32/32 (1, 2 y 4 chips) |
| PCC minimo por capa | >= 0,999813 | >= 0,999813 |

Rendimiento en Blackhole p300c (180 W TDP, batch 1, decode trazado sin MTP, tt-nn 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Sostenido tg (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| bfp4-packed | 1 | 4.277,98 | 57,32 | 54,28 | 57,98 | 75,6 | 1,305 |
| bfp4-packed | 2 | 6.781,93 | 77,46 | 71,05 | 79,50 | 122,5 | 1,540 |
| bfp4-packed | 4 | 9.213,78 | 99,10 | 88,21 | 102,11 | 214,9 | 2,104 |
| bfp8-packed | 1 | 3.901,02 | 44,58 | 41,66 | 44,11 | 68,0 | 1,542 |
| bfp8-packed | 2 | 6.129,51 | 62,56 | 58,91 | 65,72 | 132,7 | 2,019 |
| bfp8-packed | 4 | 7.534,28 | 86,60 | 76,21 | 87,88 | 225,2 | 2,562 |

## Requisitos de hardware

- VRAM/VRAM equivalente: no disponible como VRAM de GPU; el modelo esta empaquetado para NPUs Tensix de Tenstorrent (Wormhole y Blackhole) con tiles propios. El repo ocupa 13,2 GB y las carpetas empaquetadas pesan 6,269 GB (BFP4) y 9,121 GB (BFP8).
- GPU recomendadas: no aplica; el formato esta pensado para chips Tensix. No se indica soporte en GPU (A100, H100, RTX 4090) en la informacion disponible.
- Cabe en GPU consumer: no disponible; no es el objetivo del paquete. Tras desempaquetar a BF16, el modelo base Qwen2.5-7B-Instruct puede ejecutarse en GPU, pero la cuantizacion BFP no esta orientada a CUDA.
- Opciones de despliegue: `tensix-runner` (con `tensix-kernels`) para ejecucion en Tensix; `tensix-bfp-gptq` para desempaquetar/empaquetar; el repo declara libreria `transformers`.
- Latencia y throughput: Blackhole p300c (180 W TDP), batch 1: 57,32 tok/s en decode tg128 con 1 chip en BFP4 y 99,10 tok/s con 4 chips; prefill pp512 de 4.277,98 tok/s (1 chip) a 9.213,78 tok/s (4 chips). Energia por token entre 1,305 J/tok (BFP4, 1 chip) y 2,562 J/tok (BFP8, 4 chips).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (base) | 7B | no disponible en la informacion aportada | BF16, transformers | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-BFP4-MLP (este repo) | 7B | no disponible | Tiles Tensix BFP4/BFP8, safetensors | Apache 2.0 | Hugging Face, 22 descargas |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix (Xylolabs) | 7B | no disponible | Tiles Tensix BFP4/BFP8, safetensors | Apache 2.0 | Hugging Face (repo referenciado en la model card) |

Los tres comparten pesos base y licencia; la diferencia esta en el empaquetado para Tensix. No se han publicado comparativas de calidad con otros modelos de 7B en la informacion disponible; solo las metricas de KL y coincidencia greedy frente a BF16.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,0470 frente a BF16, notablemente superior a la de BFP8 (0,00158): puede degradar respuestas en tareas sensibles (razonamiento, exactitud numerica, codigo).
- La coincidencia greedy-32 en BFP4 es `31+1/32`, lo que implica al menos una discrepancia respecto a transformers; no se especifica el impacto cualitativo.
- Los benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K) no se han publicado en la informacion disponible; no deben asumirse.
- El uso esta orientado a hardware Tenstorrent Tensix; no se garantiza ejecucion en GPU/CPU sin desempaquetar a BF16 y perder la ventaja de cuantizacion.
- Las etiquetas de idioma indican solo `en`, aunque la evaluacion KL incluye coreano; la cobertura multilingue real no esta documentada.
- La model card llama a descargar el repo `Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix`, no `hletrd/Qwen2.5-7B-Instruct-BFP4-MLP`; verificar el origen y la trazabilidad de los pesos antes de usarlos en produccion.
- El proyecto comunitario no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas.
- Licencia Apache 2.0 permite uso comercial, pero las modificaciones deben documentarse en `NOTICE` segun la model card.
- Las cifras de rendimiento corresponden a compilaciones concretas de `tensix-runner` (2026-12-15 a 2026-12-18) y `tensix-kernels` (2026-12-14 a 2026-12-17) sobre tt-nn 0.83.0; pueden variar con otras versiones.
- No se detalla el contexto maximo, los sesgos conocidos ni la probabilidad de alucinacion en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen2.5-7B-Instruct-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repo referenciado en la model card: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen2.5-7b-instruct-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels: https://github.com/XylolabsInc/tensix-kernels
- Utilidad BFP/empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks (referencia en model card): BENCHMARKS.md dentro del repo Xylolabs
