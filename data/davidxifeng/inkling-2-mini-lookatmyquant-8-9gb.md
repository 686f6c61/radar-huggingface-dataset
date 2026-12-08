# davidxifeng/Inkling-2-Mini-LookAtMyQuant-8.9GB

## Resumen

Inkling-2-Mini-LookAtMyQuant-8.9GB es un paquete unificado de pesos en formato `safetensors` publicado por el usuario davidxifeng, que empaqueta en un único fichero `model.safetensors` los pesos objetivo comprimidos de Inkling-2-Mini (8,9 GB en formato LAMQ) junto con un drafter especulativo DFlash2 pre-cuantizado en 4 bits (MLX affine, `group_size=64`). No es un modelo entrenado desde cero, sino una redistribución optimizada para el runtime kikyo (`qwen-image-zig`) sobre Apple Silicon (Metal).

El modelo base original es incoai/Inkling-2-Mini-DFlash2, y esta variante parte de shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB. El objetivo es acelerar la carga y la inferencia en hardware Apple: consolida 1.660 tensores (1.485 del target LAMQ y 175 del drafter DFlash2) en un solo fichero, con carga mediante `pread` multihilo y política híbrida `F_NOCACHE` para evitar el coste de `mmap`.

La relevancia es de nicho: sirve para desplegar decodificación especulativa en Macs con Metal, con mejoras medidas de carga (3,13x más rápida en frío) y throughput de decodificación de aproximadamente 39,3 tok/s en un Apple M3 de 24 GB. El recuento real de parámetros en safetensors es de 17.953.140.298.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (Inkling-2-Mini) con drafter especulativo DFlash2; empaquetado LAMQ comprimido |
| Parámetros totales | 17.953.140.298 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | LAMQ (pesos objetivo comprimidos, 8,9 GB); DFlash2 en 4-bit MLX affine (`group_size=64`) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (formato `inkling2-packed-v2-safetensors`), 1 fichero de 9.274.375.708 B |

## Arquitectura y entrenamiento

El paquete no documenta el entrenamiento del modelo subyacente; la model card se centra en el formato de empaquetado y en el runtime. El target es Inkling-2-Mini con pesos comprimidos LAMQ (trellis/LUT metadata, tensores en `U8`/`F32`/`I32`/`F16`/`U16`/`I16`/`I8`). El drafter DFlash2 se cuantiza offline desde BF16 a `u4` con `group_size=64` en formato MLX affine, y se embebe bajo el prefijo `dflash2.*`.

La innovación técnica está en el empaquetado y la carga: un único `model.safetensors` con 1.660 tensores, un `manifest.json` (22.548 B) con metadatos por capa y `dflash2_config`, y un cargador en kikyo que lee cabeceras con `pread`, planifica slabs Metal `.shared` de hasta 512 MiB alineados a 256 bytes y carga con hasta 8 hilos usando `F_NOCACHE` híbrido (tensores de 1 MiB o más evitan la caché de páginas del SO). No se documentan datos de entrenamiento, número de tokens ni fases de RLHF/DPO.

## Capacidades

- Generación de texto autoregresiva con decodificación especulativa mediante DFlash2 (hasta `T_draft=8`).
- Razonamiento aritmético básico y paso a paso (el ejemplo de la model card es «What is 17 times 23? Show the steps.»).
- Servido como API compatible con OpenAI (`/v1/models/load`, `POST`) y WebUI integrada en kikyo.
- Selección en caliente del drafter: `auto`, `dflash2`, `dspark`, `off` o ruta explícita.
- Ejecución en Apple Silicon con Metal (slabs GPU, carga multihilo).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información.
- Visión, audio o modo thinking: no disponible en la información.

## Casos de uso

