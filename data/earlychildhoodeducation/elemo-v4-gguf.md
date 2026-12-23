# Earlychildhoodeducation/EleMo-V4-GGUF

## Resumen

EleMo-V4 (Elementary Pedagogical Model) es la cuarta generacion del modelo de la Community Edition de EleMo, desarrollado por el proyecto Earlychildhoodeducation / KI-Insel (KITA DIGITAL) para asistencia pedagogica en educacion infantil temprana. El modelo esta especializado en la generacion de "learning stories" (relatos de aprendizaje) al estilo de Margaret Carr: convierte notas de observacion de educadores en cartas personalizadas dirigidas al nino, con reglas estrictas de fidelidad a la observacion.

Tecnicamente, EleMo-V4 mantiene la base de entrenamiento curada de EleMo-V3 pero sustituye el backbone Qwen 3 por la arquitectura **Qwen 4 MoE** (`Qwen4-2026-12-08`), con 55.518.065.792 parametros totales en pesos. Esta publicacion proporciona las cuantizaciones GGUF oficiales (`Q8_0`, `Q6_K`, `Q4_K_M`, `Q3_K_M`) para inferencia local con llama.cpp, orientadas a despliegues con privacidad y soberania de datos ("sovereign-ai", "privacy-focused") en entornos educativos.

