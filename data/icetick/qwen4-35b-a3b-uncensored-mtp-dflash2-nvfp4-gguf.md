# IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF

## Resumen
Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 del modelo Qwen/Qwen4-35B-A3B, elaborada por el usuario IceTick. El modelo base es un transformer disperso (MoE) de ~56.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token, capaz de procesar texto e imagen (vision-language) y entrenado con un contexto objetivo de hasta 1 millón de tokens.

Esta variante concreta añade una abliteración orientada a reducir los rechazos del modelo en inglés y chino con baja divergencia KL, un ajuste de modo de razonamiento conciso (etiquetas think más breves) y soporte de decodificación especulativa mediante MTP nativo y un modelo auxiliar DFlash2-Q8. Está pensada para ejecutarse en una única GPU Blackwell de 32 GB con un motor de cuantización NVFP4 y una técnica de KVMem que descarga la caché de contexto al RAM del host.

Su relevancia actual radica en que combina un MoE de última generación con ventana de 1M tokens y visión en un repositorio único de GGUF, con licencia Apache-2.0, lo que facilita despliegues locales y experimentación con agentes, tool calling y contexto masivo sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (dense-sparse) con multimodal vision-language, MTP y decodificación especulativa DFlash2 |
| Parametros totales | ~56.376.752.001 |
| Parametros activos | Aproximadamente 3B (por el sufijo A3B del modelo base; valor exacto no disponible) |
| Longitud de contexto | Hasta 1M tokens (tuned con KVMem/offload de KV-cache) |
| Tipos de cuantizacion | NVFP4 (GGUF cuantizado NVFP4, 39,67 GiB); otros formatos GGUF del repo no detallados |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (single-file NVFP4), con mmproj para visión y DFlash2-Q8 auxiliar |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con ~35B de parámetros activos nominales y 56,4B totales; cada token selecciona un subconjunto de expertos, de modo que la capacidad efectiva activa ronda los 3B de parámetros. El modelo es multimodal: procesa imagen y texto (pipeline image-text-to-text) junto con un componente `mmproj` que integra el proyector visual en el GGUF. Adicionalmente incorpora Multi-Token Prediction (MTP) en el propio modelo y un modelo auxiliar DFlash2‑Q8 que actúa como draft model para decodificación especulativa.

Esta ficha cuantizada por IceTick aplica una abliteración con bajo KLD (enfocada en inglés y chino) para reducir el comportamiento de rechazo, un tuneado específico de KV‑cache/offload ("1M‑KV‑Tuned") para sostener contexto de hasta 1 millón de tokens descargando parte de la caché al RAM del host, y un ajuste de razonamiento conciso que reduce la longitud de las etiquetas think un ~85 % según la model card. No se dispone de detalles sobre el dataset de entrenamiento original, número exacto de tokens, composición, ni si se usó RLHF o DPO, ya que la información proporcionada no los incluye.

## Capacidades
- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) configurable en modo conciso.
- Capacidad multimodal vision-language (image-text-to-text) mediante el `mmproj`.
- Tool calling / function calling, orientado a flujos de agentes.
- Razonamiento multi-paso y uso de contexto muy largo (hasta 1M tokens con KVMem).
- Capacidades multilingües en inglés y chino.
- Variante "uncensored/abliterated": menor tendencia a rechazos en contenidos sensibles (con los riesgos asociados).
- Soporte de decodificación especulativa con MTP interno + draft DFlash2‑Q8 para acelerar la generación.
- Compatible con endpoints (tag `endpoints_compatible`) y con llama.cpp.
- Pipeline pensado para ejecución en una sola GPU Blackwell de 32 GB con NVFP4 y descarga de KV-cache.

