# forkjoin-ai/lfm2.5-8b-a1b-moe-nf4-v2

## Resumen

LFM2.5-8B-A1B-MoE-NF4-v2 es una version cuantizada del modelo LFM2.5-8B-A1B, una arquitectura de mezcla de expertos (MoE) con 8.000 millones de parametros totales y aproximadamente 1.000 millones de parametros activos por token (de ahi la designacion A1B). El autor del repositorio es forkjoin-ai, que publica esta variante como un brazo de una "escalera de precision" interna: un experimento controlado para medir el efecto de distintas precisiones de cuantizacion sobre la calidad del modelo.

La particularidad de esta version es que cuantiza los expertos del MoE en formato NF4 (NormalFloat 4 bits) mediante bitsandbytes, capa por capa, mientras que los parametros no expertos se distribuyen en un unico fichero safetensors de 1,34 GiB. El autor documenta un error relativo medido del 15,55 % en los expertos, aunque afirma que en su bateria de seis prompts esa degradacion resulto indistinguible de la version de 8 bits.

El modelo es relevante como pieza de investigacion sobre cuantizacion de arquitecturas MoE, no como modelo de produccion: el propio autor lo marca como superado por su variante int4pack para cualquier uso que requiera recargas bit-exactas. El repositorio ocupa 4,0 GB y se distribuye bajo licencia MPL-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) basada en LFM2.5 |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | aproximadamente 1.000 millones (1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NF4 (4 bits) para expertos; pesos no expertos en safetensors |
| Idiomas soportados | no disponible |
| Licencia | MPL-2.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (22 shards por capa para expertos NF4 + 1 fichero no experto) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 8B parametros totales de los que 1B se activan por token, lo que reduce el coste computacional de inferencia respecto a un modelo denso del mismo tamano. Esta variante concreta no reentrena ni ajusta el modelo, sino que aplica cuantizacion post-entrenamiento a los pesos de los expertos en formato NF4 mediante la libreria bitsandbytes, organizada en 22 shards por capa.

El autor indica que esta version se genero "tras la correccion de ordenacion" (ordering fix), lo que sugiere que una version previa presentaba un problema en el orden de los tensores cuantizados. No se proporcionan datos sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO. La innovacion tecnica documentada es la propia metodologia de evaluacion: una escalera de precision que compara distintas profundidades de bits sobre los mismos prompts.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base LFM2.5-8B-A1B, aunque la model card no las detalla.
- Codigo y matematicas: no documentadas en la informacion disponible.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (thinking mode, vision, audio): no documentadas.
- Uso previsto: brazo historico de una escalera de precision para reproducir mediciones de error de cuantizacion.

## Casos de uso

- Investigacion sobre cuantizacion de MoE: sirve para reproducir el experimento que compara NF4 frente a 8 bits en los expertos, midiendo error relativo por capa con los 22 shards disponibles.
- Analisis de sensibilidad por capa: al publicarse los expertos cuantizados capa por capa, permite estudiar que capas toleran peor la cuantizacion de 4 bits.
- Validacion de pipelines de cuantizacion: util como referencia para comprobar que una herramienta de cuantizacion (bitsandbytes, en este caso) produce los tensores esperados tras la correccion de ordenacion.
- Docencia y formacion: ejemplo concreto de los compromisos entre tamano en disco (4,0 GB), precision y calidad en modelos MoE.
- Pruebas de despliegue en transformers: el repositorio declara compatibilidad con la libreria transformers y con endpoints, lo que permite validar flujos de carga de modelos cuantizados.
- Comparacion de formatos de 4 bits: confrontar NF4 con int4pack sobre los mismos prompts para decidir el formato de una implementacion futura.
- Reproduccion de mediciones internas: el autor lo destina explicitamente a reproducir la escalera de precision descrita en su documentacion CORTEX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es el error relativo medido del 15,55 % en los expertos cuantizados a NF4, que el autor describe como indistinguible de 8 bits en una evaluacion cualitativa de seis prompts.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 4,0 GB en disco; con overhead de activaciones y cache KV, una GPU de 8 GB deberia ser suficiente para contextos moderados, aunque no se dispone de mediciones oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en RTX 3060 Ti, RTX 4060 Ti, RTX 4070 y superiores.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del repositorio, aunque no esta verificado por el autor.
- Opciones de despliegue: transformers (declarado); compatibilidad con endpoints. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| LFM2.5-8B-A1B-MoE-NF4-v2 | 8B | ~1B | no disponible | MPL-2.0 | Version NF4, superada por int4pack |
| LFM2.5-8B-A1B-MoE-int4pack | 8B | ~1B | no disponible | no disponible | Variante recomendada por el autor para recargas bit-exactas |
| Modelo base LFM2.5-8B-A1B | 8B | ~1B | no disponible | no disponible | Pesos sin cuantizar de referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla de la afirmacion cualitativa del autor sobre seis prompts.

## Limitaciones y advertencias

- Version superada: el autor recomienda explicitamente la variante int4pack para cualquier uso que requiera recargas bit-exactas.
- Error de cuantizacion: 15,55 % de error relativo medido en los expertos, aunque el autor lo considera indistinguible de 8 bits en su evaluacion limitada.
- Evaluacion insuficiente: la conclusion de equivalencia se basa en solo seis prompts, sin benchmarks estandar ni metricas reproducibles publicadas.
- Licencia: MPL-2.0 segun el fichero LICENSE enlazado, aunque la etiqueta de Hugging Face figura como "other"; conviene verificar los terminos exactos antes de uso comercial.
- Idiomas y contexto: no documentados, lo que impide garantizar comportamiento multilingue ni planificar despliegues con ventanas largas.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible.
- Madurez: repositorio con cero descargas y cero likes, creado y actualizado el mismo dia, sin pipeline declarado; no es un artefacto listo para produccion.
- Trazabilidad: parte de la documentacion interna del autor (CORTEX) no es verificable de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/forkjoin-ai/lfm2.5-8b-a1b-moe-nf4-v2
- Licencia (monorepo del autor): https://github.com/forkjoin-ai/monorepo/blob/main/LICENSE
- Documentacion interna citada: `open-source/gnosis/gnosis-ken/CORTEX.md` §5ep–§5ex (referencia en la model card, sin URL publica)