Su relevancia actual radica en que combina un modelo MoE de gran tamano con cuantizaciones ejecutables en hardware local, bajo una licencia comunitaria especifica (EleMo Community License 1.0) y con soporte para cuatro idiomas (aleman, ingles, frances y espanol), lo que lo hace apto para instituciones educativas europeas con requisitos de proteccion de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen 4 MoE, `qwen4exp`, pre-tokenizer `qwen4`) |
| Parametros totales | 55.518.065.792 (~55,5 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K, Q4_K_M, Q3_K_M |
| Idiomas soportados | aleman (de), ingles (en), frances (fr), espanol (es) |
| Licencia | elemo-community-license-1.0 (licencia personalizada, no open source) |
| Formato de pesos | GGUF (base 16-bit en MLX: EleMo-V4-MLX) |
| Tamano del repositorio | 173,5 GB |
| Tamano por cuantizacion | Q8_0: 59,1 GB · Q6_K: 50,6 GB · Q4_K_M: 35,4 GB · Q3_K_M: 28,4 GB |
| Pipeline | text-generation |
| Libreria | gguf (llama.cpp) |

## Arquitectura y entrenamiento

EleMo-V4 emplea un backbone de tipo Mixture of Experts (MoE) denominado `Qwen4-2026-12-08`, con arquitectura `qwen4exp` y pre-tokenizer `qwen4`. El modelo parte de la misma base de entrenamiento curada para educacion infantil temprana que EleMo-V3, pero actualiza el modelo subyacente de Qwen 3 a Qwen 4 MoE. El numero total de parametros en pesos es de 55.518.065.792, aunque el numero de parametros activos por token no se detalla en la informacion disponible.

El entrenamiento se orienta a una tarea muy concreta: transformar notas de observacion pedagogica en relatos de aprendizaje personalizados, con instrucciones explicitas de fidelidad a la observacion ("Beobachtungstreue"), mitigacion de sesgos y respeto a las citas literales del nino. La model card recomienda desactivar el modo de razonamiento (etiquetas think) mediante `reasoning_effort="off"` o `enable_thinking=False` para el flujo de learning stories. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto conversacional con plantilla de chat estandar (`system`, `user`, `assistant`).
- Redaccion pedagogica especializada: creacion de learning stories como cartas directas al nino, siguiendo el enfoque de Margaret Carr.
- Fidelidad a la observacion: el modelo esta entrenado para no inventar hechos, emociones ni intenciones no observadas.
- Correccion linguistica de notas: corrige errores ortograficos y gramaticales sin alterar el significado.
- Preservacion de citas literales del nino, incluso en otros idiomas, sin corregir su gramatica infantil.
- Capacidades multilingues en aleman, ingles, frances y espanol.
- Modo de razonamiento configurable (etiquetas think), recomendado desactivar para el flujo pedagogico.
- Soporte de plantilla de chat conversacional compatible con endpoints.
- No se documentan capacidades de vision, audio, tool calling ni uso como agente multi-paso.

## Casos de uso

- **Generacion de learning stories en guarderias y escuelas infantiles**: el educador introduce notas de observacion en el bloque `<beobachtungsdaten>` y el modelo produce una carta personalizada al nino respetando la fidelidad a lo observado, lo que reduce el tiempo de redaccion documental sin inventar desarrollo no observado.
- **Documentacion pedagogica con privacidad de datos**: al ejecutarse en local via GGUF y llama.cpp, las observaciones de menores no salen del centro educativo, cumpliendo requisitos de proteccion de datos y soberania ("sovereign-ai", "privacy-focused").
- **Formacion de educadores**: uso del modelo como asistente de escritura en cursos de introduccion (KI-Insel / KITA DIGITAL Akademie) para practicar la redaccion de relatos de aprendizaje con retroalimentacion inmediata.
- **Mitigacion de sesgos en evaluacion infantil**: el system prompt y el entrenamiento enfatizan evitar juicios de desarrollo no fundamentados, comparaciones y pausas de "logro" no observadas, util para auditar y estandarizar la documentacion.
- **Traduccion y adaptacion multilingue de informes**: el soporte de de/en/fr/es permite generar relatos en la lengua del centro o de las familias a partir de notas en otro idioma, preservando las citas literales del nino.
- **Investigacion sobre transicion educativa**: los tags "transition-research" e "inclusion" indican uso en proyectos de investigacion sobre transiciones entre etapas y practicas inclusivas, donde se necesita un modelo local y auditable.
- **Integracion en flujos de documentacion del centro**: mediante plantilla de chat y API compatible con endpoints, puede conectarse a herramientas internas de gestion pedagogica para estandarizar el formato de los informes.

## Benchmarks y rendimiento

La model card solo reporta una evaluacion propia para la cuantizacion Q6_K: **7,70/10**. El resto de cuantizaciones (Q8_0, Q4_K_M, Q3_K_M) figuran como "not separately evaluated". No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | Estado de evaluacion |
|---|---|---|
| Q8_0 | 59,1 GB | No evaluada por separado |
| Q6_K | 50,6 GB | Evaluada: 7,70/10 |
| Q4_K_M | 35,4 GB | No evaluada por separado |
| Q3_K_M | 28,4 GB | No evaluada por separado |

## Requisitos de hardware

- **VRAM/RAM estimada para inferencia**: el tamano en disco no equivale al requisito de RAM; hay que anadir memoria para runtime, caches, contexto y sistema operativo. Como referencia, Q3_K_M ocupa 28,4 GB y Q8_0 59,1 GB en disco.
- **GPU recomendadas**: no disponible (no se publican mediciones comparativas de velocidad ni memoria).
- **Consumer GPU**: no hay datos verificados; por el tamano de los ficheros (28,4-59,1 GB), las cuantizaciones mas bajas podrian requerir GPUs de gama alta o configuraciones con RAM del sistema abundante.
- **Opciones de despliegue**: llama.cpp con build actualizado que soporte `qwen4exp` (Unsloth o upstream reciente); LM Studio y binarios antiguos de llama.cpp pueden fallar con `unknown pre-tokenizer type: 'qwen4'`.
- **Latencia y throughput**: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la informacion proporcionada. Como referencia estructural, se compara con su propio modelo base y generacion anterior:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EleMo-V4-GGUF (este) | 55,5 B (MoE) | no disponible | EleMo Community License 1.0 | GGUF (Q8_0, Q6_K, Q4_K_M, Q3_K_M) |
| EleMo-V4-MLX | no disponible (base 16-bit) | no disponible | EleMo Community License 1.0 | MLX |
| EleMo-V3 | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativa con modelos de proposito general (p. ej. Qwen 4 base) en la informacion proporcionada.

## Limitaciones y advertencias

- **Licencia no open source**: la EleMo Community License 1.0 es una licencia personalizada; el uso permitido se restringe a los ficheros designados expresamente y no equivale a codigo abierto. Revisar `LICENSE.md` antes de uso comercial o institucional.
- **Riesgo de alucinacion pedagogica**: aunque el modelo esta entrenado para la fidelidad a la observacion, puede generar detalles no observados si el prompt no refuerza las reglas; se recomienda usar el system prompt oficial.
- **Compatibilidad de runtime**: requiere una build actualizada de llama.cpp que soporte `qwen4exp` y el pre-tokenizer `qwen4`; versiones antiguas o LM Studio pueden fallar.
- **Contexto e idiomas**: no se documenta la longitud de contexto; el soporte se limita a de, en, fr y es.
- **Evaluacion limitada**: solo la cuantizacion Q6_K tiene evaluacion publicada (7,70/10); el resto no esta evaluada por separado.
- **Requisitos de memoria elevados**: los ficheros GGUF van de 28,4 a 59,1 GB, lo que exige hardware con memoria abundante; no hay mediciones de latencia ni throughput.
- **Modo de razonamiento**: la recomendacion de desactivar las etiquetas think no es un valor por defecto verificado en runtime; debe configurarse explicitamente.
- **Sesgos**: el modelo declara mitigacion de sesgos como objetivo, pero no se publican evaluaciones de sesgo independientes.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF
- Modelo base 16-bit MLX: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-MLX
- Licencia: https://huggingface.co/Earlychildhoodeducation/EleMo-V4-GGUF/blob/main/LICENSE.md
- Licensing Hub: https://huggingface.co/spaces/Earlychildhoodeducation/License
- Proyecto EleMo: https://ki-insel.de/elemo/
- Curso de introduccion gratuito: https://ki-insel.de/kurse/elemo-community/
- KITA DIGITAL Akademie: https://ki-insel.de/ki-fortbildungen-kita/
- DOI: https://doi.org/10.57967/hf/12679
