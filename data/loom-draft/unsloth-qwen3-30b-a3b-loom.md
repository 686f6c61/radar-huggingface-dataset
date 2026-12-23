# loom-draft/unsloth-Qwen3-30B-A3B-loom

## Resumen

`loom-draft/unsloth-Qwen3-30B-A3B-loom` no es un modelo entrenado desde cero, sino un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Qwen3-30B-A3B-UD-Q4_K_XL.gguf` de Unsloth, derivado de Qwen3-30B-A3B, para ejecutarse sobre AMD Loom, el stack de inferencia de ROCm/hrx-system orientado a GPUs AMD (en concreto, Strix Halo). Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` en modo generador puro, sin LLM en el bucle.

El interés del artefacto es de infraestructura más que de modelado: permite servir un MoE de 30B totales con cuantización Q4_K_XL en hardware AMD integrado mediante una API compatible con OpenAI (`/v1/chat/completions`), con métricas comparadas frente a llama.cpp ROCm. La tarjeta advierte de que se trata de un runtime en borrador: los programas se generaron contra una revisión concreta de `hrx-system` con backports de `loom-port`, y ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavía sin compilar `loom-serve` desde ese commit.

El modelo subyacente es Qwen3-30B-A3B, un transformer con mezcla de expertos (MoE) de la familia Qwen3, distribuido bajo licencia MIT en este paquete. El repositorio ocupa 0,0 GB según Hugging Face (los pesos se resuelven al hacer `loom-fetch`), tiene 80 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), heredada de Qwen3-30B-A3B; el paquete Loom solo redistribuye el GGUF generado por Unsloth |
| Parametros totales | 30B (según el nombre del checkpoint base Qwen3-30B-A3B) |
| Parametros activos | No disponible en la información proporcionada (el nombre del checkpoint indica 3B activos) |
| Longitud de contexto | 40.960 tokens por petición (límite del preset Loom); el GGUF base de Qwen3-30B-A3B soporta más, pero no se detalla aquí |
| Tipos de cuantizacion | Q4_K_XL (dynamic quant de Unsloth, fichero `Qwen3-30B-A3B-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json`; el GGUF original está en `unsloth/Qwen3-30B-A3B-GGUF` |

Otros parámetros del preset Loom: `max_tokens` de 4.096, concurrencia de 1 petición simultánea, API OpenAI-style en `/v1/chat/completions`, dispositivo `amdgpu://` con `completion_spin_ns=4294967295` y `--pool_backing=fixed`.

## Arquitectura y entrenamiento

El modelo subyacente, Qwen3-30B-A3B, es un transformer de tipo MoE de la familia Qwen3 de Alibaba: 30B parámetros totales con un subconjunto activo por token (el sufijo `A3B` indica 3B activos). Este repositorio no aporta información sobre el entrenamiento del modelo base: no se detallan tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o fases de razonamiento. Tampoco hay datos sobre innovaciones técnicas del modelo original en la información disponible.

Lo específico de este paquete es la capa de ejecución: `loom-port` (commit `85a695125d`) genera kernels y programas `.loom` a partir del GGUF sin modificar los pesos, apuntando a ROCm/hrx-system (commit `cffb8e5e85`) con backports de runtime. El paquete incluye un preset con pool de memoria fijo (`--pool_backing=fixed`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`), que consume CPU mientras hay trabajo en vuelo en la GPU. No hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificación especulativa no está disponible.

## Capacidades

- Generación de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`), con hasta 40.960 tokens de contexto por petición y 4.096 tokens de salida máxima por preset.
- Hereda las capacidades del modelo base Qwen3-30B-A3B (razonamiento, código, matemáticas, multilingüismo), aunque la tarjeta no las verifica de forma explícita.
- Tool calling / function calling: estado "no determinado" en la tabla de features de la tarjeta.
- Razonamiento / modo thinking: estado "no determinado"; el campo de effort de razonamiento figura como no aplicable.
- Decodificación especulativa: no aplicable (sin cabeza MTP ni drafter).
- Entrada de imagen: no aplicable. Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Concurrencia: 1 petición simultánea en el preset publicado.

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete está pensado para servir Qwen3-30B-A3B cuantizado en Q4_K_XL sobre APUs Strix Halo con ROCm, ofreciendo una alternativa a llama.cpp con mejor throughput en decodificación de contexto corto (86 tok/s frente a +8 % sobre el mejor llama.cpp).
- Asistente conversacional de contexto medio: con 40.960 tokens por petición y decodificación de 75,6 tok/s a 2k de contexto, es adecuado para chat multi-turno con documentos adjuntos de hasta unas decenas de miles de tokens.
- Procesamiento de documentos largos (hasta ~32k tokens): el prefill alcanza 1.552 tok/s en documentos de 1k y 652,9 tok/s en 32k, lo que permite resumir o analizar documentos extensos en una sola pasada.
- Evaluación de stacks de inferencia alternativos a llama.cpp en hardware AMD: el paquete incluye metodología y comparativa reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) útil para ingeniería de rendimiento.
- Integración con Lemonade: la tarjeta documenta `lemonade pull loom-draft/unsloth-Qwen3-30B-A3B-loom`, aunque con la advertencia de que la versión publicada de Lemonade todavía no puede servir estos programas.
- Prototipado de agentes y tool calling: la API expone el esquema OpenAI, pero conviene validar antes el soporte real de tool calling, que figura como "no determinado".
- Despliegue con `loom-serve` compilado desde el commit de `loom-port`: útil para equipos que quieran fijar una revisión concreta del runtime y comparar métricas con las publicadas.

## Benchmarks y rendimiento

