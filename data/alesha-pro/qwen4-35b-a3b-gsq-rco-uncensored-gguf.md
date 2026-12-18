# alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF

## Resumen

Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF es una cuantización GGUF publicada por el usuario alesha-pro sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La variante GSQ-RCO aplica una cuantización de pesos de 3,25 bits por peso (bpw) con un tamaño resultante de 14,03 GB, junto con una técnica de "abliteration" y un vector de control de rechazo que elimina los mecanismos de negativa del modelo sin modificar los pesos originales.

El modelo está pensado para ejecutarse en una única GPU de consumo (RTX 3090) manteniendo una ventana de contexto de 256K tokens con caché KV en int8, todos los expertos residentes en VRAM y decodificación especulativa DFlash 2. La relevancia actual radica en que demuestra que un MoE de 35B puede servirse con latencia y throughput competitivos en hardware consumer, con 360.801 descargas y 418 likes acumulados en Hugging Face.

El autor recomienda su propio motor de inferencia, Strata (fork de llama.cpp con kernels CUDA sm_86 para GSQ-RCO), aunque el modelo también puede cargarse en llama.cpp, LM Studio u Ollama mediante un shard adicional enlazado simbólicamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | ~3B (3.000 millones) |
| Longitud de contexto | 256K tokens (con caché KV int8) |
| Tipos de cuantizacion | GSQ-RCO IQ3_XXS e IQ3_S (3,25 bpw, 14,03 GB); también disponible el pack n-gram en IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts con 35B parámetros totales y ~3B activos, lo que reduce el coste computacional por token a cambio de un mayor footprint de memoria. La variante GSQ-RCO (Grouped Sparse Quantization - Rate-Constrained Optimization) cuantiza los pesos a 3,25 bpw y reorganiza los expertos para que los 10.240 expertos queden residentes en VRAM en una sola RTX 3090. La cuantización se acompaña de un vector de control de rechazo (`qwen4-35b-a3b-cvec-nht.gguf`) que actúa sobre las activaciones para suprimir respuestas de rechazo, y de una técnica de abliteration que elimina direcciones de representación asociadas a la censura.

