# ahrazzle/SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4

## Resumen

SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 es un checkpoint cuantizado de forma selectiva del modelo de demostración de teoremas formales `ahrazzle/SiliGoedel-V3.2`, a su vez derivado de `PrincetonPLI/Goedel-Prover-V3`. Lo publica el usuario `ahrazzle` y su propósito es reducir el peso del modelo en disco manteniendo la capacidad de demostración en Lean 4. El checkpoint es solo de texto: se ha eliminado la torre ViT del modelo original.

La innovación principal es que no cuantiza todas las matrices lineales por igual. Comprime las 192 proyecciones MLP densas (17,11B parámetros) con NVFP4 de precisión de bits exacta (`Joint1b x 4/6`, 5,5625 bpw, 22,2619 dB de SQNR), pero deja en BF16 todas las proyecciones de mezcla de tokens: las 144 matrices recurrentes Gated-DeltaNet (GDN) repartidas en 48 capas y las 64 proyecciones de atención completa en 16 capas. El modelo tiene 20,61B parámetros totales y una ventana de contexto no especificada en la información disponible.

Es relevante porque documenta con rigor el compromiso entre compresión y rendimiento en tareas de razonamiento formal de múltiples pasos: cuantizar solo las MLP mantiene 23/80 teoremas en modo autónomo y alcanza 27/80 (93,1% del BF16) cuando se combina con el controlador de escalado causal `Hone-X 24B` con presupuesto del 5%, reduciendo el almacenamiento lineal del backbone en 1,8481x (26,33 GB frente a 48,65 GB).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated-DeltaNet (GDN) recurrente en 48 capas + atención completa en 16 capas, con MLP densas; derivada de Qwen3.5 (`qwen3_5`) |
| Parámetros totales | 20.612.407.168 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | NVFP4 (`Joint1b x 4/6`, 5,5625 bpw) solo en las 192 proyecciones MLP; BF16 en las 144 matrices GDN y las 64 proyecciones de atención completa |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `transformers`) |

## Arquitectura y entrenamiento

El modelo base `Goedel-Prover-V3` emplea una arquitectura híbrida tipo Qwen3.5 en la que conviven capas recurrentes con Gated-DeltaNet (48 capas, 144 matrices recurrentes) y capas de atención completa (16 capas, 64 proyecciones `q/k/v/o_proj`), más 192 proyecciones MLP densas. El checkpoint `SiliGoedel-V3.2` añade un ajuste LoRA de "sleep" sobre el modelo base antes de la cuantización. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO; el único dataset referenciado en los metadatos es `Salesforce/wikitext`, usado para la evaluación de perplejidad.

La técnica destacable es la cuantización selectiva por subsistema: un estudio controlado sobre 80 teoremas Lean 4.36.0 muestra que cuantizar las 400 matrices lineales con `Joint1b x 4/6` degrada Pass@1 de 29/80 a 19/80 pese a mantener la perplejidad de WikiText-2 (8,5983 frente a 8,4030 en BF16). El análisis aísla la causa: el ruido en las 64 proyecciones de atención completa corrompe el enrutamiento de atención de largo alcance en contextos de prueba multi-paso, y mantener solo las capas GDN en BF16 no basta. Al dejar en BF16 tanto GDN como atención completa, la tasa de inversión de tokens en pruebas forzadas por el profesor baja al 1,62% (68/4.208 tokens) frente a BF16, con un AUROC de margen negativo de 0,9844. El controlador `Hone-X 24B` `TubeGuard` (24 bytes, sin operaciones en coma flotante) decide el escalado causal a partir de los márgenes top-2 de logits cuantizados, con un 4,79% de escalado real sobre un presupuesto objetivo del 5%.

## Capacidades

- Demostración de teoremas formales en Lean 4.36.0 con verificación mediante `leanchecker --fresh` y cero axiomas.
- Generación de texto y razonamiento de múltiples pasos orientado a pruebas formales.
- Verificación formal y comprobación de pruebas (formal verification).
- Generación autoregresiva de tácticas Lean con decodificación greedy.
- Capacidad de operar como modelo de chat conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Integración con el controlador de escalado causal `Hone-X 24B` `TubeGuard` para recuperar precisión mediante una ruta de respaldo en BF16.
- No dispone de visión: la torre ViT fue eliminada en este checkpoint.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés.

## Casos de uso

