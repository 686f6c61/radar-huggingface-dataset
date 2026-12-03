# Hanlard/ProtScribe-SFT

## Resumen

ProtScribe-SFT es un modelo de 9.475 millones de parametros (9,47B) desarrollado por Hanlard, resultado de un ajuste fino supervisado (SFT) sobre el backbone Qwen3.5-9B. Su proposito es convertir una descripcion en lenguaje natural de una funcion proteica deseada en una secuencia de aminoacidos valida. Forma parte de la trayectoria de entrenamiento descrita en el preprint "Toward Bounded Recursive Self-Improvement in Protein Design" (bioRxiv, diciembre de 2026) y es uno de los cuatro checkpoints publicados de la misma trayectoria.

El modelo se inicializa desde ProtScribe-CPT (pretraining continuado sobre un corpus anotado automaticamente de unos 60.000 millones de tokens) y se entrena con supervision filtrada por verificador: para cada punto de conocimiento se muestrean N candidatos, se conserva el mejor segun el verificador ProTrek (Best@N) y se escribe el par como supervision SFT, apuntando al 30% de puntos de conocimiento mas debiles. El resultado es el checkpoint con mayor recuperacion media de InterPro (78,11%) de todo el benchmark ProteinArena, ademas de la mayor tasa de secuencias validas (100,00% con filtrado).

