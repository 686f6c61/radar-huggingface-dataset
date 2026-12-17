# MistVVK/Qwen4-35B-A3B-MIX1

## Resumen

Qwen4-35B-A3B-MIX1 (actualizado internamente a MIX2 v2) es una cuantización determinista de precisión mixta del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario MistVVK. El modelo base es un transformer de arquitectura MoE (mezcla de expertos) con 35.000 millones de parámetros nominales y aproximadamente 3.000 millones activos por token, diseñado para generación de texto multilingüe (inglés, japonés, chino, coreano y francés). El repositorio proporciona el cuerpo cuantizado en formato propietario `.mix` (contenedor ABI `("MIX1", 2)`) junto con tablas PLE externas en GGUF (`Q8_0` e `IQ4_NL`), pensado para su ejecución en el runtime XeStrata.

La relevancia de esta ficha radica en que ofrece seis niveles de tamaño (de 7,74 a 24,99 GiB) calibrados para ejecución residente en GPU con contexto de 256K, manteniendo una calidad KL cercana a la del profesor BF16 mediante rotación FWHT de activaciones, GPTQ con orden de activación y cuantización Group128 W×A8 INT8. El repositorio incluye el tokenizador BPE (248.077 tokens) y el perfil de enrutamiento Pass 1 embebidos en el contenedor. El peso completo en metadatos del Hub es de 20.480.458.752 parámetros, y el tamaño total del repositorio es de 217,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con Hyper-Connections, QSA indexers y GDN |
| Parametros totales | 20.480.458.752 (pesos completos en metadatos del Hub); modelo base nominal 35B-A3B |
| Parametros activos | ~3.000 millones (A3B, segun nomenclatura del modelo base) |
| Longitud de contexto | 256K (calibrado para ejecucion residente en KV) |
| Tipos de cuantizacion | MIX2 v2 (trellis + Group128 W×A8 INT8 GEMM), con tiers `mix-xl`, `mix-l`, `mix-m`, `mix-s`, `mix-xs`, `mix-xxs`; PLE externo en `Q8_0` e `IQ4_NL` |
| Idiomas soportados | en, ja, zh, ko, fr |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedor `.mix` (ABI `("MIX1", 2)`) + GGUF para PLE externo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados por capa (10.240 expertos en total). La cuantización MIX2 v2 aplica precisión mixta por experto: cada experto recibe una codificación independiente `(GU, DN)` entre 1,25 y 8,0 bpw, calibrada mediante GPTQ con orden de activación de Hessian completa, Viterbi tail-biting y reajuste exacto de escalas JointQ no negativas. Las geometrías sensibles (normas, routers, Hyper-Connections, indexadores QSA, parámetros de convolución/estado GDN y proyecciones PLE de la capa 1) se mantienen en BF16/F32 sin pérdida; los embeddings y `lm_head` usan `i8` con escalas Group128 en BF16.

La innovación técnica principal es la rotación de activaciones compartida (smooth + sign + FWHT) con transformaciones de entrada por capa en bloques de 128, 256 y 512, que absorbe valores atípicos de activación para que la cuantización INT8 Group128 añada un error KL casi nulo (entre -0,0041 y +0,0012 en ablaciones A8 activado frente a activaciones FP32). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto multilingüe en inglés, japonés, chino, coreano y francés.
- Razonamiento de múltiples pasos y modo de pensamiento (etiquetas think), segun la arquitectura Qwen4.
- Generación de código y matemáticas (dominios evaluados en los benchmarks: `code`, `math_reason`).
- Soporte de tool calling y salida estructurada (dominio `structured_tool` evaluado).
- Capacidades de agente y razonamiento multi-paso.
- Ejecución con contexto largo de hasta 256K tokens en modo residente en GPU.
- Tokenizador BPE embebido con 248.077 tokens y plantilla de chat (`chat_template.jinja`).
- Perfil de enrutamiento Pass 1 embebido en el contenedor para ejecución determinista.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens, lo que permite mantener historiales largos y documentación de referencia sin truncar.
- Generación de código en producción: soporta tool calling y salida estructurada, por lo que puede integrarse en pipelines de CI/CD para revisión automática, generación de pruebas o corrección de errores.
- Asistentes de razonamiento matemático: el dominio `math_reason` está evaluado y el modo de pensamiento permite cadenas de razonamiento largas para problemas complejos.
- Despliegue en GPU de consumo: los tiers `mix-xs` (9,74 GiB) y `mix-xxs` (7,74 GiB) caben en GPUs de 10-12 GB, lo que permite ejecutar un MoE de 35B en hardware asequible.
- Procesamiento de documentos largos en varios idiomas: con contexto de 256K y soporte para cinco idiomas, es adecuado para análisis de contratos, informes o artículos extensos.
- Agentes autónomos con herramientas: el soporte de tool calling y razonamiento multi-paso permite construir agentes que consultan APIs y ejecutan tareas encadenadas.
- Servicio de inferencia de alto rendimiento: el formato Group128 W×A8 INT8 GEMM está diseñado para ejecución de alto throughput en Intel Arc, NVIDIA CUDA y AMD ROCm.

