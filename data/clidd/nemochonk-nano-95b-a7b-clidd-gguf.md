# CLIDD/NemoChonk-Nano-95B-A7B-Clidd-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Clidd-GGUF es una cuantizacion GGUF del modelo NemoChonk-Nano-95B-A7B-Preview de Mistral (identificado en la model card como Mistral 5 Nano), publicada por el usuario CLIDD en Hugging Face. Se trata de una variante optimizada para el motor propietario Clidd y Clidd Studio, una plataforma francesa de IA privada orientada a empresas. El modelo base es un Mixture of Experts (MoE) de 98.492.739.727 parametros totales, con aproximadamente 7.000 millones activos por token (denotado por el sufijo A7B).

La particularidad de esta ficha es que combina dos estrategias de compresion: los expertos del MoE permanecen en el formato oficial de Mistral (MXFP4), mientras que el resto del modelo (atencion, capas comunes y cabeza de salida) pasa de BF16 a Q5_K_M, calibrado con un corpus variado en frances e ingles mediante imatrix. El resultado ocupa 53,5 GB frente a los 59,9 GB de la version oficial, con una mejora declarada del 30% en velocidad de escritura respecto a llama.cpp original en 8 bits y un 8% adicional en Q5_K_M con el motor Clidd.

Es relevante ahora porque muestra una tendencia creciente: cuantizaciones hibridas especializadas por componente del modelo, que preservan la precision en los expertos (donde reside la mayor parte de los parametros) y comprimen agresivamente las capas densas, manteniendo la fidelidad funcional con ahorros de memoria y mejoras de throughput. No obstante, su uso requiere un motor especifico (Clidd) que soporte la arquitectura `nemochonk`, lo que limita su portabilidad fuera de ese ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, arquitectura `nemochonk` |
| Parametros totales | 98.492.739.727 (98,5 B) |
| Parametros activos | ~7 B (denotado A7B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M en capas densas (atencion, comunes, cabeza de salida) + MXFP4 en expertos; proyector de imagen BF16 |
| Idiomas soportados | no disponible (calibracion en frances e ingles) |
| Licencia | mistral-5-ecosystem-open-weight-license (reproducida en LICENSE.md) |
| Formato de pesos | GGUF (con archivo auxiliar mmproj BF16 para vision) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Mistral con 98,5 mil millones de parametros totales y aproximadamente 7 mil millones activos por token, lo que lo situa en la categoria de modelos de gran capacidad con coste de inferencia de un modelo de 7B. La arquitectura se denomina `nemochonk` en el motor Clidd. Los expertos se distribuyen en formato MXFP4 (float de 4 bits con escala compartida), el formato oficial de Mistral para este modelo, mientras que las capas densas (mecanismo de atencion, componentes comunes y cabeza de salida) se almacenan en Q5_K_M tras cuantizacion con imatrix.

La cuantizacion se calibro sobre un corpus variado en frances e ingles. Segun la model card, la fidelidad respecto a la version oficial medida sobre texto fuera del corpus de calibracion es alta: coincidencia del primer token en el 89% de los casos y divergencia media de 0,045. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. El proyector de imagen (`mmproj-NemoChonk-Nano-95B-A7B-Clidd-BF16.gguf`) es el de la version oficial, sin cambios, lo que indica que el modelo base tiene capacidad multimodal de vision.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Razonamiento y resolucion de problemas, propio de un MoE de gran escala con 7B activos.
- Generacion de codigo: la model card reporta HumanEval+ de 129 sobre 164 y MBPP+ de 264 sobre 373, medidos sin muestreo aleatorio.
- Capacidad multimodal de vision mediante el proyector de imagen BF16 incluido.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la calibracion se hizo en frances e ingles, lo que sugiere soporte al menos para esos dos idiomas.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Compatibilidad con endpoints: el tag `endpoints_compatible` indica que puede servirse en la infraestructura de Inference Endpoints de Hugging Face.

## Casos de uso

- Despliegue empresarial privado en el ecosistema Clidd: el modelo esta disenado para Clidd Studio y el motor Clidd, con cache de expertos en GPU. Encaja en escenarios de IA soberana francesa para pymes y pmi que requieren procesamiento local de datos sensibles sin salida a la nube.
- Generacion de codigo asistida en produccion: con HumanEval+ de 129/164 y MBPP+ de 264/373, es adecuado para autocompletado, generacion de funciones y revision de codigo en pipelines internos, siempre que se ejecute sobre el motor compatible.
- Analisis de documentos con vision: el proyector de imagen BF16 permite extraer informacion de capturas, formularios o diagramas en flujos de digitalizacion documental.
- Atencion al cliente automatizada multilingue: la calibracion en frances e ingles y el formato conversacional lo hacen apto para asistentes de primer nivel en empresas francoparlanas, con la ventaja de un coste de inferencia de modelo 7B.
- Razonamiento sobre datos de negocio en lenguaje natural: la plataforma Clidd expone aplicaciones de planificacion, seguimiento de materia y encours interrogables en lenguaje natural; el modelo actua como motor de razonamiento sobre esas consultas.
- Prototipado rapido de agentes especializados: el tag `endpoints_compatible` y el formato GGUF permiten servir el modelo en infraestructura de endpoints para construir agentes verticales sin entrenamiento adicional.
- Evaluacion comparativa de cuantizaciones: como referencia tecnica para estudiar el impacto de cuantizar solo capas densas frente a cuantizar expertos, gracias a las metricas de fidelidad publicadas (89% de coincidencia en primer token, divergencia 0,045).

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| HumanEval+ | 129 / 164 | Sin muestreo aleatorio (greedy) |
| MBPP+ | 264 / 373 | Sin muestreo aleatorio (greedy) |
| Fidelidad vs. version oficial | 89% coincidencia en primer token; divergencia media 0,045 | Texto fuera del corpus de calibracion |
| Velocidad de escritura | +30% vs. llama.cpp original en 8 bits; +8% adicional en Q5_K_M con motor Clidd | Declarado por el autor |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 56,9 GB y el modelo cuantizado 53,5 GB; con cache KV y overhead del motor, se recomienda al menos 64 GB de VRAM para carga completa en GPU. El motor Clidd mantiene el cache de expertos en la tarjeta, por lo que no es posible offloading parcial de expertos a CPU.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU (2x RTX 4090 24 GB no son suficientes por el tamano total; se necesitarian al menos 3x 24 GB o una GPU de 48-80 GB).
- Cabe en consumer GPU: no en una sola GPU de consumo; el modelo completo requiere 53,5 GB, por encima de los 24 GB de una RTX 4090. Podria ejecutarse en configuraciones multi-GPU de consumo con suficiente VRAM agregada, siempre que el motor Clidd lo soporte.
- Opciones de despliegue: motor Clidd (obligatorio segun la model card, arquitectura `nemochonk`); llama.cpp original solo para la version oficial, no para esta variante Clidd; vLLM, Ollama y TGI no estan confirmados como compatibles.
- Latencia y throughput: no disponibles en cifras absolutas; solo se reportan mejoras relativas de velocidad de escritura (+30% y +8%) frente a la version oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Clidd-GGUF | 98,5 B totales / ~7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | GGUF hibrido (Q5_K_M + MXFP4) | Hugging Face, requiere motor Clidd |
| NemoChonk-Nano-95B-A7B-Preview (oficial Mistral) | 98,5 B totales / ~7 B activos | no disponible | mistral-5-ecosystem-open-weight-license | BF16 + MXFP4 | Hugging Face, llama.cpp original |
| Modelos MoE de ~100B con ~7B activos de otros proveedores | ~100 B / ~7 B activos | variable | variable | variable | variable |

La comparativa directa mas relevante es con la version oficial del modelo base: misma arquitectura y licencia, pero la variante Clidd reduce el peso de 59,9 GB a 53,5 GB y mejora la velocidad de escritura a costa de requerir un motor propietario. No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para una comparacion numerica.

## Limitaciones y advertencias

- Dependencia de motor propietario: el modelo exige el motor Clidd con arquitectura `nemochonk`; no funciona con llama.cpp estandar, lo que limita la portabilidad y ata el despliegue al ecosistema Clidd.
- Restricciones de licencia: la Mistral 5 Ecosystem Open-Weight License puede imponer condiciones al uso comercial, redistribucion o despliegue en productos derivados; es necesario revisar LICENSE.md antes de uso en produccion.
- Riesgo de alucinacion: como todo modelo generativo de gran escala, puede producir contenido plausible pero incorrecto; no se han publicado evaluaciones de factualidad.
- Idiomas: solo se confirma calibracion en frances e ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Contexto: no se ha publicado la longitud de ventana, lo que impide planificar aplicaciones que dependan de contexto largo.
- Sesgos: no se han documentado sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- Fidelidad imperfecta: la cuantizacion introduce divergencias (89% de coincidencia en primer token, divergencia media 0,045), por lo que en tareas sensibles a la precision exacta conviene validar frente a la version oficial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso en produccion ni informes independientes de rendimiento.
- La model card esta redactada en frances y no detalla el proceso de entrenamiento del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/CLIDD/NemoChonk-Nano-95B-A7B-Clidd-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Clidd (plataforma): https://www.clidd.com/
- Clidd IA: https://www.clidd.com/clidd-ia
- Clidd (acceso): https://app.clidd.com/
- Clidd en LinkedIn: https://fr.linkedin.com/company/clidd
- Ficha empresarial CLIDD (Pappers): https://www.pappers.fr/entreprise/clidd-930859921
