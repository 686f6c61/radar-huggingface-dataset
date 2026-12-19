# AtomicChat/ZAYA1.5-8B-Diffusion-Quantized

## Resumen

ZAYA1.5-8B-Diffusion-Quantized es una version cuantizada del modelo de lenguaje de difusion ZAYA1.5-8B-Diffusion de Zyphra, publicada por AtomicChat. El modelo original emplea una arquitectura de difusion para generacion de texto con decodificacion especulativa de un solo paso (single-forward), y esta ficha proporciona dos variantes cuantizadas en safetensors: FP8 (10,97 GB de pesos) e INT4 con granularidad de grupo 32 (7,45 GB de pesos), ambas conservando las cabezas de borrador (draft heads) originales en BF16 para mantener la decodificacion en un unico forward.

La relevancia de esta cuantizacion reside en que reduce el almacenamiento de pesos entre un 42% y un 61% respecto al BF16 de referencia (19,02 GB), al tiempo que mejora el rendimiento de decodificacion en una H100 PCIe: el INT4 g32 alcanza 569 tokens/s frente a los 391 tokens/s del BF16, con una precision en GSM8K identica (206/256). El modelo esta orientado a despliegue con vLLM y soporta parsers de tool calling y razonamiento especificos para ZAYA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para texto (diffusion language model) con decodificacion especulativa single-forward |
| Parametros totales | 8B (segun el nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (ejemplo de despliegue con --max-model-len 8192) |
| Tipos de cuantizacion | FP8, INT4 g32 (grupo 32), INT4 g128 (experimental) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base ZAYA1.5-8B-Diffusion de Zyphra es un modelo de lenguaje de difusion, una familia distinta de los transformers autoregresivos clasicos. La cuantizacion realizada por AtomicChat se aplica sobre las proyecciones de los expertos enrutados (routed expert projections) del modelo base, manteniendo las cabezas de borrador en BF16 para preservar la ruta de decodificacion especulativa de un solo forward. El despliegue en vLLM utiliza la configuracion de decodificacion especulativa `single_forward` y el verificador causal en modo eager.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo tecnicas de RLHF o DPO. La model card de la cuantizacion no detalla estos aspectos del entrenamiento original.

## Capacidades

- Generacion de texto mediante decodificacion por difusion con verificacion especulativa.
- Razonamiento matematico: el modelo obtiene 206/256 en GSM8K tanto en BF16 como en INT4 g32.
- Soporte de tool calling y function calling: la configuracion de vLLM incluye `--enable-auto-tool-choice` y `--tool-call-parser zaya`.
- Soporte de modo razonamiento mediante el parser `zaya` (`--reasoning-parser zaya`).
- Decodificacion especulativa con aceptacion de borradores: 2,78-2,92 borradores aceptados por paso segun la variante.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling habilitado en vLLM, integrándose en un backend OpenAI-compatible para consultas de soporte con acceso a funciones externas.
- Generacion de codigo en produccion: la configuracion de vLLM con `--enable-auto-tool-choice` y el parser `zaya` permite integrar el modelo en pipelines que requieran invocacion de herramientas, como la comprobacion de primos o la ejecucion de funciones de validacion.
- Razonamiento matematico asistido: con 206/256 en GSM8K, el modelo es adecuado para tareas de resolucion de problemas aritmeticos de varios pasos en entornos donde la latencia importa, gracias a los 569 tokens/s del INT4 g32.
- Despliegue en GPUs con VRAM limitada: la variante INT4 g32 requiere 12,51 GiB de VRAM lista, lo que permite ejecutar el modelo en GPUs de 16 GB o superiores, ampliando el acceso frente al BF16 (23,20 GiB).
- Servicio de generacion de texto de alto rendimiento: con 4251 tokens/s en modo batch, la variante INT4 g32 es adecuada para servicios con multiples solicitudes concurrentes en una H100 PCIe.
- Evaluacion de calidad de cuantizacion: los ficheros de metricas de logits (KL, acuerdo top-1, perplejidad) permiten a investigadores comparar el impacto de FP8 frente a INT4 g32 en tareas de verificacion causal.
- Prototipado de agentes con razonamiento multi-paso: el parser de razonamiento `zaya` y la decodificacion especulativa facilitan la construccion de agentes que requieran cadenas de pensamiento con baja latencia.

## Benchmarks y rendimiento

Resultados medidos en una NVIDIA H100 PCIe:

| Checkpoint | Pesos (GB) | VRAM lista (GiB) | GSM8K | Delta vs BF16 (pp) | Decode tok/s | Batch tok/s | Borradores aceptados por paso |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 19,02 | 23,20 | 206/256 | — | 391 | 3098 | 2,87 |
| FP8 | 10,97 | 15,72 | 205/256 | -0,39 [-5,08, +4,30] | 481 | 3712 | 2,78 |
| INT4 g32 | 7,45 | 12,51 | 206/256 | +0,00 [-4,30, +4,69] | 569 | 4251 | 2,83 |
| INT4 g128 (experimental) | 7,07 | 12,08 | 181/256 | -9,77 [-15,23, -4,69] | 610 | 4416 | 2,92 |
| FP8 + FP8 draft heads (opcion runtime) | 10,97 | 14,91 | 200/256 | -2,34 [-7,03, +2,34] | 480 | 3620 | 2,83 |

Metricas de logits del verificador causal frente a BF16 (5.748 posiciones next-token, 32 preguntas GSM8K):

| Checkpoint | Acuerdo top-1 | KL media | KL p99 | Perplejidad teacher-forced |
|---|---:|---:|---:|---:|
| BF16 | 100,00% | 0,00000 | 0,00000 | 14,41 |
| FP8 | 94,66% | 0,02292 | 0,24933 | 14,38 |
| INT4 g32 | 90,05% | 0,08890 | 0,84988 | 14,64 |
| INT4 g128 | 87,75% | 0,12810 | 1,15784 | 15,63 |

## Requisitos de hardware

- VRAM estimada para inferencia: 12,51 GiB (INT4 g32), 15,72 GiB (FP8), 23,20 GiB (BF16 de referencia).
- GPU recomendadas: NVIDIA H100 PCIe (hardware de los benchmarks); el modelo base BF16 documenta hardware adicional en el repositorio de Zyphra.
- Cabe en GPU consumer: la variante INT4 g32 (12,51 GiB) es compatible con GPUs de 16 GB o superiores; no se especifican modelos consumer concretos en la informacion disponible.
- Opciones de despliegue: vLLM con imagen CUDA fijada (`vllm/vllm-openai@sha256:f217c838b323e4ba035b41dfb155233be40b8aa2c7d77a4d8af94d997837395d`), con `--speculative-config '{"method":"single_forward"}'`, `--enable-auto-tool-choice`, `--tool-call-parser zaya` y `--reasoning-parser zaya`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 569 tokens/s en decodificacion single-request y 4251 tokens/s en batch para INT4 g32 en H100 PCIe; 481 y 3712 tokens/s para FP8; 391 y 3098 tokens/s para BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K | Licencia | Formato |
|---|---|---|---|---|---|
| ZAYA1.5-8B-Diffusion BF16 (Zyphra) | 8B | no disponible (ejemplo 8192) | 206/256 | apache-2.0 | safetensors BF16 |
| ZAYA1.5-8B-Diffusion FP8 (AtomicChat) | 8B | no disponible (ejemplo 8192) | 205/256 | apache-2.0 | safetensors FP8 |
| ZAYA1.5-8B-Diffusion INT4 g32 (AtomicChat) | 8B | no disponible (ejemplo 8192) | 206/256 | apache-2.0 | safetensors INT4 g32 |
| ZAYA1.5-8B-Diffusion INT4 g128 (AtomicChat) | 8B | no disponible (ejemplo 8192) | 181/256 | apache-2.0 | safetensors INT4 g128 |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion INT4 g32 reduce el acuerdo top-1 frente a BF16 al 90,05% y la perplejidad teacher-forced aumenta de 14,41 a 14,64, aunque la precision en GSM8K se mantiene.
- La variante INT4 g128 experimental degrada la precision en GSM8K en 9,77 puntos porcentuales (181/256 frente a 206/256) y no se recomienda para produccion.
- La opcion de cabezas de borrador en FP8 reduce la precision en 2,34 puntos porcentuales (200/256) respecto a las cabezas BF16 originales.
- No se dispone de informacion sobre sesgos conocidos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar los terminos del modelo base Zyphra/ZAYA1.5-8B-Diffusion.
- El despliegue requiere vLLM con la imagen CUDA fijada y la configuracion de decodificacion especulativa `single_forward`; no se documentan alternativas como llama.cpp u Ollama.
- El modelo es de difusion, no autoregresivo clasico, lo que puede implicar diferencias de comportamiento frente a modelos transformer estandar en tool calling y razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized
- Modelo base: https://huggingface.co/Zyphra/ZAYA1.5-8B-Diffusion
- Variante FP8: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/tree/main/fp8
- Variante INT4 g32: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/tree/main/int4g32
- Metricas GSM8K: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/blob/main/metrics.json
- Metricas de logits KL: https://huggingface.co/AtomicChat/ZAYA1.5-8B-Diffusion-Quantized/blob/main/kld-metrics.json
- Atomic Chat: https://atomic.chat/
- Discord: https://discord.gg/8wGSsvmg4V
- GitHub: https://github.com/AtomicBot-ai/Atomic-Chat
- X: https://x.com/atomic_chat_hq