- Inferencia local en Mac con decodificación especulativa: usar kikyo con DFlash2 activado para obtener unos 39,3 tok/s de decodificación en un M3 de 24 GB, adecuado para asistentes interactivos en local.
- Servidor compatible con OpenAI en estación de trabajo Apple: `kikyo serve -m inkling2-mini --port 8080` expone endpoints y WebUI para integrar en herramientas existentes sin GPU dedicada.
- Evaluación de drafters especulativos: alternar `--drafter dflash2|dspark|off` permite medir el impacto del drafter en la tasa de aceptación y en el throughput.
- Prototipado de pipelines de generación de texto en entornos con memoria unificada limitada: el paquete de 9,3 GB cabe en Macs de 16-24 GB con cuantización LAMQ.
- Benchmarking de carga de pesos: comparar tiempos de carga en frío (3,41 s frente a 10,69 s con el layout `.npz` anterior) para optimizar arranques de servicio.
- Pruebas de reproducibilidad en decodificación greedy: la model card reporta 64/64 de acuerdo con el gold en modo greedy, útil como smoke test de integración.

## Benchmarks y rendimiento

Datos medidos por el autor en Apple M3 (24 GB, ReleaseFast, 64/64 = 100,0 % de acuerdo greedy):

| Métrica | Antes (v1 .npz) | Después (v2 safetensors) | Mejora |
|---|---|---|---|
| Carga en frío del target | 10,69 s | 3,41 s | 3,13x |
| Carga target + DFlash2 u4 | 5,41 s (4,41 + 1,00) | 3,61 s (3,40 + 0,21) | drafter 4,8x–5,0x más rápido |
| Decodificación (`inkling2-smoke`, 64 tokens, B=8, T_draft=8) | no disponible | 39,3 tok/s decode (30,7 tok/s wall) | 4,85 tok/round, draft 9,1–9,2 ms/round |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el repo pesa 9,3 GB; se necesita al menos esa cantidad libre para los pesos, más overhead de slabs Metal (hasta 512 MiB por slab) y contexto.
- Hardware probado: Apple M3 con 24 GB de memoria unificada.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por el runtime documentado, que está orientado a Metal/Apple Silicon.
- Cabe en Mac consumer con memoria unificada de 16-24 GB, sujeto al overhead del runtime.
- Despliegue: kikyo (`qwen-image-zig`), con CLI (`kikyo run`) y servidor HTTP compatible con OpenAI (`kikyo serve`).
- Throughput medido: 39,3 tok/s decode, 30,7 tok/s wall, draft de 9,1–9,2 ms por ronda en M3 24 GB.
- vLLM, llama.cpp, Ollama o TGI: no disponible para este formato empaquetado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| davidxifeng/Inkling-2-Mini-LookAtMyQuant-8.9GB (este) | 17,95 B | no disponible | safetensors unificado + DFlash2 u4 | no disponible | Hugging Face, 42 descargas |
| shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB | no disponible | no disponible | `.npz` v1 + `steering.safetensors` | no disponible | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | no disponible | no disponible | BF16 (drafter) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparables entre las tres variantes más allá de los tiempos de carga reportados por el autor.

## Limitaciones y advertencias

- Es un artefacto de empaquetado/cuantización, no un modelo nuevo: su calidad depende del modelo base incoai/Inkling-2-Mini-DFlash2, cuyas capacidades no se detallan.
- Licencia no especificada: no se puede confirmar el uso comercial; hay que verificar la licencia del modelo base antes de producción.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada.
- Optimizado exclusivamente para Apple Silicon y el runtime kikyo; no hay soporte documentado para CUDA, vLLM o llama.cpp.
- Los benchmarks de rendimiento provienen de una única máquina (M3, 24 GB) y de un smoke test de 64 tokens; no son representativos de cargas de producción.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- El drafter DFlash2 en 4 bits puede reducir la tasa de aceptación frente a BF16 en dominios distintos al del smoke test.
- Repo con muy poca adopción (42 descargas, 1 like) y creado recientemente: menor garantía de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davidxifeng/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Modelo base (target LAMQ): https://huggingface.co/shinmegamiboson/Inkling-2-Mini-LookAtMyQuant-8.9GB
- Modelo base (drafter DFlash2): https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Runtime kikyo (`qwen-image-zig`): https://github.com/davidxifeng/qwen-image-zig
