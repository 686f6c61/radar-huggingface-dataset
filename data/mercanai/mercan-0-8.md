# MercanAI/mercan-0.8

## Resumen

Mercan-0.8 es un modelo de generacion de texto en turco desarrollado por MercanAI, publicado en Hugging Face bajo el identificador `MercanAI/mercan-0.8`. Se trata de un modelo de aproximadamente 823,7 millones de parametros (pesos completos segun los metadatos del Hub) orientado exclusivamente al idioma turco (`tr`), con pipeline de `text-generation` y pesos en formato `safetensors`. El repositorio ocupa 3,3 GB y requiere aceptar condiciones de acceso (gated) antes de su descarga.

El modelo se distribuye bajo licencia CC-BY-4.0 y emplea codigo personalizado (`custom-code`), lo que implica que su carga en librerias estandar como `transformers` puede requerir `trust_remote_code=True` o una implementacion propia. Por su tamano, se situa en la categoria de modelos pequenos-medianos, aptos para inferencia en GPU de consumo con cuantizacion.

Su relevancia actual es limitada pero especifica: cubre el nicho de modelos de lenguaje abiertos entrenados para turco, un idioma con menos cobertura que el ingles o el castellano en el ecosistema open source. No obstante, la informacion publica disponible es muy escasa (2 descargas, 0 likes en el momento de la consulta), por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `custom-code`; no se especifica transformer, MoE ni hibrida) |
| Parametros totales | 823.702.080 (aprox. 824 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | turco (`tr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la informacion disponible. La etiqueta `custom-code` sugiere que el modelo utiliza una implementacion de codigo propia en lugar de una clase estandar de `transformers`, pero no se especifica si se trata de un transformer decoder-only, un modelo hibrido (por ejemplo, combinacion de atencion y SSM) u otra variante. Tampoco se indica el numero de capas, dimensiones de atencion, cabezas ni si emplea atencion lineal o decodificacion especulativa.

Respecto al entrenamiento, no hay datos disponibles sobre el volumen de tokens, la composicion del dataset, el uso de RLHF, DPO u otras tecnicas de alineacion, ni sobre el proceso de tokenizacion o el vocabulario. Dado que el modelo esta orientado unicamente al turco, es razonable suponer un entrenamiento centrado en corpus en ese idioma, pero esto es una inferencia y no un dato confirmado en la informacion proporcionada.

## Capacidades

- Generacion de texto en turco: el modelo esta etiquetado para `text-generation` y declarado para el idioma `tr`, por lo que su capacidad principal es la generacion autoregresiva de texto en turco.
- Razonamiento, codigo y matematicas: no disponible; no hay informacion que confirme capacidades especificas en estas areas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al turco segun la etiqueta de idioma; no se declaran otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el pipeline es exclusivamente de generacion de texto.

## Casos de uso

- Generacion de texto en turco para contenidos editoriales: el modelo puede emplearse para redactar borradores, resumenes o variaciones de texto en turco, aprovechando su entrenamiento especifico en ese idioma. Su tamano de ~824 M de parametros permite ejecucion en hardware modesto.
- Prototipado de asistentes conversacionales en turco: al ser un modelo pequeno y con licencia permisiva CC-BY-4.0, es adecuado para experimentar con chatbots de dominio acotado antes de escalar a modelos mayores.
- Completado de texto en aplicaciones de escritura: integrable en editores o herramientas de productividad para sugerencias de continuacion en turco, con latencia baja gracias a su tamano reducido.
- Clasificacion y etiquetado de texto turco mediante generacion condicionada: aunque no se declara fine-tuning especifico, el modelo puede adaptarse con ajuste fino a tareas de clasificacion o extraccion en turco.
- Investigacion academica sobre modelos de lenguaje en turco: util como linea base reproducible y de bajo coste computacional para comparar tecnicas de entrenamiento o cuantizacion en un idioma de recursos medios.
- Despliegue en entornos con recursos limitados: su tamano permite ejecucion en GPU de consumo o incluso CPU con cuantizacion, lo que facilita demos locales y pruebas offline en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa basada en el tamano de pesos (~824 M de parametros), en precision FP16/BF16 los pesos ocuparian aproximadamente 1,6 GB, y en cuantizacion de 8 bits alrededor de 0,8 GB; a esto habria que sumar la memoria para el contexto KV, cuyo tamano depende de la longitud de contexto (no disponible).
- GPU recomendadas: no disponible. Por tamano, el modelo es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 en precision completa o cuantizada, y con GPU de datacenter (A100, H100) sin necesidad de ellas.
- Cabe en consumer GPU: si, previsiblemente en cualquier GPU con al menos 4-6 GB de VRAM en FP16 y menos en cuantizacion, aunque no hay confirmacion oficial.
- Opciones de despliegue: no disponible. Al usar `custom-code`, la integracion con vLLM, TGI o llama.cpp no esta garantizada; sera necesario revisar el codigo del repositorio y, probablemente, usar `transformers` con `trust_remote_code=True` o una implementacion propia. No se listan conversiones a GGUF para Ollama o llama.cpp.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de Mercan-0.8 que permitan una comparativa rigurosa. A continuacion se ofrece una comparativa estructural con alternativas de tamano y enfoque similares, marcando los datos no confirmados:

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Mercan-0.8 | ~824 M | no disponible | turco | CC-BY-4.0 | Acceso gated, `custom-code`, safetensors |
| Modelos turco-especificos de ~1 B (por ejemplo, variantes de Trendyol o similares) | no disponible | no disponible | turco | variable | No se dispone de datos verificados en la informacion proporcionada |
| Modelos multilingues pequenos (~1 B) | ~1 B | variable | multiples | variable | No comparables directamente por cobertura idiomatica |

No disponible una comparativa cuantitativa con benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documenta evaluacion de sesgos ni de toxicidad.
- Riesgo de alucinacion: presente como en cualquier modelo generativo; no hay evaluaciones publicadas de fidelidad factual en turco.
- Limitaciones de contexto o idioma: el modelo esta declarado unicamente para turco; no se garantiza un rendimiento aceptable en otros idiomas. La longitud de contexto no esta disponible, lo que impide planificar aplicaciones con ventanas largas.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero al ser un modelo con `custom-code` conviene revisar los terminos adicionales del repositorio y las condiciones de acceso gated antes de usarlo en produccion.
- Acceso restringido: el repositorio requiere aceptar condiciones en Hugging Face, lo que anade una dependencia operativa para pipelines automatizados.
- Caveats para produccion: la ausencia de benchmarks, de documentacion de arquitectura y de soporte en frameworks de inferencia estandar (vLLM, TGI, llama.cpp) supone un riesgo significativo para su adopcion en entornos productivos. El numero muy bajo de descargas y likes sugiere poca validacion comunitaria.
- Fecha de creacion y actualizacion: los metadatos indican fechas de 2026, lo que conviene verificar en el repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/MercanAI/mercan-0.8
- Repositorio de codigo, paper o blog: no disponible en la informacion proporcionada.
