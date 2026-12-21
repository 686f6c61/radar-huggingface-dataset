# loom-draft/unsloth-Qwen3.5-9B-MTP-loom

## Resumen

`loom-draft/unsloth-Qwen3.5-9B-MTP-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` publicado por unsloth, que a su vez deriva de Qwen3.5-9B-MTP. No es un modelo nuevo ni un fine-tuning: es un artefacto de portabilidad que empaqueta el GGUF sin modificar para ejecutarlo sobre el stack Loom de AMD (ROCm/hrx-system), orientado a hardware Strix Halo con GPU integrada de gran ancho de memoria.

El paquete lo genera `loom-port` (commit `85a695125d`) sin intervención de un LLM en el bucle, y se publica como borrador de runtime: la versión estable de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlo, por lo que requiere compilar `loom-serve` desde ese mismo commit. Su interés actual es que ofrece una alternativa a llama.cpp ROCm en Strix Halo con métricas publicadas de decode y prefill, y una interfaz compatible con la API de OpenAI (`/v1/chat/completions`).

El modelo subyacente es un Qwen3.5 de 9B en cuantización UD-Q4_K_XL, con 40.960 tokens de contexto por petición y 4.096 tokens de salida máxima en el preset. La licencia del paquete es MIT, heredada del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-9B-MTP; el paquete es un port a Loom, no redefine la arquitectura) |
| Parametros totales | ~9B (según el nombre del checkpoint base; no se detalla en la información disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); el paquete sirve ese preset concreto |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint original) empaquetado como programas `.loom` + `model.json` |

## Arquitectura y entrenamiento

El paquete no incluye información sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineación del modelo base. Lo que sí documenta es el pipeline de portabilidad: `loom-port` toma el GGUF `Qwen3.5-9B-UD-Q4_K_XL.gguf` de unsloth y genera kernels y programas Loom contra ROCm/hrx-system, con backports de runtime propios. El sufijo MTP del nombre del checkpoint base sugiere multi-token prediction, pero la model card indica explícitamente que no hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa queda marcada como no aplicable en las mediciones.

El artefacto incluye un preset de servicio con espera activa de completions en GPU (`completion_spin_ns=4294967295`) y pool de memoria de respaldo fijo (`--pool_backing=fixed`), que son los ajustes usados en las mediciones de rendimiento publicadas.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por petición y hasta 4.096 tokens de salida (límite del preset `max_tokens`).
- Concurrencia de 1 petición simultánea.
- Tool calling: estado no determinado en la model card.
- Razonamiento / modo thinking: estado no determinado.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream sí la tiene.
- Entrada/salida de audio: no aplicable.
- Decodificación especulativa: no aplicable (sin cabezal MTP en el GGUF ni drafter publicado).
- Muestreo: estado no determinado.

## Casos de uso

- Servicio local de chat en Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone `/v1/chat/completions`, lo que permite integrarlo como backend local en herramientas que ya hablan la API de OpenAI sin adaptadores adicionales.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por petición, admite resúmenes, extracción de información y preguntas sobre documentos de decenas de miles de tokens en una máquina con GPU integrada, sin depender de la nube.
- Evaluación comparativa de runtimes en AMD: las métricas publicadas (decode y prefill frente a llama.cpp ROCm b1413) lo convierten en un caso de prueba reproducible para medir el rendimiento de Loom en runners DevLab Dispatch con límite de 85 W.
- Prototipado de pipelines de inferencia en ROCm: al ser un borrador de runtime con instrucciones de compilación de `loom-serve` desde un commit concreto, sirve para validar integraciones antes de que hrx-loom 0.3.0 incorpore esa revisión.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribución y empaquetado en productos internos, siempre que se respeten las condiciones del checkpoint base.
- Inferencia de un solo flujo con contexto largo: el rendimiento de decode se mantiene en 30,6 tok/s a 32k de contexto, adecuado para asistentes interactivos con historial extenso en un único usuario.

## Benchmarks y rendimiento

