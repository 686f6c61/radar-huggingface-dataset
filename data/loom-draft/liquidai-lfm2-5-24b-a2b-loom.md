# loom-draft/LiquidAI-LFM2.5-24B-A2B-loom

## Resumen

LFM2.5-24B-A2B-loom es un paquete de despliegue para AMD Loom (extensión `.loom` y ficha `model.json`) generado a partir del checkpoint GGUF sin modificar `LiquidAI/LFM2.5-24B-A2B-GGUF` (`LFM2.5-24B-A2B-Q4_K_M.gguf`). No es un modelo nuevo ni un fine-tuning: es un port generado con la herramienta `loom-port` (commit `85a695125d`) contra ROCm/hrx-system `cffb8e5e85`, orientado a GPUs AMD Strix Halo (APU con memoria unificada).

Su relevancia es de infraestructura: permite servir el modelo LFM2.5-24B-A2B (arquitectura MoE con 24B parámetros totales y 2B activos, según la nomenclatura del checkpoint base) sobre el runtime Loom en lugar de llama.cpp, con una API compatible con OpenAI (`/v1/chat/completions`). El paquete se publica como borrador de runtime: la versión publicada de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, y es necesario compilar `loom-serve` desde el mismo commit de loom-port.

El autor es `loom-draft`, la licencia declarada es MIT y el repositorio tiene un tamaño de 0,0 GB, lo que indica que el paquete no incluye los pesos y estos se descargan por separado con `loom-fetch`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (según la nomenclatura del checkpoint base LFM2.5-24B-A2B); detalles internos no disponibles |
| Parametros totales | 24B (según nombre del checkpoint base) |
| Parametros activos | 2B (según nombre del checkpoint base) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset servido) |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Programas `.loom` + `model.json`; pesos GGUF descargados aparte vía `loom-fetch` |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base LiquidAI LFM2.5-24B-A2B, un modelo de mezcla de expertos (MoE) con 24B parámetros totales y 2B activos por token, según la denominación del checkpoint. Este repositorio no aporta información sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO), por lo que esos datos se consideran no disponibles.

La innovación técnica de este paquete es el propio port: `loom-port` genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos y sin intervención de un LLM en el bucle. El paquete se sirve con `loom-serve` sobre `amdgpu://` con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria). El preset limita la concurrencia a 1 petición y la salida máxima a 4.096 tokens. No hay decodificación especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generación de texto y conversación multi-turno a través de una API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por petición, con prefill medido hasta documentos de 32k tokens.
- Concurrencia de 1 petición simultánea en el preset publicado.
- Salida máxima de 4.096 tokens configurada en el preset.
- Tool calling: no determinado en la ficha del paquete.
- Razonamiento / modo thinking: no determinado.
- Esfuerzo de razonamiento: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio local de chat en equipos AMD Strix Halo: el paquete se instala con `lemonade pull` o con `loom-fetch` y se sirve con `loom-serve`, ofreciendo un endpoint `/v1/chat/completions` local sin depender de la nube. Es adecuado porque el preset está ajustado a memoria unificada de APU y a una sola petición concurrente.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 1.795,5 tok/s en documentos de 32k, el modelo puede resumir o extraer información de documentos extensos en una sola pasada.
- Evaluación de rendimiento de runtimes alternativos: el paquete incluye benchmarks reproducibles frente a llama.cpp ROCm `b1412` sobre el mismo GGUF y el mismo runner, útil para equipos que comparan motores de inferencia en AMD.
- Integración en pipelines de desarrollo con API OpenAI-compatible: cualquier cliente que hable el protocolo de chat completions puede apuntar a `http://127.0.0.1:8080` sin cambios de código, siempre que se asuma una sola petición concurrente.
- Prototipado de asistentes de código o razonamiento con un MoE de 2B activos: el coste por token generado es bajo (107,6 tok/s en prompt corto en Strix Halo a 85 W), lo que permite iterar rápido en local.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribución e integración en productos internos, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo a 85 W frente a llama.cpp ROCm `b1412` con el mismo GGUF y los mismos prompts (mediana de 3 sesiones):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 107,6 | +7 % |
| Decode tok/s, contexto 2k | 103,9 | +12 % |
| Decode tok/s, contexto 32k | 69,3 | -4 % |
| Prefill tok/s, documento 1k | 1.975,0 | -13 % |
| Prefill tok/s, documento 2k | 2.321,0 | +4 % |
| Prefill tok/s, documento 8k | 2.591,3 | +5 % |
| Prefill tok/s, documento 16k | 2.210,3 | +0 % |
| Prefill tok/s, documento 32k | 1.795,5 | -10 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección del port (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la ficha del paquete.

## Requisitos de hardware

- VRAM/memoria: no disponible de forma explícita; el checkpoint es un MoE de 24B en Q4_K_M y el objetivo declarado es Strix Halo, APU con memoria unificada, por lo que se ejecuta sobre memoria compartida en lugar de VRAM dedicada.
- GPU recomendadas: AMD Strix Halo (medido en runners DevLab Dispatch X2-LA03-S03-D02). No hay datos para NVIDIA ni para otras GPU AMD.
- GPU de consumo: no hay confirmación de funcionamiento en RTX 4090 u otras GPU de consumo; el runtime es específico de AMD (`amdgpu://`).
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de loom-port) y Lemonade para la descarga del paquete (no para servirlo en la versión publicada).
- Latencia y throughput: decode de 107,6 tok/s en prompt corto, 103,9 tok/s a 2k y 69,3 tok/s a 32k; prefill entre 1.795,5 y 2.591,3 tok/s según longitud del documento, en Strix Halo a 85 W.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-24B-A2B-loom (este paquete) | 24B totales / 2B activos | 40.960 tokens (preset) | 107,6 tok/s decode (Strix Halo, 85 W) | MIT | Paquete `.loom` en HF; requiere `loom-serve` compilado |
| LiquidAI/LFM2.5-24B-A2B-GGUF (base) | 24B totales / 2B activos | no disponible | Referencia del benchmark; llama.cpp ROCm `b1412` como comparador | no disponible en esta ficha | GGUF público en HF |
| llama.cpp ROCm `b1412` sirviendo el mismo GGUF | 24B totales / 2B activos | 65.536 (`-c 65536`) | Base de comparación: Loom gana hasta +12 % en decode 2k y pierde hasta -13 % en prefill 1k | no aplica (runtime) | Disponible |

No hay datos suficientes para comparar con otros modelos de la misma categoría (MoE de ~24B) porque la información proporcionada solo cubre el paquete Loom y su comparación con llama.cpp.

## Limitaciones y advertencias

- Runtime en borrador: hrx-loom 0.3.0 publicado y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no está verificado que la salida coincida token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultánea en el preset publicado, lo que descarta cargas de trabajo con múltiples usuarios concurrentes.
- Salida máxima de 4.096 tokens en el preset; contextos de 32k muestran una caída de decode del 36 % respecto a prompt corto (69,3 frente a 107,6 tok/s).
- Sin decodificación especulativa disponible: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Tool calling, razonamiento y muestreo figuran como "no determinado"; no deben asumirse en producción sin verificación previa.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- Licencia MIT del paquete, pero la licencia y condiciones del modelo base LiquidAI LFM2.5-24B-A2B no se detallan en la información disponible y deben consultarse antes de uso comercial.
- Riesgo de alucinación y sesgos: no hay información publicada en esta ficha.
- El repositorio no contiene los pesos (tamaño 0,0 GB); la descarga se realiza por separado con `loom-fetch`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/LiquidAI-LFM2.5-24B-A2B-loom
- Modelo base GGUF: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50575313465
