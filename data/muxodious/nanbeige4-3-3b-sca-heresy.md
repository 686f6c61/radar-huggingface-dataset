# MuXodious/Nanbeige4.3-3B-SCA-heresy

## Resumen

Nanbeige4.3-3B-SCA-heresy es una variante "decensored" (abliterated) del modelo Nanbeige4.3-3B, un LLM de 3B parametros desarrollado por Nanbeige. La modificacion la firma el usuario MuXodious y se ha generado con la herramienta Heretic v2.2.0.dev0 aplicando Sparse Column Abliteration (SCA), una tecnica que elimina selectivamente direcciones de representacion asociadas a rechazos sin reentrenar los pesos.

El objetivo es reducir drasticamente la tasa de negativas del modelo original (de 97/101 a 5/101 en el conjunto de evaluacion del autor) manteniendo una divergencia KL de 0.0301 respecto al modelo base, lo que indica que el comportamiento general se preserva en gran medida. El modelo conserva la arquitectura y el entrenamiento del Nanbeige4.3-3B original, con 4.169.800.704 parametros segun los metadatos del Hub y un repo de 8.4 GB en safetensors.

Es relevante para quienes necesitan un modelo pequeno (3B) sin filtros de rechazo para investigacion, generacion creativa o pipelines donde las negativas del modelo base resultan un cuello de botella, aunque su uso en produccion exige auditoria propia por la ausencia de salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B; detalles de capas no disponibles) |
| Parametros totales | 4.169.800.704 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/otras no publicadas) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tune derivado de Nanbeige/Nanbeige4.3-3B mediante Sparse Column Abliteration (SCA) con Heretic v2.2.0.dev0. La ablacion se aplica sobre columnas concretas dentro de una ventana de capas (window_start 6, window_end 17), con una fraccion de 0.0007, alpha 9.86, window_lo 0.30, window_hi 0.76 y un presupuesto de 995 columnas (las 995 seleccionadas). La politica empleada es "benign-aware".

No se dispone de informacion sobre el numero de tokens de entrenamiento del modelo base, la composicion de su dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones de arquitectura especificas del base mas alla de tratarse de un transformer de 3B. La modificacion SCA no reentrena pesos: interviene selectivamente en representaciones internas para suprimir la direccion de rechazo, lo que explica la baja divergencia KL (0.0301) frente al original.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento y respuesta a instrucciones generales heredadas del modelo base.
- Soporte de agentes y flujos multi-paso (el tag "agent" figura en la model card).
- Reduccion drastica de rechazos: 5/101 frente a 97/101 del modelo original en el conjunto de evaluacion del autor.
- Capacidad de seguir instrucciones sin salvaguardas de contenido (comportamiento "uncensored"/"decensored").
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar como la ablacion selectiva de direcciones de rechazo afecta al comportamiento sin reentrenar, comparando directamente con el base mediante la divergencia KL reportada (0.0301).
- Generacion creativa sin filtros: escritura de ficcion, dialogos o guiones donde el modelo base rechaza temas sensibles; el modelo mantiene el idioma y el estilo del original con solo 995 columnas modificadas.
- Evaluacion comparativa de tecnicas de abliteration: sirve como referencia reproducible de SCA con parametros publicados (alpha 9.86, fraction 0.0007, ventana de capas 6-17) para contrastar con otras variantes abliterated.
- Pipelines de agentes en entornos controlados: al conservar el tag "agent" y el comportamiento del base, puede integrarse en flujos multi-paso donde las negativas interrumpen la tarea, siempre con supervision humana.
- Red teaming y pruebas de robustez: util para generar respuestas que un modelo alineado bloquearia y medir la eficacia de filtros externos o clasificadores de contenido.
- Despliegue en hardware modesto para experimentacion: con ~4.17B parametros y pesos safetensors de 8.4 GB, cabe en GPUs consumer de gama alta (por ejemplo RTX 4090 de 24 GB) en precision completa o cuantizado, aunque no se publican recetas de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son la tasa de rechazos, la divergencia KL y PIQA para varias configuraciones de la busqueda de Heretic:

| Metrica | Este modelo (trial 93) | Modelo original |
|---|---|---|
| Refusals | 5/101 | 97/101 |
| KL divergence | 0.0301 | 0 (por definicion) |
| PIQA acc | 0.7067 | 0.7024 |
| PIQA acc_norm | 0.7307 | 0.7252 |

Otros trials de la busqueda muestran PIQA acc entre 0.7057 y 0.7062 y acc_norm entre 0.7269 y 0.7318, con tasas de rechazo de 6/101 a 23/101 y KL de 0.0227 a 0.0138. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~8.4 GB en fp16/bf16 para los 4.17B parametros; aproximadamente 4-5 GB en cuantizacion de 8 bits y 2.5-3 GB en 4 bits (estimacion propia, no publicada por el autor).
- GPU recomendadas: A100, H100 o L40S para serving; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia local en precision completa.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas en fp16 y en tarjetas de 8 GB cuantizado a 4 bits.
- Opciones de despliegue: transformers (libreria declarada, requiere custom_code); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible, aunque al ser un transformer estandar de 3B son compatibles en principio si se generan los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-SCA-heresy | 4.17B | no disponible | Abliterated con SCA (Heretic) | apache-2.0 | Hugging Face (MuXodious) |
| Nanbeige/Nanbeige4.3-3B | 4.17B | no disponible | Modelo base alineado | apache-2.0 | Hugging Face (Nanbeige) |
| Otras variantes abliterated de 3B | no disponible | no disponible | Abliteration clasica | variable | no disponible |

La comparativa se limita al modelo base, ya que no se dispone de datos de otras alternativas abliterated de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica ausencia de salvaguardas: el modelo puede generar contenido danino, ilegal o sesgado sin negarse; no es apto para exposicion directa a usuarios sin filtros externos.
- La divergencia KL de 0.0301 indica cambios no nulos en la distribucion de salida; pueden aparecer degradaciones en tareas especificas no cubiertas por PIQA.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia apache-2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo deriva de un base con condiciones propias que conviene revisar.
- Riesgo de alucinacion no cuantificado; no hay benchmarks de fidelidad o factualidad publicados.
- El modelo requiere custom_code en transformers, lo que anade dependencias y riesgo de ejecucion de codigo no auditado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de comunidad ni de validacion independiente.
- La longitud de contexto no esta documentada, lo que impide planificar tareas de contexto largo con seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MuXodious/Nanbeige4.3-3B-SCA-heresy
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Heretic: https://heretic-project.org
- Organizacion Nanbeige en Hugging Face: https://huggingface.co/Nanbeige
- Organizacion Nanbeige en ModelScope: https://modelscope.cn/organization/nanbeige
- GitHub de Nanbeige: https://github.com/Nanbeige/
- Technical report del base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/blob/main/report.pdf
- Discord de Nanbeige: https://discord.gg/H6pNjbt8Ad
