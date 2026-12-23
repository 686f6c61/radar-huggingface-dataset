# florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt

## Resumen

Muse-Glimmer-1.5-30B-STQ-Basalt es una cuantización de tipo STQ (structured trellis quantization) con formato PAIR1 del modelo multimodal denso Muse-Glimmer-1.5-30B, publicado por el usuario florian862-art y derivado de los pesos BF16 oficiales de meta-models/Muse-Glimmer-1.5-30B. El objetivo es permitir la ejecución completa de un modelo de 30.000 millones de parámetros en una única GPU de 16 GB o 12 GB de VRAM, algo que las cuantizaciones escalares o por bloques convencionales como NVFP4 o Q4_K no logran con la misma fidelidad.

El modelo mantiene intactos el encoder de visión ViT-G/14, los embeddings y la cabeza de salida en NVFP4, las normas en BF16, y el drafter especulativo DFlash-2, cuantizando únicamente las 52 capas densas del transformer (260 proyecciones de atención y MLP SwiGLU) mediante un pipeline de calibración propio. Se distribuye en cuatro niveles de bitrate (de 2,00 a 3,50 bpw) para ajustarse a distintos presupuestos de memoria.

Su relevancia actual radica en que demuestra que la codificación trellis sobre teselas rotadas con Hadamard y la asignación adaptativa de bits por capa pueden superar en fidelidad (menor KLD frente a BF16) a cuantizaciones de 4 bits estándar ocupando menos VRAM, todo ello bajo licencia Apache 2.0 y con soporte upstream en el motor Basalt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas densas, atención + MLP SwiGLU) con encoder de visión ViT-G/14 y drafter especulativo DFlash-2 |
| Parámetros totales | 30B (modelo base Muse-Glimmer-1.5-30B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 256K con INT8 KV en 16 GB (Linux); 128K–384K según tier y modo `--spec 0`; 32K–64K en Windows WDDM en varios tiers |
| Tipos de cuantización | STQ PAIR1 en cuatro tiers: 3.50bpw-Attn4.00, 3.00bpw-Attn3.50, 2.50bpw-Attn3.00 y 2.00bpw-Attn2.50; embeddings y cabeza en NVFP4; normas en BF16 |
| Idiomas soportados | Inglés, alemán y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato nativo Basalt (librería `basalt`); no se indica disponibilidad en GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con 52 capas, cada una con proyecciones de atención y MLP SwiGLU (260 proyecciones en total). Incorpora un encoder de visión ViT-G/14 (1,61 GiB, cargado solo con `--vision`) y un drafter especulativo DFlash-2 (1,74 GiB, activado con `--spec 16`) para decodificación especulativa. Los embeddings y la cabeza de salida se mantienen en NVFP4 (1,41 GiB) y las normas en BF16 centrado.

La cuantización se realizó directamente desde los pesos BF16 oficiales de meta-models/Muse-Glimmer-1.5-30B, sin usar GGUF ni pesos repackeados de terceros. La técnica STQ PAIR1 aplica codificación trellis estructurada sobre teselas de pesos rotadas con Hadamard, junto con asignación adaptativa de bitrate mixto por capa, operando cerca del límite teórico de compresión de Shannon. Según la model card, el tier 3.50bpw-Attn4.00 reduce el KLD frente a BF16 un 28,2% respecto a la referencia NVFP4 oficial, con un 94,27% de Top-1, usando 2,66 GiB menos de VRAM. No se dispone de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto (pipeline image-text-to-text).
- Razonamiento y generación de texto en inglés, alemán y otros idiomas multilingües.
- Comprensión de imágenes mediante el encoder ViT-G/14 (requiere flag `--vision`).
- Decodificación especulativa con el drafter DFlash-2 (`--spec 16`), con ganancias de velocidad de entre el 3% y el 43% según tier y configuración.
- Ejecución en una sola GPU de 12 GB o 16 GB gracias a los cuatro tiers de cuantización.
- Soporte de contexto largo (hasta 256K–384K según tier y sistema operativo) con KV cache en INT8.
- Soporte de batching continuo en el motor Basalt.
- No se mencionan en la información disponible capacidades de tool calling, function calling ni modo de razonamiento explícito.

## Casos de uso

- Inferencia multimodal en estación de trabajo con una sola GPU de 16 GB: el tier 3.00bpw-Attn3.50 (10,47 GiB de texto) permite cargar el modelo completo con DFlash-2, visión y KV INT8 de 160K–256K en Linux, útil para prototipos de visión-lenguaje sin infraestructura de servidor.
- Despliegue en GPU de 12 GB: los tiers 2.50bpw y 2.00bpw (9,00 y 7,54 GiB de texto) habilitan el modelo en tarjetas consumer de gama media, con contextos de 128K–384K usando `--spec 0`.
- Procesamiento de documentos largos con imágenes: la ventana de hasta 256K tokens con KV INT8 permite analizar informes extensos con figuras en una sola pasada, sin trocear el contexto.
- Asistencia multilingüe inglés-alemán: el soporte declarado de en, de y multilingüe lo hace adecuado para atención al cliente o traducción asistida en esos idiomas.
- Evaluación comparativa de cuantizaciones: los cuatro tiers con métricas KLD y Top-1 publicadas sirven para estudiar el compromiso fidelidad-VRAM en pipelines de investigación sobre compresión de modelos.
- Servicio de inferencia con batching continuo en Basalt: el soporte de batching continuo y decodificación especulativa permite servir múltiples peticiones concurrentes en una GPU de 24 GB o en dos de 16 GB.
- Integración en pipelines de visión por computador: el encoder ViT-G/14 preservado bit a bit permite tareas de image-text-to-text (descripción de imágenes, VQA) sin pérdida adicional por la cuantización del encoder.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de fidelidad de la cuantización frente al modelo BF16 y comparaciones de velocidad con NVFP4:

| Métrica | STQ PAIR1 3.50bpw-Attn4.00 | Referencia NVFP4 oficial |
|---|---|---|
| KLD frente a BF16 | −28,2% (menor) | Referencia |
| Top-1 | 94,27% | No disponible |
| Dominios evaluados | 6/6 | No disponible |
| VRAM de texto | 11,93 GiB | 2,66 GiB más |
| Velocidad decode (`--spec 0`) | +6% frente a 2×16 GB Split NVFP4 | Referencia |

Para el tier 3.00bpw-Attn3.50 se reporta un decode un 18% más rápido con `--spec 0` y entre un 3% y un 43% más rápido con `--spec 16` frente a NVFP4 en 2×16 GB Split. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos de texto): 11,93 GiB (tier 3.50bpw), 10,47 GiB (tier 3.00bpw), 9,00 GiB (tier 2.50bpw) y 7,54 GiB (tier 2.00bpw). Añadir 1,61 GiB si se carga visión y 1,74 GiB si se usa DFlash-2.
- GPU recomendadas: una sola GPU de 16 GB (tier 3.00bpw con todo activado en Linux), una de 12 GB (tiers 2.50bpw y 2.00bpw), o 24 GB / 2×16 GB para el tier 3.50bpw con DFlash-2.
- Cabe en GPU consumer de 12 GB y 16 GB; la model card menciona optimizaciones para Blackwell (SM_120) y kernels AVX2 para CPU.
- Opciones de despliegue: motor Basalt desde `main` (commit 386cf02cf o posterior, tras PR #3637); no se indica soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican valores absolutos; solo mejoras relativas de decode (+6% a +43% frente a NVFP4 según configuración).
- En Windows WDDM hay restricciones de contexto: usar `--spec 0` para 256K+ o el tier 2.50bpw para `--spec 16`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-STQ-Basalt (este) | 30B denso | Hasta 256K–384K según tier | STQ PAIR1 2,00–3,50 bpw | Apache 2.0 | Basalt `main` |
| Muse-Glimmer-1.5-30B (base) | 30B denso | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Referencia NVFP4 oficial de Muse-Glimmer-1.5-30B | 30B denso | No disponible | NVFP4 4 bits | Apache 2.0 | Hugging Face |
| Cuantizaciones GGUF Q4_K / IQ4 genéricas | 30B denso | No disponible | 4 bits escalar/bloque | Apache 2.0 (heredada) | No disponible |

Frente a la referencia NVFP4, este paquete ocupa 2,66 GiB menos de VRAM en el tier 3.50bpw, reduce el KLD un 28,2% y decodifica entre un 6% y un 43% más rápido según configuración. Frente a cuantizaciones escalares Q4_K o IQ4, la model card afirma mayor fidelidad al operar cerca del límite de Shannon, aunque no se aportan métricas comparativas directas con esos formatos.

## Limitaciones y advertencias

- Requiere compilar Basalt desde `main` (commit 386cf02cf o posterior); no funciona con la release v0.10.0 precompilada.
- El formato de pesos es específico de Basalt; no hay conversión a GGUF ni a safetensors estándar, lo que limita la portabilidad a otros motores.
- En Windows WDDM el contexto máximo se reduce (32K–64K en varios tiers) y algunas combinaciones de `--spec 16` no son viables.
- La cuantización introduce pérdida de fidelidad respecto a BF16 (Top-1 del 94,27% en el mejor tier); los tiers de 2,00 y 2,50 bpw tienen mayor degradación, aunque no se publican sus métricas.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de seguridad ni de sesgos.
- El idioma principal es inglés, con alemán y multilingüe declarados; el rendimiento en español no está documentado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B antes de uso comercial.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en producción sin validación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio Basalt: https://github.com/jesdga95/basalt
- PR de soporte STQ PAIR1: https://github.com/jesdga95/basalt/pull/3637
- Commit mínimo requerido: https://github.com/jesdga95/basalt/commit/386cf02cf
- PR de integración MoE STQ: https://github.com/jesdga95/basalt/pull/1793 y https://github.com/jesdga95/basalt/pull/1887
- PR multi-GPU peer mode: https://github.com/jesdga95/basalt/pull/2215
- PR kernels AVX2 y gestión de VRAM: https://github.com/jesdga95/basalt/pull/2422
- Contribuciones del autor: https://github.com/jesdga95/basalt/pulls?q=is%3Apr+is%3Amerged+author%3Aflorian862-art
- Perfil del autor: https://huggingface.co/florian862-art
- Licencia: https://huggingface.co/florian862-art/Muse-Glimmer-1.5-30B-STQ-Basalt/blob/main/LICENSE
