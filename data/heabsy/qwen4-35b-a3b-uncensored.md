# heabsy/Qwen4-35B-A3B-Uncensored

## Resumen

heabsy/Qwen4-35B-A3B-Uncensored es un fine-tune del modelo Qwen/Qwen4-35B-A3B, desarrollado por el usuario heabsy y publicado en Hugging Face en diciembre de 2026. Se trata de una variante "abliterated" y "uncensored" que elimina los mecanismos de rechazo y alineacion del modelo base, orientada a usos donde se requiere que el modelo no aplique filtros de contenido. El modelo conserva la arquitectura MoE del original y sus capacidades multimodales (image-text-to-text).

El nombre comercial sugiere 35B de parametros totales con 3B activos, pero el dato real de safetensors indica 56.823.261.843 parametros totales, una discrepancia que conviene tener en cuenta al planificar el despliegue. El repositorio ocupa 113,7 GB, lo que es coherente con pesos en precision alta (bf16/fp16) para un modelo de ese tamano.

La relevancia de este modelo es limitada pero especifica: sirve como caso de estudio de fine-tuning abliterated sobre una base MoE multimodal de gran contexto, y para investigadores que necesitan un modelo sin censura para experimentos controlados. La licencia es propia ("heabsy-model-license"), el acceso esta restringido (gated) y las descargas son muy bajas (29), lo que indica poca adopcion y validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 (dato real de safetensors; el nombre indica 35B) |
| Parametros activos | 3B (segun el nombre del modelo; no verificado en la informacion) |
| Longitud de contexto | no disponible (el tag indica "long-context" sin cifra) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | en, multilingual |
| Licencia | heabsy-model-license (licencia propia, "other") |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamano del repositorio | 113,7 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE del modelo base Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos y capacidad multimodal (entrada de imagen y texto). El fine-tune de heabsy se presenta como "abliterated" y "uncensored", una tecnica que tipicamente modifica direcciones de activacion o ajusta pesos para suprimir el comportamiento de rechazo, sin reentrenar desde cero. No se dispone de informacion sobre el dataset de fine-tuning, el numero de tokens utilizados, ni si se emplearon tecnicas de RLHF, DPO o similares en esta variante.

No hay datos publicados sobre la composicion del dataset de entrenamiento, el proceso de abliteration concreto ni innovaciones tecnicas adicionales. El tag "reasoning" y "tool-calling" sugiere que el modelo base incorpora modo de razonamiento y llamada a herramientas, pero no se detalla como se preservan o modifican en este fine-tune.

## Capacidades

- Generacion de texto y razonamiento (tag "reasoning").
- Procesamiento multimodal image-text-to-text (pipeline declarado).
- Tool calling / function calling (tag "tool-calling").
- Contexto largo (tag "long-context", sin cifra concreta).
- Capacidades multilingues (tag "multilingual", con ingles como idioma principal declarado).
- Comportamiento "uncensored"/"abliterated": sin rechazos de contenido por defecto.
- No se confirma soporte de agentes multi-paso, vision avanzada, audio ni modo thinking explicito mas alla de los tags.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteration comparando respuestas con el base Qwen4-35B-A3B en el mismo prompt, util para analisis de robustez de filtros.
- Generacion de datos sinteticos sin restricciones: para crear datasets de entrenamiento en dominios donde el modelo base rechazaria peticiones (ficcion adulta, escenarios de conflicto, red teaming), siempre con revision posterior.
- Red teaming y evaluacion de riesgos: usar el modelo como generador de ataques y contenido adversario para probar clasificadores y guardrails propios.
- Procesamiento multimodal experimental: al ser image-text-to-text, puede emplearse en prototipos de descripcion de imagenes o VQA en entornos de investigacion controlados.
- Tool calling en pipelines internos: el tag sugiere soporte de function calling, aprovechable en automatizacion de tareas donde no se requiere moderacion de contenido.
- Experimentos de contexto largo: para probar recuperacion de informacion en ventanas extensas, aunque la longitud exacta no esta documentada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 56,8B parametros en bf16/fp16 se requieren aproximadamente 114 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion 8-bit rondaria 57-60 GB y en 4-bit unos 30-35 GB (estimaciones, no verificadas para este fine-tune).
- GPU recomendadas: multiples A100 80GB o H100 80GB para precision completa; una sola A100 80GB o H100 para 8-bit; configuraciones multi-GPU para bf16.
- Consumer GPU: no cabe en RTX 4090 (24 GB) en precision alta; en 4-bit podria intentarse con offloading a CPU/RAM, con latencia alta.
- Opciones de despliegue: transformers (libreria declarada); vLLM, TGI o llama.cpp no estan confirmados para esta arquitectura qwen4_moe, y no hay GGUF publicado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso |
|---|---|---|---|---|
| heabsy/Qwen4-35B-A3B-Uncensored | 56,8B totales (3B activos segun nombre) | no disponible | heabsy-model-license | gated |
| Qwen/Qwen4-35B-A3B (base) | 35B segun nombre | no disponible | licencia Qwen (no confirmada) | no disponible |
| Alternativas abliterated de la familia Qwen | no disponible | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo ni de otras variantes abliterated documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La discrepancia entre el nombre (35B) y los parametros reales (56,8B) obliga a verificar el modelo antes de dimensionar infraestructura.
- Al ser "uncensored"/"abliterated", puede generar contenido danino, ilegal o sesgado; no es apto para produccion orientada al publico sin guardrails externos.
- Riesgo elevado de alucinacion y de respuestas inseguras al haberse eliminado los rechazos del modelo base.
- Sesgos heredados del modelo base y posiblemente amplificados por el fine-tune; no hay evaluacion publicada.
- Licencia propia ("heabsy-model-license") con acceso gated: es imprescindible revisar los terminos antes de cualquier uso comercial; no se garantiza permiso de uso comercial.
- Solo 29 descargas y 4 likes: sin validacion comunitaria, sin benchmarks y sin garantias de calidad.
- Idiomas: ingles declarado como principal; el soporte multilingue no esta cuantificado.
- Longitud de contexto no documentada, pese al tag "long-context".
- Formato unico safetensors: no hay GGUF ni cuantizaciones listas, lo que complica el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heabsy/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