El pack incluye además una tabla n-gram de 11,52 GB mapeada en RAM, un proyector de visión F16 (`mmproj-F16.gguf`) que se ejecuta en CPU con 0 MiB de VRAM, un borrador DFlash 2 preempaquetado para decodificación especulativa y un perfil de expertos (`expert-profile-40x256.bin`). Los detalles completos de entrenamiento del modelo base (número de tokens, composición del dataset, fases de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto en modo chat completions con API compatible OpenAI (`/v1/chat/completions`).
- Razonamiento y generación de código, con soporte de tool calling y function calling.
- Capacidades multimodales de visión mediante el proyector `mmproj-F16.gguf`, ejecutado en CPU.
- Modo "uncensored" activado por defecto mediante vector de control escalado; puede desactivarse por petición con `"experimental_speed_projection": false`.
- Decodificación especulativa DFlash 2 con borrador preempaquetado.
- Soporte de contexto largo (256K tokens) con caché KV en int8.
- Compatibilidad con harnesses de agentes como Claude Code, OpenCode, Cursor, Cline, OpenWebUI y SillyTavern.
- Multilingüe: no disponible (no se especifican idiomas).

## Casos de uso

- Atención al cliente multi-turno: el modelo puede gestionar conversaciones largas con 256K tokens de contexto y caché KV en int8, lo que permite mantener historial extenso sin reentrenamiento ni truncado agresivo en una sola RTX 3090.
- Generación de código en producción: soporta tool calling y API compatible OpenAI, por lo que puede integrarse en pipelines de CI/CD o en asistentes de IDE (Cursor, Cline) apuntando a `http://127.0.0.1:18451/v1`.
- Agentes autónomos multi-paso: la combinación de razonamiento, tool calling y contexto largo permite construir agentes que planifican, ejecutan herramientas y mantienen estado entre pasos.
- Servicio de batching en 2× RTX 3090: con la configuración `strata-qwen4-gsq-iq3xxs-batch-uncensored.json` se alcanzan 967 tok/s con 32 slots concurrentes o 1.026 tok/s con 48 slots, adecuado para servir a varios usuarios simultáneamente.
- Análisis de documentos con imágenes: el proyector de visión en CPU permite procesar capturas, diagramas o PDFs escaneados sin consumir VRAM adicional.
- Investigación sobre alineación y censura: el vector de control y la abliteration permiten estudiar cómo se comporta el modelo con y sin mecanismos de rechazo, útil para trabajos de interpretabilidad.
- Generación creativa sin filtros: el modo uncensored por defecto resulta adecuado para escritura creativa, roleplay (SillyTavern) o generación de contenido que los modelos alineados rechazan.
- Despliegue en hardware consumer: una sola RTX 3090 con 24 GB de VRAM es suficiente para inferencia interactiva con 256K de contexto y todos los expertos residentes.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados numéricos de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de throughput del motor Strata:

| Metrica | Valor | Configuracion |
|---|---|---|
| Throughput batching | 967 tok/s | 2× RTX 3090, 32 slots concurrentes, KV int8 |
| Throughput batching | 1.026 tok/s | 2× RTX 3090, 48 slots concurrentes, KV int8 |
| Tamano del quant | 14,03 GB | GSQ-RCO IQ3_XXS, 3,25 bpw |
| Contexto maximo | 256K tokens | 1× RTX 3090, KV int8 + DFlash 2 |

No se han publicado resultados de benchmarks de calidad en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~14 GB para los pesos del quant IQ3_XXS, más la caché KV en int8 para 256K tokens (el autor indica que cabe en una RTX 3090 de 24 GB con todos los expertos residentes).
- GPU recomendadas: RTX 3090 (sm_86) como objetivo principal; el motor Strata soporta también sm_89 (RTX 4090) y sm_120 (RTX 5090) mediante `CMAKE_CUDA_ARCHITECTURES`.
- Cabe en GPU consumer: sí, en RTX 3090 (24 GB) en configuración solo; en 2× RTX 3090 para batching concurrente.
- Opciones de despliegue: motor Strata (recomendado, fork de llama.cpp con kernels CUDA sm_86 para GSQ-RCO), llama.cpp, LM Studio y Ollama (requieren enlazar el shard n-gram como `*-00002-of-00002.gguf`).
- Latencia y throughput: 967 tok/s con 32 slots en 2× RTX 3090; 1.026 tok/s con 48 slots. Latencia individual no disponible.
- Requisitos adicionales: CUDA 12.8+, CMake 3.24+, Ninja, Python 3.10+ con numpy y regex; 11,52 GB de RAM para la tabla n-gram mapeada; proyector de visión en CPU con 0 MiB de VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GSQ-RCO-Uncensored (este) | 35B totales / ~3B activos | 256K | Apache 2.0 | GGUF IQ3_XXS/IQ3_S | Cuantizado a 3,25 bpw, uncensored por defecto, 14,03 GB |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | Apache 2.0 | safetensors (original) | Modelo base sin cuantizar ni modificar |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | no disponible | Apache 2.0 | GGUF | Variante GSQ-RCO sin el componente uncensored |

No se dispone de datos de benchmarks comparativos entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El modo uncensored está activado por defecto mediante vector de control; puede generar contenido que otros modelos rechazarían, lo que exige revisión en despliegues de cara al público.
- El modelo es una cuantización agresiva (3,25 bpw), por lo que puede degradar la calidad respecto al modelo base en tareas sensibles a precisión numérica.
- No se especifican idiomas soportados; el rendimiento multilingüe no está verificado.
- El vector de control de rechazo y la abliteration pueden introducir sesgos o comportamientos no deseados no documentados.
- La integración con llama.cpp, LM Studio u Ollama requiere enlazar manualmente el shard n-gram (`ngram/Qwen4-35B-A3B-ngram-IQ4_NL.gguf`) como `*-00002-of-00002.gguf`; sin este paso la carga falla.
- El motor Strata es un fork mantenido por el mismo autor del modelo; la dependencia de un motor no estándar puede suponer un riesgo de mantenimiento en producción.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B antes de desplegar.
- Riesgo de alucinación no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Repositorio del motor Strata: https://github.com/alesha-pro/Strata
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper GSQ-RCO (referencia en tags): arxiv:2604.18556
- Paper DFlash 2 (referencia en tags): arxiv:2605.00649
