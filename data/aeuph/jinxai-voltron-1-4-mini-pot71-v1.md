# AEUPH/jinxai-voltron-1.4-mini-pot71-v1

## Resumen

AEUPH/jinxai-voltron-1.4-mini-pot71-v1 es una publicacion de cuantizacion extrema de bajo precision del modelo base Akahsizrr/voltron-1.4-mini, realizada por el autor AEUPH dentro de su familia de builds "JINXAI EISEN-NC7". No es un modelo entrenado desde cero, sino un checkpoint fine-tuned y cuantizado con un esquema propio denominado PoT 7+1 (power-of-two), que reduce el checkpoint original de 3,71 GB a 1,55 GB, es decir, una reduccion de 2,4x con aproximadamente 3,324 bits por peso en las capas lineales.

El objetivo es demostrar que se puede comprimir un modelo de aproximadamente 1,5-2 mil millones de parametros a ~3,3 bits/peso manteniendo una similitud coseno media de 0,981594 frente a los pesos originales y una retencion de super-pesos atipicos de 1,0. El checkpoint incluye un desempaquetador propio (pot71_loader.py) y metadatos de telemetria (telemetry.json) que permiten reconstruir cada tensor cuantizado a FP16 antes de la inferencia.

Su relevancia radica en el interes practico por tecnicas de cuantizacion sub-4 bits que no dependan de kernels especializados (el codebook usa solo desplazamientos de potencia de dos) y por la integracion declarada con un ecosistema MCP 2.0 propio del autor. El repositorio es muy reciente (creado y actualizado el 26 de diciembre de 2026), con 0 descargas y 0 likes en el momento de la consulta, y la licencia figura como "other" sin terminos detallados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia lfm3, segun el tag del repositorio); detalles de capas no disponibles |
| Parametros totales | No disponible de forma explicita; el checkpoint cuantizado ocupa 1,7 GB y el tag sugiere un modelo "1.4-mini" (tamano exacto no confirmado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | PoT 7+1: codebook por fila de potencias de dos {0, +-s, +-2s, +-4s} con exponente int8 por fila, mas 2% de valores de escape FP16 sin acotar; ~3,324 bits por peso en capas lineales |
| Idiomas soportados | No disponible |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | safetensors con tensores empaquetados (sufijos .pot71_packed, .pot71_exp, .pot71_esc) y desempaquetado mediante pot71_loader.py |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Akahsizrr/voltron-1.4-mini, etiquetado en el repositorio con la familia arquitectonica "lfm3". No se dispone de informacion sobre el numero de capas, dimensiones ocultas, mecanismo de atencion, datos de entrenamiento, numero de tokens, composicion del dataset ni si el modelo base empleo RLHF o DPO. El checkpoint hereda las capacidades conversacionales y de generacion de texto del modelo base, pero esta informacion no esta detallada en la documentacion proporcionada.

La innovacion tecnica del build reside exclusivamente en la cuantizacion. Cada fila de las 142 capas lineales cuantizadas se representa con un codebook de potencias de dos escalado por un exponente int8 por fila, lo que permite reconstruir el valor con desplazamientos de bits en lugar de multiplicaciones generales. Ademas, un 2% de los pesos seleccionados por magnitud (|w|) se almacena como valores de escape FP16 sin acotar, siguiendo la regla de la "familia AEUPH forge". Las 145 tensores frontera (embeddings, normalizaciones, lm_head, sesgos) se mantienen sin cuantizar en su dtype original. El protocolo de medicion de perplejidad utilizo fp16, 6 textos fijos (2.837 bytes UTF-8), cuantizacion RTN zero-shot y seleccion de edges por |w| * L2 de activaciones; la publicacion advierte que los pesos desplegados pueden diferir ligeramente de la ejecucion de PPL porque el empaquetado final usa solo |w|.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tags conversational y text-generation).
- Razonamiento y generacion de codigo: solo inferidas por herencia del modelo base; no se documentan capacidades especificas ni benchmarks en la informacion disponible.
- Soporte de tool calling / MCP: el autor declara integracion con una pasarela MCP 2.0 propia, pero no se detalla el mecanismo ni si es nativo del modelo.
- Capacidades de agente: referenciadas por el "Interactive Agent Studio Space" de la familia, sin especificacion tecnica disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas del repositorio esta vacio).
- Modo de razonamiento explicito (etiquetas think): no se menciona en la model card.

## Casos de uso

- Experimentacion en cuantizacion sub-4 bits: el checkpoint sirve como caso de estudio reproducible para investigadores que evaluen codebooks de potencia de dos con exponente por fila, gracias a los scripts de desempaquetado y a telemetry.json con formas de cada capa.
- Despliegue en GPU de gama media con presupuesto de VRAM reducido: con 1,55-1,7 GB de pesos cuantizados, el modelo puede cargarse en GPUs consumer de 8-16 GB una vez desempaquetado capa a capa a FP16.
- Investigacion sobre fidelidad de cuantizacion: la tabla de PPL/BPB y las metricas de similitud coseno permiten comparar el impacto de la cuantizacion frente al baseline FP16 en tareas de generacion.
- Integracion en prototipos de agentes mediante la pasarela MCP 2.0 declarada por el autor: util para validar flujos de tool calling en entornos experimentales, no de produccion.
- Generacion de texto conversacional en entornos locales con llama.cpp o vLLM: requiere implementar el desempaquetador pot71_loader.py antes de pasar los pesos al runtime, por lo que solo es viable para equipos con capacidad de escribir codigo de carga personalizado.
- Evaluacion comparativa de familias de cuantizacion AEUPH EISEN-NC7: este build puede compararse con otras variantes de la familia (nc5, nc7) publicadas por el mismo autor para medir el compromiso entre bpw y perplejidad.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a la medicion de perplejidad sobre un corpus fijo de 6 textos (2.837 bytes UTF-8, 412 tokens, sin chat template, en GPU NVIDIA A16):

