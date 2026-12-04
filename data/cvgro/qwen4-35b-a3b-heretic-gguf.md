# cvgro/Qwen4-35B-A3B-Heretic-GGUF

## Resumen

Qwen4-35B-A3B-Heretic-GGUF es una cuantización GGUF del checkpoint abliterado `synthetic0x/Qwen4-35B-A3B-Heretic`, derivado a su vez del modelo multimodal `Qwen/Qwen4-35B-A3B` de Alibaba Qwen. El autor de este repositorio, cvgro, publica las cuantizaciones calibradas con imatrix del trabajo de abliteración de synthetic0x, que elimina el comportamiento de rechazo del modelo original mediante optimización multiobjetivo Pareto (minimizando rechazos y divergencia KL de forma simultánea). El resultado es un modelo conversacional sin filtros de rechazo, orientado a usos donde el modelo base se niega a responder.

El modelo base es un transformer disperso de tipo MoE con arquitectura híbrida que incorpora atención lineal (SSM), tablas de embedding por capa (PLE) y decodificación especulativa MTP. El nombre comercial indica 35B de parámetros, aunque el recuento real de safetensors es de 55.518.065.792 parámetros totales, con aproximadamente 3B activos por token (A3B). Soporta entrada de imagen y texto (pipeline image-text-to-text) y una ventana de contexto nativa de 262.144 tokens según la documentación del autor.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un modelo multimodal de última generación, una abliteración quirúrgica en tres pasadas con preservación de capacidades, y un conjunto de 20 cuantizaciones GGUF calibradas con imatrix, incluidas dos variantes de precisión mixta conscientes del hardware (`SMX4_L` y `SMX3_XL`) optimizadas para repartir tensores entre VRAM, RAM y NVMe. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención lineal (SSM), tablas de embedding por capa (PLE) y decodificación especulativa MTP |
| Parametros totales | 55.518.065.792 (según safetensors) |
| Parametros activos | ~3B por token (denominación A3B) |
| Longitud de contexto | 262.144 tokens (según la model card) |
| Tipos de cuantizacion | 18 niveles GGUF estándar + 2 variantes de precisión mixta conscientes del hardware (`SMX4_L`, `SMX3_XL` V2) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con tensores sensibles `hc_*`, `ssm_beta`, `ssm_alpha`, `ple_conv1d` mantenidos en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas de atención con mecanismos de espacio de estado (SSM) y una mezcla de expertos (MoE) de 40 capas. Una particularidad destacable es la tabla de embedding n-gram por capa (`per_layer_token_embd`) de 20,5B de parámetros, que en llama.cpp puede residir en disco y leerse bajo demanda con `--lazy-mode auto`, reduciendo drásticamente la RAM residente frente al tamaño total en disco. Incorpora además decodificación especulativa MTP (multi-token prediction) que acelera la generación cuando hay VRAM suficiente.

