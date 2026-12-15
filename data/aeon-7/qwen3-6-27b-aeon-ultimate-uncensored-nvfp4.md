# AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-NVFP4

## Resumen

Qwen3.6-27B-AEON-Ultimate-Uncensored-NVFP4 es una cuantización NVFP4 (4 bits en formato FP4) del modelo AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16, un derivado abliterado y sin censura de la familia Qwen3.6 con 27.000 millones de parámetros. Lo publica el usuario AEON-7 y está pensado para su despliegue en hardware Blackwell con soporte nativo de FP4, en particular DGX Spark (GB10 / sm_121a), B100/B200 y RTX PRO 6000 Blackwell.

El modelo emplea una arquitectura híbrida que combina 16 capas de atención completa con 48 capas de atención lineal basadas en Gated DeltaNet (SSM/Mamba), además de un componente multimodal de visión que se mantiene en BF16. La cuantización reduce el tamaño en disco de 51 GB a 26 GB (un 49 %) y preserva tanto la torre de visión como las capas lineales en BF16, ya que el estado de Mamba colapsa bajo FP4.

Es relevante ahora porque permite ejecutar un modelo de 27B multimodal y con razonamiento en GPUs Blackwell de consumo profesional o en estaciones DGX Spark con aceleración FP4 nativa, manteniendo las capacidades del modelo original y un supuesto 0/50 de tasa de rechazo. La model card indica que esta versión ha sido superada por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED y se mantiene solo por compatibilidad con descargas existentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + SSM: 16 capas de atención completa y 48 capas de atención lineal Gated DeltaNet (Mamba), multimodal con torre de visión |
| Parametros totales | 27B (según nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | NVFP4 (4 bits, formato E2M1, block_size=16, escalas FP8 E4M3 por bloque, escala FP32 por tensor, simétrico con signo); capas de visión, atención lineal, normas, embeddings y lm_head en BF16 |
| Idiomas soportados | en, zh, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors / llmcompressor), 1 shard, 1952 claves |

## Arquitectura y entrenamiento

El modelo base es un derivado de Qwen3.6 con arquitectura híbrida: 16 capas de atención completa más 48 capas de atención lineal Gated DeltaNet (SSM/Mamba), lo que da un total de 64 capas. Incluye además un componente multimodal de visión (clase `Qwen3_5ForConditionalGeneration`) que permite entrada de texto e imagen. El modelo original ha sido sometido a un proceso de abliteración (eliminación de mecanismos de rechazo) por parte del autor AEON-7, lo que da lugar a la variante "Uncensored" con una tasa de rechazo declarada de 0/50.

La cuantización se realizó con `llm-compressor 0.10.1.dev107` mediante `QuantizationModifier(scheme="NVFP4")` en modo post-entrenamiento. Se excluyeron explícitamente de la cuantización `lm_head`, `embed_tokens`, la torre de visión (`visual.*`), todas las capas `linear_attn.*` (SSM/Gated DeltaNet), las normas (`norm`, `q_norm`, `k_norm`). La calibración usó el dataset open-platypus con 512 muestras de 4096 tokens. El pipeline fue secuencial con `sequential_targets=["Qwen3_5DecoderLayer"]`, necesario para pila híbridas. El tiempo de cuantización fue de aproximadamente 57 minutos en 1× RTX PRO 6000 Blackwell (96 GB). La verificación confirma 64 proyecciones de atención completa cuantizadas, 432 claves `linear_attn.*` en BF16, 333 claves `visual.*` en BF16, 319 claves de normas en BF16, y `lm_head`/`embed_tokens` en BF16. La divergencia KL esperada frente al BF16 es ≤0,001.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento (etiquetas think) y modo de razonamiento multi-paso.
- Capacidades multimodales: entrada de imagen y texto (image-text-to-text) con torre de visión preservada en BF16.
- Soporte de tool calling / function calling.
- Soporte de agentes y razonamiento multi-paso.
- Modelo abliterado: rechazo eliminado (tasa declarada 0/50 en el BF16 de origen).
- Atención híbrida con capas SSM/Gated DeltaNet para eficiencia en contextos largos.
- Compatible con decodificación especulativa mediante el drafter z-lab/Qwen3.6-27B-DFlash (num_speculative_tokens=10 validado).
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con razonamiento y tool calling, y puede desplegarse en DGX Spark o GPUs Blackwell con FP4 nativo para reducir coste de inferencia.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletado, revisión y generación de pruebas, con la ventaja de la ventana de contexto híbrida SSM.
- Análisis de documentos con imágenes: la torre de visión en BF16 permite extraer información de capturas, diagramas o documentos escaneados junto con texto.
- Asistentes de investigación sin filtros: la abliteración lo hace adecuado para entornos de investigación donde se necesita explorar temas sensibles sin rechazos del modelo, siempre con las salvaguardas del operador.
- Despliegue en estaciones DGX Spark: el formato NVFP4 con kernels CUTLASS nativos en sm_121a permite servir el modelo en un único GB10 con decodificación especulativa DFlash.
- Agentes autónomos multi-paso: el razonamiento con etiquetas think y el soporte de herramientas permiten construir agentes que planifican y ejecutan tareas encadenadas.
- Traducción y generación multilingüe (en/zh): útil para equipos que trabajan con contenido bilingüe inglés-chino.
- Prototipado de modelos multimodales en RTX PRO 6000 Blackwell: el formato comprimido permite iterar más rápido con menor huella de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta métricas de cuantización (tamaño en disco, número de claves cuantizadas y preservadas, divergencia KL esperada ≤0,001 frente al BF16) y la tasa de rechazo declarada de 0/50 heredada del modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 27,7 GB en disco; el modelo cuantizado son 26 GB, por lo que se necesita al menos ~28-30 GB de VRAM para cargar pesos en FP4 (más overhead de KV cache y activaciones).
- GPU recomendadas: DGX Spark (GB10 / sm_121a), B100/B200, RTX PRO 6000 Blackwell (96 GB), con soporte nativo de FP4. El modelo base BF16 se orienta a A100/H100/RTX PRO 6000 BF16.
- Cabe en consumer GPU: en GPUs Blackwell con al menos 32 GB (por ejemplo RTX PRO 6000 Blackwell); no cabe en GPUs consumer de 24 GB sin cuantización adicional.
- Opciones de despliegue: vLLM con el contenedor `ghcr.io/aeon-7/aeon-vllm-ultimate:latest` (Spark/GB10) o `ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest` (RTX discreta). No se recomienda forzar `VLLM_NVFP4_GEMM_BACKEND=marlin` en builds con CUTLASS funcional. La decodificación especulativa usa el drafter `z-lab/Qwen3.6-27B-DFlash` con `num_speculative_tokens: 10`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-NVFP4 | 27B (no verificado) | no disponible | NVFP4 (4 bits) | apache-2.0 | Hugging Face (este repo) |
| AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16 | 27B (no verificado) | no disponible | BF16 | apache-2.0 | Hugging Face (modelo base) |
| AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED | 27B (no verificado) | no disponible | NVFP4 + FP8 mixta | no disponible | Hugging Face (sucesor recomendado) |

