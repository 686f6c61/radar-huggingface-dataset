# dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF

## Resumen

`dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF` es una cuantizacion en formato GGUF para llama.cpp de un modelo derivado de `Qwen/Qwen4-35B-A3B`, un modelo de mezcla de expertos (MoE) publicado por el equipo Qwen y adaptado por el usuario dakeldani bajo el nombre "filibustero-cyber-red". El repositorio contiene los pesos cuantizados orientados a inferencia local de texto conversacional, y su licencia declarada en el Hub es Apache 2.0.

La ficha se basa unicamente en los metadatos publicados en Hugging Face (ID, etiquetas, licencia, parametros declarados, tamano del repositorio y modelo base). No hay model card descriptiva, datos de entrenamiento, benchmarks ni informacion de idiomas accesibles en la informacion proporcionada, por lo que la mayoria de campos tecnicos se marcan como "no disponible". Aun asi, el modelo es relevante para desarrolladores que quieran probar variantes cuantizadas de modelos MoE medianos en entornos locales o con llama.cpp servidor, siempre atendiendo al acceso restringido del repositorio.

El tamano del repositorio (266,7 GB) indica que contiene multiples archivos de cuantizacion para distintos niveles de precision; no se especifica que cuantizaciones concretas incluye. Los metadatos del Hub declaran 55.518.065.792 parametros en pesos completos, cifra que no coincide con el nombre comercial "35B-A3B" y que debe tratarse con cautela hasta validacion directa de los archivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) segun etiquetas del Hub; detalle de capas, dimensiones y atencion no disponible |
| Parametros totales | 55.518.065.792 segun metadatos del Hub (el nombre del modelo indica 35B; discrepancia no resuelta) |
| Parametros activos | Indicado "A3B" en el nombre del modelo (aprox. 3B activos); no confirmado en la informacion disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Contenedor GGUF; niveles concretos (Q4, Q5, Q8, etc.) no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

los metadatos del Hub etiquetan el modelo como MoE (`moe`) y lo vinculan como cuantizacion de `Qwen/Qwen4-35B-A3B`, un modelo base de Qwen con arquitectura de mezcla de expertos. El nombre "A3B" sugiere que solo una fraccion pequena de parametros (del orden de 3 mil millones) se activa por token, lo que explicaria la eleccion de formato GGUF para inferencia en hardware modesto. Sin embargo, no hay model card incluida en la informacion disponible que describa la arquitectura exacta (numero de capas, numero de expertos, funcion de enrutamiento, uso de atencion lineal o estandar) ni la longitud de contexto nativa.

