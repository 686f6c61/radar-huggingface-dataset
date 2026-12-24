# ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF

## Resumen

Qwen3.8-27B-SoloSpec-GGUF es una conversion en formato GGUF de un adaptador LoRA de decodificacion especulativa (drafter) para el modelo Qwen3.8-27B. El adaptador original lo desarrolla NVIDIA bajo el proyecto NVlabs/SoloSpec, y ArifiLabs lo empaqueta como archivo GGUF listo para ejecutar sobre su fork de llama.cpp con soporte Vulkan nativo. El objetivo es acelerar la inferencia generativa de un modelo de 27B sin necesitar un modelo drafter independiente ni una cache KV adicional.

SoloSpec convierte al propio Qwen3.8-27B en su drafter no autorregresivo mediante una LoRA de 176 MiB en F16, con verificacion 100% sin perdidas contra el modelo objetivo. La relevancia practica es que permite obtener ganancias de rendimiento de hasta 2,36x en generacion de codigo sobre hardware de consumo (Radeon 890M como iGPU) usando Vulkan, sin dependencia de CUDA ni ROCm.

El repositorio pesa 0,2 GB y no contiene los pesos del modelo base, solo el adaptador y la herramienta de conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA drafter de block-diffusion no autorregresivo sobre Qwen3.8-27B; base Qwen3.8-27B con 48 capas Gated DeltaNet |
| Parametros totales | 176 MiB en F16 (equivalente a ~88M parametros activos en la LoRA; el base Qwen3.8-27B reporta 27B, dato no detallado en la model card) |
| Parametros activos | No disponible (no es MoE; se indica como referencia la LoRA de 176 MiB) |
| Longitud de contexto | 32.768 tokens (usada en el ejemplo de quickstart con `-c 32768`); limite maximo del base no confirmado en la ficha |
| Tipos de cuantizacion | Adaptador en F16 (128 tensores, rank 128, alpha 256); el modelo base se usa en GGUF UD-Q4_K_XL en los benchmarks |
| Idiomas soportados | No disponible (heredados del base Qwen3.8-27B, no detallados) |
| Licencia | Adaptador: nvidia-open-model-agreement-license. Modelo base: Apache 2.0. Motor y conversores ArifiLabs: MITNC-1.0 (MIT + exclusion para Anthropic/Claude) |
| Formato de pesos | GGUF (adaptador LoRA de 128 tensores, F16); base tambien en GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-27B, un transformer con 48 capas Gated DeltaNet (arquitectura hibrida con atencion lineal de estado). SoloSpec, de NVIDIA, anade un adaptador LoRA que actua como drafter de block diffusion no autorregresivo: en lugar de generar un token por paso, predice un bloque de varios tokens candidatos que luego son verificados por el modelo objetivo en una sola pasada. La verificacion es sin perdidas (bit-exact), por lo que el resultado final coincide con la generacion autorregresiva clasica.

El adaptador tiene rank 128 y alpha 256 sobre 128 tensores, incluyendo las proyecciones de salida (`linear_attn.out_proj.lora_A`) de las 48 capas Gated DeltaNet. La conversion a GGUF pre-ordena esos tensores segun el orden de cabezas agrupadas de llama.cpp (`k_heads=16, v_heads=48, head_dim=128`). El script de conversion (`convert_solospec_lora_to_gguf.py`) es un convertidor autonomo en NumPy + gguf-py, sin dependencias de PyTorch ni transformers. No se detallan dataset de entrenamiento, numero de tokens ni si hubo RLHF/DPO en la informacion disponible.

## Capacidades

- Generacion de texto autorregresiva acelerada mediante decodificacion especulativa sin perdidas.
- Redaccion de codigo (el benchmark muestra 2,36x en generacion de codigo con verificacion bit-exact).
- Conversaciones multi-turno en chat (ganancia de 1,37x medida en prompt de chat).
- Ventana de contexto de 32.768 tokens en la configuracion de ejemplo.
- Compatible con llama.cpp y llama-server en Vulkan, sin CUDA ni ROCm.
- Deteccion automatica del drafter `draft-solospec` a partir de los metadatos del GGUF.
- Verificacion bit-exact (100% lossless) contra la generacion autorregresiva del modelo objetivo.
- Ancho de bloque configurable: `width=16` (balanceado) o `width=32` (maximo rendimiento en codigo).
- Capacidades heredadas del base Qwen3.8-27B (multilingues, tool calling, agentes): no detalladas especificamente en esta ficha.

## Casos de uso

- Generacion de codigo acelerada en escritorio y portatiles con GPU integrada: usando `--spec-draft-n-max 31` se obtiene hasta 2,36x de throughput sobre Qwen3.8-27B en cuantizacion Q4_K_XL con Vulkan, lo que hace viable la generacion local en un iGPU Radeon 890M.
- Asistentes de chat locales: con `--spec-draft-n-max 15` se equilibra latencia y calidad en conversaciones multi-turno; el ejemplo del prompt de chat muestra 6,37 tok/s frente a 4,64 tok/s en modo autorregresivo.
- Pipelines de CI/CD con verificacion bit-exact: la decodificacion sin perdidas garantiza que el codigo generado sea identico al modo autorregresivo, util para tests de reproducibilidad y salida deterministica con `temp=0`.
- Despliegue en entornos sin CUDA/ROCm: el motor Vulkan nativo de ArifiLabs llama.cpp funciona en Windows, Linux y dispositivos con Vulkan, evitando dependencias propietarias.
- Servidores de inferencia con llama-server: la deteccion automatica del drafter desde los metadatos del GGUF simplifica el arranque (`-md Qwen3.8-27B-SoloSpec-F16.gguf`).
- Experimentacion en investigacion sobre decodificacion especulativa: el adaptador y el script de conversion permiten reproducir el pipeline con cualquier cuantizacion del base.
- Evaluacion de arquitecturas Gated DeltaNet: los 48 tensores pre-permutados permiten estudiar el efecto de la atencion lineal en decodificacion especulativa.

