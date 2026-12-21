# loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom

## Resumen

Este repositorio no contiene un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3-Next-80B-A3B-Instruct-UD-Q4_K_XL.gguf` publicado por unsloth. El paquete lo produce la herramienta `loom-port` (commit `85a695125d`) y está orientado a la ejecución del modelo sobre GPU AMD Strix Halo mediante el runtime `hrx-loom`/`loom-serve`, con una API compatible con OpenAI en `/v1/chat/completions`.

El modelo subyacente es Qwen3-Next-80B-A3B-Instruct, un modelo MoE de Qwen con 80.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí la nomenclatura A3B), cuantizado en Q4_K_XL para caber en memoria unificada de APUs Strix Halo. La relevancia de este paquete es que permite servir un modelo de 80B en hardware de consumo de gama alta con GPU integrada AMD, aunque con un runtime en estado de borrador y sin evidencia de validación de correctitud publicada.

El repositorio tiene 51 descargas y 0 likes, tamaño de repo reportado de 0,0 GB (los pesos no se alojan aquí, se referencian desde el repo base de unsloth) y licencia MIT heredada del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (transformer disperso) del modelo base Qwen3-Next; el paquete Loom es un artefacto de despliegue, no una arquitectura nueva |
| Parámetros totales | 80B (según nomenclatura del modelo base) |
| Parámetros activos | ~3B (A3B, según nomenclatura del modelo base) |
| Longitud de contexto | 40.960 tokens por petición (preset Loom); el modelo base soporta más, no disponible en esta ficha |
| Tipos de cuantización | Q4_K_XL (UD-Q4_K_XL, GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (referenciado desde `unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF`); paquete Loom con programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no documenta entrenamiento propio: es una conversión de formato del GGUF `Qwen3-Next-80B-A3B-Instruct-UD-Q4_K_XL.gguf` de unsloth a programas Loom mediante `loom-port` (generador automático, sin LLM en el bucle). El modelo subyacente Qwen3-Next-80B-A3B-Instruct es un MoE de Qwen con 80B totales y ~3B activos, en modo instruct. No se proporcionan en la información disponible detalles sobre número de tokens de entrenamiento, composición del dataset, RLHF/DPO ni innovaciones técnicas del modelo base más allá de lo que implica la nomenclatura MoE.

El runtime Loom introduce dos parámetros de ejecución relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones GPU, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria en lugar de crecimiento elástico). El preset limita a 1 petición concurrente y 4.096 tokens de salida máxima.

## Capacidades

- Generación de texto en modo chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición según el preset Loom.
- Concurrencia: 1 petición simultánea.
- Salida máxima: 4.096 tokens (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta del paquete.
- Razonamiento / thinking mode: no aplicable según la tarjeta.
- Decodificación especulativa: no aplicable (sin cabeza MTP en el GGUF y sin drafter publicado para este modelo exacto).
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Servicio local de chat sobre APU AMD Strix Halo: desplegar un modelo de 80B en memoria unificada de una APU de gama alta usando `loom-serve` con el preset incluido, útil para entornos sin GPU discreta de gran VRAM.
- Integración con Lemonade: `lemonade pull loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom` permite incorporar el modelo a un servidor local compatible con OpenAI sin gestionar manualmente el runtime.
- Evaluación de rendimiento de runtimes alternativos: el paquete incluye benchmarks comparativos frente a llama.cpp ROCm (`b1413`) sobre el mismo GGUF y el mismo runner, útil para decidir entre motores de inferencia en Strix Halo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, adecuado para resumir o analizar documentos de decenas de miles de tokens en local (prefill medido de 728–862 tok/s según longitud).
- Prototipado de aplicaciones con API OpenAI: al exponer `/v1/chat/completions`, se pueden reutilizar clientes y SDK existentes apuntando a `http://127.0.0.1:8080`.
- Investigación sobre cuantización Q4_K_XL en MoE de 80B: permite medir latencia y throughput reales de un MoE grande cuantizado a 4 bits en hardware de consumo.

## Benchmarks y rendimiento

