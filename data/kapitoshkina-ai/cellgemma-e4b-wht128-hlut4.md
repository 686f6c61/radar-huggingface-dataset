# kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4

## Resumen

CellGemma-E4B-WHT128-HLUT4 es un ajuste fino (fine-tune) del modelo google/cellgemma-e4b, derivado a su vez de google/gemma-4-E4B-it, publicado por el usuario kapitoshkina-ai en Hugging Face. El modelo se presenta como una variante especializada en biología de células individuales (single-cell), transcriptómica y predicción de perturbaciones, con un enfoque declarado en biología traslacional (reumatología, oftalmología, uveítis). El repositorio ocupa 11,7 GB y se distribuye en formato safetensors en precisión bf16, con la etiqueta adicional de cuantización WHT128-HLUT4.

La model card describe un trabajo de análisis computacional sobre 225.113 células humanas primarias procedentes de tres cohortes (GSE160097/ImmPort SDY1777, GSE194315 y GSE178833), combinado con 1.152 aristas de la kinoma AlphaFold de EMBL-EBI y 1.472 rollouts de inferencia en BF16 sobre hardware Tenstorrent Blackhole P150A. El autor declara cumplimiento de múltiples normativas ISO y de privacidad de California (zero-egress, zero-PII), así como firmas stateless NIST FIPS 205 SLH-DSA.

