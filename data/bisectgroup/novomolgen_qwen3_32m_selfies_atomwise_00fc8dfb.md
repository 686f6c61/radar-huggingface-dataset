# bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_00fc8dfb

## Resumen

NovoMolGen es un modelo de lenguaje quimico preentrenado de la familia `qwen3` desarrollado por el grupo Bisect, orientado a la generacion de moleculas mediante representacion SELFIES (cadenas de texto que codifican estructuras moleculares de forma robusta). El checkpoint concreto, `NovoMolGen_qwen3_32m_selfies_atomwise_00fc8dfb`, tiene 33.715.200 parametros y una anchura de modelo (`d_model`) de 384, lo que lo situa en la categoria de modelos pequenos (32M) aptos para entrenamiento e inferencia en hardware modesto.

El modelo se entrena bajo la parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, una tecnica que permite escalar hiperparametros de forma consistente al cambiar el tamano del modelo. Esta disenado como punto de partida (pretrained) para tareas de generacion molecular, probablemente afinable para objetivos especificos como diseno de farmacos, optimizacion de propiedades o generacion condicionada.

Su relevancia radica en que aplica arquitecturas transformer modernas tipo Qwen3 a un dominio cientifico concreto (quimica) con un modelo ligero y de licencia Apache 2.0, lo que facilita su uso en pipelines de investigacion y en entornos con recursos limitados. No obstante, la informacion publicada es escasa: no hay datos de benchmarks, idiomas ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (causal LM) |
| Parametros totales | 33.715.200 (33,7 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de dominio quimico, no de lenguaje natural) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint emplea una arquitectura transformer causal de la familia Qwen3, con `d_model = 384` y aproximadamente 33,7 millones de parametros. Se entrenó bajo parametrizacion muP (maximal-update parameterization) con anchura base `d_base = 384`, lo que implica que la capa de salida (readout) debe escalarse con el multiplicador `logit_mult = 384 / d_model`. Para este checkpoint concreto, `d_model = 384`, por lo que `logit_mult = 1`; sin embargo, la model card advierte explicitamente de que no se debe muestrear directamente con `AutoModelForCausalLM` sin aplicar el multiplicador muP, ya que en anchuras distintas la temperatura efectiva de los logits seria incorrecta. Se recomienda cargar el modelo mediante `load_novomolgen`, que instala automaticamente el hook de escalado de readout.

La representacion de entrada son cadenas SELFIES (Self-Referencing Embedded Strings), un formato de texto que codifica moleculas de manera que cualquier secuencia generada es quimicamente valida. El sufijo `atomwise` sugiere un esquema de tokenizacion o entrenamiento a nivel de atomo. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla si hubo decodificacion especulativa u otras optimizaciones de inferencia.

## Capacidades

- Generacion de moleculas en formato SELFIES a partir de prompts o condiciones.
- Modelo de dominio quimico: no es un modelo de lenguaje natural generalista.
- Entrenamiento bajo muP que facilita el escalado de hiperparametros a otros tamanos de la familia NovoMolGen.
- Punto de partida (pretrained) para fine-tuning en tareas de diseno molecular.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingues ni modos de pensamiento (thinking).
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Generacion de moleculas candidatas para cribado virtual: el modelo puede muestrear cadenas SELFIES validas que se convierten a estructuras moleculares para su evaluacion posterior con docking o simulacion.
- Fine-tuning para diseno de farmacos: al ser un checkpoint pretrained pequeno (33,7 M), puede afinarse con datasets especificos de moleculas bioactivas en una sola GPU consumer.
- Optimizacion de propiedades moleculares: mediante fine-tuning condicionado (por ejemplo, con prompts que codifiquen propiedades objetivo) se pueden generar moleculas con caracteristicas deseadas como solubilidad o peso molecular.
- Aumento de datos para quimioinformatica: generacion de moleculas sinteticas para ampliar datasets de entrenamiento de modelos predictivos de propiedades.
- Exploracion de espacio quimico en investigacion: muestreo de regiones del espacio de moleculas validas para descubrir scaffolds novedosos.
- Educacion y prototipado: modelo ligero que cabe en hardware modesto, util para demostrar pipelines de generacion molecular en cursos o entornos de investigacion con recursos limitados.
- Integracion en pipelines de TGI: el tag `text-generation-inference` y `endpoints_compatible` indica compatibilidad con despliegue via TGI, util para servir el modelo como API en un flujo de descubrimiento de farmacos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 33,7 M de parametros, en precision FP16 ocupa aproximadamente 67 MB de pesos; en FP32, unos 135 MB. La VRAM total depende del contexto y del batch, pero es muy baja (tipicamente menos de 1 GB).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es mas que suficiente; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: `transformers` (cargando via `load_novomolgen`), text-generation-inference (TGI) segun los tags del Hub. No se documenta soporte explicito de llama.cpp, Ollama ni vLLM, aunque al ser un transformer estandar podria ser compatible con conversiones.
- Latencia y throughput estimados: no disponible. Dado el tamano reducido, se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la misma categoria (modelos de lenguaje quimico basados en SELFIES con arquitectura Qwen3 y entrenamiento muP). La informacion proporcionada no incluye alternativas ni datos de rendimiento que permitan una comparacion rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NovoMolGen_qwen3_32m_selfies_atomwise | 33,7 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo de dominio quimico, los sesgos estarian en la distribucion del dataset de entrenamiento (no documentado).
- Riesgo de alucinacion: en generacion molecular, el riesgo se traduce en moleculas validas sintacticamente (SELFIES garantiza validez) pero quimicamente inviables o no deseadas; no hay evaluacion publicada de calidad.
- Limitaciones de contexto o idioma: no se documenta la longitud de contexto; el modelo no es multilingue en el sentido de lenguaje natural, sino que opera sobre representaciones SELFIES.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; no hay restricciones adicionales documentadas.
- Caveat critico de produccion: es obligatorio aplicar el multiplicador muP de readout (`logit_mult = 384 / d_model`) o cargar via `load_novomolgen`; muestrear directamente con `AutoModelForCausalLM` puede producir logits con temperatura efectiva incorrecta en anchuras distintas de 384.
- Informacion muy escasa: no hay datos de entrenamiento, benchmarks, contexto ni evaluacion de calidad; el checkpoint tiene 0 descargas y 0 likes en el Hub, lo que sugiere que es un artefacto de investigacion reciente o poco validado por la comunidad.
- Fecha de creacion en el Hub: 2026-12-16, lo que indica un lanzamiento muy reciente; no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/bisectgroup/NovoMolGen_qwen3_32m_selfies_atomwise_00fc8dfb
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