| Regimen | bpw | PPL | BPB | Top-1 vs FP16 | Top-5 vs FP16 | KL vs FP16 |
|---|---:|---:|---:|---:|---:|---:|
| FP16 baseline | 16,00 | 203,76 | 1,988 | 100,0% | 100,0% | 0,000 |
| PoT71_2pctEsc_3.26b | 3,26 | 424,55 | 2,262 | 48,5% | 81,1% | 1,104 |

Otras metricas reportadas para el build: similitud coseno media de 0,981594, retencion de super-pesos atipicos de 1,0, 142 capas lineales cuantizadas y 145 tensores frontera sin cuantizar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. El salto de perplejidad (203,76 a 424,55) y la caida de Top-1 al 48,5% indican una degradacion significativa pese a la similitud coseno alta.

## Requisitos de hardware

- VRAM: aproximadamente 1,7 GB para los pesos cuantizados en disco, mas memoria para descomprimir una capa a FP16 y para el runtime. En inferencia completa a FP16 tras desempaquetar todo, el requisito estimado es de 3-4 GB para pesos; el tamaño exacto de parametros no esta confirmado.
- GPU recomendadas: la medicion de PPL se realizo en NVIDIA A16 (16 GB). No hay datos de latencia ni throughput en H100, A100 o similares.
- GPU consumer: cabe en GPUs de 8, 12 y 16 GB (RTX 3060, 4060 Ti, 4070, 4080, 5060, 5090) siempre que el runtime soporte el esquema de cuantizacion; con 4-6 GB de VRAM es probable que entre, pero no se ha verificado.
- Opciones de despliegue: no hay integracion confirmada con vLLM, llama.cpp, Ollama o TGI. La carga requiere safetensors mas el script pot71_loader.py y telemetry.json, por lo que el despliegue directo con los runtimes habituales no es posible sin convertir previamente los pesos a un formato estandar.
- Latencia y throughput: no disponibles. El proceso de desempaquetado por capa en CPU anade una sobrecarga no cuantificada en la documentacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Rendimiento |
|---|---|---|---|---|---|
| AEUPH/jinxai-voltron-1.4-mini-pot71-v1 | No confirmado (familia 1.4-mini) | No disponible | other | PoT 7+1, ~3,3 bpw | PPL 424,55 a 3,26 bpw |
| Akahsizrr/voltron-1.4-mini (base) | No disponible | No disponible | No disponible | Sin cuantizar | No disponible |
| Otras builds AEUPH EISEN-NC7 (familia jinxai) | No disponible | No disponible | other | PoT con codebook de potencias de dos | No disponible |
| Modelos sub-4 bits de 1-2B (varias familias) | No disponible | No disponible | Variable | Principales familias de cuantizacion | Datos no recopilados |

No se dispone de comparativas publicadas en el repositorio frente a modelos de terceros. Las builds de la misma familia AEUPH son el unico punto de referencia documentado.

## Limitaciones y advertencias

- Degradacion de calidad: pese a la similitud coseno de 0,98, la perplejidad se duplica (203,76 a 424,55) y la coincidencia Top-1 cae al 48,5%, lo que sugiere una fidelidad insuficiente para tareas sensibles al detalle.
- Incompatibilidad con runtimes estandar: la carga exige el script pot71_loader.py y el archivo telemetry.json; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI, por lo que no puede desplegarse en produccion sin trabajo adicional.
- Advertencia del autor sobre pesos desplegados: la seleccion de los escapes FP16 difiere entre el protocolo de PPL (|w| * L2 de activaciones) y el empaquetado final (solo |w|), por lo que las metricas reportadas no corresponden exactamente al checkpoint publicado.
- Licencia "other": no se detallan terminos de uso comercial, atribucion ni redistribucion; la reutilizacion en producto requiere contactar con el autor.
- Idiomas y contexto no documentados: el repositorio no declara idiomas ni longitud de ventana, lo que impide evaluar su idoneidad multilingue o para contextos largos.
- Sesgos y alucinacion: no se han publicado evaluaciones de sesgo ni de tendencia a la alucinacion; deben asumirse los del modelo base, no documentados.
- Madurez del proyecto: 0 descargas y 0 likes en el momento de la consulta, creado el mismo dia de la ficha; no hay evidencia externa de uso en produccion ni revisiones de la comunidad.
- Ecosistema propietario: la integracion con la pasarela MCP 2.0 y el "Agent Studio" enlazados apuntan a un stack externo del autor sin documentacion tecnica publica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AEUPH/jinxai-voltron-1.4-mini-pot71-v1
- Modelo base: https://huggingface.co/Akahsizrr/voltron-1.4-mini
- Interactive Agent Studio Space: https://huggingface.co/spaces/AEUPH/jinxai-nc5-ue-pro-agent-studio
- Benchmarks GPU verificados: https://mcp.dubwarz.live/benchmarks
- Pasarela MCP 2.0 en vivo: https://mcp.dubwarz.live/MCP