## Benchmarks y rendimiento

Los datos disponibles comparan MIX2 v2 frente al profesor BF16 (`teacher_ppl = 13.3394`) y frente a Unsloth GGUF sobre 6.483 posiciones de next-token del split `eval` (12 documentos, 5 dominios). Las filas MIX2 v2 incluyen cuantización de activación Group128 A8 en tiempo de ejecución; Unsloth GGUF y MIX1 v1 usan activaciones FP32.

| Modelo | Formato | Cuerpo (GiB) | KL ↓ | PPL (vs BF16) | Top-1 ↑ | ja_multi KL | en_chat KL | code KL | math_reason KL | structured_tool KL |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | BF16 | no disponible | 0.0 | 13.3394 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| MIX2 v2 (6 tiers) | .mix | 7.74–24.99 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |
| Unsloth GGUF | GGUF | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

Nota: la model card incluye una figura Pareto KL (`benchmark_kl_pareto.jpg`) y menciona que el error KL de la cuantización de activación A8 oscila entre -0,0041 y +0,0012, pero los valores numéricos completos de la tabla de benchmarks no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia (cuerpo `.mix` + PLE externo):
  - `mix-xl`: 24,99 GiB de cuerpo + PLE `Q8_0` (20,27 GiB) → ~45 GiB totales; recomendado para GPU de 32 GB con contexto 256K residente.
  - `mix-l`: 18,49 GiB + PLE `Q8_0` → ~39 GiB; recomendado para GPU de 24 GB con contexto 256K residente.
  - `mix-m`: 14,99 GiB; GPU de 20 GB+ o configuración híbrida de 12 GB+.
  - `mix-s`: 11,49 GiB; GPU de 16 GB con contexto 256K residente.
  - `mix-xs`: 9,74 GiB; GPU de 12 GB con contexto 256K residente.
  - `mix-xxs`: 7,74 GiB; GPU de 10-12 GB o configuración híbrida compacta.
  - PLE `IQ4_NL`: 10,73 GiB (opción compacta de almacenamiento).
- GPU recomendadas: Intel Arc, NVIDIA CUDA (A100, H100, RTX 4090) y AMD ROCm, segun el diseño del formato Group128 W×A8 INT8 GEMM.
- Cabe en GPU de consumo: sí, los tiers `mix-xs` y `mix-xxs` caben en GPUs de 10-12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070).
- Opciones de despliegue: runtime XeStrata (repositorio `MistVVK/XeStrata`); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MIX1 (MIX2 v2) | 20.480.458.752 (pesos Hub); 35B-A3B nominal | 256K | KL casi nulo frente a BF16 en ablaciones A8; tabla completa no disponible | apache-2.0 | Hugging Face (5.156 descargas) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | 256K (segun modelo base) | Profesor de referencia (`teacher_ppl = 13.3394`) | apache-2.0 | Hugging Face |
| Unsloth GGUF (Qwen4-35B-A3B) | 35B-A3B | no disponible | Comparado en la figura Pareto KL; valores no disponibles | apache-2.0 (heredada) | Hugging Face |
| MIX1 v1 (revision `486b94a7`) | 35B-A3B | 256K | Versión anterior del contenedor | apache-2.0 | Historial git del repositorio |

## Limitaciones y advertencias

- El formato `.mix` es propietario y requiere el runtime XeStrata; no es compatible directamente con vLLM, llama.cpp u otras herramientas estándar.
- La cuantización de precisión mixta introduce degradación de calidad frente al profesor BF16, aunque el error KL medido en ablaciones es pequeño; los valores completos de la tabla de benchmarks no están disponibles en la información proporcionada.
- Los tiers más agresivos (`mix-xxs` con ~1,39 bpw MoE y `mix-xs` con ~1,90 bpw) presentan mayor riesgo de degradación en tareas sensibles.
- El modelo base puede presentar sesgos y alucinaciones propios de los LLM; no se documentan sesgos específicos en la información disponible.
- El soporte multilingüe se limita a en, ja, zh, ko y fr; no se garantiza rendimiento en otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe cumplir su propia licencia (apache-2.0 según los metadatos).
- El repositorio tiene 217,3 GB de tamaño total; la descarga completa de todos los tiers y PLE puede ser costosa en almacenamiento.
- La versión actual (MIX2 v2) cambió el ABI del contenedor respecto a MIX1 v1; las versiones antiguas de XeStrata deben fijarse a la revisión `486b94a74e86282398d43dc2993b25777941d6ae` para resolver los artefactos originales.

## Enlaces

- Hugging Face: https://huggingface.co/MistVVK/Qwen4-35B-A3B-MIX1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime XeStrata: https://github.com/MistVVK/XeStrata
- Herramientas de pesos: `MistVVK/llm-weight-tools` (repositorio mencionado en la model card, sin URL directa en la información proporcionada)
