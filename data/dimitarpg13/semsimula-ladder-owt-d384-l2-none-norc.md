# dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc

## Resumen

`semsimula-ladder-owt-d384-l2-none-norc` es un modelo de lenguaje experimental de tipo "conservative language model" desarrollado por el usuario `dimitarpg13` dentro de la línea de investigación SemSimula. No es un transformer: carece de bloque de atención y se formula como un modelo basado en energía con potencial escalar, mecánica lagrangiana y geometría riemanniana (geodésicas de Riemann y métrica de Jacobi). Tiene 384 dimensiones de modelo y 2 capas (d=384, L=2), entrenado sobre OpenWebText con un presupuesto de 532.480.000 tokens.

Forma parte de una "escalera" (ladder) pre-registrada de cinco brazos que se diferencian en exactamente un mecanismo cada uno, con el objetivo de aislar componentes por construcción. Este brazo concreto es el **control conservativo puro**: elimina el mecanismo de Fock (la ruta registro-a-token). El autor lo publica como control emparejado de la Generación 2 y lo marca explícitamente como **obsoleto/superado** por la Generación 3.

Su relevancia es metodológica más que de producto: sirve para estudiar si arquitecturas no-transformer basadas en potenciales conservativos pueden competir con GPT-2 bajo el mismo presupuesto de tokens. El modelo declara una perplejidad de validación de 87,93 (frente a 49,81 del GPT-2 emparejado), aunque el autor retira la interpretación de estas cifras como "precio de la conservatividad" tras descubrir un problema de gradientes desconectados (*gradient starvation*) que corrigió en modelos posteriores.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No-transformer; modelo de lenguaje conservativo basado en energía con potencial escalar anisótropo gaussiano, formulación lagrangiana y geodésicas riemannianas (métrica de Jacobi); sin bloque de atención; espacio de Fock (PARFLM); integrador BAOAB y dinámica de campo de flujos (cfc) |
| Parametros totales | No disponible (repo de 0,6 GB, d=384, L=2) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (las evaluaciones se realizan a block 512) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (library_name: pytorch); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

El modelo es un "conservative language model" (*fully-conservative*) que modela la dinámica del texto en un espacio de estados de Fock (PARFLM) mediante un potencial escalar. Las fuerzas que actúan sobre el estado se derivan como gradiente de dicho potencial, lo que impone conservatividad al mecanismo. El potencial empleado es un potencial gaussiano anisótropo y la integración temporal utiliza el esquema BAOAB, propio de dinámicas de Langevin, con métrica de Jacobi y geodésicas riemannianas. En este brazo concreto se desactiva el mecanismo de Fock, es decir, la ruta directa de registro a token.

El entrenamiento usa OpenWebText (cada brazo de la escalera ve exactamente 532.480.000 tokens: 32.500 pasos × 32 × 512 tokens), con el mismo corpus, tokenizador y lotes de validación para todos los brazos, de modo que las diferencias en perplejidad aislan diferencias de mecanismo y no de presupuesto. No se registra el uso de RLHF ni DPO. Un detalle fundamental y documentado por el autor: en toda esta colección de Generación 2 las fuentes del potencial se entrenaron *detached*, de modo que ningún gradiente llegaba a tokens anteriores por esos canales (el denominado *gradient starvation*). Al reentrenar con gradientes vivos en la Generación 3, la perplejidad de este brazo mejora de 87,93 a 57,76.

## Capacidades

- Generación de texto en inglés, con pipeline `text-generation`.
- No dispone de bloque de atención ni de mecanismo de auto-atención; el modelado de contexto se delega en la dinámica conservativa.
- Sin capacidades declaradas de visión, audio o multimodalidad.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; solo inglés.
- Modo de razonamiento (*thinking*): no disponible.

## Casos de uso

- Investigación de arquitecturas no-transformer: este modelo actúa como control de referencia para medir el coste de desactivar el mecanismo de Fock dentro de la escalera de ablación, comparando siempre bajo presupuesto de tokens idéntico.
- Estudios de ablación reproducible: sirve para replicar mediciones de perplejidad bajo el convenio de fuentes desconectadas y contrastarlas con los modelos de Generación 3 con gradientes vivos.
- Análisis de modelos basados en energía: permite estudiar empíricamente cómo se comporta un potencial escalar anisótropo sin ruta de registro a token en una tarea de predicción de siguiente token.
- Benchmark metodológico de problemas de gradiente: su pareja de métricas (87,93 desconectado frente a 57,76 con gradientes vivos) lo convierte en un caso concreto para ilustrar el *gradient starvation* en modelos físicos.
- Referencia para replicación científica: con licencia CC-BY-4.0 y pesos PyTorch de 0,6 GB, es adecuado como artefacto de cita y replicación en publicaciones sobre modelos conservativos.
- Prototipado en entornos de investigación con recursos limitados: el tamaño del repo (0,6 GB) permite cargarlo en GPUs de gama media para inspección de mecanismos y sondas de gradiente.
- No se recomienda para producción: la model card lo marca como superseded y su perplejidad es muy superior a la del baseline GPT-2 emparejado.

## Benchmarks y rendimiento