Datos de rendimiento del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413` en AMD DevLab Dispatch Strix Halo (límite de 85 W), mismo GGUF y mismos prompts:

| Métrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 45,2 | -19 % | no calculado |
| Decode tok/s, contexto 2k | 43,9 | -21 % | no calculado |
| Decode tok/s, contexto 32k | 34,7 | -25 % | no calculado |
| Prefill tok/s, documento 1k | 796,8 | -18 % | no calculado |
| Prefill tok/s, documento 2k | 861,9 | -16 % | no calculado |
| Prefill tok/s, documento 8k | 832,0 | -20 % | no calculado |
| Prefill tok/s, documento 16k | 827,1 | -15 % | no calculado |
| Prefill tok/s, documento 32k | 728,3 | -15 % | no calculado |
| 4 streams, decode agregado | no medido | no medido | no medido |
| Decodificación especulativa, tokens aceptados | n/a | n/a | n/a |

Metodología: mediana de 3 sesiones (cada sesión, mediana de sus muestras; 4 muestras para decode_2k, 1 muestra para el resto). Loom servido con espera activa; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1` y valores por defecto del build. Sin barrido de ajuste en ninguno de los dos motores. Medido el 2026-12-20 en runner X2-LA03-S01-D05, Linux, hrx-loom `loom-serve` de loom-port `85a695125d` (hrx-system `cffb8e5`). Un margen dentro de ±3 % se considera empate. No hay benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el GGUF Q4_K_XL de un MoE de 80B requiere del orden de decenas de GB de memoria; la información proporcionada no da una cifra exacta, pero el paquete está diseñado para memoria unificada de AMD Strix Halo.
- GPU objetivo: AMD Strix Halo (APU con GPU integrada y memoria unificada), medido en runners AMD DevLab Dispatch a 85 W.
- GPU consumer NVIDIA: no soportada por este paquete (runtime `hrx-loom` orientado a `amdgpu://`).
- Despliegue: `loom-serve` (hrx-loom 0.3.0 o build desde el commit de loom-port indicado) y Lemonade. llama.cpp ROCm se usa como referencia comparativa, no como runtime del paquete.
- Latencia/throughput: decode 34,7–45,2 tok/s según contexto; prefill 728–862 tok/s según longitud del documento (ver tabla anterior).
- Nota crítica: los programas se generaron con un runtime en borrador; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavía. Hasta que una release incluya esa revisión, hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.

## Comparativa con modelos similares

| Aspecto | Este paquete (Qwen3-Next-80B-A3B-Instruct en Loom) | Qwen3-Next-80B-A3B-Instruct GGUF (unsloth) en llama.cpp ROCm | Qwen3-Next-80B-A3B-Instruct GGUF en llama.cpp Vulkan |
|---|---|---|---|
| Parámetros | 80B totales / ~3B activos | 80B / ~3B | 80B / ~3B |
| Contexto | 40.960 tokens (preset) | configurable (`-c 65536` en el benchmark) | configurable |
| Rendimiento (decode corto) | 45,2 tok/s | ~19 % más rápido (referencia del margen) | no disponible |
| Licencia | MIT | MIT (modelo base) | MIT (modelo base) |
| Disponibilidad | Paquete Loom en HF, runtime en borrador | GGUF público en HF | GGUF público en HF |

No se dispone de comparativas con otros modelos de la misma categoría (por ejemplo, otros MoE de ~80B) en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit indicado de loom-port.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay validación publicada de que las salidas coincidan con la referencia de llama.cpp.
- Rendimiento inferior a llama.cpp: entre un 15 % y un 25 % menos de throughput que el mejor llama.cpp (ROCm o Vulkan) en todas las métricas medidas.
- Concurrencia limitada a 1 petición y salida máxima de 4.096 tokens en el preset.
- Tool calling y muestreo en estado "no determinado".
- Sin decodificación especulativa (no hay cabeza MTP en el GGUF ni drafter publicado para este modelo).
- Sin soporte de visión ni audio.
- Idiomas soportados no documentados en esta ficha.
- Licencia MIT heredada del modelo base; verificar términos del modelo Qwen3-Next original antes de uso comercial.
- El repositorio no aloja los pesos (tamaño 0,0 GB); depende del repo base de unsloth.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base Qwen3-Next.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3-Next-80B-A3B-Instruct-loom
- Modelo base GGUF (unsloth): https://huggingface.co/unsloth/Qwen3-Next-80B-A3B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50670648124
