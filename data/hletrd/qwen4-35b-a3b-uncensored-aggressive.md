# hletrd/Qwen4-35B-A3B-Uncensored-Aggressive

## Resumen

Qwen4-35B-A3B-Uncensored-Aggressive es un ajuste fino (finetune) del modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario hletrd en Hugging Face. El modelo conserva la arquitectura MoE (mixture of experts) del original y la pipeline multimodal image-text-to-text, pero se distribuye con las etiquetas "abliterated" y "uncensored", lo que indica que sus capas de seguridad y rechazo han sido modificadas para reducir las negativas del modelo ante peticiones sensibles.

El paquete de pesos ocupa 113,7 GB en formato safetensors, aunque los metadatos del Hub declaran 56.823.261.843 parametros totales (aproximadamente 56,8 B, por encima de los 35 B que sugiere el nombre comercial). La variante se publica bajo licencia Apache 2.0 y con acceso restringido (gated), lo que obliga a aceptar condiciones antes de descargarlo. El repo se creo el 23 de diciembre de 2026 y se actualizo el 24 de diciembre de 2026, con 46 descargas y 0 likes en el momento de la consulta.

Su relevancia es limitada pero concreta: para desarrolladores e investigadores que ya trabajan con el ecosistema Qwen4 y necesitan una variante sin filtros de contenido para estudios de seguridad, red-teaming o generacion de datos sinteticos en dominios sensibles. No obstante, al tratarse de un finetune de terceros con informacion tecnica muy escasa, cualquier uso en produccion exige validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) de la familia Qwen4, pipeline image-text-to-text; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); tamano del repo 113,7 GB |

## Arquitectura y entrenamiento

La arquitectura base es Qwen4 MoE, segun el tag qwen4_moe y el modelo padre Qwen/Qwen4-35B-A3B. El modelo tiene 56,8 B de parametros totales segun los metadatos del Hub, lo que sugiere una organizacion por expertos con un subconjunto activo por token, aunque el numero de expertos, el numero de expertos activos y la ventana de contexto no se documentan en la informacion disponible.

El proceso de ajuste combina las etiquetas "abliterated" y "uncensored", es decir, una intervencion sobre los componentes de rechazo del modelo base para eliminar o atenuar su comportamiento de negativa. No se publican datos sobre volumen de tokens empleados, composicion del dataset de ajuste, uso de RLHF o DPO, ni hiperparametros del finetune. Tampoco se detalla si se preservaron los capacidades multimodales (imagen-texto) del modelo base tras la ablacion, ni si el ajuste afecto a capas de vision.

## Capacidades

- Generacion de texto y conversacion multimodal image-text-to-text, heredada del modelo base Qwen4.
- Capacidades "uncensored": reduccion de rechazos ante temas sensibles, segun las etiquetas del repo; el alcance real no esta documentado.
- Razonamiento, codigo, matematicas e idiomas: no hay informacion especifica para este finetune; se heredan, en principio, del modelo base Qwen/Qwen4-35B-A3B, pero no se detallan.
- Tool calling / function calling: no disponible (no se documenta).
- Soporte de agentes y razonamiento multi-paso: no disponible (no se documenta).
- Capacidades multilingues: no disponible.
- Modo "thinking" o capacidades especiales: no disponible.
- Etiqueta endpoints_compatible: el repo se marca como compatible con endpoints, lo que indica preparacion para despliegue gestionado, sin mas detalles.

## Casos de uso

