# Joakimpalm-Zen/Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-GGUF

## Resumen

Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-GGUF es una conversión cuantizada en formato GGUF del modelo Kimi-K3.1-Pro de Moonshot AI, publicada por Xyntetik (con cuenta de Hugging Face Joakimpalm-Zen). Se trata de un modelo MoE de 93 capas con 82.432 expertos enrutados, 2,8 TB de parámetros totales y 104.000 millones de parámetros activos por token, acompañado de un borrador especulativo paralelo de 5 capas (DSpark) derivado de Inferact/Kimi-K3.1-Pro-DSpark.

La particularidad de esta conversión es su estrategia de precisión selectiva: mantiene una espina dorsal protegida de capas no enrutadas en Q6_K/Q8_0/BF16/F32 y almacena los expertos enrutados en cápsulas atómicas IQ3_XXS alineadas a sectores de 4.096 bytes, reduciendo el checkpoint de 1,56 TB a 1.093,44 GB repartidos en 25 shards de menos de 46 GB cada uno. El objetivo declarado es que el modelo completo, sin podar, quepa en un único SSD NVMe de 2 TB junto a una estación de trabajo con 16 GB de VRAM y 64 GB de DDR5.

Requiere el motor Xyntetik Runner (arquitectura nativa `kimi`), no siendo compatible con llama.cpp. El modelo está en estado de subida en curso según la propia model card, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer con KDA, LatentMoE y Gated DSA), 93 capas; borrador especulativo DSpark de 5 capas |
| Parametros totales | 2,8 T (82.432 expertos enrutados, 896 expertos por capa en las capas indicadas) |
| Parametros activos | 104 B |
| Longitud de contexto | No disponible (la evaluación de fidelidad usa 2.000 posiciones, sin especificar ventana máxima) |
| Tipos de cuantizacion | Espina protegida Q6_K / Q8_0 / BF16 / F32 + expertos en IQ3_XXS |
| Idiomas soportados | No disponible |
| Licencia | Otra (Kimi K3.1-Pro License, con umbrales MaaS comerciales y atribución en UI) |
| Formato de pesos | GGUF (25 shards multiparte, 1.093,44 GB totales) |
| Vocabulario | 163.840 tokens |
| Dimension de modelo | 7.168 |
| Tamaño de repo | 226,6 GB (repo expuesto; el conjunto completo de shards suma 1.093,44 GB) |

## Arquitectura y entrenamiento

El modelo base combina capas densas y capas MoE con enrutamiento top-16 sobre 896 expertos, e incorpora mecanismos KDA, LatentMoE y Gated DSA (esta última con top-2048). La conversión preserva las 93 capas y los 82.432 expertos enrutados sin poda: la capa 0 es densa con proyección KDA de dimensión 33.792, la capa 1 es KDA LatentMoE de 896 expertos y la capa 3 es Gated DSA LatentMoE con top-2048 y 896 expertos. El checkpoint base deriva de moonshotai/Kimi-K3.1-Pro (commit c51ef0766d2c) y el borrador especulativo DSpark de Inferact/Kimi-K3.1-Pro-DSpark (commit 50f5a10c9385).

La innovación técnica de esta publicación es el contenedor de dos zonas del motor Xyntetik Runner: la Zona 1 almacena de forma contigua 45,88 GiB de espina dorsal no enrutada y el borrador DSpark de 5 capas en Q6_K/Q8_0/BF16/F32; la Zona 2 almacena cápsulas atómicas de expertos IQ3_XXS alineadas a sectores de 4.096 bytes para lectura con O_DIRECT e io_uring. La model card no detalla datos de entrenamiento (número de tokens, composición del dataset ni etapas de RLHF/DPO).

## Capacidades

- Generación de texto en modo base (pipeline text-generation).
- Decodificación especulativa: el borrador DSpark de 5 capas permite predicción especulativa paralela para acelerar la generación.
- Razonamiento de tipo agéntico: la model card reporta tasas de generación superiores en código y tareas agénticas que en prosa, lo que sugiere uso en esos dominios.
- Enrutamiento MoE de alta selectividad (top-16 sobre 896 expertos) con capas Gated DSA top-2048.
- No hay información disponible sobre tool calling, function calling, capacidades multilingües, visión o audio.

## Casos de uso

- Investigación sobre cuantización selectiva: el modelo sirve como banco de pruebas para medir fidelidad de espina protegida más expertos IQ3_XXS frente a referencias en float32, con métricas KL y acuerdo top-1.
- Evaluación de decodificación especulativa: permite probar el efecto del borrador DSpark de 5 capas en latencia y aceptación de tokens sobre un MoE de 2,8 T.
- Ejecución local de modelos de escala fronteriza en hardware de escritorio: con 16 GB de VRAM y 64 GB de DDR5 más un SSD NVMe de 2 TB se puede servir el modelo sin poda, a cambio de 0,67–0,82 tokens por segundo.
- Generación de código y tareas agénticas en entornos con requisitos de residencia de datos, aprovechando que la propia model card reporta mayor velocidad en código/agéntico (0,82 tok/s frente a 0,67 tok/s en prosa).
- Experimentación en pipelines de razonamiento multi-paso con enrutamiento disperso, donde el coste de lectura en disco se amortiza si los expertos calientes se mantienen en RAM (hasta 1,44–2,16 tok/s con cero lecturas de SSD).
- Reproducción y auditoría de inferencias: el ecosistema Xyntetik Runner registra cada ejecución como un recibo, lo que permite trazabilidad de resultados en entornos de evaluación.