- Verificación automática de pruebas Lean 4 en pipelines de investigación: el modelo genera tácticas que se comprueban con `leanchecker --fresh` sin axiomas, y su tasa de manipulación de enunciados (`ERR_STATEMENT_TAMPERED`) iguala la del BF16 (29 frente a 29), lo que lo hace apto para entornos donde la integridad del enunciado es crítica.
- Despliegue con restricciones de memoria en servidores de inferencia: al reducir el almacenamiento lineal del backbone de 48,65 GB a 26,33 GB (1,8481x) y el checkpoint total de 53,80 GB a 31,47 GB (1,7095x), permite servir el modelo en GPUs con menos VRAM que el BF16 original.
- Evaluación de técnicas de cuantización en razonamiento formal: sirve como referencia reproducible para comparar cuantización selectiva por subsistema frente a cuantización completa (400 matrices) en una misma batería de 80 teoremas Pure-Init.
- Generación de borradores de prueba con escalado selectivo: combinado con `Hone-X 24B` al 5%, solo el 4,79% de los tokens de decodificación requieren la ruta BF16, lo que abarata la inferencia manteniendo 27/80 teoremas demostrados.
- Investigación en controladores causales de escalado: el par cuantizado + `TubeGuard` permite estudiar políticas de escalado basadas únicamente en márgenes de logits cuantizados, sin acceso al modelo BF16 durante la decisión.
- Benchmarking de retención de capacidad tras compresión: el checkpoint incluye resultados de 9 brazos experimentales sobre el mismo conjunto de evaluación, útil para calibrar metodologías de evaluación de modelos cuantizados en tareas de razonamiento.
- Aplicaciones de asistencia a la demostración interactiva: el modelo puede proponer tácticas en un bucle de retroalimentación con un verificador Lean, aunque su uso en producción exigiría validar la tasa de alucinación de tácticas.

## Benchmarks y rendimiento

Evaluación en NVIDIA H200 sobre 80 teoremas Lean 4.36.0 Pure-Init retenidos (`max_new_tokens=384`, decodificación greedy, cero axiomas, sin solapamiento dev/test/cal) y WikiText-2 retenido (`64 x 512`).

| Brazo | Alcance de cuantización (400 matrices lineales) | bpw lineal (comp.) | WT2 PPL | Lean 4.36.0 Pass@1 | Retención vs BF16 | `ERR_STATEMENT_TAMPERED` | Bucles de táctica | `mean_first_diff` vs BF16 | Escalado real |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `Arm 0` (V3.2Sleep BF16) | 0 cuantizadas / 400 BF16 | 16,0000 (1,0000x) | 8,4030 | 29/80 (36,25%) | 100,0% | 29 | 1 | ref | 0,00% |
| `Arm D` (MLP-Only + Hone-X 24B 5%) | 192 MLP q / 144 GDN + 64 Attn BF16 | 8,6578 (1,8481x) | 8,5116 | 27/80 (33,75%) | 93,1% | 29 | 0 | 32,81 | 4,79% |
| `Arm B` (MLP-Only autónomo) | 192 MLP q / 144 GDN + 64 Attn BF16 | 8,6578 (1,8481x) | 8,5116 | 23/80 (28,75%) | 79,3% | 35 | 0 | 19,77 | 0,00% |
| `Arm S` (Goedel-Prover-V3 stock MLP-Only) | 192 MLP q / 208 BF16 | 8,6578 (1,8481x) | 8,5394 | 21/80 (26,25%) | 72,4% | 31 | 2 | 13,30 | 0,00% |
| `Arm D_alt` (MLP+Attn + Hone-X 24B 5%) | 256 q / 144 GDN BF16 | 7,9379 (2,0156x) | 8,5216 | 20/80 (25,00%) | 69,0% | 30 | 2 | 23,73 | 4,93% |
| `Arm C` (MLP+Attn autónomo) | 256 q / 144 GDN BF16 | 7,9379 (2,0156x) | 8,5216 | 19/80 (23,75%) | 65,5% | 35 | 0 | 10,16 | 0,00% |
| `Arm A` (All-400 autónomo) | 400 q / 0 BF16 | 5,5625 (2,8764x) | 8,5983 | 19/80 (23,75%) | 65,5% | 37 | 0 | 10,44 | 0,00% |
| `Arm E` (All-400 + Spherical Rescue 10%) | 400 q + 320,25 KiB vectores int8 | 5,5625 (2,8764x) | 8,5983 | 21/80 (26,25%) | 72,4% | 35 | 0 | 9,79 | 9,95% |
| `Arm E_null` (All-400 + Null ortogonal 10%) | 400 q + 320,25 KiB null Haar | 5,5625 (2,8764x) | 8,5983 | 18/80 (22,50%) | 62,1% | 40 | 0 | 9,64 | 9,92% |

