# CharlieBT/kd31-sp3vp

## Resumen

CharlieBT/kd31-sp3vp es un modelo de 31.273.088.876 parametros (aproximadamente 31,3 mil millones) publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo derivado, construido a partir de la fusion (merge) de tres modelos base: Victory61/dm-31b-c, popstar2026/popstar-r2-final y whynotBeTop/gemma4-31b-choice-ft. La nomenclatura y las etiquetas asociadas (gemma4) sugieren que la arquitectura subyacente es de tipo transformer derivada de la familia Gemma 4, aunque no se dispone de documentacion oficial que lo confirme.

El modelo esta etiquetado con el pipeline text-classification, pero tambien incluye la etiqueta image-text-to-text, lo que indica que el repositorio puede contener artefactos o configuraciones orientadas a tareas multimodales. El acceso al repositorio esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargar los pesos.

La relevancia de esta ficha es limitada en terminos de datos publicos: no hay model card con resultados de benchmarks, no se declaran idiomas soportados y no existe informacion sobre el proceso de entrenamiento. Aun asi, el tamano (31B), el formato safetensors y la compatibilidad con transformers y endpoints lo convierten en un candidato evaluable para tareas de clasificacion de texto y experimentacion con modelos fusionados de gran tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4, segun etiquetas; no confirmado oficialmente) |
| Parametros totales | 31.273.088.876 (aprox. 31,3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatible con cuantizacion estandar, pero no declarado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline declarado | text-classification (con etiqueta adicional image-text-to-text) |
| Tamano del repositorio | 62,6 GB |
| Acceso | Restringido (gated): requiere aceptar condiciones |
| Libreria | transformers |
| Modelos base | Victory61/dm-31b-c, popstar2026/popstar-r2-final, whynotBeTop/gemma4-31b-choice-ft |
| Fecha de creacion | 2026-12-05 |
| Fecha de actualizacion | 2026-12-05 |

## Arquitectura y entrenamiento

No se dispone de informacion publica sobre la arquitectura interna mas alla de las etiquetas del repositorio. La etiqueta `gemma4` y los nombres de los modelos base (`gemma4-31b-choice-ft`, `dm-31b-c`, `popstar-r2-final`) apuntan a una arquitectura transformer de la familia Gemma 4 con aproximadamente 31B parametros. El modelo es el resultado de una fusion (merge) de tres checkpoints, una tecnica habitual para combinar capacidades de modelos afinados de forma independiente sin reentrenamiento completo.

No hay datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas (atencion lineal, decodificacion especulativa, etc.). Tampoco se documenta si la fusion se realizo mediante tecnicas como SLERP, TIES, DARE o model souping. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y clasificacion de texto: el pipeline declarado es text-classification, aunque el tamano y la naturaleza del modelo permiten generacion de texto generica.
- Procesamiento image-text-to-text: la etiqueta sugiere capacidades multimodales de entrada imagen + texto, aunque no hay documentacion que detalle el alcance.
- Razonamiento y codigo: no confirmado oficialmente; esperable en un modelo de 31B derivado de Gemma, pero sin datos verificables.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Capacidades especiales (thinking mode, vision, audio): solo la etiqueta image-text-to-text sugiere vision; el resto no disponible.

## Casos de uso

- Clasificacion de texto a escala: el pipeline declarado es text-classification, por lo que el uso mas directo es etiquetar documentos, tickets o resenas; con 31B parametros puede capturar matices que modelos mas pequenos pierden, aunque requiere hardware considerable.
- Experimentacion con model merging: al ser una fusion de tres checkpoints, es util como caso de estudio para investigar como afecta la combinacion de modelos afinados al rendimiento en clasificacion.
- Investigacion academica sobre modelos derivados: sirve para analizar el comportamiento de merges de la familia Gemma 4 y comparar con los modelos base originales.
- Prototipado de pipelines multimodales: la etiqueta image-text-to-text permite probar flujos que combinen imagen y texto en tareas de clasificacion o descripcion, siempre validando empiricamente el soporte real.
- Evaluacion interna de modelos gated: util para equipos que ya tienen acceso aprobado y quieren comparar este merge frente a alternativas de 30B en tareas propias.
- Base para afinado especifico: con licencia Apache 2.0 y pesos safetensors, puede servir como punto de partida para fine-tuning en dominios verticales (legal, medico, financiero) si el presupuesto de GPU lo permite.
- Generacion de codigo en produccion: no recomendable sin benchmarks que lo respalden; solo como uso exploratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 62,5 GB solo para pesos (31,3B x 2 bytes), mas overhead de activaciones y cache KV; se recomienda al menos 80 GB.
- Cuantizacion a 8 bits: alrededor de 31-35 GB de VRAM; cabe en una A100 40GB o H100 80GB con margen.
- Cuantizacion a 4 bits: alrededor de 16-20 GB; podria caber en una RTX 4090 (24 GB) o RTX 3090, con contexto limitado.
- GPU recomendadas: A100 80GB, H100 80GB, o multiples GPUs consumer (2x RTX 4090) para FP16.
- Cabe en consumer GPU: solo con cuantizacion agresiva (4 bits) en RTX 4090/3090; en FP16 no.
- Opciones de despliegue: transformers (declarado), vLLM, TGI, llama.cpp/Ollama si se generan GGUF (no disponibles en el repo); endpoints compatibles segun etiqueta.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| CharlieBT/kd31-sp3vp | 31,3B | no disponible | Apache 2.0 | Gated | Merge de 3 checkpoints Gemma 4; sin benchmarks |
| Victory61/dm-31b-c (base) | ~31B (inferido) | no disponible | no disponible | no disponible | Uno de los modelos base del merge |
| popstar2026/popstar-r2-final (base) | ~31B (inferido) | no disponible | no disponible | no disponible | Uno de los modelos base del merge |
| whynotBeTop/gemma4-31b-choice-ft (base) | ~31B (inferido) | no disponible | no disponible | no disponible | Uno de los modelos base del merge |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre entrenamiento, datos, sesgos ni evaluacion; el uso en produccion requiere validacion empirica propia.
- Riesgo de alucinacion: inherente a modelos generativos de este tamano; sin benchmarks no puede acotarse.
- Idiomas no declarados: no se puede asumir soporte multilingue ni calidad en castellano.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion a pipelines automatizados y despliegues CI/CD.
- Licencia Apache 2.0: permite uso comercial, pero al ser un merge de modelos base con licencias no verificadas en esta ficha, conviene revisar las condiciones de cada modelo base antes de explotacion comercial.
- Contexto desconocido: planificar el despliegue sin asumir una ventana concreta; verificar en la configuracion del repositorio tras aceptar el acceso.
- Naturaleza de merge: los merges pueden heredar sesgos y fallos de cualquiera de los modelos base y producir comportamientos impredecibles fuera de las tareas evaluadas.
- Pipeline declarado (text-classification) frente a etiquetas multimodales: posible inconsistencia; validar la tarea real antes de integrar.
- Sin cuantizaciones publicadas (GGUF, AWQ, GPTQ): el despliegue en consumer GPU exige generarlas uno mismo.

## Enlaces

- Hugging Face: https://huggingface.co/CharlieBT/kd31-sp3vp
- Modelo base Victory61/dm-31b-c: https://huggingface.co/Victory61/dm-31b-c
- Modelo base popstar2026/popstar-r2-final: https://huggingface.co/popstar2026/popstar-r2-final
- Modelo base whynotBeTop/gemma4-31b-choice-ft: https://huggingface.co/whynotBeTop/gemma4-31b-choice-ft
