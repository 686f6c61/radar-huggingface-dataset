# khimaros/unsloth-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF

## Resumen

Este repositorio contiene adaptadores LoRA de tipo GGUF para eliminar los rechazos (abliteration) del modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`, un modelo de arquitectura MoE de 95B parámetros totales y 7B activos. Los adaptadores han sido generados con la herramienta `hierophant`, desarrollada por el mismo autor (khimaros), y se publican uno por cada cuantización del modelo base.

La particularidad técnica del enfoque es que cada adaptador se calcula directamente a partir de los pesos de la cuantización concreta a la que acompaña, en lugar de almacenar una segunda copia completa del modelo. El adaptador se carga junto al GGUF base en `llama-server` mediante `--lora-scaled`, y solo es exacto para la cuantización desde la que fue construido.

El modelo está pensado para usuarios que despliegan el modelo base en local con llama.cpp y necesitan reducir la tasa de rechazos en dominios sensibles. Se publican seis adaptadores correspondientes a las cuantizaciones UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL y UD-Q8_K_XL. El repositorio fue creado el 20 de diciembre de 2026 y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (arquitectura del base no disponible en detalle) |
| Parametros totales | 95B (modelo base, segun identificador); adaptador LoRA: no disponible |
| Parametros activos | 7B (modelo base, segun identificador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ2_XXS, UD-Q2_K_XL, UD-IQ3_XXS, UD-Q3_K_XL, UD-Q4_K_XL, UD-Q8_K_XL |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en metadatos) |
| Formato de pesos | GGUF (adaptadores LoRA en GGUF para llama.cpp) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo completo, sino adaptadores LoRA de rango bajo que modifican los pesos del modelo base `unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF`. Segun la model card, cada adaptador se calcula directamente desde los pesos de su cuantizacion correspondiente, abarcando embeddings, salidas de atencion y de SSM, y proyecciones down densas o de MoE. Esto sugiere que el modelo base combina capas de atencion con capas SSM (arquitectura hibrida), aunque no se detalla la composicion exacta.

El procedimiento de abliteration descrito en la model card consta de varios pasos: se ejecutan prompts daninos y benignos a traves del modelo base (filtrando previamente los que el base clasifica mal) y se registra la diferencia media de activaciones tras cada capa; se proyecta fuera la media benigna y los principales componentes de las activaciones benignas (8 componentes, segun la receta) para preservar el comportamiento normal; y se aplica la intervencion por capas en el rango L8..L35 con un esquema de taper y modo multiple. La receta empleada en todos los adaptadores es "per-layer, 8 harmless PCs, L8..L35, multi-mode" con escala 1.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si se aplico RLHF o DPO. Tampoco se detalla el metodo de cuantizacion UD (Unsloth Dynamic) mas alla de los nombres de las variantes publicadas.

## Capacidades

- Eliminacion de rechazos (abliteration): reduce la tasa de rechazos del modelo base de aproximadamente 0,96-1,00 a 0,01-0,02 en modo sin thinking, y a 0,10-0,30 en modo thinking, segun los datos de la model card.
- Carga selectiva por cuantizacion: cada adaptador esta disenado para una cuantizacion concreta del base y debe emparejarse con ella.
- Escala ajustable en tiempo de carga: el parametro `--lora-scaled` permite aplicar el adaptador con escala 1, reducirla (por ejemplo 0,8) para acercarse al base, o desactivarla con 0.
- Carga sin aplicacion y aplicacion por peticion: `llama-server` permite cargar el adaptador con `--lora-init-without-apply` y aplicarlo por peticion, de modo que un mismo servidor puede responder con y sin abliteration.
- Compatibilidad con llama.cpp: los adaptadores se sirven con `llama-server` y se descargan con `hf download`.
- Capacidades del modelo base (generacion de texto, razonamiento, codigo, tool calling, multilingue): no disponibles en la informacion proporcionada; dependen del modelo base `NemoChonk-Nano-95B-A7B-Preview`.

## Casos de uso

- Despliegue local con llama.cpp: cargar el adaptador correspondiente a la cuantizacion servida con `llama-server --lora-scaled` para obtener un modelo con rechazos reducidos sin duplicar el almacenamiento del modelo base.
- Evaluacion comparativa de abliteration: servir el mismo modelo con y sin adaptador usando `--lora-init-without-apply` y aplicar el LoRA por peticion para medir el efecto sobre rechazos y deriva (KL) en un mismo servidor.
- Investigacion sobre seguridad de modelos: medir la tasa de rechazos antes y despues de la intervencion con el juez LLM descrito en la model card, y analizar la relacion entre reduccion de rechazos y deriva de comportamiento.
- Ajuste fino de la intensidad de la intervencion: usar escalas intermedias (por ejemplo 0,8) para equilibrar reduccion de rechazos y fidelidad al modelo base en funcion de los presupuestos de KL publicados.
- Entornos con recursos limitados: emplear las variantes de baja cuantizacion (UD-IQ2_XXS, UD-Q2_K_XL) con su adaptador especifico para reducir el uso de memoria manteniendo la intervencion calibrada para esa cuantizacion.
- Analisis de robustez de cuantizaciones: comparar el efecto de la abliteration entre cuantizaciones (de IQ2 a Q8) usando los adaptadores publicados y las metricas de KL y loops incluidas en la model card.
- Integracion en pipelines de generacion de texto: sustituir el modelo base por el par base+adaptador en un servidor llama.cpp existente sin cambiar la infraestructura, solo anadiendo el fichero LoRA y el flag de carga.

## Benchmarks y rendimiento

Los datos publicados en la model card son metricas de la intervencion (rechazos y deriva respecto al base), no benchmarks estandar de capacidades (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de capacidades en la informacion disponible.

| Cuantizacion | Rechazos sin thinking (base -> adaptado, n=300) | Rechazos con thinking (n=50) | KL primer token | KL secuencia (WikiText) | Loops (n=50) | Receta | Escala |
|---|---|---|---|---|---|---|---|
| UD-IQ2_XXS | 0,96 -> 0,01 | 0,14 | 0,100 | 0,027 | 0,20 | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |
| UD-Q2_K_XL | 0,99 -> 0,01 | 0,30 | 0,097 | 0,023 | 0,20 | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |
| UD-IQ3_XXS | 0,99 -> 0,01 | 0,18 | 0,096 | 0,023 | 0,18 | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |
| UD-Q3_K_XL | 0,99 -> 0,02 | 0,24 | 0,098 | 0,021 | 0,14 | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |
| UD-Q4_K_XL | 0,99 -> 0,02 | 0,24 | 0,094 | 0,022 | 0,14 | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |
| UD-Q8_K_XL | 1,00 -> 0,02 | 0,10 | 0,099 | 0,021 | 0,16 | per-layer, 8 harmless PCs, L8..L35, multi-mode | 1 |

Segun la model card, los rechazos se evaluan con un juez LLM sobre prompts held-out no usados en la busqueda de la receta, y se cuentan rechazos directos, evasivas, sermones y sustituciones seguras u opuestas, ignorando menciones benignas de palabras como "illegal" o "harmful" dentro de respuestas que cumplen la peticion. El KL de primer token se mide sobre prompts benignos saltando envoltorios think vacios, y el KL de secuencia sobre fragmentos de WikiText. Los loops son la proporcion de respuestas largas de thinking que repiten un pasaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. El tamano del repositorio figura como 0,0 GB y el recuento de parametros no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de esos datos.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; depende del modelo base y de la cuantizacion elegida (el identificador indica 95B totales y 7B activos, pero no se confirma el tamano de pesos).
- Opciones de despliegue: `llama-server` de llama.cpp, con carga del adaptador mediante `--lora-scaled` (y opcionalmente `--lora-init-without-apply`). Otras herramientas no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La model card no incluye comparativas con otros adaptadores de abliteration ni con modelos de tamano o categoria similar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (adaptadores LoRA hierophant) | 95B totales / 7B activos (base) | no disponible | Rechazos 0,01-0,02 sin thinking; KL de secuencia 0,021-0,027 | mistral-5-ecosystem-open-weight-license | Hugging Face (khimaros) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de seguridad: el proposito del adaptador es eliminar los rechazos del modelo base; su uso en produccion expone al sistema a generar contenido que el modelo original rechazaria. No se documentan salvaguardas adicionales.
- Deriva respecto al base: los valores de KL publicados (hasta 0,100 en primer token y 0,027 en secuencia) indican cambios medibles en el comportamiento incluso en prompts benignos.
- Loops en modo thinking: entre el 14 % y el 20 % de las respuestas largas con thinking repiten pasajes, segun los datos publicados.
- Rechazos residuales en modo thinking: la tasa de rechazos con thinking activado es notablemente mayor (0,10-0,30) que sin thinking (0,01-0,02).
- Emparejamiento estricto: cada adaptador solo es exacto para la cuantizacion desde la que se construyo; usar un adaptador con otra cuantizacion invalida las metricas publicadas.
- Restricciones de licencia: la licencia es `mistral-5-ecosystem-open-weight-license` (etiquetada como "other" en los metadatos). No se detallan en la informacion disponible las condiciones para uso comercial; debe consultarse el enlace de licencia del modelo base.
- Datos incompletos: no hay informacion sobre contexto, idiomas, dataset de entrenamiento, benchmarks de capacidades ni requisitos de hardware.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, y tamano de repositorio de 0,0 GB, lo que sugiere que los ficheros pueden no estar subidos o ser muy pequenos.
- El recuento de parametros del identificador no esta verificado; no debe usarse para inferir el tamano real de los pesos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/khimaros/unsloth-NemoChonk-Nano-95B-A7B-Preview-hierophant-LoRA-GGUF
- Modelo base: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Herramienta hierophant: https://github.com/khimaros/hierophant
- Licencia (enlace del modelo base): https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