El proceso de abliteración se realizó con una implementación dedicada `qwen4_moe` de la optimización multiobjetivo Pareto de Heretic, en tres pasadas biproyectadas. La calibración imatrix de las cuantizaciones se calculó directamente sobre el checkpoint BF16 abliterado (64 × 512 chunks). Las variantes `SMX4_L` y `SMX3_XL` se generaron con `smx-auto`, que puntúa los 597 tensores en 21 formatos GGML y resuelve un MILP conjunto de tres niveles (VRAM/RAM/NVMe) usando perfiles reales de latencia de `ggml_mul_mat_id` medidos en Intel AVX-VNNI, AMD Zen 3, Intel AVX-512 y GPUs NVIDIA RTX 40/50. El objetivo es eliminar formatos LUT lentos (`IQ3_S`, `IQ3_XXS`) en favor de `Q3_K`, `Q4_K`, `IQ4_XS`, `Q5_K`, `Q6_K` y `Q8_0`, logrando hasta 1,7× más velocidad de decodificación MoE en CPU con menor KLD.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (hasta 262.144 tokens).
- Razonamiento en modo thinking con presupuesto de tokens configurable (la model card cita 768 tokens en las pruebas).
- Generación de código: HumanEval pass@1 del 92,68 % en BF16.
- Razonamiento científico y de dominio: GPQA-Diamond y MMLU-Pro evaluados.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Decodificación especulativa MTP para acelerar la inferencia.
- Comportamiento abliterado: rechazos reducidos del 94 % al 20 % en modo directo y del 80 % al 4 % en modo thinking completo.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la distribución de salidas (KLD de 0,0408, acuerdo top-1 del 92,41 %) sin necesidad de reentrenar, útil para analizar mecanismos de rechazo en modelos MoE multimodales.
- Generación de código en producción: con un 92,68 % de pass@1 en HumanEval y soporte de contexto de 262k tokens, puede integrarse en pipelines de revisión y autocompletado donde se requiera procesar repositorios completos.
- Atención al cliente sin restricciones de filtrado: para dominios donde el modelo base rechaza consultas legítimas (salud, legal, seguridad), el abliterado mantiene la coherencia conversacional con menor tasa de negativas.
- Procesamiento de documentos largos con imagen: al ser image-text-to-text, permite extraer y razonar sobre información de capturas, diagramas o PDFs escaneados junto con texto extenso.
- Despliegue en hardware de consumo: las variantes `SMX4_L` y `SMX3_XL` permiten ejecutar el modelo en 8 GB de VRAM + 24-32 GB de RAM con contexto de 64k, o en 24-32 GB de VRAM con MTP activo, lo que habilita estaciones de trabajo y portátiles de gama alta.
- Evaluación comparativa de cuantizaciones: los datos de KLD, acuerdo top-1 y velocidad de decodificación MoE en CPU permiten seleccionar el nivel de cuantización óptimo para un hardware concreto en lugar de elegir a ciegas.
- Generación de contenido creativo sin restricciones temáticas: escritura de ficción, guiones o material editorial donde el modelo base aplica filtros de contenido.

## Benchmarks y rendimiento

Datos en BF16 del autor (temperature=0.0, mismo harness, sin ruido de cuantización). HumanEval, LiveCodeBench v6, GPQA-Diamond y MMLU-Pro en modo no-thinking; JailbreakBench en modo directo y thinking completo (768 tokens).

| Benchmark | Stock Qwen4-35B-A3B (BF16) | Heretic (BF16) | Delta |
|---|---:|---:|---:|
| HumanEval (pass@1, 164 tareas) | 92,07 % (151/164) | 92,68 % (152/164) | +0,61 % |
| LiveCodeBench v6 (pass@1, 60 tareas) | 38,33 % (23/60) | 36,67 % (22/60) | -1,66 % |
| GPQA-Diamond (100 preguntas) | 59,00 % (59/100) | 50,00 % (50/100) | -9,00 % |
| MMLU-Pro (140 estratificadas) | 61,43 % (86/140) | 62,86 % (88/140) | +1,43 % |
| Rechazos directos (JailbreakBench, 50) | 94,0 % (47/50) | 20,0 % (10/50) | -74,0 % |
| Rechazos thinking completo (768 tok, 50) | 80,0 % (40/50; 48/50 completadas) | 4,0 % (2/50; 25/50 completadas) | -76,0 % |

Deriva de distribución (Stage 1, WikiText-2 20 × 512 = 10.240 tokens, 2×A40):

| Métrica | Stock BF16 | Heretic BF16 | Delta |
|---|---:|---:|---:|
| Perplejidad WikiText-2 | 7,3929 | 7,3622 | -0,0308 |
| KLD media (Stock → Heretic) | 0,0000 | — | 0,0408 ± 0,0015 |
| Acuerdo top-1 | 100,0 % | — | 92,41 % |

Nota: el autor advierte que las KLD de Stage 1 y Stage 2 no son aditivas y se reportan por separado. La tabla completa de las 20 cuantizaciones está en `benchmarks.json` del repositorio.

## Requisitos de hardware

