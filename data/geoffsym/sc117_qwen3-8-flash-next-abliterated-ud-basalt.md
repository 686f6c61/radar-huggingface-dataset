# geoffsym/SC117_Qwen3.8-Flash-Next-abliterated-UD-basalt

## Resumen

`geoffsym/SC117_Qwen3.8-Flash-Next-abliterated-UD-basalt` es un empaquetado en formato Basalt de una cuantización GGUF IQ3_XXS del modelo Qwen3.8-Flash-Next en variante "abliterated" y "UD" (Unsloth Dynamic), publicado por el usuario geoffsym. El modelo subyacente es un MoE multimodal (pipeline `image-text-to-text`) desarrollado originalmente por Qwen y cuantizado por Unsloth; esta versión aplica una modificación "abliterated" que elimina las direcciones de rechazo del modelo base.

El pack está pensado para el motor de inferencia Basalt 0.6.0 o superior sobre GPUs NVIDIA Blackwell (`sm_120`), e incluye secciones de proyector de visión, tokenizador y drafter MTP copiadas de otro pack Basalt. Su relevancia radica en que permite ejecutar un modelo MoE multimodal con contexto de hasta 262.144 tokens en una GPU de consumo de 16 GB (RTX 5060 Ti), con decodificación especulativa integrada y un tamaño total de 81,59 GiB.