El brazo correspondiente a este checkpoint (`Arm D`) alcanza 27/80 (93,1% de BF16) con McNemar exacto bilateral p = 0,7266 frente a BF16, elimina los bucles de táctica (0 frente a 1) y mantiene el mismo número de manipulaciones de enunciado (29). Los vectores de dirección esférica del brazo `Arm E` no se incluyen en el checkpoint, ya que no superaron el umbral preregistrado de +3 teoremas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El checkpoint ocupa 31,47 GB en disco (31,5 GB de tamaño de repositorio) frente a 53,80 GB del BF16; los pesos lineales del backbone suman 26,33 GB con 8,6578 bpw. A esa cifra hay que añadir el coste de la caché KV y las activaciones, no cuantificadas.
- GPU recomendadas: la evaluación se realizó en NVIDIA H200. Por tamaño del checkpoint (31,47 GB) cabría en GPUs con 40 GB o más de VRAM, como A100 80 GB, H100 o H200; para GPUs de 24 GB no se dispone de datos.
- ¿Cabe en GPU de consumo? No se ha verificado. Con 31,47 GB de pesos no cabe en una RTX 4090 (24 GB) sin cuantizar más el modelo; no hay información sobre versiones GGUF o de menor precisión.
- Opciones de despliegue: librería `transformers` (formato safetensors). No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El único dato relacionado es que el 4,79% de los tokens de decodificación requieren escalado a BF16 cuando se usa `Hone-X 24B` al 5%.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 Lean 4.36.0 (80 teoremas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4 (este) | 20,61B | no disponible | 27/80 con Hone-X 5%; 23/80 autónomo | Apache 2.0 | Hugging Face |
| SiliGoedel-V3.2 (BF16, base directo) | no disponible | no disponible | 29/80 | no disponible | Hugging Face |
| Goedel-Prover-V3 (PrincetonPLI, MLP-Only stock) | no disponible | no disponible | 21/80 | no disponible | Hugging Face |
| Goedel-Prover-V3 (BF16, referencia del estudio) | no disponible | no disponible | 29/80 | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de demostración de teoremas Lean 4 en la información proporcionada.

## Limitaciones y advertencias

- El rendimiento del 93,1% (27/80) solo se obtiene con la ruta de escalado BF16 de `Hone-X 24B` al 5%; en modo autónomo el modelo baja a 23/80 (79,3% de BF16). Es un modelo pensado para desplegarse junto a un mecanismo de escalado, no como checkpoint aislado.
- La cuantización selectiva deja en BF16 las 144 matrices GDN y las 64 proyecciones de atención completa, por lo que el ahorro de memoria es menor que el de una cuantización completa (1,8481x frente a 2,8764x).
- Tasa de manipulación de enunciados (`ERR_STATEMENT_TAMPERED`) de 29 sobre 80 en el brazo desplegado, igual que en BF16: el modelo puede alterar el enunciado del teorema en una fracción significativa de las generaciones, lo que exige verificación externa con `leanchecker`.
- El modelo está entrenado y evaluado únicamente en inglés y en Lean 4.36.0; no hay datos de generalización a otras versiones de Lean u otros asistentes de pruebas.
- El checkpoint es solo de texto: se ha eliminado la torre ViT, por lo que no admite entradas de imagen pese a que el modelo base tenga arquitectura multimodal (`image-text-to-text`).
- No se han publicado datos sobre sesgos, tasa de alucinación fuera de Lean, longitud de contexto ni comportamiento en producción.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales del autor ni del modelo base.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; es un checkpoint experimental sin validación de terceros.
- El presupuesto de escalado del 5% se midió sobre un conjunto de 80 teoremas; no hay garantía de que la tasa real de escalado se mantenga en otros dominios.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/SiliGoedel-V3.3-SelectiveGDN-Joint1b46-NVFP4
- Modelo base: https://huggingface.co/PrincetonPLI/Goedel-Prover-V3
- Modelo base intermedio: https://huggingface.co/ahrazzle/SiliGoedel-V3.2
- Dataset de evaluación: https://huggingface.co/datasets/Salesforce/wikitext