- Red-teaming y evaluacion de seguridad de LLM: el modelo permite estudiar como se comporta una variante abliterated frente a la base en medidas de rechazo, toxicidad y seguimiento de instrucciones, util para disenar auditorias y taxonomias de riesgo.
- Generacion de datos sinteticos en dominios sensibles: para conjuntos que requieren tematicas que una variante con filtros rechazaria (seguridad ofensiva, forense, contenido conflicto), pudiendo filtrar despues la calidad.
- Investigacion academica sobre alineacion y censura: comparar respuestas del finetune frente a Qwen4-35B-A3B original para medir el efecto de la ablacion en benchmarks de refusal y utilidad.
- Pruebas de robustez de filtros de seguridad aguas abajo: usar el modelo como generador adversario para validar clasificadores de contenido y politicas organizativas antes de produccion.
- Prototipado conversacional multimodal: proyecto interno que necesita descripciones de imagen y dialogo largo con una ventana amplia (heredada del base), sin restricciones de negativa para fines de evaluacion.
- Simulacion de escenarios de abuso para formacion: crear dialogos controlados que enseñen a moderadores a identificar intentos de jailbreak o contenido problematico.
- Evaluacion comparativa en pipelines de CI: ejecutar suites de evaluacion automatizadas (refusal rate, toxicidad) sobre el modelo para validarlo como candidato de investigacion antes de decidir su uso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Como referencia derivada del tamano del repo, los pesos en safetensors ocupan 113,7 GB (precisión de P16/P32 o un pack multimodal completo), lo que impide carga completa en GPU consumer; una cuantizacion a 8 bits rondaria 56-60 GB y a 4 bits aproximadamente 28-30 GB, como estimacion propia no validada por el autor.
- GPU recomendadas: no disponible. Para cargar el modelo en precision completa serian necesarias configuraciones multi-GPU (clase H100/A100 o equivalentes); no se documentan pruebas.
- GPU consumer: no hay confirmacion. Teoricamente una cuantizacion agresiva de 4 bits podria acercar los 30 GB y ajustarse a una RTX 4090 (24 GB) solo si los pesos activos reducen la huella, pero no esta verificado.
- Opciones de despliegue: transformers (libreria declarada); el tag vllm sugiere compatibilidad con vLLM; endpoints_compatible indica soporte para despliegue gestionado. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| hletrd/Qwen4-35B-A3B-Uncensored-Aggressive | 56,8 B totales (según Hub) | no disponible | apache-2.0 | Gated en HF, 46 descargas | Finetune abliterated, multimodal, información escasa |
| Qwen/Qwen4-35B-A3B (base) | ~35 B según nomenclatura | no disponible | no disponible en esta ficha | Publico en HF | Modelo oficial; referencia de comportamiento y seguridad |
| Otras variantes abliterated/uncensored de Qwen | no disponible | no disponible | variable | variable | No verificadas en la informacion proporcionada |

No se dispone de comparativas mas alla del modelo base; no hay benchmarks comparativos publicados en la informacion disponible.

## Limitaciones y advertencias

- Licencia Apache 2.0: permite uso comercial y modificacion, pero la licencia no exime al despliegue de cumplir normativa aplicable sobre contenido generado.
- Acceso restringido (gated): hay que aceptar condiciones en Hugging Face antes de la descarga; esto puede limitar la automatizacion en pipelines.
- Ablacion de seguridad: las etiquetas "abliterated" y "uncensored" implican un mayor riesgo de generar contenido danino, ilegal o sensible. No se conoce el metodo exacto de ablacion ni sus efectos colaterales.
- Sin documentacion de entrenamiento: no hay informacion sobre dataset, tokens ni evaluaciones de regresion, por lo que se desconoce si el finetune degrada el rendimiento original en razonamiento, codigo o vision.
- Idioma: no se indican idiomas soportados; el comportamiento multilingue puede diferir del base.
- Sesgos: no hay evaluacion de sesgos publicada; se heredan sesgos del base mas los del ajuste.
- Alucinaciones: sin datos de evaluacion, el riesgo es desconocido y probablemente no inferior al del base.
- Modelo de terceros: autor no oficial (hletrd), 0 likes y 46 descargas; no existe validacion de la comunidad que respalde el publicado.
- Riesgo reputacional y legal: usar una variante uncensored en aplicaciones publicas puede exponer al operador a incumplimiento de politicas de plataforma y normativa de contenido.
- Cuantizaciones no oficiales no disponibles: quien necesite GGUF debera convertirlas y verificar calidad.
- No se confirma si las capacidades de vision siguen operativas tras el finetune.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen4-35B-A3B-Uncensored-Aggressive
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Qwen4 (referencia de la familia): no disponible en la informacion proporcionada.