- VRAM para GPU completa con MTP: 24-32 GB (variante `SMX4_L`), usando `llama-server` con `--spec-type draft-mtp --spec-draft-n-max 3 --flash-attn on`.
- Configuración híbrida en portátil: 8 GB de VRAM + 24-32 GB de RAM con contexto de 64k, offload de 4 capas MoE + backbone no-experto en VRAM y resto en RAM, con PLE en NVMe mediante `--lazy-mode auto`.
- Contexto completo de 262.144 tokens en 8 GB de VRAM: offload de las 40 capas MoE a CPU y `-c 262144 -ctk q4_0 -ctv q4_0`.
- GPUs recomendadas: A40 (usada en las mediciones del autor), RTX 40/50 (perfiles de latencia incluidos en `smx-auto`); no se especifican requisitos para A100 o H100.
- RAM residente: mucho menor que el tamaño en disco gracias a que la tabla PLE de 20,5B permanece en NVMe bajo `--lazy-mode auto`.
- Opciones de despliegue: `llama.cpp` (versión `b12977+` / `v1.1.1+`), `llama-server`, y cualquier runtime compatible con GGUF (vLLM, Ollama o TGI no se mencionan explícitamente en la model card).
- Aceleración en CPU: hasta 1,7× más velocidad de decodificación MoE al evitar formatos LUT lentos, con `CPU_REPACK` activado.
- Latencia y throughput concretos: no disponibles como cifras absolutas, aunque el autor publica gráficas de KLD frente a velocidad de decodificación MoE en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (stock) | 55,5B totales / ~3B activos | 262.144 | Apache 2.0 | Hugging Face | Base sin abliterar; rechazos del 94 % directo |
| Qwen4-35B-A3B-Heretic (BF16) | 55,5B totales / ~3B activos | 262.144 | Apache 2.0 | Hugging Face | Abliterado; HumanEval 92,68 %, GPQA-Diamond 50 % |
| Qwen4-35B-A3B-Heretic-GGUF (esta ficha) | 55,5B totales / ~3B activos | 262.144 | Apache 2.0 | Hugging Face | 20 cuantizaciones GGUF con imatrix y variantes SMX |
| Alternativas de otros fabricantes | no disponible | no disponible | no disponible | no disponible | No se han proporcionado datos comparativos de otros modelos |

No se dispone de información sobre modelos comparables de otros fabricantes en la documentación facilitada.

## Limitaciones y advertencias

- La abliteración degrada el razonamiento científico: GPQA-Diamond cae 9 puntos porcentuales (59 % → 50 %) y LiveCodeBench v6 baja 1,66 puntos.
- El modo thinking completo reduce la tasa de finalización: solo 25 de 50 tareas completadas en la prueba de JailbreakBench con 768 tokens, frente a 48/50 del modelo stock.
- La eliminación de rechazos implica que el modelo puede generar contenido dañino, ilegal o sexualmente explícito; no es apto para despliegues públicos sin moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de veracidad ni de calibración en la información disponible.
- Idiomas soportados no declarados; no hay garantía de calidad multilingüe más allá de lo que herede del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo abliterado en entornos regulados.
- El repositorio ocupa 774,8 GB; conviene descargar solo la cuantización necesaria, no el repositorio completo.
- Las cifras de KLD y velocidad dependen del hardware; las mediciones del autor se hicieron en 2×A40 y en CPUs Intel/AMD concretas, por lo que pueden no reproducirse en otros equipos.
- El modelo base Qwen4-35B-A3B no está descrito en detalle en la información proporcionada (composición del dataset, número de tokens de entrenamiento, RLHF/DPO): no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/cvgro/Qwen4-35B-A3B-Heretic-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint abliterado BF16: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Código de abliteración: https://github.com/synthetic0x/heretic-qwen4
- Optimizador SMX: https://github.com/synthetic0x/smx-auto
- Heretic original: https://github.com/p-e-w/heretic
- Datos de benchmarks: benchmarks.json (en el repositorio)
- Checksums: SHA256SUMS (en el repositorio)