La tarjeta publica una comparativa de rendimiento de Loom frente a llama.cpp ROCm (`llamacpp-rocm/b1413`) sobre AMD DevLab Dispatch Strix Halo a 85 W, con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 86,0 | +8 % |
| Decode tok/s, contexto 2k | 75,6 | +4 % |
| Decode tok/s, contexto 32k | 26,8 | -28 % |
| Prefill tok/s, documento 1k | 1.552,0 | -8 % |
| Prefill tok/s, documento 2k | 1.607,7 | -5 % |
| Prefill tok/s, documento 8k | 1.463,1 | -1 % |
| Prefill tok/s, documento 16k | 1.025,5 | -11 % |
| Prefill tok/s, documento 32k | 652,9 | -20 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificación especulativa, tokens aceptados | no aplicable | no aplicable |

Metodología resumida: mediana de 3 sesiones (cada sesión, mediana de sus muestras), sin barrido de tuning en ninguno de los dos motores, sin drafting en ambas partes, y margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`. Medido el 2026-12-20 en un runner DevLab Dispatch X2-LA03-S02-D02. La roofline no se calculó. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la tarjeta; con 30B parámetros en Q4_K_XL, el peso ronda los 17-19 GB, pero el dato exacto no se publica. El preset usa pool de memoria fijo (`--pool_backing=fixed`), por lo que reserva la memoria por adelantado.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), servido vía `amdgpu://` sobre ROCm/hrx-system.
- Cabe en GPU consumer: sí, en equipos con memoria unificada o GPU de 24 GB o más, siempre que el runtime Loom esté disponible; no hay confirmación de soporte en GPUs NVIDIA o en GPUs AMD discretas en la información proporcionada.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `85a695125d` de `loom-port`), `hrx-loom` 0.3.0 con `loom-fetch` para descargar, y Lemonade (con la salvedad de que la versión publicada aún no sirve estos programas). llama.cpp ROCm se usa como referencia comparativa, no como motor de este paquete.
- Latencia y throughput: decodificación de 86 tok/s en contexto corto y 26,8 tok/s a 32k; prefill entre 652,9 y 1.607,7 tok/s según longitud del documento; concurrencia de 1 petición.
- Ajustes relevantes: `completion_spin_ns=4294967295` activa la espera activa en CPU (las métricas de la tarjeta se midieron con ese ajuste); `--pool_backing=fixed` evita el crecimiento elástico del pool.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Qwen3-30B-A3B-loom` | 30B MoE (Q4_K_XL) | 40.960 tokens por petición en preset Loom | 86 tok/s decode corto, 26,8 tok/s decode 32k (Strix Halo, 85 W) | MIT | Paquete Loom en HF; requiere `loom-serve` de un commit concreto |
| `unsloth/Qwen3-30B-A3B-GGUF` | 30B MoE en GGUF (incluye UD-Q4_K_XL) | Según runtime (llama.cpp, etc.) | Referencia de la comparativa: hasta -8 % en decode corto frente a Loom | MIT (según el paquete) | Ampliamente disponible en HF; compatible con llama.cpp, Ollama y otros |
| Qwen3-30B-A3B original (Alibaba) | 30B MoE | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Disponible en HF y ecosistema Qwen |
| llama.cpp ROCm (`llamacpp-rocm/b1413`) ejecutando el mismo GGUF | 30B MoE en Q4_K_XL | Configurado con `-c 65536` en la comparativa | Base de comparación (mejor en contexto 32k: +28 % sobre Loom) | MIT (herramienta) | Disponible; motor de referencia en AMD |

La comparativa se limita a variantes del mismo modelo base y al motor de referencia; no se han encontrado comparaciones con otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `85a695125d` contra `hrx-system` `cffb8e5e85`; ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavía. Hay que compilar `loom-serve` desde ese commit con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Correctitud sin evidencia: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence" en la tarjeta; no hay verificación publicada de que la salida coincida con la referencia de llama.cpp ni de que las probabilidades se acerquen al cálculo exacto del modelo.
- Tool calling, modo thinking y muestreo están marcados como "no determinado"; no deben asumirse en producción sin validación previa.
- Rendimiento peor que llama.cpp en contextos largos: -28 % en decodificación a 32k y -20 % en prefill de 32k; el beneficio de Loom se concentra en contexto corto y medio.
- Sin decodificación especulativa (no hay cabeza MTP en el GGUF ni drafter publicado), lo que limita el throughput máximo.
- Concurrencia de 1 petición y `max_tokens` de 4.096 en el preset: no apto tal cual para cargas con múltiples usuarios simultáneos.
- La cuantización Q4_K_XL introduce pérdida de precisión respecto al modelo en punto flotante; no se publican evaluaciones de calidad asociadas.
- No hay datos sobre sesgos, riesgo de alucinación ni cobertura de idiomas en la información proporcionada; el modelo base Qwen3 tiene limitaciones conocidas de idioma y sesgo que no se documentan aquí.
- Licencia MIT declarada en el paquete; conviene verificar las condiciones del modelo base Qwen3-30B-A3B antes de uso comercial, ya que la tarjeta no las detalla.
- El repositorio ocupa 0,0 GB en Hugging Face: los pesos no están alojados directamente, se resuelven mediante `loom-fetch` desde el checkpoint base.
- Las métricas se midieron en runners DevLab concretos que varían entre sesiones; los márgenes dentro de ±3 % se consideran empate.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/unsloth-Qwen3-30B-A3B-loom
- Checkpoint GGUF base: https://huggingface.co/unsloth/Qwen3-30B-A3B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de referencia DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50669012740
- Fichero de métricas crudas: `info.json` dentro del repositorio del paquete