Los datos que se muestran a continuación son los declarados por el autor en el `model-index` y en la model card (no verificados, `verified: false`).

| Modelo / brazo | Mecanismo eliminado | Perplejidad de validación (OpenWebText, block 512) | Vs GPT-2 |
|---|---|---:|---:|
| GPT-2 baseline emparejado | arquitectura de referencia | 49,81 | 1,000× |
| Fock-PARFLM, campo de intercambio activo (`attention`) | el transformer | 63,51 | 1,275× |
| Fock-PARFLM, campo de intercambio como potencial (`attention_potential`) | parte no conservativa del campo | 80,90 | 1,624× |
| Fock-PARFLM, sin campo de intercambio (`no-exchange`) | campo de intercambio | 66,98 | 1,345× |
| **semsimula-ladder-owt-d384-l2-none-norc** (este modelo) | mecanismo de Fock (ruta registro-a-token) | **87,93** | 1,765× |

La métrica de este modelo es la "Validation perplexity at block 512, settled (mean of the last three 500-step evals at block 512)". El autor retira la lectura de esta diferencia como "precio de la conservatividad" o "precio del mecanismo de Fock", y publica valores de las versiones con gradientes vivos (Generación 3): 57,76 para este brazo, 53,12 para `no-exchange` y 54,21 para `attention_potential` con todas las rutas vivas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con d=384, L=2 y un repo de 0,6 GB, la huella en memoria es pequeña, pero no se documenta el presupuesto real de inferencia del integrador BAOAB.
- GPU recomendadas: no disponible.
- Capacidad de ejecución en GPU de consumo: previsiblemente sí por tamaño de repo, aunque no está documentado; el requisito real depende del coste de integración de la dinámica.
- Opciones de despliegue: biblioteca PyTorch (no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; al no ser un transformer con atención, el soporte de estos motores no está garantizado).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Perplejidad (OpenWebText, block 512) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-2 baseline emparejado (`semsimula-ladder-owt-d384-l2-gpt2-matched`) | Transformer | No disponible (eval a 512) | 49,81 | No disponible | Hugging Face |
| Fock-PARFLM `attention` (`semsimula-ladder-owt-d384-l2-attention`) | No-transformer, campo de intercambio | No disponible | 63,51 | No disponible | Hugging Face |
| Fock-PARFLM `none` (`semsimula-ladder-owt-d384-l2-none`) | No-transformer, sin campo de intercambio | No disponible | 66,98 | No disponible | Hugging Face |
| semsimula-ladder-owt-d384-l2-none-norc | No-transformer conservativo, sin Fock | No disponible | 87,93 | CC-BY-4.0 | Hugging Face |
| Generación 3 `live-owt-d384-l2-none-norc` | No-transformer conservativo, gradientes vivos | No disponible | 57,76 | No disponible | Hugging Face |

Todos los brazos comparten corpus (OpenWebText), tokenizador, lotes de validación y presupuesto de 532.480.000 tokens, por lo que la comparativa interna es directa. No se dispone de comparativas con modelos externos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como **superseded** (Generación 2 de 3); el autor recomienda usar la colección de Generación 3 con gradientes vivos.
- Las métricas principales se obtuvieron con las fuentes del potencial *detached*; la interpretación de la perplejidad como coste de un mecanismo está retirada por el propio autor.
- Perplejidad muy alta (87,93) frente al GPT-2 emparejado (49,81), lo que lo hace inadecuado para aplicaciones reales de generación.
- Solo entrenado y declarado en inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación: no evaluado; al ser un modelo de investigación de baja calidad de lenguaje, el riesgo es alto y desconocido.
- Sesgos conocidos: no documentados formalmente; hereda los sesgos del corpus OpenWebText.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero no hay garantía ni soporte.
- Al no ser un transformer, no encaja en flujos estándar de serving (vLLM/TGI) y no se documenta cuantización ni optimizaciones de inferencia.
- Artefacto de investigación con 372 descargas y 0 *likes*; no hay evidencia de mantenimiento activo más allá de la actualización del repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none-norc
- Brazo `attention`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention
- Brazo `attention_potential`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential
- Brazo `attention_potential` con sonda de gradiente: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-attention-potential-rglive
- Brazo `no-exchange`: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-none
- Baseline GPT-2 emparejado: https://huggingface.co/dimitarpg13/semsimula-ladder-owt-d384-l2-gpt2-matched
- Generación 3, `live` con campo de intercambio: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-attention-potential
- Generación 3, `live` `none`: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none
- Generación 3, `live` `none-norc`: https://huggingface.co/dimitarpg13/semsimula-ladder-live-owt-d384-l2-none-norc
- Colección Generación 3: https://huggingface.co/collections/dimitarpg13/semantic-simulation-gen-3-cfc-baoab-live-gradients-6abf371ea3c83f127057020c
- Nota de investigación *Gradient Starvation Investigation*: https://github.com/dimitarpg13/semsimula-paper/blob/main/companion_notes/Gradient_Starvation_Investigation.md
- Dataset OpenWebText: https://huggingface.co/datasets/Skylion007/openwebtext