Es relevante ahora porque demuestra que un modelo de lenguaje generalista de 9B puede adaptarse a generacion de secuencias cientificas con verifier-grounded training, superando en recuperacion funcional a referencias como Claude Opus 5 (0813) en la tarea de diseno condicionado por descripcion. La licencia Apache 2.0 y el formato estandar de transformers facilitan su evaluacion e integracion en pipelines de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), checkpoint vision-language completo (`Qwen3_5ForConditionalGeneration`) con solo la ruta de lenguaje entrenada |
| Parametros totales | 9.475.349.744 (9,47B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (entrenamiento con secuencias empaquetadas de 16.384 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, 18,9 GB en disco) |

## Arquitectura y entrenamiento

El modelo es un checkpoint completo de Qwen3.5 vision-language (`Qwen3_5ForConditionalGeneration`), aunque solo la ruta de lenguaje se entrena para diseno de proteinas. Se carga con `AutoModelForImageTextToText` (o con vLLM usando `language_model_only=True` para servicio); la clase text-only `AutoModelForCausalLM` no coincide con los prefijos de pesos almacenados. El repositorio incluye `chat_template.jinja` para el formato conversacional.

El entrenamiento parte de ProtScribe-CPT y aplica SFT sobre disenos filtrados por el verificador ProTrek (Best@N). Se seleccionan los pares apuntando al 30% de puntos de conocimiento con peor tasa de secuencias validas y recuperacion de InterPro. Hiperparametros: learning rate 5e-5, batch size 64, secuencias empaquetadas de 16.384 tokens (Tabla 3 del paper); esta release es el checkpoint de 950 pasos. La trayectoria completa consta de cuatro etapas: pretraining continuado (~60B tokens), SFT, RL condicionado por recuperacion (RL-Stage1) y RL composicional (RL-Stage2), cada una publicada como repositorio independiente.

## Capacidades

- Generacion de secuencias de proteinas a partir de descripciones funcionales en vocabulario InterPro/GO (dominios, familias, superfamilias, funciones biologicas).
- Generacion de texto conversacional de un solo turno (single-turn chat) para la tarea de diseno.
- Razonamiento sobre restricciones funcionales multiples dentro de un mismo prompt (p. ej., dominio + clasificacion estructural + funcion).
- Salida de secuencias de aminoacidos en mayusculas del alfabeto estandar de 20 aminoacidos, con longitud entre 1 y 1024 residuos (criterio de validez del benchmark).
- Capacidad de generar pools de candidatos para cribado computacional posterior (plegamiento con ESMFold/AlphaFold, scoring con ProTrek).
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: hereda la ruta de vision del backbone Qwen3.5, pero no se entrena para vision; thinking mode no disponible en la informacion.

## Casos de uso

- Diseno condicionado de proteinas: dado un prompt con vocabulario InterPro/GO (p. ej., "Domain(s): Kazal domain for biological function; Structurally classified within Kazal domain superfamily"), el modelo devuelve una secuencia candidata. Adecuado porque es exactamente la distribucion de entrenamiento y su tasa de validez es del 100% con filtrado.
- Generacion de pools de candidatos para cribado computacional: producir diez candidatos por prompt a temperatura 0,6 / top-p 0,95 con `max_tokens=2048`, plegarlos con ESMFold y puntuarlos con ProTrek o un pipeline de anotacion. El modelo esta optimizado para este flujo Best@N.
- Anotacion funcional inversa asistida: usar el modelo como generador de hipotesis de secuencias que cumplan una anotacion InterPro dada, para contrastar con bases de datos existentes y medir novedad de secuencia.
- Investigacion en bucles de entrenamiento con verificador: servir como checkpoint SFT de referencia para estudiar el efecto del curriculum (CPT -> SFT -> RL) en generacion de secuencias cientificas, comparando con ProtScribe-CPT y las etapas RL.
- Filtrado y priorizacion de disenos en pipelines bioinformaticos: integrar el modelo en un pipeline que genere candidatos y aplique filtros de validez (alfabeto de 20 aminoacidos, longitud 1-1024), novedad y recuperacion de InterPro antes de cualquier analisis estructural.
- Evaluacion comparativa de modelos generativos en biologia: usar el checkpoint como linea base SFT en ProteinArena (870 prompts, diez candidatos por prompt) frente a modelos generalistas como Claude Opus 5 (0813).
- Generacion de secuencias con restricciones estructurales: prompts que combinen dominio funcional y clasificacion estructural (superfamilia homologa) para obtener candidatos con pLDDT razonable (77,69 en el benchmark).

## Benchmarks y rendimiento

Metricas de la model card en ProteinArena design-track (870 prompts, diez candidatos por prompt, temperatura 0,6 / top-p 0,95, `max_tokens=2048`; validez contra alfabeto de 20 aminoacidos con 1 <= |x| <= 1024, pLDDT de ESMFold, recuperacion de InterPro con InterProScan, novedad de secuencia dura):

| Modelo / etapa | ProTrek val. reward (x100) | SR | Rep5 | pLDDT | InterPro | Novelty |
|---|---|---|---|---|---|---|
| ProtScribe-CPT | +3,23 a +7,01 sobre base | 93,07 | 0,46 | 78,35 | 69,66 | 27,67 |
| **ProtScribe-SFT** | **14,92** | **100,00** | 0,56 | 77,69 | **78,11** | 29,29 |
| ProtScribe-RL-Stage1 | 23,74 | 99,89 | 0,66 | 71,19 | 68,09 | 34,01 |
| ProtScribe-RL-Stage2 | 29,18 | ~99 | no disponible | 75,8 (grupo dificil) | no disponible | no disponible |
| Referencia: datos de laboratorio | 28,44 | no disponible | no disponible | no disponible | no disponible | no disponible |
| Referencia: Claude Opus 5 (0813) | 25,24 | 79,89 | 1,12 | 76,23 | 75,90 | 34,05 |

ProtScribe-SFT presenta la mejor recuperacion media de InterPro del benchmark (78,11%, +2,21 puntos sobre Claude Opus 5), la mayor tasa de secuencias validas (100,00% con filtrado) y el mayor pLDDT de las etapas posteriores al CPT (77,69).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 19 GB en bf16 (pesos de 18,9 GB mas overhead de activaciones y cache KV); no se publican cifras de cuantizacion.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para servicio en bf16 con margen; RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con poco margen para contexto largo.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, no documentada por el autor.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` y `device_map="auto"`; vLLM con `language_model_only=True` para servicio. `AutoModelForCausalLM` no es compatible con los prefijos de pesos.
- Latencia y throughput: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterPro (ProteinArena) | ProTrek reward (x100) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ProtScribe-SFT | 9,47B | no disponible | 78,11 | 14,92 | Apache 2.0 | Hugging Face |
| ProtScribe-RL-Stage2 | 9,47B (misma trayectoria) | no disponible | no disponible | 29,18 | Apache 2.0 | Hugging Face |
| Claude Opus 5 (0813) | no disponible | no disponible | 75,90 | 25,24 | propietaria | API |
| Datos de laboratorio (referencia) | no aplica | no aplica | no disponible | 28,44 | no aplica | no aplica |

La comparacion relevante es interna a la trayectoria ProtScribe: el checkpoint SFT maximiza recuperacion funcional (InterPro) y validez, mientras que las etapas RL priorizan la recompensa ProTrek y la novedad a costa de pLDDT e InterPro. Frente a Claude Opus 5, el SFT supera la recuperacion de InterPro pero queda por debajo en recompensa ProTrek y en novedad.

## Limitaciones y advertencias

- No apto para uso clinico, terapeutico, relevante para bioseguridad ni para laboratorio humedo sin revision independiente; no sustituye la caracterizacion experimental.
- Solo ingles declarado; los prompts deben usar el vocabulario InterPro/GO de los datos de entrenamiento para funcionar bien.
- Riesgo de alucinacion: las secuencias generadas pueden ser validas sintacticamente pero no plegarse ni cumplir la funcion descrita; el propio autor recomienda filtrado con ESMFold/AlphaFold, ProTrek y anotacion.
- Tasa de validez del 100% reportada solo con filtrado; sin filtrado la cifra puede ser inferior.
- Ventana de contexto no documentada; el entrenamiento usa secuencias empaquetadas de 16.384 tokens, lo que no garantiza ese contexto en inferencia.
- El backbone es vision-language pero la ruta de vision no se entrena; no debe esperarse capacidad de vision util.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las advertencias de bioseguridad del autor siguen aplicando.
- Checkpoint SFT con menor recompensa ProTrek (14,92) que las etapas RL posteriores (hasta 29,18); para maximizar calidad de diseno puede ser preferible ProtScribe-RL-Stage2.
- Sin datos publicados de latencia, throughput ni cuantizacion; el despliegue en produccion requiere validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hanlard/ProtScribe-SFT
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Checkpoint CPT: https://huggingface.co/Hanlard/ProtScribe-CPT
- Checkpoint RL etapa 1: https://huggingface.co/Hanlard/ProtScribe-RL-Stage1
- Checkpoint RL etapa 2: https://huggingface.co/Hanlard/ProtScribe-RL-Stage2
- Coleccion ProtScribe: https://huggingface.co/collections/Hanlard/protscribe-9b-protein-design-6b10f41faeef5d8f199d549d
- Preprint bioRxiv: https://www.biorxiv.org/content/10.64898/2026.12.01.770703v1
- DOI: https://doi.org/10.64898/2026.12.01.770703
