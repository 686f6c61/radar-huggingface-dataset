# hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit

## Resumen

Ling-3.0-tiny-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo inclusionAI/Ling-3.0-tiny, publicada por el usuario hletrd. Se trata de un modelo de generacion de texto con arquitectura hibrida MoE (tag `bailing_hybrid`), sometido a un proceso de "abliteration" para eliminar las capas de rechazo (uncensored), y optimizado para ejecutarse en el framework MLX de Apple sobre hardware Apple Silicon.

El modelo conserva la topologia del modelo base de inclusionAI (arquitectura densa-dispersa de tipo Mixture of Experts) pero redistribuye los pesos con rechazo reducido, lo que permite respuestas menos sesgadas en dominios creativos o controvertidos. Al ser una cuantizacion de 8 bits en safetensors para MLX, su interes principal es la ejecucion local en Mac con memoria unificada, reduciendo el tamano del repositorio a 8,4 GB. No hay datos publicados sobre el numero de parametros activos, contexto ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mixture of Experts (`bailing_hybrid`, `moe`, custom_code) |
| Parametros totales | No disponible (recuento sin verificar) |
| Parametros activos | No disponible (es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits (MLX) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, 8-bit) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `bailing_hybrid` del modelo base inclusionAI/Ling-3.0-tiny, que combina capas de atencion con capas de mezcla dispersa (MoE) segun la clasificacion de los tags. Se trata de un modelo con codigo personalizado (`custom_code`), lo que implica que la carga requiere la implementacion especifica del autor del modelo base y no es compatible directamente con implementaciones genericas sin dicho codigo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La variante Uncensored se ha obtenido mediante abliteration (abliterated) y ajuste adicional para reducir rechazos, pero los detalles exactos del procedimiento, datasets empleados y metodologia no estan documentados en la informacion proporcionada. La cuantizacion a 8 bits se realizo con el framework MLX de Apple, orientado a inferencia en Apple Silicon.

## Capacidades

- Generacion de texto conversacional y de dominio general, segun los tags `text-generation` y `conversational`.
- Razonamiento y respuesta a instrucciones, aunque no hay evaluaciones publicadas.
- Capacidad de generacion con rechazo reducido (uncensored/abliterated), lo que permite respuestas en dominios editoriales, creativos o controversiales sin las restricciones habituales.
- No se ha documentado soporte de tool calling, function calling ni agentes.
- No se ha documentado capacidad multimodal (vision, audio).
- No se han documentado capacidades multilingues especificas; los idiomas soportados aparecen como no disponibles.

## Casos de uso

- Generacion creativa local en Mac: el modelo puede ejecutarse en Apple Silicon via MLX con pesos de 8 bits, lo que permite escribir ficcion, guiones o contenido editorial en local sin depender de APIs externas.
- Investigacion sobre alineacion y rechazo: al ser una variante abliterated, es util para estudiar como cambia el comportamiento del modelo al eliminar las capas de rechazo, comparando respuestas con el modelo base inclusionAI/Ling-3.0-tiny.
- Prototipado de asistentes conversacionales en escritorio: con 8,4 GB de pesos en formato MLX, es viable cargarlo en un Mac con memoria unificada suficiente para pruebas de UX y conversaciones multi-turno.
- Evaluacion de cuantizacion en MLX: sirve como referencia para medir la perdida de calidad de una cuantizacion de 8 bits frente al modelo base en tareas de generacion libre.
- Generacion de contenido sin filtros en pipelines internos: para equipos que necesitan un modelo local para tareas de redaccion tecnica o editorial con menos restricciones de contenido.
- Educacion y demos offline: al ejecutarse localmente sin conexion, es adecuado para talleres o entornos sin acceso a red donde se quiera mostrar inferencia de un MoE cuantizado en MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,4 GB en safetensors de 8 bits, por lo que la VRAM o memoria unificada necesaria para cargar los pesos es del orden de 8-10 GB, mas el espacio para la cache KV (no disponible).
- Al estar en formato MLX, el despliegue esta pensado para Apple Silicon (M1/M2/M3/M4 con memoria unificada de al menos 16 GB recomendable).
- No es directamente compatible con CUDA, vLLM, TGI ni llama.cpp en su forma actual, ya que los pesos son MLX safetensors y requieren el runtime MLX.
- Opciones de despliegue: MLX (mlx-lm) en macOS; para otros entornos seria necesario reconvertir los pesos a otro formato, lo que no esta documentado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit | No disponible | No disponible | MIT | safetensors MLX 8-bit | Gated en HF |
| inclusionAI/Ling-3.0-tiny (base) | No disponible | No disponible | No disponible en la ficha | No disponible | HF |
| Alternativas MoE cuantizadas en MLX | No disponible | No disponible | Variable | MLX | Variable |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con modelos equivalentes; la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser una variante abliterated puede amplificar sesgos presentes en el modelo base al reducir los mecanismos de rechazo.
- Riesgo de alucinacion: no evaluado; la ausencia de benchmarks impide cuantificarlo.
- Limitaciones de contexto e idioma: no se han publicado, por lo que no se puede garantizar un rendimiento adecuado en castellano ni en contextos largos.
- Restricciones de licencia: MIT permite uso comercial, pero el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Advertencia de produccion: el modelo usa `custom_code` y depende del runtime MLX; no es portable a entornos CUDA sin conversion. Ademas, el contenido sin filtros puede ser inapropiado para productos orientados al publico general, por lo que se recomienda moderacion externa en despliegues comerciales.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Ling-3.0-tiny-Uncensored-MLX-8bit
- Modelo base: inclusionAI/Ling-3.0-tiny (referenciado en los tags del repositorio)