La licencia declarada es Apache 2.0 para el pack, aunque el modelo base Qwen3.8-Flash-Next permanece bajo Qwen Community License 1.0. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una publicación reciente y sin validación comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) multimodal, transformer con proyector de visión y drafter MTP |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configurado en el ejemplo de servicio) |
| Tipos de cuantizacion | IQ3_XXS (GGUF de origen), empaquetado en formato Basalt |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pack); Qwen Community License 1.0 (modelo base) |
| Formato de pesos | Basalt (`.basalt`), derivado de GGUF IQ3_XXS en 4 shards |
| Tamano del pack | 87.602.091.043 bytes (81,59 GiB) |
| SHA-256 | `34600d1f50d95b3d02cda35cce2d79c2320a06b35ad4812d17a0bb53c6a2ab5d` |
| Motor requerido | Basalt 0.6.0+ (build probado: 0.8.0.230.g8d3b9c4b4) |
| Hardware objetivo | NVIDIA Blackwell (`sm_120`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next, una arquitectura MoE multimodal con capacidad de entrada imagen-texto. Esta versión concreta no aporta información sobre el entrenamiento original: no se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de este pack es la integración de decodificación especulativa mediante un drafter MTP (Multi-Token Prediction), con una tasa de aceptación de draft del 67,2 % medida en el benchmark del autor. El pack se construye con `convert.py` de Basalt, copiando las secciones de visión, tokenizador y drafter desde `jesdga/Qwen3.8-Flash-Next-Basalt` mediante `--sections-from`, y usando `--compat-bf16`. La variante "abliterated" es una modificación post-entrenamiento que elimina las direcciones de representación asociadas al rechazo, y "UD" indica cuantización dinámica de Unsloth.

## Capacidades

- Generación de texto multimodal: acepta imágenes y texto como entrada (pipeline `image-text-to-text`).
- Razonamiento y generación de texto en contexto largo, hasta 262.144 tokens.
- Decodificación especulativa con drafter MTP integrado.
- Capacidad de visión mediante proyector copiado del pack Basalt de referencia.
- Modo de cuantización KV en `int8` para reducir huella de memoria.
- No se documenta soporte de tool calling, function calling, agentes o multi-step reasoning en la información disponible.
- No se documenta soporte multilingüe específico.
- No se documenta modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Procesamiento de documentos largos con imágenes: el modelo puede analizar contratos, informes o expedientes de hasta 262.144 tokens combinando texto e imágenes, gracias a su ventana de contexto extendida y su capacidad de visión.
- Análisis de capturas de pantalla y diagramas técnicos: la entrada imagen-texto permite extraer información de interfaces, gráficos o esquemas y generar descripciones o resúmenes estructurados.
- Asistente de código con contexto de repositorio completo: la ventana de 256K tokens permite cargar múltiples ficheros de un proyecto y mantener conversaciones coherentes sobre el código.
- Despliegue en estación de trabajo con GPU de consumo: con 13,91 GiB de VRAM y 52,88 GiB de RAM medidos en una RTX 5060 Ti 16 GB, es viable ejecutar el modelo localmente en equipos con 64 GB de RAM DDR4.
- Generación aumentada por recuperación (RAG) multimodal: el contexto largo permite inyectar muchos fragmentos recuperados junto con imágenes de soporte en una sola pasada.
- Investigación sobre modelos sin rechazo: la variante abliterated permite estudiar el comportamiento del modelo sin las capas de alineación de seguridad, útil en entornos de investigación controlados.
- Evaluación de motores de inferencia: el pack sirve como caso de prueba para medir rendimiento de Basalt con decodificación especulativa y KV int8 en GPUs Blackwell.

## Benchmarks y rendimiento

Medido en una RTX 5060 Ti 16 GB (64 GB DDR4, headless) con Basalt `0.8.0.230.g8d3b9c4b4`:

| Contexto | KV | Profundidad de prompt | Prefill (t/s) | Decode (t/s) | Aceptación de draft | VRAM (GiB) | RAM (GiB) | Flags |
|---:|---|---:|---:|---:|---:|---:|---:|---|
| 262.144 | `int8` | 2.048 | 497,8 | 49,2 | 67,2 % | 13,91 | 52,88 | `--vision dynamic` |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,91 GiB con contexto de 262.144 tokens, KV `int8` y `--vision dynamic` (medido).
- RAM del sistema: 52,88 GiB en la configuración medida (requiere al menos 64 GB).
- GPU recomendadas: NVIDIA Blackwell (`sm_120`), como la RTX 5060 Ti 16 GB usada en el benchmark. El motor Basalt 0.6.0+ exige arquitectura Blackwell.
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB con 64 GB de RAM DDR4.
- Opciones de despliegue: Basalt (`basalt-inference serve`), con flags `--max-context`, `--kv int8`, `--vision dynamic` y `--vram-reserve-mib 1024`. No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput medidos: prefill de 497,8 t/s y decode de 49,2 t/s a profundidad de prompt de 2.048 y contexto de 262.144.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `geoffsym/SC117_Qwen3.8-Flash-Next-abliterated-UD-basalt` | no disponible | 262.144 | 49,2 t/s decode (RTX 5060 Ti) | Apache 2.0 (pack) / Qwen Community 1.0 (base) | Hugging Face, formato Basalt |
| `SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF` | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face, formato GGUF |
| `jesdga/Qwen3.8-Flash-Next-Basalt` | no disponible | no disponible | no disponible | no disponible | Hugging Face, formato Basalt |
| `Qwen/Qwen3.8-Flash-Next` | no disponible | no disponible | no disponible | Qwen Community License 1.0 | Hugging Face |

No se dispone de datos de parámetros ni de benchmarks de calidad de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La variante "abliterated" elimina las direcciones de rechazo del modelo, lo que reduce las salvaguardas de seguridad y puede producir contenido inapropiado; no es recomendable para despliegues en producción orientados al público sin filtros adicionales.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad ni de tasas de alucinación para este pack.
- Restricción de hardware: el pack requiere Basalt 0.6.0+ y GPU NVIDIA Blackwell (`sm_120`); no es ejecutable en arquitecturas anteriores ni en los motores habituales (llama.cpp, vLLM, Ollama).
- Licencia dual: el pack es Apache 2.0, pero el modelo base Qwen3.8-Flash-Next está bajo Qwen Community License 1.0, con posibles restricciones de uso comercial que deben revisarse.
- Idiomas soportados no documentados: no se puede garantizar el rendimiento multilingüe.
- Publicación sin validación comunitaria: 0 descargas y 0 likes; no hay evidencia externa de calidad ni de estabilidad.
- El tamaño del pack (81,59 GiB) y el requisito de 52,88 GiB de RAM limitan el despliegue a equipos con al menos 64 GB de memoria del sistema.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/geoffsym/SC117_Qwen3.8-Flash-Next-abliterated-UD-basalt
- Modelo base GGUF: https://huggingface.co/SC117/Qwen3.8-Flash-Next-abliterated-UD-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Cuantización Unsloth: https://huggingface.co/unsloth/Qwen3.8-Flash-Next-GGUF
- Pack Basalt de referencia: https://huggingface.co/jesdga/Qwen3.8-Flash-Next-Basalt
- Repositorio Basalt: https://github.com/jesdga95/basalt
- Documentación de Basalt para Qwen3.8 Flash Next: https://github.com/jesdga95/basalt/blob/main/docs/models/qwen38-flash-next.md