## Casos de uso
- Atención al cliente multilingüe en inglés y chino: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens almacenando parcialmente la caché en RAM, lo que permite mantener historiales largos sin agotar la VRAM.
- Generación y asistencia de código en local: el soporte de tool calling y razonamiento multi-paso facilita integrarlo en pipelines de CI/CD o asistentes de IDE sobre una GPU Blackwell de 32 GB con la cuantización NVFP4.
- Análisis de documentos largos y RAG con contexto masivo: la ventana de 1M tokens permite introducir libros completos o múltiples conversaciones de forma no fragmentada, apoyándose en KVMem para evitar saturar la GPU.
- Procesado de imágenes y documentos escaneados: el `mmproj` convierte la variante en un modelo VLM capaz de describir capturas, extraer información de diagramas o responder preguntas sobre contenido visual junto a texto.
- Investigación en seguridad y evaluación de comportamientos no censurados: la abliteración con bajo KLD permite estudiar cómo cambia el comportamiento del modelo sin alterar significativamente la distribución de salida (baja divergencia KL).
- Ajuste y experimentation con decodificación especulativa: el combo MTP + DFlash2‑Q8 sirve para medir aceleraciones reales frente a inferencia estándar en llama.cpp sobre hardware de consumo alto de gama.
- Despliegue de agentes autónomos con herramientas: la combinación de tool calling, contexto largo y razonamiento multi-paso hace viable construir agentes que planifican y ejecutan subtareas con estado persistente.
- Prototipado de asistentes con el modelo como endpoint: el repo está marcado como `endpoints_compatible`, de modo que puede servirse desde un endpoint local compatible con APIs de chat.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Tamaño del archivo NVFP4: 39,67 GiB; el repo completo ocupa 129,1 GB (incluye mmproj, DFlash2‑Q10 y otros artefactos).
- GPU objetivo según la model card: una GPU Blackwell de 32 GB, con ajuste de KVMem para descargar parcialmente la caché al RAM del host y permitir contexto de hasta 1M tokens.
- No se indica que quepa en GPUs de consumo como RTX 4090 (24 GB) con la cuantización NVFP4 principal; requeriría versiones GGUF más agresivas del repo o descarga adicional de KV-cache a RAM, pero no hay cifras confirmadas.
- Opciones de despliegue: llama.cpp (biblioteca indicada), GGUF, compatible con endpoints, y motor específico `kvmem-qwen4-nvfp4` publicado por el autor para la gestión de KV en RAM.
- Latencia y throughput estimados: no disponibles. El modelo usa MTP y DFlash2‑Q8 como mecanismos de decodificación especulativa que en teoría aceleran la generación, pero no hay métricas publicadas en la información proporcionada.
- Separar el `mmproj` (para visión) y el draft DFlash2‑Q8 como artefactos adicionales que añaden requisitos de VRAM/RAM cuando se usan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF | ~56B totales, ~3B activos | Hasta 1M (KVMem) | Sí (image-text-to-text) | Apache-2.0 | GGUF NVFP4 + mmproj + DFlash2-Q8 |
| Qwen/Qwen4-35B-A3B (base) | ~56B totales, ~3B activos | Hasta 1M (según configuración) | Sí | Apache-2.0 | safetensors |
| RadixArk/Qwen4-35B-A3B-NVFP4 | ~56B totales | No disponible | Sí | Apache-2.0 | NVFP4 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | ~56B totales | No disponible | Sí | Apache-2.0 | DFlash2 |

Comparativa centrada en variantes derivadas del mismo modelo base; no se dispone de datos de benchmarks para contrastar con modelos de otras familias (por ejemplo, otros MoE de ~35B activos o VLMs de tamaño comparable) dentro de la información proporcionada.

## Limitaciones y advertencias
- Modelo abliterated/uncensored: reduce los rechazos y puede generar contenido sensible; requiere mitigaciones adicionales en producción.
- No se han publicado benchmarks: no hay evidencia cuantitativa del impacto de la abliteración, del tuning de KVMem ni del ajuste de reasoning conciso en la calidad.
- Solo cubre inglés y chino; no hay garantía de rendimiento en otros idiomas, incluido el español.
- El contexto efectivo de 1M tokens depende de la configuración KVMem y de la descarga a RAM; en configuraciones menores el contexto real será inferior.
- Riesgo de alucinación propio de modelos generativos; especialmente relevante en tareas de código, datos numéricos o razonamiento factual.
- Licencia Apache-2.0 permite uso comercial, pero la condición "uncensored" traslada al usuario la responsabilidad sobre filtros de contenido.
- Tamaño de repo alto (129,1 GB) y peso del archivo NVFP4 (39,67 GiB): coste de descarga y almacenamiento considerable.
- Compatibilidad NVFP4 restringida a hardware específico (Blackwell) para explotar el formato; en otras GPUs el gestor GGUF deberá convertirlo o descargar otras cuantizaciones.
- El modelo auxiliar DFlash2‑Q8 y el `mmproj` deben cargarse si se quiere visión y especulación; no hacerlo reduce capacidades frente a lo anunciado.
- Añadir múltiples artefactos (mmproj, draft, KVMem) complica el despliegue; verificar versiones de llama.cpp compatibles con NVFP4.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante DFlash2 base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor KVMem y scripts (repositorio del autor): https://github.com/IcPick/kvmem-qwen4-nvfp4/releases
- Descarga del GGUF NVFP4 principal: https://huggingface.co/IceTick/Qwen4-35B-A3B-Uncensored-MTP-Dflash2-NVFP4-GGUF/resolve/main/Qwen4-35B-A3B-abliterated-Dflash2-1M-KV-Tuned-NVFP4.gguf