## Benchmarks y rendimiento

No hay benchmarks estándar publicados (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye una prueba de fidelidad de la cuantización frente a una referencia eager en PyTorch float32:

| Metrica | Resultado | Objetivo |
|---|---|---|
| KL media (full-vocab-f64, 2.000 posiciones) | 0,018880 | <= 0,05 |
| Acuerdo top-1 con margen (587/597) | 98,32 % | >= 97,0 % |
| Acuerdo top-1 sin margen | 76,75 % | No disponible |
| Posiciones con divergencia >= 1,0 nat | 0 | No disponible |
| Throughput en prosa (RTX 5060 Ti 16 GB + NVMe) | 0,67 tok/s | No disponible |
| Throughput en código/agéntico | 0,82 tok/s | No disponible |
| Throughput con el modelo residente en RAM | 1,44–2,16 tok/s | No disponible |

La prueba se ejecutó sobre una rebanada real de 3 capas (capa 0 densa KDA, capa 1 KDA LatentMoE de 896 expertos, capa 3 Gated DSA top-2048 de 896 expertos) con embeddings de vocabulario 163.840, sobre 4.009 tokens de gold-corpus-2k.txt y posiciones con paso 2.

## Requisitos de hardware

- Almacenamiento: 1.093,44 GB en 25 shards GGUF (menos de 46 GB por archivo); la model card indica que cabe en un único SSD NVMe de 2 TB.
- Memoria: la configuración de referencia es 16 GB de VRAM más 64 GB de DDR5; con el modelo residente en RAM (no cabe completo en 64 GB) se reportan 1,44–2,16 tok/s sin lecturas de disco.
- GPU de referencia: una GeForce RTX 5060 Ti de 16 GB (sm_120) con Ryzen 9 9900X y SSD PCIe 4.0 de 2 TB (~7,3 GB/s en O_DIRECT).
- Ancho de banda efectivo: cada token aceptado requiere la lectura de unos 5,9 GB de cápsulas IQ3_XXS en frío, lo que determina el techo de 0,67–0,82 tok/s (entre 2,4 y 2,9 veces más rápido que el streaming de un checkpoint de 1,56 TB).
- Opciones de despliegue: solo Xyntetik Runner (archivo binario GGUF en C para CPU, CUDA y Metal, rama feat/kimi-20toks, commit aaf46b21e263). No es compatible con llama.cpp; no hay información sobre soporte en vLLM, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-GGUF | 2,8 T totales / 104 B activos | No disponible | GGUF (25 shards, 1.093,44 GB) | Kimi K3.1-Pro License | Hugging Face, subida en curso |
| moonshotai/Kimi-K3.1-Pro | 2,8 T totales / 104 B activos (83432 expertos sin poda en esta conversión) | No disponible | Checkpoint de 1,56 TB | Kimi K3.1-Pro License | Hugging Face |
| Inferact/Kimi-K3.1-Pro-DSpark | Borrador especulativo de 5 capas | No disponible | No disponible | Kimi K3.1-Pro License | Hugging Face |

No hay datos de benchmarks comparativos frente a otros modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Estado de la publicación: la model card indica que la subida de los 25 shards está en curso; recomienda no descargar hasta que aparezcan SHA256SUMS y evaluation.json en la raíz del repositorio.
- No compatible con llama.cpp: depende de un motor específico (Xyntetik Runner) con layout de contenedor propio, lo que limita la portabilidad.
- Rendimiento muy bajo en inferencia en frío: 0,67–0,82 tokens por segundo con el hardware de referencia, limitado por el ancho de banda de lectura del SSD.
- La prueba de fidelidad cubre solo una rebanada de 3 capas sobre 93 y 2.000 posiciones; no hay validación equivalente sobre el modelo completo.
- El acuerdo top-1 sin margen de decisión es del 76,75 %, sensiblemente inferior al 98,32 % con margen, lo que indica divergencias en predicciones de baja confianza.
- Licencia restrictiva: la Kimi K3.1-Pro License incluye umbrales para uso comercial como servicio (Model-as-a-Service) y requisitos de atribución en interfaz de usuario.
- Riesgo de alucinación, sesgos y cobertura de idiomas no documentados en la información disponible.
- El repositorio muestra 0 descargas y 0 likes: no hay evidencia comunitaria de uso en producción.
- El tamaño de repo expuesto (226,6 GB) no coincide con el total declarado de shards (1.093,44 GB), coherente con una subida todavía incompleta.
- Atribución obligatoria: copyright 2026 Moonshot AI; la conversión debe distribuirse bajo la misma licencia y con la atribución indicada.

## Enlaces

- Hugging Face: https://huggingface.co/Joakimpalm-Zen/Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-GGUF
- Modelo base principal: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/tree/c51ef0766d2cef8b78c972f97710245f9866c939
- Borrador especulativo: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark/tree/50f5a10c9385fb9a225c534dda8f7a1f5ae87110
- Motor Xyntetik Runner: https://github.com/Joakimpalm-Zen/xyntetik-runner
- Licencia: https://huggingface.co/Joakimpalm-Zen/Kimi-K3.1-Pro-Q6K-IQ3XXS-DSpark-GGUF/blob/main/LICENSE.md
- Web del proyecto: https://xyntetik.com
- Evidencias de mediciones: https://xyntetik.com/evidence/
- Organización en Hugging Face: https://huggingface.co/Xyntetik
