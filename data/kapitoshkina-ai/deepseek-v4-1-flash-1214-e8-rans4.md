# kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-E8-RANS4

## Resumen

DeepSeek-V4.1-Flash-1214-E8-RANS4 es un ajuste fino (finetune) del modelo MoE DeepSeek-V4.1-Flash-1214, publicado por el usuario kapitoshkina-ai y atribuido en la model card a "bespoke ontology (the kitchen)". El modelo conserva la arquitectura MoE del original con aproximadamente 782B parámetros y una ventana de contexto de 1M tokens, e introduce una capa de compresión/entropía propietaria denominada E8-RANS4 (codificación rANS sobre la retícula de Gosset E8 con cosets Hamming 8-4-4) aplicada a una parte de las matrices de la columna vertebral y del módulo Engram.

El problema que declara resolver es el despliegue air-gapped en entornos regulados (hospitales, biopharma, ensayos clínicos, salas limpias de semiconductores) sin dependencias de Python ni salida de datos a la red, con binarios C++17 a medida para ROCm gfx906, AMD Instinct MI50, Tenstorrent Blackhole P150A, NVIDIA Blackwell SM120, DGX Spark SM121a y TPU v6e. Es relevante para desarrolladores e investigadores únicamente como referencia de un experimento de compresión de pesos y de ingeniería de despliegue; sus afirmaciones de conformidad normativa, metrología y validación clínica no están verificadas externamente y muchas de las etiquetas y cifras de la model card son heterodoxas.

Hay que advertir desde el principio de que la mayor parte de las afirmaciones de la model card (certificaciones ISO, cumplimiento de normativa californiana y federal, pruebas Lean 4, recuentos de kernels, resultados de "deconvolución" farmacológica) provienen exclusivamente del autor y no vienen acompañadas de reproducibilidad independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (base DeepSeek-V4.1-Flash-1214) con compresión rANS sobre retícula E8 (E8-RANS4) en 633 matrices |
| Parametros totales | ~782B |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens (con KV en BF16 "lossless" según el autor) |
| Tipos de cuantizacion | FP8 (tag), BF16 condicionado en `head.weight`; esquemas rANS4 y rANS3 sobre E8 |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible explícitamente; repo de 630.2 GB, librería `bespoke-dsv41-cpp17` (no safetensors/GGUF estándar) |

## Arquitectura y entrenamiento

El modelo parte de `deepseek-ai/DeepSeek-V4.1-Flash-1214`, declarado como `base_model_relation: finetune`. Sobre esa base, el autor describe una "spine" E8-RANS4 que sustituye 633 matrices (incluidas matrices `wkv'` del módulo Engram) por una representación codificada con rANS sobre la retícula de Gosset E8 y cosets Hamming 8-4-4, dejando `head.weight` en BF16 condicionado. Se citan métricas internas de fidelidad de esa compresión: `kld_vs_cond_bf16_nats = 0.000829 <= 0.0150`, `NLL = 6.384404 <= 6.618707` respecto a BF16 sin comprimir y `CVaR_0.99 = 7.616065 <= 7.876110`. No se detalla el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La model card menciona además un runtime propio en C++17 (`bespoke-dsv41-cpp17`) sin Python, con decodificación especulativa implícita en el flujo descrito ("novel think decode"), reutilización de bloques KV en formato `.kvblk` v3 y latencias declaradas de `20.21-35.70 tok/s` en decodificación y `808-840 tok/s` en prefill con M = 2048. Se citan verificaciones en Lean 4 con `nanoda` y 64 mutantes, pero sin artefactos verificables públicamente. Los detalles de arquitectura interna más allá de "MoE" no se especifican.

## Capacidades

- Generación de texto y conversación en inglés, con modo de razonamiento mediante etiquetas think.
- Contexto largo de hasta 1M tokens, orientado a casos de lectura masiva de documentos.
- Capacidades de agente y razonamiento multi-paso (declaradas, sin evaluación pública).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés según el campo `language`.
- Capacidades de visión o audio: no disponibles.
- Despliegue en hardware heterogéneo: ROCm gfx906, AMD MI50, Tenstorrent Blackhole P150A, NVIDIA Blackwell SM120, DGX Spark SM121a y TPU v6e.
- Operación air-gapped sin dependencias de Python según el autor.

## Casos de uso