Mediciones en AMD DevLab Dispatch Strix Halo (runner X2-LA03-S03-D07), límite de 85 W, Loom con espera activa frente a llama.cpp ROCm `llamacpp-rocm/b1413`, mismo GGUF y mismos prompts. Medianas de 3 sesiones.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 37,1 | +0 % |
| Decode tok/s, contexto 2k | 36,5 | -1 % |
| Decode tok/s, contexto 32k | 30,6 | +0 % |
| Prefill tok/s, documento 1k | 1368,6 | +35 % |
| Prefill tok/s, documento 2k | 1381,8 | +31 % |
| Prefill tok/s, documento 8k | 1311,7 | +22 % |
| Prefill tok/s, documento 16k | 1174,5 | +14 % |
| Prefill tok/s, documento 32k | 937,1 | -1 % |
| 4 flujos, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "sin evidencia" en la model card.

## Requisitos de hardware

- Hardware de referencia: AMD Strix Halo (GPU integrada con memoria unificada), probado en runners DevLab Dispatch a 85 W.
- VRAM estimada: no disponible de forma explícita; el checkpoint es un 9B en cuantización Q4_K_XL, por lo que el peso ronda los 5-6 GB y el pool de memoria se reserva fijo con `--pool_backing=fixed`.
- GPU recomendadas: AMD Strix Halo es el objetivo declarado; no hay datos para A100, H100 ni RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, en el sentido de que está pensado para GPU integrada Strix Halo; no se documenta compatibilidad con GPUs de consumo NVIDIA.
- Opciones de despliegue: `loom-serve` compilado desde el commit de loom-port `85a695125d`, o Lemonade (`lemonade pull loom-draft/unsloth-Qwen3.5-9B-MTP-loom`), con la salvedad de que las versiones publicadas todavía no sirven este borrador.
- Latencia y throughput: decode 30,6-37,1 tok/s según contexto; prefill 937-1382 tok/s según tamaño del documento.
- Concurrencia máxima del preset: 1 petición simultánea.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/unsloth-Qwen3.5-9B-MTP-loom | ~9B (Q4_K_XL) | 40.960 tokens | Decode 37,1 tok/s; prefill 1368,6 tok/s (Strix Halo) | MIT | Hugging Face (borrador de runtime) |
| unsloth/Qwen3.5-9B-MTP-GGUF | ~9B (GGUF) | no disponible | No disponible | no disponible | Hugging Face |
| llama.cpp ROCm b1413 sobre el mismo GGUF | ~9B (GGUF) | 65.536 (`-c 65536`) | Decode ~37 tok/s; prefill hasta 35 % inferior en documentos de 1k | no disponible | Repositorio llama.cpp |

La comparación directa con llama.cpp se limita a rendimiento en el mismo hardware y mismo GGUF; no hay datos de calidad ni de otros modelos de 9B en la información proporcionada.

## Limitaciones y advertencias

- Borrador de runtime: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Sin evidencia de corrección: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "sin evidencia", por lo que no hay garantía publicada de equivalencia numérica con la implementación de referencia.
- Concurrencia limitada a 1 petición simultánea en el preset, lo que descarta escenarios de servidor multiusuario.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tenga.
- Tool calling y modo de razonamiento sin determinar; no deben asumirse en producción.
- Sin decodificación especulativa: no hay cabezal MTP en el GGUF ni drafter publicado para este modelo.
- Idiomas soportados no disponibles en la información del paquete.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; son los inherentes al modelo base Qwen3.5-9B, que no se detallan aquí.
- Licencia MIT del paquete, pero las condiciones del checkpoint base de Qwen y de la cuantización de unsloth no se detallan en la información proporcionada.
- El tamaño del repositorio figura como 0.0 GB, lo que sugiere que los pesos no están incluidos y se descargan mediante `loom-fetch`.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Qwen3.5-9B-MTP-loom
- Checkpoint base: https://huggingface.co/unsloth/Qwen3.5-9B-MTP-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50677146865
