# ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF

## Resumen

Qwen3.8-27B-SoloSpec-GGUF es una conversión a GGUF del adaptador LoRA de decodificación especulativa `nvidia/Qwen3.8-27B-SoloSpec`, publicada por ArifiLabs para su fork de llama.cpp con soporte nativo de Vulkan. No es un modelo generativo completo, sino un adaptador de 176 MiB en F16 (rango 128, alpha 256, 128 tensores) que convierte a `Qwen/Qwen3.8-27B` en su propio borrador no autorregresivo mediante difusión por bloques, eliminando la necesidad de un modelo draft separado y de una caché KV adicional para el borrador.

La relevancia del artefacto es de infraestructura: permite acelerar la inferencia de un modelo de 27B en hardware sin CUDA ni ROCm (por ejemplo, iGPUs Radeon con Vulkan) manteniendo verificación 100 % sin pérdida contra el modelo objetivo. El autor reporta ganancias de hasta 2,36x en generación de código en una Radeon 890M integrada, con salida bit-exacta verificada por SHA frente a la generación autorregresiva simple.

El repositorio tiene un tamaño de 0,2 GB, cero descargas y cero likes en el momento de la consulta, y la licencia declarada es la NVIDIA Open Model Agreement, heredada del adaptador upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer híbrido con capas Gated DeltaNet (arquitectura `qwen35` según el conversor) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; el adaptador ocupa 176,01 MiB en F16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No definida por el adaptador; el ejemplo de uso emplea `-c 32768` sobre el modelo base |
| Tipos de cuantizacion | F16 para el adaptador GGUF; el modelo base se distribuye aparte (ejemplo con `UD-Q4_K_XL`) |
| Idiomas soportados | No disponibles |
| Licencia | NVIDIA Open Model Agreement (`nvidia-open-model-agreement-license`) |
| Formato de pesos | GGUF (LoRA F16, 128 tensores, rank 128, alpha 256); el adaptador upstream está en safetensors |

## Arquitectura y entrenamiento

El adaptador SoloSpec implementa un esquema de decodificación especulativa en el que el propio modelo objetivo actúa como borrador mediante difusión por bloques no autorregresiva. Según la model card, el LoRA se aplica sobre 48 capas Gated DeltaNet, cuyos tensores `linear_attn.out_proj.lora_A` han sido pre-permutados al orden de cabezas agrupado de llama.cpp (`k_heads=16, v_heads=48, head_dim=128`) para poder ejecutarse directamente. La verificación de los tokens propuestos se realiza contra el modelo objetivo, por lo que la salida es matemáticamente equivalente a la decodificación autorregresiva (el autor reporta coincidencia bit-exacta por SHA-256 en el benchmark de código).

No se dispone de información sobre el dataset de entrenamiento del adaptador, el número de tokens utilizados, ni si hubo etapas de RLHF o DPO. El repositorio incluye un conversor propio (`convert_solospec_lora_to_gguf.py`, 5,9 KiB, licencia MIT, dependencias de NumPy y gguf-py únicamente) que documenta la receta reproducible de conversión desde el adaptador safetensors de NVIDIA.

## Capacidades

- Aceleración de la inferencia del modelo base `Qwen3.8-27B` mediante decodificación especulativa con borrador integrado (sin modelo draft separado ni caché KV extra).
- Generación de código acelerada: el autor reporta 10,82 tok/s frente a 4,59 tok/s en modo autorregresivo con `--spec-draft-n-max 31`.
- Conversación multi-turno acelerada: 6,37 tok/s frente a 4,64 tok/s con `--spec-draft-n-max 15`.
- Verificación sin pérdida: los tokens aceptados se validan contra el modelo objetivo, con salida bit-exacta verificada.
- Ejecución portable vía Vulkan en llama.cpp de ArifiLabs (`v1.2.8+`), sin dependencia de CUDA ni ROCm.
- Detección automática del modo `draft-solospec` por parte de `llama-server` a partir de los metadatos del GGUF.
- Capacidades heredadas del modelo base (razonamiento, código, multilingüismo, tool calling): no detalladas en la información disponible de este repositorio.

## Casos de uso

- Aceleración de generación de código en estaciones de trabajo sin GPU NVIDIA: el adaptador permite casi duplicar o más que duplicar el throughput en una iGPU Radeon 890M usando Vulkan, sin instalar CUDA ni ROCm.
- Asistentes de chat locales de baja latencia: con `--spec-draft-n-max 15` se obtiene un equilibrio entre velocidad y consumo de cómputo para conversaciones multi-turno en equipos de gama media.
- Despliegue en portátiles y mini-PCs con gráfica integrada: el ejemplo de benchmark usa un Minisforum AI X1 Pro, un escenario donde un modelo de 27B cuantizado a Q4_K_XL no cabe en VRAM dedicada pero sí en memoria unificada.
- Pipelines de evaluación reproducibles: la verificación bit-exacta permite usar el modo especulativo en tests de regresión sin alterar la salida esperada.
- Servidores de inferencia con `llama-server` en entornos heterogéneos: la detección automática del adaptador simplifica el despliegue sin variables de entorno adicionales.
- Investigación en decodificación especulativa: el repositorio incluye el conversor y la receta completa, útil para reproducir o adaptar el esquema SoloSpec a otros modelos con arquitectura similar.

