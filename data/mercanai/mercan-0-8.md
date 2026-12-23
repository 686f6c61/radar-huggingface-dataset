# MercanAI/mercan-0.8

## Resumen

Mercan-0.8 es un modelo de generacion de texto en turco desarrollado por MercanAI, publicado en Hugging Face bajo el identificador `MercanAI/mercan-0.8`. Se trata de un modelo de aproximadamente 823,7 millones de parametros (0,8B), orientado especificamente al idioma turco (`tr`), con pipeline de `text-generation` y pesos en formato safetensors. Su publicacion es reciente (diciembre de 2026) y el acceso esta restringido: requiere aceptar condiciones en Hugging Face antes de poder descargarlo.

El modelo se distribuye bajo licencia CC-BY-4.0, lo que permite uso comercial con atribucion, y emplea codigo personalizado (`custom-code`), lo que implica que la carga requiere `trust_remote_code=True` y revision del codigo incluido en el repositorio. Con 6 descargas y 0 likes en el momento de la consulta, es un modelo de nicho con muy poca traccion publica y sin documentacion tecnica detallada disponible en la informacion proporcionada.

Su relevancia radica en ser una alternativa ligera y especifica para turco, un idioma con menos cobertura que el ingles en el ecosistema open source. Sin embargo, la ausencia de model card detallada, benchmarks y datos de entrenamiento limita seriamente la evaluacion rigurosa de su calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (se infiere transformer decoder-only por el pipeline `text-generation`, sin confirmar) |
| Parametros totales | 823.702.080 (aproximadamente 0,82B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se listan variantes GGUF o cuantizadas) |
| Idiomas soportados | turco (`tr`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 3,3 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Codigo | personalizado (`custom-code`, requiere `trust_remote_code`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Por el pipeline declarado (`text-generation`) y el tag `mercan`, se trata presumiblemente de un modelo autoregresivo de generacion de texto, pero no se confirma si es un transformer decoder-only clasico, un modelo hibrido o alguna variante propietaria. El tag `custom-code` sugiere que la implementacion no sigue exclusivamente las clases estandar de `transformers`, lo que refuerza la necesidad de revisar el codigo del repositorio antes de usarlo en produccion.

Tampoco hay datos sobre el corpus de entrenamiento: no se indica el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF, DPO o instruction tuning. No se documentan innovaciones tecnicas destacables (decodificacion especulativa, atencion lineal, etc.). Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto en turco como capacidad principal declarada.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidad multilingue: limitada al turco segun el campo `language: tr`; no se declaran otros idiomas.
- No se documentan capacidades especiales como modo thinking, vision, audio o matemáticas avanzadas.
- El pipeline `text-generation` confirma la generacion autoregresiva basica, pero no hay detalle sobre instruction following o chat template.

## Casos de uso

- Generacion de contenido en turco: el modelo puede emplearse para redactar textos, resumenes o borradores en turco en aplicaciones editoriales o de marketing, aprovechando su especializacion idiomatica y su tamano reducido para despliegues ligeros.
- Prototipado rapido de asistentes conversacionales en turco: con 0,82B de parametros, es viable ejecutarlo en hardware modesto para validar flujos de chat antes de escalar a modelos mayores.
- Completado de texto en herramientas internas: integrable en editores o formularios para autocompletar contenido en turco, siempre que se valide la calidad de salida mediante pruebas propias.
- Filtrado y clasificacion ligera de texto turco: aunque no se declara fine-tuning para clasificacion, la generacion condicionada permite construir clasificadores por prompt en entornos con presupuesto de computo limitado.
- Investigacion academica sobre modelos pequenos en turco: util como linea base para comparar tecnicas de entrenamiento o cuantizacion en un idioma de recursos medios.
- Despliegue en entornos con restricciones de VRAM: al ser un modelo de menos de 1B de parametros, puede ejecutarse en GPU consumer o incluso en CPU con cuantizacion, si bien no se ofrecen pesos cuantizados oficiales.
- Educacion y demostraciones: adecuado para ensenar conceptos de generacion de texto y evaluacion de modelos en turco sin requerir infraestructura grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,6-2 GB solo para pesos, mas overhead de activaciones y KV cache; en la practica, entre 2 y 4 GB segun longitud de contexto y batch.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, aproximadamente 0,5-0,7 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (por ejemplo, RTX 3050, RTX 4060, RTX 3060) deberia ser suficiente para inferencia en fp16 con contextos moderados. GPU de datacenter (A100, H100) no son necesarias y estarian sobredimensionadas.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con 4 GB o mas, aunque no se han publicado requisitos oficiales.
- Opciones de despliegue: al usar `custom-code`, la carga requiere `trust_remote_code=True` en `transformers`. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama no son opciones directas sin conversion previa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a caracteristicas estructurales. Los modelos comparables se indican como referencia de categoria (aproximadamente 0,5-1B de parametros), sin datos verificados de rendimiento para Mercan-0.8.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mercan-0.8 | 823,7M | no disponible | turco | CC-BY-4.0 | gated en Hugging Face |
| Qwen2.5-0.5B | 0,49B | 32K | multilingue (incluye turco) | Apache 2.0 | abierta |
| Llama 3.2 1B | 1,24B | 128K | multilingue | Llama 3.2 Community | gated |
| SmolLM2-1.7B | 1,7B | 8K | ingles principalmente | Apache 2.0 | abierta |

La comparativa de rendimiento no esta disponible porque Mercan-0.8 no publica benchmarks. La principal diferencia frente a alternativas como Qwen2.5-0.5B es la especializacion en turco y la licencia CC-BY-4.0, aunque el acceso restringido y la falta de documentacion reducen su atractivo frente a modelos abiertos con soporte multilingue.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser un modelo entrenado presumiblemente con datos en turco, puede heredar sesgos de sus fuentes, pero no hay documentacion al respecto.
- Riesgo de alucinacion: no cuantificado; los modelos de menos de 1B de parametros suelen presentar tasas de alucinacion elevadas en tareas de conocimiento factual.
- Limitaciones de contexto: la longitud de contexto no esta documentada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Limitaciones de idioma: solo se declara turco; el rendimiento en otros idiomas es desconocido y probablemente deficiente.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribucion, pero exige cumplir las condiciones de atribucion y no impone restricciones adicionales conocidas. El acceso gated anade un requisito operativo: aceptar condiciones en Hugging Face antes de descargar.
- Codigo personalizado: el tag `custom-code` implica ejecutar codigo del repositorio con `trust_remote_code=True`, lo que conlleva riesgos de seguridad si no se audita.
- Falta de documentacion: sin model card detallada, sin benchmarks y sin datos de entrenamiento, no es recomendable para produccion sin una evaluacion propia exhaustiva.
- Traccion minima: 6 descargas y 0 likes indican ausencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MercanAI/mercan-0.8
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
