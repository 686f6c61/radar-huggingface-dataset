# MultAI/Devstral-Small-2-24B-16GB-HPTQ

## Resumen

MultAI/Devstral-Small-2-24B-16GB-HPTQ es una version cuantizada del modelo mistralai/Devstral-Small-2-24B-Instruct-2512, orientada a tareas de agente de codigo. La cuantizacion la ha realizado MultAI con su herramienta NEXUS Edge v0.5.0, aplicando un esquema propio denominado HPTQ-INT4 sobre superbloques rotados, a partir de los pesos originales en F8_E4M3 con escalares weight_scale_inv.

El resultado es un paquete GGUF de aproximadamente 16 GB que permite ejecutar un modelo de ~24 mil millones de parametros en hardware de consumo, con una ventana declarada de 16384 tokens en la configuracion de ejemplo. El modelo base deriva de la familia Devstral de Mistral, especializada en agentes de programacion e interaccion con herramientas.

Su relevancia radica en que reduce la huella de memoria de un modelo de codigo de 24B a un tamano manejable en GPU de consumo, manteniendo una licencia permisiva Apache 2.0. No obstante, la ficha del modelo es extremadamente escueta: no publica benchmarks, ni datos de entrenamiento, ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Devstral-Small-2-24B-Instruct-2512 (detalles internos no disponibles); empaquetado con superbloques HPTQ rotados |
| Parametros totales | ~24B (segun el nombre del base model) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | 16384 tokens en el ejemplo de ejecucion (--max-seq 16384); contexto nativo del base no disponible |
| Tipos de cuantizacion | HPTQ-INT4 (MoeCompact), pesos fuente F8_E4M3 con weight_scale_inv de tipo escalar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (acompanado de tokenizer.json) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de mistralai/Devstral-Small-2-24B-Instruct-2512, un modelo de la familia Devstral de Mistral orientado a agentes de codigo. La arquitectura interna del base (numero de capas, dimensiones, tipo de atencion, etc.) no se detalla en la informacion disponible. El proceso de cuantizacion, segun la model card, dequantiza los pesos originales en F8_E4M3 junto con sus escalares weight_scale_inv y los reorganiza en superbloques HPTQ rotados, con perfil Tekken/Mistral para agentes de codigo.

No se aportan datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, fases de RLHF o DPO) ni innovaciones adicionales mas alla del propio esquema de cuantizacion HPTQ. El runtime propietario asociado (nexus-edge) sugiere que la inferencia esta pensada para ejecutarse con herramientas de MultAI, aunque el artefacto se distribuye en formato GGUF.

## Capacidades

- Generacion de texto y razonamiento, heredadas del modelo base Devstral-Small-2-24B-Instruct-2512.
- Programacion y asistencia a agentes de codigo: el base esta orientado a tareas de agentes software, aunque la ficha no detalla capacidades concretas.
- Soporte de tool calling y function calling: no disponible de forma explicita en la ficha; se presume por el proposito del modelo base, pero no esta documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado en la ficha.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Asistencia a la programacion en local: ejecutar un modelo de ~24B dedicado a codigo en una estacion de trabajo de consumo gracias a la cuantizacion INT4 de 16 GB, evitando envios de codigo a la nube.
- Generacion de codigo en pipelines de CI/CD: integrar el modelo en tareas automatizadas de revision o generacion de codigo con una ventana de 16384 tokens, suficiente para ficheros y diffs medios.
- Agentes de desarrollo autonomos en local: el modelo base Devstral esta orientado a agentes de codigo, por lo que puede emplearse en bucles de edicion y ejecucion de herramientas con el runtime nexus-edge.
- Prototipado educativo y experimental: permite estudiar tecnicas de cuantizacion HPTQ y superbloques rotados sobre un modelo de codigo abierto con licencia Apache 2.0.
- Despliegue en entornos con GPU limitada: opcion para equipos que quieren un modelo de codigo de 24B en una GPU de 24 GB o incluso en configuraciones con descarga de capas a memoria del sistema (--host-embed en el ejemplo).
- Evaluacion de tecnicas de cuantizacion frente a otras alternativas GGUF (p. ej., comparacion de calidad INT4 HPTQ frente a Q4_K_M en tareas de codigo).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: pesos ~16 GB en HPTQ-INT4; con cache KV k4v2 y 16384 tokens, el consumo total depende del modelo base (no disponible) pero previsiblemente en el entorno de 18-24 GB.
- GPU recomendadas: RTX 4090 (24 GB) o A10G/L4 24 GB como minimo practico; A100 40/80 GB o H100 para margen amplio.
- GPU de consumo: cabe en una RTX 4090 24 GB con configuraciones k4v2 y ventanas moderadas; podria ejecutarse en GPUs de 16 GB solo con ventanas cortas o descarga parcial.
- Opciones de despliegue: runtime oficial nexus-cli (libreria multai-nexus-edge con wheels de consumo); al ser GGUF, en teoria puede usarse con llama.cpp, Ollama o vLLM si soportan el esquema HPTQ (compatibilidad no verificada en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MultAI/Devstral-Small-2-24B-16GB-HPTQ | ~24B (cuantizado INT4) | 16384 en ejemplo | Apache 2.0 | Hugging Face |
| mistralai/Devstral-Small-2-24B-Instruct-2512 | ~24B | no disponible | Apache 2.0 (segun el base) | Hugging Face |
| Otras cuantizaciones GGUF del mismo base (Q4_K_M, etc.) | ~24B | segun configuracion | Apache 2.0 | no disponible |

Los datos de rendimiento comparativo no estan disponibles; la principal diferencia frente al base es la cuantizacion a INT4 con el esquema HPTQ de MultAI.

## Limitaciones y advertencias

- La ficha del modelo es extremadamente escueta: no hay datos de benchmarks, idiomas, contexto nativo ni detalles de arquitectura del base.
- Al ser una cuantizacion INT4, es previsible cierta perdida de calidad respecto a los pesos originales, especialmente en tareas de codigo sensibles a precision; no se publican mediciones.
- El modelo se distribuye con un runtime propietario (nexus-edge) del que no se detalla el soporte ni la compatibilidad con runners GGUF estandar.
- Riesgo de alucinacion y sesgos propios de un modelo de codigo de 24B; no documentados por el autor.
- Licencia Apache 2.0 permisiva para uso comercial, heredada del modelo base, pero no se incluye aviso legal adicional ni limitaciones especificas.
- Modelo con 0 descargas y 0 likes en Hugging Face a fecha de la ficha; no hay evidencia de uso en produccion ni validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/MultAI/Devstral-Small-2-24B-16GB-HPTQ
- Repositorio del runtime: https://github.com/MultAI-Technologies-Inc/nexus-edge
- Modelo base: mistralai/Devstral-Small-2-24B-Instruct-2512 (referenciado en los tags de la ficha)