No se dispone de informacion sobre el corpus de entrenamiento, numero de tokens, composicion del dataset, procesos de alineacion (RLHF, DPO) ni sobre el procedimiento de "filibustero-cyber-red" aplicado por el autor del repositorio. Tampoco se documentan innovaciones tecnicas especificas ni si el ajuste implico una personalizacion de estilo, una variante de rol o un cambio de tokenizer. Cualquier afirmacion sobre estas cuestiones requeriria consultar el modelo base `Qwen/Qwen4-35B-A3B`, no disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional (`text-generation`, etiqueta `conversational`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Inferencia local mediante llama.cpp en formato GGUF.
- Arquitectura MoE con activacion dispersa, orientada a reducir coste computacional por token (segun nomenclatura "A3B").
- El resto de capacidades (razonamiento, codigo, matematicas, tool calling, function calling, agentes, multilingue, vision, audio, modo pensamiento con etiquetas think) no estan documentadas en la informacion disponible.

## Casos de uso

- Prototipado local de chatbots: el modelo se distribuye en GGUF y puede cargarse con llama.cpp o servidores compatibles (llama-server, Ollama, LM Studio), lo que permite levantar una API conversacional en una estacion de trabajo sin GPU de datacenter. La activacion dispersa MoE (si se confirma "A3B") reduce la latencia por token.
- Evaluacion de cuantizaciones de MoE: al estar el repositorio en formato GGUF con multiples niveles (a juzgar por los 266,7 GB), resulta util para comparar degradacion de calidad entre cuantizaciones sobre un mismo modelo base.
- Integracion en pipelines conversacionales con `endpoints_compatible`: permite exponer el modelo detras de un endpoint HTTP compatible con OpenAI y sustituir servicios externos en pruebas internas.
- Investigacion sobre adaptaciones comunitarias: util para analizar que hace una personalizacion como "filibustero-cyber-red" sobre un modelo base Qwen, comparando respuestas frente al modelo original.
- Inferencia en entornos con restricciones de red: la distribucion GGUF permite ejecucion totalmente offline, adecuada para entornos de laboratorio o desarrollo aislado.
- Evaluacion comparativa de MoE en consumer GPU: como alternativa a modelos densos del mismo rango de parametros activos, siempre que se disponga de VRAM suficiente o se use descarga parcial a RAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa, un modelo MoE con aproximadamente 55.500 millones de parametros almacenados requiere entre 30 y 40 GB en cuantizaciones de 4-5 bits si se ejecuta completamente en GPU; si se descargan expertos a RAM/CPU (offload), el requisito de VRAM puede bajar significativamente, a costa de velocidad.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de pesos completos, encajan tarjetas de datacenter (A100 80 GB, H100 80 GB) o multi-GPU consumer (2x RTX 4090) en configuraciones de carga completa.
- Cabe en consumer GPU: probablemente en una unica RTX 4090 (24 GB) solo con cuantizacion agresiva y offload; no confirmado.
- Opciones de despliegue: llama.cpp y servidores compatibles GGUF (llama-server, Ollama, LM Studio). vLLM y TGI no consumen GGUF directamente.
- Latencia y throughput: no disponibles. Dependen del nivel de cuantizacion, del numero de expertos activos por token y de la memoria ancho de banda de la GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| `dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF` | 55.518M segun Hub (nombre indica 35B/A3B) | no disponible | Apache 2.0 | GGUF | Cuantizacion comunitaria; acceso restringido |
| `Qwen/Qwen4-35B-A3B` | Segun nombre, 35B totales / ~3B activos | no disponible | no disponible en esta ficha | Pesos originales (no GGUF) | Modelo base; referencia para validar calidad frente a la cuantizacion |
| Otras cuantizaciones GGUF de Qwen MoE | Variable | no disponible | Depende del autor | GGUF | No se dispone de datos especificos en la informacion proporcionada |

No hay datos de benchmarks ni comparaciones cuantitativas oficiales en la informacion disponible; la comparativa anterior es estructural.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Discrepancia de parametros: el nombre indica "35B-A3B" mientras los metadatos del Hub reportan 55.518.065.792 parametros; debe verificarse antes de planificar hardware.
- No hay model card: se desconocen datos de entrenamiento, dataset, procesos de alineacion, idiomas y longitud de contexto.
- La personalizacion "filibustero-cyber-red" puede alterar el estilo, el tono o el comportamiento del modelo base; no se documenta su metodologia ni su impacto en sesgos o alucinacion.
- Licencia Apache 2.0 declarada por el autor del repositorio; el uso comercial esta permitido segun esa licencia, pero conviene revisar las condiciones del modelo base `Qwen/Qwen4-35B-A3B` por si imponen requisitos adicionales.
- Al tratarse de una cuantizacion, puede existir degradacion de calidad respecto a los pesos originales; no hay mediciones publicadas.
- Riesgo de alucinacion no cuantificado; no hay evaluaciones publicadas.
- No se especifica que niveles de cuantizacion contiene el repo ni su calidad; el tamano de 266,7 GB sugiere varios archivos, pero no se detalla su contenido.
- Tampoco esta confirmada la longitud de contexto efectiva en los GGUF ni el soporte multilingue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dakeldani/qwen4-35b-a3b-filibustero-cyber-red-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp (runtime recomendado por el formato): https://github.com/ggml-org/llama.cpp
