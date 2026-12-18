# BellflowerLabs/superposition-of-learned-experts

## Resumen

Superposition of Learned Experts (`bellflower-soe-v2`) es un conjunto de overlays aditivos de expertos dispersos que se acoplan en tiempo de ejecución sobre el modelo base congelado `Qwen/Qwen3.5-4B`, desarrollado por BellflowerLabs (Breeana Bellflower, diciembre de 2026). El repositorio no redistribuye pesos del modelo base: publica 16 overlays por neurona (rejilla 4×4 con E ∈ {128, 256, 512, 1024} expertos y u* ∈ {60 %, 50 %, 40 %, 30 % de neuronas activas) más overlays alineados a bloques de hardware (b ∈ {16, 32}), junto con kernels Triton + CUDA-Graph de decodificación dispersa SwiGLU y las recepciones de evaluación.

El problema que resuelve es la inferencia adaptativa de cómputo sobre un LLM ya post-entrenado sin reentrenarlo: cada overlay actúa como una máscara dispersa sobre las 32 capas MLP SwiGLU congeladas (294.912 neuronas), de modo que el ancho efectivo del MLP se puede barrer entre el 22,0 % y el 81,1 % desplazando un único escalar de sesgo del router en tiempo de inferencia (dial de cómputo sin reentrenamiento). Es relevante porque demuestra que los expertos solapados se pueden identificar dentro de un modelo congelado cuando tanto el número de neuronas por experto como el número de expertos activos por token se aprenden de los datos, algo que el trabajo previo (SoE desde cero) no lograba con máscaras fijas top-2.

Los overlays ocupan entre 182,3 y 326,0 MiB cada uno, con deriva de bits nula en los 426 tensores del backbone de texto (`max_bit_drift == 0`), y la decodificación dispersa acelera el batch-1 en una RTX A6000 entre un 12,0 % y un 28,5 % (1,14×–1,40× de throughput, hasta 1,43× en generación real de 128 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MLP SwiGLU disperso por overlay (superposición de expertos sobre Qwen3.5-4B congelado); 32 capas MLP, 294.912 neuronas |
| Parametros totales | No disponible (overlays de 182,3–326,0 MiB; pesos base no redistribuidos) |
| Parametros activos | Ancho MLP activo configurable: 22,0 %–81,1 % (dial de sesgo del router); overlays por neurona con u* = 30 %–60 % |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en PyTorch; kernels Triton de decodificación dispersa) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (overlays aditivos; modelo base `Qwen/Qwen3.5-4B` cargado aparte desde Hugging Face) |

## Arquitectura y entrenamiento

El sistema parte de `Qwen/Qwen3.5-4B` completamente congelado y le superpone máscaras de neuronas solapadas por capa MLP SwiGLU. A diferencia del trabajo previo (Paper 1, SoE desde cero), donde máscaras top-2 de tamaño fijo fallaban sobre un modelo preentrenado congelado, aquí se aprenden de los datos tanto el número de neuronas por experto (k_e) como el número de expertos activos por token (N). La rejilla completa es 4×4: E ∈ {128, 256, 512, 1024} × u* ∈ {60 %, 50 %, 40 %, 30 %}, cubriendo las 32 capas MLP congeladas (294.912 neuronas). Se incluyen además overlays alineados a bloques de hardware (b ∈ {16, 32}), con el overlay estrella `b=32, E=512, u*=50 %` de 0,56 MiB de máscaras estáticas.

El repositorio aporta kernels propios de inferencia dispersa SwiGLU en Triton + CUDA-Graph (`dense_to_soe/`), con optimizaciones idénticas aplicadas a las variantes densa y SoE (Triton DeltaNet, RMSNorm, SwiGLU y CUDA-Graph) para que la comparación de latencia sea justa. El entrenamiento de los overlays usa los datasets `HuggingFaceFW/fineweb-edu`, `HuggingFaceTB/smol-smoltalk`, `meta-math/MetaMathQA` y `m-a-p/CodeFeedback-Filtered-Instruction`; el número de tokens, la composición exacta y si hubo RLHF/DPO no están disponibles en la información proporcionada. También se documentan recepciones de SFT de realineamiento de pesos con máscaras bloqueadas (`E512_U60 → 68,11 %`, `E512_U50 → 68,03 % / 68,46 % GSM8K`, `E256_U40 → 66,29 %`, `E1024_U30 → 64,84 %`).

## Capacidades

- Generación de texto en inglés con razonamiento multi-paso y aritmética de cadena de pensamiento (evaluado en GSM8K greedy CoT).
- Conocimiento y respuesta a preguntas de opción múltiple (MMLU de 57 materias y MC8 de 8 benchmarks zero-shot).
- Modo de razonamiento con trazas de pensamiento ("thinking-enabled chat"): el overlay `E512_U50` comprime las trazas redundantes de metaplanificación y autoduda del modelo denso (de 4.406 a 1.168 tokens mediana en borradores de problemas matemáticos abiertos; de 2.509 a 388 en traducción) conservando la aritmética multi-paso completa.
- Dial de cómputo en inferencia sin reentrenamiento: desplazar un escalar de sesgo del router barre el ancho MLP activo entre el 22,0 % y el 81,1 %.
- Decodificación dispersa acelerada por hardware mediante kernels Triton + CUDA-Graph que saltan entre el 40 % y el 70 % de las neuronas MLP.
- Soporte de tool calling / function calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Hospedaje de un solo usuario en GPU de gama media: cargar `Qwen/Qwen3.5-4B` congelado y acoplar un overlay `E512_U50` o `E256_U40` en una RTX A6000 o similar para reducir la latencia de decodificación batch-1 entre un 12 % y un 28,5 % sin tocar los pesos base, manteniendo el 66–67 % de precisión agregada en las diez tareas evaluadas.
- Despliegue en dispositivos edge con presupuesto de cómputo variable: usar el dial de sesgo del router para bajar el ancho MLP activo hasta el 22,0 % en picos de carga o subirlo al 81,1 % cuando haya holgura, sin reentrenar ni recargar pesos.
- Servicio de razonamiento matemático con control de coste de tokens: el overlay `E512_U50` reduce las trazas de pensamiento redundantes en borradores de problemas abiertos (4.406 → 1.168 tokens de mediana) manteniendo GSM8K en 66,79 %, lo que abarata la facturación por token de salida en asistentes de matemáticas.
- Traducción y reescritura con modo thinking: la compresión de trazas en traducción (2.509 → 388 tokens de mediana) permite usar el modelo en pipelines de traducción asistida donde el presupuesto de latencia es ajustado.
- Evaluación de investigación sobre sparsity y routing: los 16 overlays por neurona y los 12 overlays alineados a bloques, junto con las recepciones JSON de evaluación y tiempos, permiten reproducir el barrido E × u* y comparar estrategias de enmascarado por neurona frente a enmascarado por bloque.
- Integración en pipelines de CI/CD para benchmarking de kernels: el directorio `dense_to_soe/` con kernels Triton y CUDA-Graph y las recepciones de tiempos permiten validar regresiones de latencia de decodificación dispersa frente a la variante densa con optimizaciones idénticas.
- Fine-tuning ligero de realineamiento: las recepciones de SFT con máscaras bloqueadas (`E512_U60 → 68,11 %`, `E256_U40 → 66,29 %`) sirven como línea base para recuperar precisión tras aplicar un overlay agresivo.

## Benchmarks y rendimiento

Evaluación ítem a ítem frente a `Qwen/Qwen3.5-4B` denso sobre 37.047 ítems de test: MC8 (8 benchmarks zero-shot, 21.686 ítems), MMLU (57 materias, 14.042 ítems) y GSM8K (CoT greedy, 1.319 ítems), con tiempos de decodificación dispersa en RTX A6000 (512 tokens, `dense_triton` vs. `triton_decode`).

| Overlay | U% val | KL val | Δ NLL | All-10 | MC8 | MMLU | GSM8K | Δ Shuf | Disperso solo (A6000) | Tamano |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dense (congelado) | 100,0 % | 0,0000 | 0,00 % | 70,04 % | 69,84 % | 74,36 % | 67,40 % | — | 1,00× (13,94 ms) | — |
| `E512_U60` | 59,9 % | 0,0925 | +1,55 % | 67,34 % | 67,33 % | 70,16 % | 64,52 % | +30,6 % | 1,15× (12,09 ms) | 243,9 MiB |
| `E512_U50` | 50,1 % | 0,1153 | +2,25 % | 66,84 % | 66,76 % | 67,50 % | 66,79 % | +46,2 % | 1,22× (11,45 ms) | 243,9 MiB |
| `E256_U40` | 39,9 % | 0,1627 | +4,37 % | 65,14 % | 65,30 % | 66,03 % | 62,93 % | +57,9 % | 1,30× (10,69 ms) | 202,8 MiB |
| `E1024_U40` | 40,1 % | 0,1482 | +3,62 % | 65,03 % | 64,87 % | 64,34 % | 66,94 % | +62,4 % | 1,28× (10,86 ms) | 326,0 MiB |
| `E1024_U30` | 30,0 % | 0,2029 | +5,54 % | 63,35 % | 64,08 % | 61,05 % | 59,74 % | +84,3 % | 1,37× (10,18 ms) | 326,0 MiB |
| `b32_E512_U50` | 51,0 % | 0,1628 | +4,18 % | 65,79 % | 65,34 % | 68,17 % | 67,02 % | +41,0 % | 1,09× dec / 1,10× pref (L40S) | 227,0 MiB |

Recepciones adicionales de SFT con máscaras bloqueadas: `E512_U60 → 68,11 %`, `E512_U50 → 68,03 % / 68,46 % GSM8K`, `E256_U40 → 66,29 %`, `E1024_U30 → 64,84 %`.

## Requisitos de hardware

- VRAM de inferencia: no disponible de forma explícita. El modelo base `Qwen/Qwen3.5-4B` debe cargarse aparte desde Hugging Face; el repositorio solo aporta overlays de 182,3–326,0 MiB cada uno (máscaras estáticas del overlay alineado a bloques `b=32, E=512, u*=50 %`: 0,56 MiB).
- GPU utilizadas en las mediciones: NVIDIA RTX A6000 (decodificación dispersa batch-1, 512 tokens) y NVIDIA L40S (servicio, prefill y entrenamiento, rejilla de bloques de 12 celdas).
- Cabe en GPU de consumo: no disponible; las pruebas publicadas son en A6000 y L40S, con ganancias confirmadas para single-user y low-batch hosting (dispositivos edge).
- Opciones de despliegue: runtime propio con kernels Triton + CUDA-Graph (`dense_to_soe/`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en A6000, decodificación batch-1 de 512 tokens entre 10,18 ms (`E1024_U30`, 1,37×) y 12,09 ms (`E512_U60`, 1,15×) frente a 13,94 ms de la variante densa (1,00×); hasta 1,43× en generación real de 128 tokens; en L40S, 1,10× en prefill y 1,20×–1,35× en MLPs por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bellflower-soe-v2` (overlay sobre Qwen3.5-4B) | Overlay 182,3–326,0 MiB; base 4B congelado | No disponible | All-10 63,35–67,34 %; MMLU 61,05–70,16 %; GSM8K 59,74–67,40 %; 1,14×–1,40× decodificación batch-1 | Apache 2.0 | Hugging Face (solo overlays; base aparte) |
| `Qwen/Qwen3.5-4B` (denso, referencia) | 4B | No disponible | All-10 70,04 %; MC8 69,84 %; MMLU 74,36 %; GSM8K 67,40 % | No disponible en la información | Hugging Face |
| `BellflowerLabs/superposition-of-experts` (Paper 1, SoE desde cero) | No disponible | No disponible | No disponible (máscaras top-2 fijas fallaban sobre modelo preentrenado congelado) | No disponible en la información | Hugging Face |
| Alternativas de la misma categoría (sparsity dinámica sobre LLM congelado) | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no redistribuye pesos del modelo base: es obligatorio descargar `Qwen/Qwen3.5-4B` por separado y adjuntar un overlay en tiempo de ejecución; no es un modelo autónomo.
- Las ganancias de rendimiento se confirman para single-user y low-batch hosting (dispositivos edge); en servicio por lotes las ganancias son menores (1,10× prefill, 1,20×–1,35× en MLPs por lotes en L40S) y el propio autor concluye que adaptar expertos aprendidos a un modelo congelado encaja mejor en ese régimen.
- Pérdida de precisión medible frente al denso: entre +1,55 % y +5,54 % de Δ NLL y caídas de All-10 de hasta 6,69 puntos (`E1024_U30`: 63,35 % frente a 70,04 %); los overlays más agresivos (u* = 30 %) degradan MMLU hasta 61,05 %.
- Idioma: solo inglés según la etiqueta del repositorio; no hay evidencia de capacidades multilingües.
- Longitud de contexto y tipos de cuantización no disponibles; la compatibilidad con cuantización (GGUF, AWQ, etc.) no está documentada.
- Riesgo de alucinación: no se publican tasas de alucinación ni evaluaciones de seguridad; el comportamiento en dominios fuera de los benchmarks (matemáticas, código, opción múltiple) no está caracterizado.
- Sesgos: no se documentan análisis de sesgos; al heredar el backbone de `Qwen/Qwen3.5-4B` congelado, los sesgos del modelo base se mantienen.
- Licencia Apache 2.0 para los overlays y el código del repositorio; las condiciones de uso comercial del modelo base `Qwen/Qwen3.5-4B` deben consultarse en su propia licencia.
- Los kernels Triton + CUDA-Graph son específicos de GPU NVIDIA y requieren el runtime propio (`dense_to_soe/`); no hay soporte documentado para CPU ni para stacks de inferencia estándar.
- Fecha de creación del repositorio: 9 de diciembre de 2026; 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/BellflowerLabs/superposition-of-learned-experts
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Paper (Zenodo, DOI 10.5281/zenodo.25024105): https://doi.org/10.5281/zenodo.25024105
- Paper PDF: `paper/superposition_of_experts_post_trained.pdf` (dentro del repositorio)
- Trabajo previo (Paper 1, SoE desde cero, DOI 10.5281/zenodo.24729989): https://doi.org/10.5281/zenodo.24729989
- Repositorio previo: https://huggingface.co/BellflowerLabs/superposition-of-experts
- Datasets citados: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk, https://huggingface.co/datasets/meta-math/MetaMathQA, https://huggingface.co/datasets/m-a-p/CodeFeedback-Filtered-Instruction