La model card indica que el sucesor Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED es superior en capacidades y usa una metodología de cuantización mixta más refinada (NVFP4 + FP8 lattice). No se han encontrado en la información proporcionada comparativas con modelos de otros autores.

## Limitaciones y advertencias

- La model card declara que esta versión está superada por Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED; se mantiene solo por historial y descargas existentes. Para trabajo nuevo se recomienda el sucesor.
- La tasa de rechazo 0/50 se hereda del BF16 y está pendiente de verificación tras el despliegue, según la propia model card.
- El modelo está abliterado (sin censura): puede producir contenido sensible o inapropiado. El operador debe implementar sus propias salvaguardas en producción.
- La cuantización NVFP4 requiere hardware Blackwell con kernels CUTLASS funcionales; en builds de vLLM con CUTLASS roto en SM121 hay que usar el fallback Marlin, con posible impacto en rendimiento.
- Las capas SSM/Gated DeltaNet deben permanecer en BF16 porque el estado de Mamba colapsa bajo FP4; intentar cuantizarlas degradaría el modelo.
- No se han publicado benchmarks de rendimiento (MMLU, HumanEval, GSM8K, etc.) en la información disponible, lo que impide validar empíricamente la calidad frente a alternativas.
- Longitud de contexto no disponible; no se puede garantizar el comportamiento en contextos muy largos sin verificación.
- Idiomas soportados limitados a inglés, chino y multilingüe genérico; no hay garantía de calidad en otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base y el proceso de abliteración pueden conllevar obligaciones adicionales del modelo Qwen3.6 original que deben verificarse.
- El recuento de parámetros no está verificado y no debe inferirse tamaño de pesos ni VRAM a partir de él.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-NVFP4
- Modelo base BF16: https://huggingface.co/AEON-7/Qwen3.6-27B-AEON-Ultimate-Uncensored-BF16
- Sucesor recomendado NVFP4-MIXED: https://huggingface.co/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED-NVFP4-MIXED
- Repositorio de recetas del sucesor: https://github.com/AEON-7/Qwen3.8-27B-AEON-ULTIMATE-UNCENSORED
- Contenedor vLLM (Spark/GB10): ghcr.io/aeon-7/aeon-vllm-ultimate:latest
- Contenedor vLLM (RTX discreta): ghcr.io/aeon-7/aeon-vllm-ultimate-rtx:latest
- Drafter DFlash: https://huggingface.co/z-lab/Qwen3.6-27B-DFlash
- Los resultados de búsqueda web sobre "Aeon" corresponden a la revista Aeon (aeon.co) y a Aeon Athletics, sin relación con este modelo.
