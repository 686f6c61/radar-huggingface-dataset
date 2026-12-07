# alibayram/magibu-melez-304m

## Resumen

Magibu Melez 304M es un modelo de generacion de texto de 304 millones de parametros desarrollado por el usuario alibayram y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo hibrido que combina capas del tipo Mamba (concretamente etiquetado como mamba-3) con componentes propios de un transformer, una arquitectura que busca reducir el coste computacional del mecanismo de atencion tradicional manteniendo la calidad en tareas de generacion autoregresiva. El modelo esta orientado a conversacion y esta entrenado principalmente para turco e ingles.

El modelo se presenta con la etiqueta `magibu_melez` y `conversational`, lo que sugiere un ajuste especifico para dialogos multirretorno, aunque la informacion publica disponible es muy limitada: cero descargas y cero likes en el momento de la consulta, y el repositorio esta restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face para acceder a los pesos. Su tamano compacto (304M parametros) lo situa en la categoria de modelos ligeros desplegables en hardware de consumo.

La relevancia de este modelo radica en su caracter experimental: explora la combinacion de Mamba-3 con atencion en un modelo pequeno y bilingue turco-ingles, un nicho poco cubierto por los modelos mainstream. No obstante, la ausencia de documentacion tecnica detallada (model card extensa, benchmarks, datos de entrenamiento) limita seriamente su evaluacion rigurosa y su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-3 + transformer (segun tags: mamba, mamba-3, hybrid) |
| Parametros totales | 304.379.316 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan GGUF ni otras variantes) |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere custom_code) |

## Arquitectura y entrenamiento

La arquitectura se describe mediante los tags como hibrida y basada en Mamba-3, lo que implica la presencia de capas de espacio de estados (SSM) combinadas con mecanismos de atencion. Este diseno busca un equilibrio entre la eficiencia lineal en longitud de secuencia de los modelos SSM puros y la capacidad expresiva de la atencion. El modelo requiere `custom_code` en transformers, lo que indica que la implementacion de sus capas no es la estandar de la libreria y debe cargarse con `trust_remote_code=True`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la existencia de fases de RLHF o DPO, ni innovaciones tecnicas adicionales como decodificacion especulativa. La model card publica no aporta estos detalles en la informacion proporcionada, por lo que deben considerarse no disponibles. El hecho de que el repositorio ocupe 11.0 GB para 304M parametros sugiere la presencia de multiples checkpoints o pesos en precision alta, aunque no se puede confirmar.

## Capacidades

- Generacion de texto autoregresiva en turco e ingles.
- Orientacion conversacional (tag `conversational`), adecuada para dialogos multirretorno.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues limitadas a turco e ingles.
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso

- Asistente conversacional en turco: el modelo puede gestionar dialogos en turco gracias a su entrenamiento bilingue, adecuado para prototipos de chatbots orientados al mercado turco donde los modelos grandes resultan costosos.
- Generacion de texto ligera en ingles: util para tareas de completado y redaccion en entornos con recursos limitados, dado su tamano de 304M parametros.
- Prototipado e investigacion en arquitecturas hibridas: sirve como banco de pruebas para estudiar el comportamiento de Mamba-3 combinado con atencion en un modelo pequeno.
- Despliegue en hardware de consumo: su tamano permite ejecucion en GPUs de gama media o incluso CPU, util para demos y entornos de desarrollo sin infraestructura dedicada.
- Traduccion y parafraseo turco-ingles: puede emplearse en tareas de transformacion de texto entre ambos idiomas, aunque sin garantias de calidad por falta de benchmarks.
- Educacion y experimentacion: adecuado para cursos y talleres sobre modelos de lenguaje, SSM y arquitecturas hibridas, al ser un modelo abierto y compacto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en FP16 (304M parametros x 2 bytes), alrededor de 1,2 GB en FP32; con overhead de activaciones y cache, se recomienda al menos 2-4 GB.
- GPU recomendadas: cualquier GPU con 4 GB o mas (RTX 3050, RTX 4060, T4, etc.); para mayor throughput, A100 o H100 aunque el modelo es demasiado pequeno para aprovecharlas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por `custom_code`); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI, ya que no se listan variantes GGUF ni integraciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Magibu Melez 304M | 304M | no disponible | Hibrida Mamba-3 + transformer | Apache 2.0 | Gated en HF |
| Mamba-2.8B (state-spaces) | 2.8B | 2048 (tipico) | SSM puro | Apache 2.0 | Abierto en HF |
| TinyLlama 1.1B | 1.1B | 2048 | Transformer | Apache 2.0 | Abierto en HF |
| Qwen2.5-0.5B | 0.5B | 32768 | Transformer | Apache 2.0 | Abierto en HF |

La comparativa es orientativa: no se dispone de datos de rendimiento de Magibu Melez que permitan una comparacion cuantitativa justa. Los modelos alternativos citados son referencias del mismo orden de magnitud en parametros, pero con documentacion y benchmarks publicos.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en generacion, razonamiento o codigo.
- Sesgos desconocidos: al no documentarse la composicion del dataset, no se pueden evaluar sesgos de genero, etnicos o culturales.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; sin evaluacion especifica, el riesgo es indeterminado.
- Limitacion idiomatica: solo turco e ingles; el rendimiento en otros idiomas es incierto.
- Contexto desconocido: no se especifica la longitud de contexto, lo que impide planificar su uso en tareas de contexto largo.
- Repositorio gated: requiere aceptar condiciones en Hugging Face, lo que anade friccion para su adopcion.
- Requiere `trust_remote_code=True`: implica ejecutar codigo personalizado del autor, con el riesgo de seguridad asociado.
- Licencia Apache 2.0: permite uso comercial, pero la falta de garantias tecnicas desaconseja su uso en produccion sin una evaluacion previa exhaustiva.
- Modelo muy reciente y sin traccion (0 descargas, 0 likes): no hay comunidad ni soporte documentado.

## Enlaces

- Hugging Face: https://huggingface.co/alibayram/magibu-melez-304m
