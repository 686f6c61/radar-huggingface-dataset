# jcsagre1987/gutenberg_stemdna_curriculum-v55-v5.pt

## Resumen
Gutenberg StemDNA es un modelo experimental de código abierto desarrollado por Juan Carlo Sagre (usuario de Hugging Face jcsagre1987) que propone una arquitectura unificada de 7 capas que intercala atención con ventana deslizante y capas SSM (State Space Model) con memoria asociativa de delta-rule, además de un VAE jerárquico (HR-VAE) y un cabezal de generación de imagen por Conditional Flow Matching (Latent CFM). El objetivo declarado es entrenar e inferir en CPU x86 de consumo, sin GPUs ni kernels CUDA, usando pesos ternarios de 1.58 bits (`BitLinear158`) y un esquema de currículo modular con C-LoRA bloqueado por etapas para evitar olvido catastrófico.

El checkpoint publicado (`curriculum-v55-v5`) contiene 40.392.329 parámetros (156,48 MB) y corresponde a la etapa 25 del currículo, con una retención media declarada de 0,9722. Integra un pipeline de visión nativo de 768×768 píxeles. La licencia es Apache-2.0.

Es relevante como artefacto de investigación sobre alternativas a la arquitectura transformer en entornos sin GPU, aunque se trata de un proyecto individual, de un único autor, sin publicación peer-reviewed ni resultados comparables externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida SSM + atención intercalada (7 capas: attn, ssm, attn, ssm, attn, ssm, attn) con HR-VAE y cabezal Latent CFM |
| Parametros totales | 40.392.329 (156,48 MB en el checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la KV cache está limitada al 10% de la ventana; no se explicita el número de tokens de contexto) |
| Tipos de cuantizacion | Pesos ternarios de 1.58 bits (`BitLinear158`, valores {-1, 0, +1}) con activaciones de 8 bits (absmax STE) |
| Idiomas soportados | No disponible (el historial menciona un currículo "Global" de 12 lenguas, pero no se detallan cuáles) |
| Licencia | Apache-2.0 (Copyright 2026 Juan Carlo Sagre) |
| Formato de pesos | `.pt` (PyTorch); no se indican safetensors ni GGUF |

## Arquitectura y entrenamiento
La arquitectura combina cuatro capas de atención con RoPE y KV cache limitada al 10% (ratio 0,10) para memoria acotada O(1), y tres capas SSM con memoria asociativa de delta-rule sin decaimiento y modulada por sorpresa (`e_t = v_t - S k_t`), con acotación de la norma de Frobenius del estado. El cómputo usa pesos ternarios de 1.58 bits con `RMSNorm` y bloques feed-forward ReLU². El entrenamiento se estructura como un currículo de 25 etapas con Stage-Gated Modular C-LoRA: cada unidad pasa por una fase A con congelado del 70% de las capas y una fase B que refina el módulo C-LoRA hasta el 100%, y la combinación posterior bloquea las capacidades previas mediante enrutado de adaptadores por `stage_key`.

El pipeline de visión incluye un VAE híbrido PixelShuffle + bilineal de 8× que produce latentes de 96×96×32 (MSE de reconstrucción declarado de 0,00012), y un cabezal de Conditional Flow Matching con patchify 2×2 sobre una rejilla de 48×48 (2.304 tokens, dimensión 256) con FiLM y mezcla espacial multiescala. Se mencionan además un adaptador de condicionamiento textual post-backbone (`TextCondAdapter`) y hooks de procedencia (SynthID, AudioSeal, C2PA v2.5). El conjunto exacto de tokens de entrenamiento y su composición no se detallan; sí se indica que el desarrollo se realizó entre el 20 y el 29 de diciembre de 2026.

## Capacidades
- Generación de texto y razonamiento por currículo modular dividido en unidades de skills.
- Generación de imagen a 768×768 mediante Latent CFM (12 pasos Heun, 1,37–2,26 s/imagen en 6 hilos de CPU).
- Rutado de prompts textuales no vistos hacia anclas de condicionamiento (coseno declarado de 0,9988 en paráfrasis).
- Capacidades multimodales declaradas (Image, Audio, Video) mediante cabezales CFM compartidos, aunque el estado del checkpoint no detalla el rendimiento de audio y vídeo.
- Memoria asociativa con estado SSM sin decaimiento.
- Entrenamiento incremental con C-LoRA bloqueado por etapas, sin olvido catastrófico declarado (retención media de 0,9722; media exhaustiva de 0,8884 en 26 suites).
- Soporte multilingüe mencionado a nivel de currículo (fase "Global", 12 lenguas), sin lista explícita.
- Tool calling, function calling y uso de agentes: no disponible en la información proporcionada.

## Casos de uso
- Investigación sobre alternativas a transformer en CPU: replicar el currículo modular para estudiar retención y olvido en dispositivos sin GPU, dado que el entrenamiento e inferencia se validaron en un Ryzen 5 4600G.
- Prototipado de generación de imagen en entornos sin tarjeta gráfica: el cabezal Latent CFM produce imágenes de 768×768 en 1,37–2,26 s por imagen con 12 pasos Heun sobre 6 hilos, lo que hace viable la generación en CPU de consumidor.
- Docencia y experimentación sobre SSM y delta-rule: el checkpoint expone una topología concreta (7 capas intercaladas attn/ssm) con pesos ternarios, útil para comparar frente a implementaciones de Mamba o Gated DeltaNet.
- Pruebas de cuantización ternaria de 1.58 bits en inferencia: el uso de `BitLinear158` con activaciones de 8 bits permite medir el impacto de pesos ternarios sin depender de kernels CUDA.
- Experiencias de adaptación incremental C-LoRA: el esquema Stage-Gated permite añadir nuevas skills sin reentrenar todo el modelo, aplicable a escenarios de investigación sobre aprendizaje continuo.
- Evaluación de sistemas de condicionamiento textual en generación de imagen: el `TextCondAdapter` que mapea paráfrasis a anclas canónicas puede probarse en pipelines de prompt engineering para imagen.
- Bancos de pruebas de portabilidad cross-ISA: la política de inferencia declara compatibilidad con x86-64, ARM y RISC-V, útil para validar despliegue en arquitecturas alternativas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos métricos reportados son internos del currículo y del pipeline de imagen:

| Metrica | Valor |
|---|---|
| Retención media del currículo (Stage 25) | 0,9722 |
| Media exhaustiva (26 suites) | 0,8884 |
| Precisión media de ID de texto (currículo 5 capas, v22) | 0,9968 |
| Precisión media de ID de texto (currículo 7 capas, v23) | 0,9974 |
| MSE de reconstrucción HR-VAE | 0,00012 |
| Coseno de anclar condicionamiento | 0,9998 (anclar), 0,9988 (paráfrasis) |
| MSE EMA del cabezal CFM (12 pasos Heun) | 0,0020–0,0021 |
| Throughput en CPU 6C/12T (Stage 0, 1,54 M parámetros) | 5,27 ms/token (~190 tok/s) |

Estos valores no son comparables con benchmarks públicos, ya que provienen de las suites internas del propio autor.

## Requisitos de hardware
- Inferencia en CPU x86-64, ARM y RISC-V; no requiere GPU ni CUDA.
- Tamaño del checkpoint: 156,48 MB; huella de memoria estimada del orden de 200–400 MB en RAM según activaciones y KV cache.
- GPU recomendadas: no aplica, aunque podría ejecutarse en GPU mediante PyTorch estándar; no se menciona optimización CUDA.
- Cabida en GPU de consumo: sí, el peso de 156 MB cabe en cualquier GPU moderna (RTX 3060, RTX 4090, etc.), pero no se ha validado ni optimizado para ellas.
- Opciones de despliegue: Python 3.10+ con `torch` (build CPU), `numpy` y `pillow`; scripts `--mode eval`, `--mode infer`, `--mode generate`. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Ajuste recomendado en CPU: `OMP_NUM_THREADS=6`, `MKL_NUM_THREADS=6`, `OMP_PROC_BIND=TRUE`, `OMP_PLACES=cores`, `TORCH_ENABLE_NNPACK=0` (validado en Ryzen 5 4600G, 6C/12T).
- Latencia: 5,27 ms/token (~190 tok/s) en Stage 0 (1,54 M parámetros); 1,37–2,26 s por imagen a 768×768 con 12 pasos Heun.
- Requisito de entrenamiento: CPU x86-64 con AVX2, validado en Ryzen 5 4600G.

## Comparativa con modelos similares
No se dispone de comparativas oficiales en la información proporcionada. A continuación se contrastan características estructurales frente a alternativas del mismo nicho (SSM/atención híbrida en CPU):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gutenberg StemDNA v55-v5 | 40,39 M | No disponible (KV cache al 10%) | Apache-2.0 | Hugging Face (jcsagre1987) |
| BitNet b1.58 (Microsoft) | 700 M – 3,8 B | 2.048+ tokens | MIT (referencia) | Hugging Face / repo oficial |
| Mamba-2 (SSD) | 130 M – 2,8 B | Ilimitado efectivo | Apache-2.0 | GitHub (state-spaces) |
| Gated DeltaNet | 340 M – 1,3 B | Ilimitado efectivo | MIT | GitHub / paper |

Los tres modelos comparables cuentan con arquitecturas ampliamente documentadas y benchmarks públicos; Gutenberg StemDNA no tiene ninguno de los dos, por lo que la comparación se limita a dimensiones de tamaño, licencia y disponibilidad. Los datos de parámetros, contexto y licencia de las alternativas provienen de sus respectivas publicaciones oficiales.

## Limitaciones y advertencias
- Artefacto de investigación individual: un solo autor, sin revisión por pares ni benchmarks externos; no se recomienda su uso en producción sin validación propia.
- Sesgos conocidos: no documentados, dado que la composición del dataset de entrenamiento no se detalla.
- Riesgo de alucinación: no medido; el modelo no reporta métricas de fidelidad factual en generación de texto.
- Limitaciones de contexto: la KV cache al 10% de la ventana implica una capacidad de recuperación de memoria de largo alcance deliberadamente reducida respecto a un transformer estándar.
- Idiomas: no se lista la cobertura real pese a mencionarse una fase "Global" de 12 lenguas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe respetar la atribución del autor (Copyright 2026 Juan Carlo Sagre).
- Formato: `.pt` de PyTorch de 156,48 MB, sin conversión a safetensors ni GGUF; interoperabilidad limitada con herramientas estándar de inferencia.
- Portabilidad: la inferencia en ARM y RISC-V se declara pero no se documenta con métricas; las pruebas se hicieron en x86-64 con AVX2.
- Métricas internas no comparables: los valores de retención y MSE proceden de suites del propio autor y no permiten extrapolación a benchmarks estándar.
- No hay soporte documentado de tool calling ni function calling, por lo que no es adecuado para pipelines de agentes.

## Enlaces
- Hugging Face: https://huggingface.co/jcsagre1987/gutenberg_stemdna_curriculum-v55-v5.pt
- Repositorio oficial del modelo: no disponible
- Paper o publicación: no disponible
- Demos o documentación adicional: no disponible