## Benchmarks y rendimiento

Resultados reportados por el autor en Minisforum AI X1 Pro con iGPU Radeon 890M, Windows Vulkan, modelo objetivo `Qwen3.8-27B-UD-Q4_K_XL.gguf`, decodificación voraz (`temp=0`), 256 tokens generados y `cache_prompt=False`:

| Prompt | Autorregresivo simple | SoloSpec w16 (`-n-max 15`) | SoloSpec w32 (`-n-max 31`) | Verificación |
|---|---:|---:|---:|---|
| Código (Fibonacci por duplicación rápida + tests) | 4,59 tok/s | 9,40 tok/s (2,05x, AL 7,94) | 10,82 tok/s (2,36x, AL 9,85) | SHA bit-exacto (`22f168e2fac60f84`) |
| Chat (B-trees frente a índices hash en SSD) | 4,64 tok/s | 6,37 tok/s (1,37x, AL 5,33) | 6,14 tok/s (1,32x, AL 5,57) | Verificación sin pérdida |

No se han publicado resultados de benchmarks de calidad del modelo base (MMLU, HumanEval, GSM8K u otros) en la información disponible de este repositorio.

## Requisitos de hardware

- El adaptador LoRA ocupa 176,01 MiB en F16; no requiere VRAM adicional significativa más allá de la del modelo base.
- El modelo base `Qwen3.8-27B` en `UD-Q4_K_XL` necesita aproximadamente 15-17 GB de memoria según el reparto de capas; el ejemplo de ejecución usa `-ngl 99`, es decir, todas las capas en GPU.
- Hardware de referencia del autor: Minisforum AI X1 Pro con iGPU Radeon 890M (memoria unificada), Windows y Vulkan.
- No cabe en GPUs de consumo con 8-12 GB en cuantizaciones de 4 bits; sí en GPUs con 24 GB (RTX 3090/4090) o superiores (A100, H100) con cuantizaciones mayores o contexto largo.
- Motor de ejecución: llama.cpp de ArifiLabs `v1.2.8+` con soporte Vulkan; el adaptador se pasa con `-md` y `--spec-draft-n-max`.
- Throughput reportado: 4,59-4,64 tok/s en modo autorregresivo y hasta 10,82 tok/s con SoloSpec w32 en la iGPU de referencia; no hay datos de latencia en GPUs dedicadas.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B-SoloSpec-GGUF (este) | Adaptador LoRA GGUF para decodificación especulativa | 176 MiB (adaptador) | Depende del base (ejemplo: 32768) | Hasta 2,36x sobre autorregresivo en iGPU Radeon 890M | NVIDIA Open Model Agreement | Hugging Face |
| nvidia/Qwen3.8-27B-SoloSpec | Adaptador LoRA original en safetensors | No disponible | No disponible | No disponible en la información proporcionada | NVIDIA Open Model Agreement | Hugging Face |
| Decodificación especulativa clásica con modelo draft separado (p. ej. variantes de llama.cpp) | Borrador autorregresivo independiente | Depende del draft elegido | Compartido con el objetivo | Requiere modelo draft adicional y caché KV extra | Según el draft | llama.cpp upstream |

No se dispone de comparativas publicadas frente a otros esquemas de decodificación especulativa (EAGLE, Medusa, lookahead) en la información proporcionada.

## Limitaciones y advertencias

- El adaptador está acoplado a la arquitectura `qwen35` y a las 48 capas Gated DeltaNet de `Qwen3.8-27B`; no es portable a otros modelos sin reconversión.
- Requiere el fork de llama.cpp de ArifiLabs `v1.2.8+`; el llama.cpp upstream no reconoce el modo `draft-solospec`.
- La licencia NVIDIA Open Model Agreement impone restricciones específicas de uso comercial y redistribución; conviene revisar el texto completo antes de desplegar en producción.
- Los benchmarks provienen de una única configuración de hardware (iGPU Radeon 890M, Windows, Vulkan) y de dos prompts; no hay datos de generalización a otras GPUs ni a cargas más diversas.
- El repositorio no declara idiomas soportados ni datos de entrenamiento del adaptador.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse el tamaño del modelo base a partir de él.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; dependen del modelo base `Qwen3.8-27B`.
- La decodificación especulativa puede degradar el throughput en prompts de chat cortos o con alta entropía, como muestra el benchmark (1,37x en chat frente a 2,36x en código).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF
- Adaptador upstream: https://huggingface.co/nvidia/Qwen3.8-27B-SoloSpec
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Código SoloSpec (NVlabs): https://github.com/NVlabs/SoloSpec
- Paper SoloSpec: https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Fork de llama.cpp: https://github.com/ArifiLabs/llama.cpp
- Sitio del motor: https://arifilabs.com/llama-cpp/
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