- Procesamiento de historia clínica y documentación hospitalaria en local: con 1M tokens de contexto el modelo puede ingerir expedientes completos y resumir o responder preguntas sobre ellos sin salida de datos, que es el escenario declarado por el autor (air-gapped, zero-egress).
- Revisión de literatura regulatoria y farmacovigilancia: análisis de secciones de fichas técnicas y de informes FAERS en lotes largos, aprovechando el contexto extendido y el despliegue sin red.
- Búsqueda y síntesis sobre repositorios de código extensos: carga de árboles de proyecto completos en una sola ventana para explicación de código, generación de pruebas y detección de regresiones.
- Asistente de ingeniería en salas limpias o redes aisladas: despliegue en estaciones Blackwell SM120 o DGX Spark sin egress, útil cuando el cumplimiento interno prohíbe APIs externas.
- Evaluación experimental de compresión de pesos: comparar la spine E8-RANS4 frente a BF16 sin comprimir usando las métricas de KL y NLL que reporta el autor, como caso de estudio de cuantización entrópica.
- Servido en flota de GPUs AMD gfx906 o nodos Tenstorrent: el runtime C++17 evita la pila Python, lo que reduce superficie de ataque y dependencias en entornos con restricciones de software.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no aparecen). Las únicas cifras reportadas son internas del autor sobre fidelidad de la compresión (KL, NLL, CVaR) y velocidad de decodificación/prefill en su propio runtime, ya citadas en la sección de arquitectura.

## Requisitos de hardware

- Un modelo de ~782B parámetros en FP8 ocupa del orden de 780 GB; el repositorio pesa 630.2 GB, coherente con pesos comprimidos con la spine E8-RANS4. La VRAM necesaria depende de si se ejecuta el formato comprimido o descomprimido: no disponible con precisión.
- El primer nodo `dev4` se situa en `>= 2,718 MiB` según la model card, lo que sugiere un reparto por dispositivos, pero el reparto completo no se detalla.
- GPU citadas por el autor: NVIDIA Blackwell SM120 (`RTX PRO 6000 Blackwell 96 GB GDDR7 ECC`, configuraciones de 2, 4 u 8 tarjetas), DGX Spark SM121a, AMD Instinct MI50 (gfx906), Tenstorrent Blackhole P150A y Google Cloud TPU v6e.
- No cabe en GPU de consumo convencional (RTX 4090 24 GB) en su formato completo; solo cabría el formato comprimido si el reparto y el runtime lo permiten, dato no confirmado.
- Opciones de despliegue: runtime propietario C++17 `bespoke-dsv41-cpp17` en `127.0.0.1:3081`. No se declara compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento declarado: `20.21-35.70 tok/s` en decodificación con etiquetas think, `808-840 tok/s` de prefill con M = 2048 y `3.3M-7.17M tok/s` en reutilización de `.kvblk` v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-E8-RANS4 | ~782B (MoE) | 1M | MIT | Hugging Face (895 descargas, 1 like) | Finetune con spine E8-RANS4, runtime C++17 |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | Hugging Face (base) | Modelo base del que parte este finetune |
| Modelos comparables de la misma escala | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la información proporcionada |

## Limitaciones y advertencias

- Solo inglés: el campo `language` es `en`, por lo que no cabe esperar buen rendimiento en castellano u otros idiomas.
- Riesgo de alucinación: al finetunear sobre una base no documentada y sin benchmarks públicos (MMLU, HumanEval, GSM8K), no hay evidencia de calidad conversacional, de código o matemáticas.
- Afirmaciones no verificadas: las referencias a ISO 13485, ISO 27001, ISO 42001, ISO 5725-2, AB 2013, SB 942, 21 CFR 201.57, Lean 4, FIPS 205 y "0/185 zero-egress" son afirmaciones del autor sin auditoría externa; no deben tomarse como garantía legal ni regulatoria.
- Base de despliegue propietaria: el runtime `bespoke-dsv41-cpp17` y el formato `.kvblk` no son estándar; la integración con ecosistemas habituales (transformers, vLLM, llama.cpp) no está soportada ni documentada.
- Repositorio de 630 GB: la descarga y el almacenamiento son costosos y la reproducibilidad en máquinas convencionales es limitada.
- Licencia MIT: permite uso comercial, pero el finetune hereda las obligaciones y condiciones del modelo base, cuyas cláusulas no se detallan aquí.
- Números de métricas propietarias (KL, NLL, CVaR) reportados por el autor sin semilla, script ni dataset reproducibles.
- Etiquetas y referencias a arXiv (`2605.10943`, `2611.21749`, etc.) aparecen como tags sin verificación en la información proporcionada; conviene consultarlas antes de citarlas.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/DeepSeek-V4.1-Flash-1214-E8-RANS4
- Sitio del autor: https://bespokeontology.com
- ORCID: https://orcid.org/0009-0008-1719-5277
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- DOI citado (BO-OPEN-020): 10.5281/zenodo.25681409
- Referencias arXiv citadas en tags: 2605.10943, 2611.21749, 2602.20628, 2610.05640, 2612.04545
