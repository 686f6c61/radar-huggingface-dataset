# jcsagre1987/Gutenberg-StemDNA

## Resumen

Gutenberg StemDNA es un modelo experimental de arquitectura híbrida SSM-Attention desarrollado por Juan Carlo Sagre (usuario de Hugging Face `jcsagre1987`), diseñado específicamente para entrenar y ejecutar inferencia exclusivamente en CPU sin requerir GPU ni kernels CUDA. El checkpoint publicado, `gutenberg_stemdna_curriculum-v55-v5.pt`, contiene 40.392.329 parámetros (156,48 MB) y combina capas de atención con ventana deslizante al 90 % y capas SSM de decaimiento nulo sobre pesos ternarios de 1,58 bits (`BitLinear158`).

La propuesta técnica principal es un pipeline multimodal nativo para texto e imágenes 768×768 mediante un VAE jerárquico (`HRVAE256`) y un cabezal de Conditional Flow Matching (`CFMVelocityHead`) con 2.304 tokens y dimensión 256, junto con un adaptador de condicionamiento textual (`TextCondAdapter`) para enrutar paráfrasis. El entrenamiento se organiza como un currículum por etapas (hasta la etapa 25) usando Stage-Gated Modular C-LoRA para evitar olvido catastrófico entre habilidades.

Es relevante ahora porque explora una línea poco habitual: modelos multimodales capaces de entrenarse y ejecutarse en CPU de consumo (validado en un AMD Ryzen 5 4600G), con una licencia permisiva Apache-2.0. La model card reporta métricas internas de retención del currículum (0,9722 de media), pero no publica resultados de benchmarks estándar, lo que limita la evaluación comparativa externa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + Attention (7 capas: attn, ssm, attn, ssm, attn, ssm, attn) con VAE jerárquico y Conditional Flow Matching |
| Parámetros totales | 40.392.329 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de KV cache limitada al 10 % reciente, `kv_cache_ratio=0.10`) |
| Tipos de cuantización | Pesos ternarios 1,58 bits (`BitLinear158`, valores {-1, 0, +1}) con activaciones absmax de 8 bits |
| Idiomas soportados | Multilingüe según la model card (12 idiomas en etapas 10-11); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoint PyTorch `.pt` (`gutenberg_stemdna_curriculum-v55-v5.pt`) |

## Arquitectura y entrenamiento

La arquitectura de 7 capas intercala atención y SSM. Las capas de atención (1, 3, 5, 7) usan RoPE con detección de offset y una KV cache limitada al 10 % más reciente (`kv_cache_ratio=0.10`) para mantener memoria acotada O(1), además de un mecanismo de vinculación role-filler VSA inicializado a cero. Las capas SSM (2, 4, 6) emplean una regla delta asociativa modulada por sorpresa sin decaimiento (`e_t = v_t - S k_t`) con acotación de la norma de Frobenius del estado. El cómputo se realiza en pesos ternarios 1,58 bits con estimador directo (STE) de 8 bits, normalización RMSNorm y bloques feed-forward ReLU².