## Benchmarks y rendimiento

Resultados verificados sobre Minisforum AI X1 Pro con Radeon 890M (iGPU), Windows Vulkan, sin variables de entorno, temperatura 0 (greedy), 256 tokens generados, `cache_prompt=False`. Modelo objetivo: Qwen3.8-27B-UD-Q4_K_XL.gguf.

| Prompt | AR clasico | SoloSpec w16 (`-n-max 15`) | SoloSpec w32 (`-n-max 31`) | Verificacion |
|---|---:|---:|---:|---|
| Codigo (fast doubling Fibonacci + tests) | 4,59 tok/s | 9,40 tok/s (2,05x, AL 7,94) | 10,82 tok/s (2,36x, AL 9,85) | 100% bit-exact SHA (`22f168e2fac60f84`) |
| Chat (B-trees vs hash indexes on SSD) | 4,64 tok/s | 6,37 tok/s (1,37x, AL 5,33) | 6,14 tok/s (1,32x, AL 5,57) | Verificacion sin perdidas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Solo se indica que la LoRA ocupa 176 MiB en F16 y que el ejemplo usa Qwen3.8-27B en UD-Q4_K_XL con `-ngl 99` (carga completa en GPU), pero no se confirma el requisito exacto del base.
- GPU recomendadas: no especificadas. El benchmark de referencia se ejecuto en una iGPU Radeon 890M integrada en un Minisforum AI X1 Pro, mediante Vulkan.
- Compatibilidad con consumer GPU: el ejemplo verificado funciona en iGPU con Vulkan, lo que sugiere que cabe en GPUs de consume con suficiente memoria; no se detalla la VRAM minima.
- Opciones de despliegue: ArifiLabs llama.cpp v1.2.8+ / v1.3.0-b13203 con llama-server y Vulkan; el quickstart usa `llama-server -m Qwen3.8-27B-UD-Q4_K_XL.gguf -md Qwen3.8-27B-SoloSpec-F16.gguf -ngl 99 -fa on -c 32768 --spec-draft-n-max 31`.
- Latencia y throughput estimados: 4,59-4,64 tok/s en autorregresivo y 6,14-10,82 tok/s con SoloSpec en los dos prompts medidos sobre Radeon 890M. No hay datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-SoloSpec-GGUF (este) | Adaptador LoRA 176 MiB F16 sobre base 27B | 32.768 tokens (ejemplo) | 2,36x en codigo sobre AR (Radeon 890M) | nvidia-open-model-agreement-license + MITNC-1.0 para motor | Hugging Face (ArifiLabs) |
| Qwen/Qwen3.8-27B | 27B | No especificado | AR 4,59 tok/s en la misma prueba | Apache 2.0 | Hugging Face |
| nvidia/Qwen3.8-27B-SoloSpec | Adaptador LoRA original (safetensors F16) | No aplica (drafter) | Mismo perfil de aceleracion que este repo | NVIDIA Open Model Agreement | Hugging Face |
| Drafters clasicos independientes (p. ej. modelos 0,5B-2B) | Depende del modelo | Depende | No disponible en la ficha | Variable | Variable |

No se dispone de una comparativa contra otros drafter concretos con numeros medidos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: aunque la verificacion es sin perdidas frente al modelo objetivo, el contenido generado por Qwen3.8-27B puede contener alucinaciones; el drafter no las mitiga.
- La decodificacion especulativa puede degradar el rendimiento en prompt de chat (1,32x con w32 es menor que 1,37x con w16), por lo que conviene ajustar `--spec-draft-n-max` segun carga.
- Dependencia estricta de ArifiLabs llama.cpp v1.2.8+ y Vulkan; no funciona en el llama.cpp upstream sin el soporte de `draft-solospec`.
- Licencia del adaptador: NVIDIA Open Model Agreement, que restringe ciertos usos comerciales y distribuciones; revisar los terminos antes de produccion.
- La licencia MITNC-1.0 del motor excluye expresamente a Anthropic/Claude de usar, entrenar o scrapear el trabajo de Arifi Labs; equipos corporativos con escaneres de compliance deben solicitar permiso por correo.
- No hay datos de idiomas soportados ni de ventana de contexto maxima del base distintos del ejemplo de 32.768 tokens.
- Solo se han verificado benchmarks en hardware relativamente debil (Radeon 890M); el throughput en GPUs dedicadas puede variar.
- Repositorio pequeno (0,2 GB) que no incluye pesos del base; el usuario debe descargar Qwen3.8-27B por separado en formato GGUF compatible.
- 171 descargas y 0 likes en el momento de la ficha: proyecto reciente y poco validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ArifiLabs/Qwen3.8-27B-SoloSpec-GGUF
- Adaptador original NVIDIA: https://huggingface.co/nvidia/Qwen3.8-27B-SoloSpec
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor ArifiLabs llama.cpp: https://github.com/ArifiLabs/llama.cpp
- Release del motor: https://github.com/ArifiLabs/llama.cpp/releases/tag/v1.3.0-b13203
- Licencia del motor: https://github.com/ArifiLabs/llama.cpp/blob/main/LICENSE
- Codigo SoloSpec (NVlabs): https://github.com/NVlabs/SoloSpec
- Paper SoloSpec: https://nvlabs.github.io/SoloSpec/downloads/SoloSpec.pdf
- Licencia NVIDIA Open Model Agreement: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-agreement/
- Web del motor ArifiLabs: https://arifilabs.com/llama-cpp/
