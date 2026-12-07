# Distilledoreo/qwen4-p100-final

## Resumen

P100-Qwen4 (`qwen4-p100-final`) es una destilación arquitectónica con conciencia de hardware del modelo `Qwen/Qwen4-35B-A3B` de Alibaba, re-arquitecturada por el autor independiente Distilledoreo para inferencia en GPUs NVIDIA Tesla P100 (arquitectura Pascal, `sm_60`). El objetivo es recuperar la mayor parte de las capacidades del modelo original eliminando las decisiones estructurales que penalizan el rendimiento en hardware sin Tensor Cores, sin BF16 nativo ni instrucciones INT8 `DP4A`.

El modelo conserva el backbone híbrido de Qwen4 con proporción 3:1 entre Gated DeltaNet y Sparse Attention, el vocabulario de 248.320 tokens y los 256 expertos MoE del modelo base, pero colapsa las Hyper-Connections de 4 ramas a 1, reduce la dimensión de cabeza de atención de 256 a 128 y sustituye la cuantización Strata mixta por un esquema homogéneo `S4_K` con transformada FWHT-128. Los pesos resultantes suman 24.798.684.496 parámetros reales según los safetensors publicados, frente a los 35B nominales del modelo base.

Es relevante porque demuestra una técnica de cirugía de modelos orientada a hardware legacy: en lugar de descartar GPUs P100 para modelos modernos, se modifica la arquitectura y se recupera calidad mediante destilación de logits contra el profesor vivo. La licencia Apache 2.0 heredada facilita su uso comercial, aunque el modelo depende de un parche de compatibilidad en `transformers` para cargarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con backbone 3:1 Gated DeltaNet + Sparse Attention, 40 capas, dimensión oculta 2048 |
| Parametros totales | 24.798.684.496 (según safetensors) |
| Parametros activos | No disponible (modelo base denominado A3B; `top_k` configurable en {4, 6, 8}) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `S4_K` homogéneo con FWHT-128 (paquete `.strata`); pesos BF16 completos en safetensors |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 3 shards) y `.strata` (`P100-Qwen4-AllS4K.strata`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen4-35B-A3B`, un transformer MoE con 40 capas, dimensión oculta 2048, 256 expertos y un backbone híbrido que combina capas Gated DeltaNet con capas de Sparse Attention en proporción 3:1. La intervención del autor se ejecuta en tres etapas. En la primera, "cirugía matemática", se colapsan las 83 normas de Hyper-Connection de 4 ramas (`4*D → D`), se eliminan 250 matrices `down/up/inject` de HC y se aplica una SVD conjunta que preserva RoPE para reducir `head_dim` de 256 a 128 (`rope_dim=64` exacto) en las 10 capas de atención completa. En la segunda etapa se congelan los 256 expertos MoE y se alinean las costuras modificadas (normas colapsadas, cabezas comprimidas, PLE y routers) contra el profesor BF16 intacto.

La tercera etapa consiste en destilación de logits extremo a extremo contra `Qwen/Qwen4-35B-A3B` vivo, sobre un corpus equilibrado compuesto por 35% código, 35% texto web educativo, 20% matemáticas y 10% conversación. Durante la destilación se cicla `top_k ∈ {4, 6, 8}` para calibrar los tres modos de expertos activos. El resultado es un modelo con enrutamiento Matryoshka que permite ajustar en tiempo de inferencia el equilibrio entre velocidad y calidad.

## Capacidades

- Generación de texto y conversación multi-turno con la plantilla de chat exacta de Qwen4.
- Razonamiento y matemáticas, con corpus de destilación que incluye un 20% de datos matemáticos.
- Generación de código, con un 35% del corpus de destilación dedicado a código.
- Procesamiento image-text-to-text (el pipeline declarado es `text-generation` pero el tag y la clase de carga apuntan a `AutoModelForImageTextToText`).
- Enrutamiento de expertos ajustable en runtime: `top_k=4` para modo rápido, `6` equilibrado, `8` máxima calidad.
- Compatibilidad con el tokenizador y chat template originales de Qwen4-35B-A3B mediante el directorio `tokenizer-compat/`.
- Soporte de tool calling, function calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües específicas: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en infraestructura con GPUs Tesla P100: el modelo está específicamente optimizado para `sm_60`, lo que permite reutilizar clústeres legacy de P100 para inferencia de un modelo de clase 35B sin Tensor Cores.
- Servicio de chat con control de latencia: el modo `top_k=4` reduce el número de expertos activos por token y permite servir conversaciones con menor coste computacional en hardware limitado.
- Generación de código asistida: el 35% del corpus de destilación es código, lo que respalda su uso en autocompletado y revisión de código dentro de pipelines de desarrollo.
- Razonamiento matemático y resolución de problemas: el 20% del corpus de destilación es matemático, adecuado para asistentes de cálculo y verificación.
- Investigación en destilación y cirugía de modelos: el repositorio documenta paso a paso las tres etapas, útil como referencia para reproducir técnicas de colapso de Hyper-Connections y compresión de cabezas de atención.
- Evaluación comparativa de cuantización Strata: el paquete `S4_K` con FWHT-128 permite estudiar el impacto de la cuantización homogénea frente al esquema mixto original en GPUs sin `DP4A`.
- Fine-tuning posterior sobre dominio específico: al conservar el vocabulario y los 256 expertos, sirve como base para ajustes con menor coste que partir del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 50 GB para los pesos completos (24,8B parámetros a 2 bytes), más overhead de activaciones y caché KV.
- VRAM estimada con el paquete `S4_K`: en torno a 12-13 GB para los pesos cuantizados a 4 bits, más activaciones.
- GPU objetivo: NVIDIA Tesla P100 (`sm_60`, 16 GB HBM2, 732 GB/s). El modelo está diseñado para encajar en este perfil.
- GPU recomendadas: P100 para el caso de uso previsto; en GPUs modernas (A100, H100, RTX 4090) funciona pero pierde la ventaja de la optimización específica.
- Cabe en consumer GPU: el paquete `S4_K` podría caber en GPUs de 16 GB o más, pero no se confirma compatibilidad con arquitecturas consumer en la información disponible.
- Opciones de despliegue: `transformers` con el shim de compatibilidad `hc_count == 1`; el paquete `.strata` requiere `strata-q4-lite` parcheado para `sm_60`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| P100-Qwen4 (`qwen4-p100-final`) | 24,8B reales | No disponible | Apache 2.0 | Optimizado para P100 `sm_60`; requiere shim en transformers |
| Qwen4-35B-A3B (base) | 35B nominales | No disponible | Apache 2.0 | Modelo original; orientado a GPUs con Tensor Cores |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de información sobre otros modelos comparables en la documentación |

## Limitaciones y advertencias

- Requiere un shim de compatibilidad en `transformers` porque `Qwen4MoeTextConfig` exige `hc_count > 1`; sin el parche la carga falla.
- El paquete `.strata` solo funciona con `strata-q4-lite` parcheado para `sm_60`; no es un formato estándar portable.
- El modelo está optimizado para P100 y puede no aprovechar las capacidades de GPUs modernas (Tensor Cores, BF16 nativo).
- Los pesos publicados suman 24,8B parámetros frente a los 35B del modelo base; parte de la capacidad se ha eliminado mediante cirugía y se recupera parcialmente por destilación.
- Riesgo de alucinación: no evaluado en la información disponible; al ser una destilación, puede heredar y amplificar errores del profesor.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible.
- Longitud de contexto: no disponible; limita la planificación de aplicaciones con documentos largos.
- Uso comercial permitido por Apache 2.0, pero conviene verificar la licencia del modelo base y de los datos de destilación.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- [Hugging Face: Distilledoreo/qwen4-p100-final](https://huggingface.co/Distilledoreo/qwen4-p100-final)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
