# karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw

## Resumen

NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw es un checkpoint cuantizado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario karwin7664. Se trata de una conversión automática realizada con FITQ 1.0 (Fewest-Instruction Trellis Quantization), un formato de cuantización hardware-neutral que comprime los pesos a una tasa efectiva de 3,50 bits por peso (bpw), reduciendo el repositorio a 44,52 GB. El nombre del modelo sugiere una arquitectura de mezcla de expertos (MoE) con 95B parámetros totales y aproximadamente 7B activos, aunque estos datos no están confirmados en la información proporcionada.

El modelo está diseñado para ejecutarse en un presupuesto de 48 GiB de VRAM con una ventana de contexto de 128k tokens y KV cache en bf16. Su relevancia radica en que permite desplegar un modelo de gran tamaño en GPUs de gama alta para consumidores (como una RTX 4090 de 48 GB modificada o una A6000) o en aceleradores con 48 GB, sin necesidad de reconversión por arquitectura gracias a la portabilidad del formato .fitq entre CUDA (sm_70 a sm_120) y Apple Metal. La licencia heredada es mistral-5-ecosystem-open-weight-license.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere MoE, sin confirmar) |
| Parametros totales | 95B (según el nombre del modelo; no confirmado en la model card) |
| Parametros activos | Aproximadamente 7B (según el nombre del modelo; no confirmado) |
| Longitud de contexto | 128k tokens (objetivo de conversión) |
| Tipos de cuantizacion | FITQ 1.0 (trellis quantization), 3,50 bpw efectivos |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | .fitq (FITQ 1.0, hardware-neutral) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de lo que sugiere su nombre (NemoChonk-Nano-95B-A7B-Preview), que apunta a un transformer de mezcla de expertos con 95B parámetros totales y aproximadamente 7B activos. Tampoco se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica destacable de este checkpoint es el formato FITQ 1.0 (Fewest-Instruction Trellis Quantization), un esquema de cuantización determinista y hardware-neutral. Según la model card, el mismo archivo .fitq se ejecuta sin reconversión en CUDA sm_80, sm_86, sm_89, sm_90, sm_100 y sm_120, así como en Apple Metal. La conversión se realizó en un servidor con hasta seis Tesla V100-SXM2 (sm_70) mediante un fork público de FITQ para Volta, y se verificó con `fitq verify PASS` (SHA-256: 7ffc61e9a6256f76168aeefb...). El presupuesto de VRAM (48 GiB), el contexto (128k) y el dtype del KV cache (bf16) son los parámetros que determinan la asignación de cuantización.

## Capacidades

- Generación de texto (pipeline text-generation).
- Razonamiento y código: capacidades inferidas del modelo base, no confirmadas en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (idiomas no listados).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Despliegue en GPU de 48 GB: el checkpoint está calibrado para un presupuesto de 48 GiB de VRAM con KV en bf16, lo que permite ejecutar un modelo de 95B parámetros (7B activos) en una única GPU de 48 GB como una RTX A6000 o una RTX 4090 de 48 GB modificada, sin necesidad de sharding multi-GPU.
- Inferencia con contexto largo: la ventana objetivo de 128k tokens permite procesar documentos extensos, contratos o bases de código completas en una sola pasada, útil para análisis documental y resumen de repositorios.
- Portabilidad entre plataformas: al ser un formato hardware-neutral, el mismo archivo .fitq puede desplegarse en servidores con A100/H100 (sm_80/sm_90) y en estaciones con Apple Silicon (Metal) sin reconvertir, lo que simplifica pipelines de desarrollo y producción.
- Evaluación de cuantización: investigadores que estudien el impacto de trellis quantization a 3,50 bpw pueden comparar este checkpoint con el modelo base en tareas de generación y razonamiento.
- Prototipado de agentes: si el modelo base soporta tool calling (no confirmado), este checkpoint permitiría probar flujos agénticos en hardware de 48 GB antes de escalar a infraestructura mayor.
- Servicio de generación de texto en entornos con restricciones de memoria: el tamaño de 44,52 GB cabe en nodos con 48 GB de VRAM, adecuado para despliegues on-premise con presupuesto de memoria ajustado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 48 GiB (presupuesto objetivo del checkpoint, con KV cache en bf16 y contexto de 128k).
- GPU recomendadas: cualquier GPU con 48 GB de VRAM y soporte CUDA sm_70 o superior (V100, A100, H100, RTX 4090 de 48 GB modificada, RTX A6000) o Apple Silicon con Metal.
- Cabe en consumer GPU: sí, en GPUs de 48 GB (por ejemplo, RTX 4090 modificada a 48 GB); no cabe en GPUs consumer estándar de 24 GB sin reducir contexto o cuantizar más agresivamente.
- Opciones de despliegue: runtime FITQ (librería `fitq`), con soporte para CUDA sm_70/sm_80/sm_86/sm_89/sm_90/sm_100/sm_120 y Apple Metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw | 95B (7B activos, según nombre) | 128k | .fitq (3,50 bpw) | mistral-5-ecosystem-open-weight-license | Hugging Face (11 descargas) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B (7B activos, según nombre) | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no evaluado en la información disponible; como modelo generativo de texto, existe riesgo inherente.
- Limitaciones de contexto o idioma: los idiomas soportados no están listados; el contexto objetivo es de 128k tokens, pero el rendimiento real a esa longitud no está verificado en la model card.
- Restricciones de licencia: hereda la licencia mistral-5-ecosystem-open-weight-license del modelo base; es necesario revisar LICENSE.md para conocer las restricciones de uso comercial.
- Caveats para producción: el checkpoint tiene 11 descargas y 0 likes, lo que indica una validación comunitaria muy limitada; la cuantización a 3,50 bpw puede degradar la calidad respecto al modelo base (no se reportan métricas de degradación); el formato .fitq requiere un runtime específico (librería fitq) y no es compatible con los formatos estándar (safetensors, GGUF) ni con los motores de inferencia habituales.
- La model card incluye texto en coreano y referencias a un fork de FITQ para Volta; la verificación de integridad solo cubre el hash SHA-256 indicado.

## Enlaces

- Hugging Face: https://huggingface.co/karwin7664/NemoChonk-Nano-95B-A7B-Preview-FITQ-3.5bpw
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Especificación FITQ 1.0: https://github.com/Morrowmake/fitq/blob/main/FORMAT.md
- Repositorio FITQ (Morrowmake): https://github.com/Morrowmake/fitq
- Fork FITQ para Volta: https://github.com/wjsghk7664/fitq-Volta
- Licencia: LICENSE.md (en el repositorio de Hugging Face)
- Verificación de integridad: SHA256SUMS.txt (en el repositorio de Hugging Face)