Es relevante ahora porque propone un caso de uso muy específico: aplicar un modelo de lenguaje de la familia Gemma 4, de tamaño "E4B" (efectivo ~4B), a tareas de predicción de perturbaciones y análisis transcriptómico, con énfasis en despliegue en hardware alternativo (AMD gfx906, Tenstorrent Blackhole, TPU v6e/v5e). La información pública disponible sobre arquitectura, entrenamiento y benchmarks es muy limitada más allá de lo que declara la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4_text`; derivado de google/cellgemma-e4b y google/gemma-4-E4B-it) |
| Parametros totales | no disponible (denominacion "E4B" en el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos publicados); etiqueta `wht128-hlut4` (cuantizacion WHT128-HLUT4 declarada) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. El identificador de arquitectura en las etiquetas de Hugging Face es `gemma4_text`, y el modelo se declara como ajuste fino de `google/cellgemma-e4b` y `google/gemma-4-E4B-it`. La nomenclatura "E4B" sugiere un modelo de la familia Gemma 4 con aproximadamente 4.000 millones de parametros efectivos, pero no se confirma en la documentacion disponible si se trata de un modelo denso o de mezcla de expertos.

Respecto al entrenamiento, la model card no detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La etiqueta `minimal-soup` sugiere una fusion de pesos (model soup), pero no se aportan hiperparametros ni detalles del procedimiento. El autor describe el uso de cuantizacion WHT128-HLUT4 (transformada de Walsh-Hadamard de 128 puntos con tablas de busqueda de 4 bits) y menciona despliegue en ROCm/HIP sobre gfx906, Tenstorrent Blackhole P150A con SRAM HiFi4, y TPU v6e/v5e con Pallas. Tambien se cita un componente en C++17 bare-metal y firmas NIST FIPS 205 SLH-DSA, aunque no se especifica como afectan al entrenamiento del modelo.

## Capacidades

- Generacion de texto (pipeline declarado: `text-generation`).
- Analisis de datos de celula individual y transcriptomica (etiquetas `single-cell`, `transcriptomics`).
- Prediccion de perturbaciones biologicas (`perturbation-prediction`, `perturbation-biology`).
- Razonamiento cientifico orientado a biologia traslacional (`science-skills`).
- Capacidades de cuantizacion y despliegue en hardware heterogeneo (gfx906, Blackhole P150A, TPU v6e/v5e).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de expresion genica en celulas individuales: el modelo puede procesar datos transcriptomicos agregados por cluster (por ejemplo, los 36 clusters / 3.745 filas descritos en la model card) para identificar patrones de expresion diferencial entre cohortes de pacientes.
- Prediccion de perturbaciones farmacologicas: aplicable a la simulacion de respuestas celulares a tratamientos (metotrexato, anti-TNF, golimumab) a partir de perfiles de expresion, tal como se describe en los rollouts de la model card.
- Investigacion en enfermedades autoinmunes: analisis comparativo de poblaciones de celulas T reguladoras (Treg) entre artritis idiopatica juvenil, espondilitis anquilosante axial y uveitis anterior, con foco en genes purinergicos (ENTPD1, ADORA2A, ATIC, TYMS).
- Integracion de datos multi-omicos: combinacion de datos CITE-seq (ARN + proteinas de superficie) con anotaciones de kinoma AlphaFold para modelar vias de senalizacion (por ejemplo, ADORA2A -> GRK2).
- Despliegue en entornos con requisitos regulatorios estrictos: el autor declara cumplimiento de ISO 13485, ISO 14971, IEC 62304 y normativas de privacidad de California, lo que lo hace candidato para pipelines de investigacion clinica con requisitos de trazabilidad.
- Inferencia en hardware no convencional: el modelo esta etiquetado para ejecucion en AMD gfx906, Tenstorrent Blackhole P150A y TPU v6e/v5e, lo que permite desplegarlo en infraestructura heterogenea sin depender exclusivamente de GPU NVIDIA.
- Procesamiento con requisitos de zero-egress y zero-PII: adecuado para entornos donde los datos no pueden salir del perimetro local, segun las etiquetas declaradas por el autor.

## Benchmarks y rendimiento

La model card no presenta resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.). Los unicos datos numericos publicados son metricas internas del analisis biologico y de la concordancia de rollouts:

| Metrica declarada | Valor |
|---|---|
| Rollouts BF16 en 2x Blackhole P150A | 1.472 rollouts, 23 perturbaciones |
| Tokens generados en los rollouts | 748.321 tokens a 115,4 tok/s |
| Correlacion media (mean_r) | 0,990489 |
| Repetibilidad ISO 5725-2 (s_r) | 0,002446 |
| J4 | 0,917981 |
| VRAM AMD consumida | 0 B |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio pesa 11,7 GB en safetensors bf16, lo que sugiere que la inferencia en bf16 requiere del orden de 10-12 GB de memoria, aunque no se confirma en la documentacion.
- GPU recomendadas: el autor etiqueta explicitamente AMD gfx906 (ROCm/HIP), Tenstorrent Blackhole P150A (con SRAM HiFi4) y Google Cloud TPU v6e/v5e (Pallas). No se mencionan GPU NVIDIA concretas.
- Cabe en consumer GPU: no confirmado. Con 11,7 GB de pesos en bf16, encajaria en GPUs consumer de 16 GB o mas (por ejemplo, RTX 4080/4090) si la arquitectura y el runtime lo permiten, pero no hay datos que lo verifiquen.
- Opciones de despliegue: el autor cita ROCm/HIP (gfx906), Tenstorrent (Blackhole P150A), TPU con Pallas y un componente en C++17 bare-metal. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 115,4 tok/s declarados en los rollouts BF16 sobre 2x Blackhole P150A, con 748.321 tokens generados en 1.472 rollouts.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| CellGemma-E4B-WHT128-HLUT4 | no disponible ("E4B") | no disponible | Apache 2.0 | Hugging Face (kapitoshkina-ai) | Fine-tune de google/cellgemma-e4b; especializado en single-cell y perturbaciones |
| google/cellgemma-e4b | no disponible | no disponible | no disponible | Hugging Face (google) | Modelo base declarado por el autor |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Hugging Face (google) | Modelo base instruct declarado por el autor |

No se dispone de datos suficientes para comparar rendimiento, contexto o parametros con alternativas de la misma categoria. Los modelos comparables mas directos son los dos modelos base declarados, pero no se aportan metricas comparativas en la informacion disponible.

## Limitaciones y advertencias

- La model card esta redactada en un registro muy tecnico y con numerosas afirmaciones de cumplimiento normativo (ISO 27001, ISO 42001, ISO 13485, ISO 14971, IEC 62304, NIST FIPS 205, normativas de California) que no van acompanadas de certificaciones o auditorias verificables en la informacion proporcionada.
- El modelo se presenta como "non-device research software" y el propio autor indica que la gestion clinica final recae exclusivamente en el medico tratante; no debe usarse como dispositivo medico sin las validaciones correspondientes.
- Riesgo de alucinacion: no evaluado en la informacion disponible. Al tratarse de un modelo de lenguaje aplicado a datos biologicos, existe riesgo de generar asociaciones genicas o mecanisticas no respaldadas por evidencia.
- Sesgos conocidos: no disponibles. Los datos proceden de cohortes especificas (GSE160097, GSE194315, GSE178833) con poblaciones y patologias concretas, lo que puede limitar la generalizacion.
- Limitaciones de contexto o idioma: no disponibles. No se especifican idiomas soportados ni longitud de contexto.
- Restricciones de licencia: la licencia declarada es Apache 2.0, pero la model card menciona que los JSON upstream de AlphaFold con licencia CC BY-NC 4.0 se mantienen fuera de los arboles git Apache-2.0; conviene revisar la compatibilidad si se reutilizan esos datos.
- Caveats para produccion: no hay benchmarks estandar publicados, no se detalla el procedimiento de entrenamiento ni el dataset, y las metricas declaradas (mean_r = 0,990489, J4 = 0,917981) proceden de evaluaciones internas del autor sin validacion independiente.
- La cuantizacion WHT128-HLUT4 y el despliegue en hardware no convencional (Tenstorrent, TPU con Pallas, C++17 bare-metal) pueden requerir toolchains y runtimes especificos no estandarizados.

## Enlaces

- Hugging Face: https://huggingface.co/kapitoshkina-ai/CellGemma-E4B-WHT128-HLUT4
- Modelo base declarado: https://huggingface.co/google/cellgemma-e4b (referencia por identificador; no se aporta URL verificada en la informacion)
- Modelo base declarado: https://huggingface.co/google/gemma-4-E4B-it (referencia por identificador; no se aporta URL verificada en la informacion)
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