El entrenamiento se estructura en un currículum por etapas gestionado con Stage-Gated Modular C-LoRA: cada unidad se entrena en fase A con el 70 % congelado, fase B con refinamiento del módulo C-LoRA hasta el 100 %, y luego se combina y congela enrutando adaptadores por `stage_key`. El pipeline de visión 768×768 integra el VAE `HRVAE256` (latentes 96×96×32, `recon_mse=0.00012`) y el `CFMVelocityHead` con patchify 2×2, FiLM y mezcla espacial multiescala. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento dentro del currículum entrenado (13 unidades de texto en etapas previas).
- Capacidad de matemáticas y aritmética mediante subniveles dedicados (etapas 4.1 a 4.7).
- Soporte multilingüe declarado (12 idiomas en las etapas 10-11), aunque la lista concreta no está disponible.
- Capacidades multimodales nativas: generación condicionada de imagen 768×768 vía VAE + CFM.
- Modos declarados en la model card: `--mode eval`, `--mode infer`, `--mode generate`.
- Condicionamiento por texto mediante `TextCondAdapter` para enrutar paráfrasis no vistas.
- Ganchos de procedencia y marca de agua determinista (`SynthID+AudioSeal+C2PA-v2.5`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.

## Casos de uso

- Prototipado multimodal en CPU sin GPU: ejecutar el pipeline completo (texto + generación de imagen 768×768) en un equipo de sobremesa x86 con AVX2, útil para entornos sin acceso a CUDA.
- Investigación en arquitecturas híbridas SSM-Attention: usar el código y el checkpoint para estudiar el efecto de la KV cache limitada al 10 % y de las capas SSM de decaimiento nulo.
- Entrenamiento curricular incremental: aplicar Stage-Gated Modular C-LoRA para añadir nuevas habilidades sin olvido catastrófico, un patrón relevante en investigación de aprendizaje continuo.
- Inferencia en dispositivos ARM y RISC-V: el modelo declara portabilidad de inferencia en estas arquitecturas de CPU, útil para entornos embebidos o de borde sin acelerador.
- Generación de imágenes condicionada por texto a 768×768: usar `HRVAE256` + `CFMVelocityHead` con 12 pasos de Heun (~1,37-2,26 s/imagen en 6 hilos de CPU) para instalaciones de bajo presupuesto.
- Experimentación con modelos ternarios de 1,58 bits: servir como banco de pruebas para evaluar `BitLinear158`, RMSNorm y ReLU² en CPU de consumo.
- Enrutamiento de paráfrasis textuales: usar `TextCondAdapter` (coseno 0,9988 en paráfrasis) para mapear descripciones no vistas a anclas canónicas de condicionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card reporta únicamente métricas internas del currículum:

| Métrica interna | Valor |
|---|---|
| Parámetros del checkpoint v55-v5 | 40.392.329 |
| Retención media del currículum | 0,9722 |
| Media exhaustiva (26 suites) | 0,8884 |
| Mean Text ID Acc (etapa 16 unidades) | 0,9974 |
| `ema_cfm_mse` (12 pasos Heun) | 0,0020-0,0021 |
| `recon_mse` del VAE | 0,00012 |
| `anchor_cos` / `paraphrase_cos` | 0,9998 / 0,9988 |
| Throughput etapa 0 (6C/12T) | 5,27 ms/token (~190 tok/s) |
| Tiempo por imagen 768×768 | 1,37-2,26 s (6 hilos CPU) |

## Requisitos de hardware

- Entrenamiento y reentrenamiento: CPU x86-64 con soporte AVX2 (validado en AMD Ryzen 5 4600G, 6 núcleos / 12 hilos, DDR4).
- Inferencia y evaluación: portable en CPU x86-64, ARM y RISC-V; no requiere GPU ni CUDA.
- VRAM estimada: no aplica (ejecución en CPU); el checkpoint ocupa 156,48 MB.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU.
- Cabe en consumer GPU: no aplica, al ser CPU-nativo.
- Opciones de despliegue: script propio en Python 3.10+ con `torch` (build CPU), `numpy` y `pillow`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~190 tok/s en etapa 0 (modelo de 1,54 M parámetros) y 1,37-2,26 s por imagen a 768×768 en 6 hilos de CPU.
- Ajuste de entorno recomendado: `OMP_NUM_THREADS=6`, `MKL_NUM_THREADS=6`, `OMP_PROC_BIND=TRUE`, `OMP_PLACES=cores`, `TORCH_ENABLE_NNPACK=0`.

## Comparativa con modelos similares

No se dispone de benchmarks públicos ni de comparaciones directas con modelos de la misma categoría en la información proporcionada. Como referencia arquitectónica, la model card menciona la síntesis de BitNet b1.58, Gated DeltaNet, Mamba-2 SSD, Titans y C-LoRA, pero no aporta datos comparativos de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gutenberg StemDNA (v55-v5) | 40,39 M | No disponible | Apache-2.0 | HF (`jcsagre1987/Gutenberg-StemDNA`) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Validación interna limitada: las métricas reportadas (retención 0,9722, media exhaustiva 0,8884) proceden de suites propias del autor y no de benchmarks estándar externos.
- Riesgo de alucinación: no evaluado externamente; el modelo no documenta mitigaciones específicas más allá de la arquitectura.
- Idiomas: la lista concreta de idiomas soportados no está disponible; solo se indica "12 idiomas" en etapas intermedias.
- Contexto: no se especifica la longitud máxima de contexto; la KV cache limitada al 10 % puede afectar a tareas de recuperación a largo plazo.
- Licencia: Apache-2.0 permite uso comercial, pero el copyright pertenece a Juan Carlo Sagre y conviene revisar las condiciones de atribución.
- Madurez: proyecto creado en diciembre de 2026 con 0 descargas y 0 likes; el código de entrenamiento es específico del autor y no se documentan integraciones con frameworks estándar de despliegue.
- Formato de pesos: solo `.pt` de PyTorch; no hay versiones GGUF u otros formatos para herramientas de inferencia habituales.
- Marcas de agua y ganchos de procedencia (`SynthID+AudioSeal+C2PA-v2.5`): pueden afectar a usos que requieran salidas sin metadatos incrustados.

## Enlaces

- Hugging Face: https://huggingface.co/jcsagre1987/Gutenberg-StemDNA
- Repositorio o paper adicionales: no disponibles en la información proporcionada.
