# flintglass/Gemma-4-26B-A4B-PrismNginx

## Resumen

Gemma-4-26B-A4B-PrismNginx es un adaptador LoRA PEFT entrenado sobre el modelo base google/gemma-4-26b-a4b-it, un transformer Mixture-of-Experts (MoE) de 26.000 millones de parametros totales con 4.000 millones activos por token. Lo desarrolla el usuario flintglass y esta especializado en la generacion y validacion de configuraciones de NGINX para entornos de produccion, con enfasis en seguridad TLS, higiene de proxy inverso y conformidad con el AST de `crossplane`, la herramienta oficial de NGINX Inc.

El adaptador se entrena sobre el corpus sintetico flintglass/PrismNginx-Hard-Corpus (licencia Apache-2.0) y anade verificacion de ejecucion: las configuraciones generadas se validan contra el parser real de NGINX. Segun la model card, eleva el All-Pass@1 del 7,80% del modelo base al 98,00% en el conjunto hard_test de 500 configuraciones repartidas en cuatro dominios empresariales disjuntos, manteniendo un 98,40% de AST valido y de endurecimiento de seguridad.

Es relevante porque demuestra un patron de especializacion vertical barata: un adaptador LoRA de 0,1 GB sobre un MoE abierto supera en una tarea acotada y verificable a modelos frontera de mayor tamano (Qwen3.8-27B, DeepSeek-V3.2, GPT-OSS-120B) que obtienen entre el 39,20% y el 89,20% de All-Pass@1 en el mismo benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) sobre Gemma-4-26B-A4B; adaptador LoRA PEFT |
| Parametros totales | 26.000 millones (modelo base); el adaptador LoRA ocupa 0,1 GB en disco |
| Parametros activos | 4.000 millones (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en este repositorio; existe una version GGUF Q4_K_M en flintglass/Gemma-4-26B-A4B-PrismNginx-GGUF |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, formato PEFT LoRA) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26b-a4b-it es un transformer de arquitectura MoE con 26.000 millones de parametros totales y 4.000 millones activos por token, lo que reduce el coste de inferencia frente a un modelo denso del mismo tamano. Sobre el se aplica un adaptador LoRA (PEFT) que no modifica los pesos originales y que se carga con `PeftModel.from_pretrained`.

El entrenamiento se realizo sobre flintglass/PrismNginx-Hard-Corpus, un dataset Apache-2.0 orientado a configuraciones NGINX dificiles. La model card destaca que las salidas se verifican contra el AST de `crossplane` (herramienta oficial de NGINX Inc.) y contra comprobaciones de seguridad de ejecucion, de modo que el ajuste penaliza configuraciones sintacticamente validas pero inseguras o con comportamiento incorrecto de proxy. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos no estan disponibles.

La innovacion tecnica destacable es el bucle de verificacion por ejecucion: el corpus y la evaluacion se apoyan en un parser real en lugar de en juicios humanos o de modelo, lo que explica la diferencia de 90,20 puntos porcentuales en All-Pass@1 frente al modelo base.

## Capacidades

- Generacion de configuraciones NGINX completas y validas sintacticamente segun el AST de `crossplane` (98,40% de AST valido en hard_test).
- Endurecimiento de seguridad TLS: configuraciones con TLS 1.2/1.3 y sin la perdida de cabeceras por herencia de `add_header` (98,40% de exito en la metrica de seguridad).
- Higiene de proxy inverso: directivas de proxy correctas y sin fugas de cabeceras (98,40% en proxy hygiene).
- Reduccion de verbosidad: el modelo genera de media 1137,4 tokens frente a los 1395,1 del base, un 18,5% menos.
- Dominios empresariales: el benchmark cubre cuatro dominios disjuntos, lo que indica generalizacion mas alla de plantillas memorizadas.
- Idioma: solo ingles.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Generacion de configuraciones de proxy inverso en produccion: el modelo produce bloques `server` y `location` con TLS 1.2/1.3 y cabeceras de seguridad correctas, validables automaticamente con `crossplane` antes de aplicarlos, lo que evita el 98,40% de errores de AST que presenta el modelo base.
- Auditoria y correccion de configuraciones existentes: dado un `nginx.conf` con problemas de herencia de `add_header` o de protocolos TLS obsoletos, el adaptador reescribe la seccion afectada respetando la semantica de herencia de NGINX, un fallo clasico donde el base solo acierta el 9,40% de las veces en proxy hygiene.
- Automatizacion de cambios en pipelines de CI/CD: el adaptador puede integrarse como paso de generacion de configuracion en un pipeline que ejecute `crossplane` como gate; si el AST no valida, el cambio se rechaza antes de llegar a produccion.
- Plataformas de autoservicio para equipos de desarrollo: un portal interno que pida host, upstream y certificado y devuelva un `server` block endurecido, con la ventaja de que el modelo es local y no envia configuraciones internas a APIs externas.
- Migracion de configuraciones legadas: reescritura de configuraciones de versiones antiguas de NGINX a practicas actuales (TLS moderno, cabeceras de seguridad, directivas de proxy actualizadas) con verificacion automatica posterior.
- Formacion y revision de SRE: generacion de ejemplos contrastados de configuraciones seguras e inseguras para documentacion interna o ejercicios de revision, aprovechando que el corpus esta verificado por ejecucion.
- Asistentes de codigo especializados: integracion como modelo de autocompletado en editores para ficheros `.conf` de NGINX, donde el modelo base falla en el 92,20% de los casos completos y el adaptador acierta el 98,00%.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismNginx hard_test` (n=500 configuraciones, 4 dominios empresariales disjuntos):

| Modelo | All-Pass@1 | AST valido | Seguridad | Proxy hygiene | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismNginx (26B-A4B MoE, 4B activos) | 98,00% | 98,40% | 98,40% | 98,40% | 1137,4 |
| Qwen3.8-27B (frontera) | 89,20% | 98,60% | 98,00% | 98,60% | 654,4 |
| Qwen3.6-35B-A3B (frontera) | 73,60% | 100,00% | 78,80% | 100,00% | 723,1 |
| DeepSeek-V3.2 (frontera) | 71,60% | 100,00% | 81,80% | 100,00% | 548,1 |
| Gemma-4-31B-IT (frontera) | 67,40% | 98,20% | 98,00% | 79,40% | 1030,7 |
| GPT-OSS-120B (frontera) | 39,20% | 53,60% | 51,60% | 51,20% | 1406,3 |
| google/gemma-4-26b-a4b-it (base) | 7,80% | 86,80% | 86,00% | 9,40% | 1395,1 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible; todas las cifras corresponden al benchmark especifico de configuraciones NGINX.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 0,1 GB y se suma a los pesos del modelo base. Con el base en bf16 (26.000 millones de parametros) se necesitan aproximadamente 52 GB de VRAM; en cuantizacion Q4_K_M (version GGUF publicada aparte) el peso ronda los 15-16 GB, aunque no se da una cifra oficial en la informacion disponible.
- GPU recomendadas: para bf16, A100 80 GB, H100 80 GB o H200; para la version GGUF Q4_K_M, RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes para cargar los pesos, con margen limitado para contexto largo.
- Cabe en GPU de consumo: si, en la variante GGUF Q4_K_M en tarjetas de 24 GB; en bf16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: PEFT + transformers para el adaptador; Ollama, llama.cpp y LM Studio para la version GGUF; vLLM y TGI no estan documentados para este adaptador en la informacion disponible.
- Latencia y throughput: no disponibles. La model card solo reporta la longitud media de salida (1137,4 tokens), no tiempos de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismNginx | 26B totales / 4B activos | no disponible | 98,00% | Apache-2.0 | LoRA PEFT (0,1 GB) + GGUF Q4_K_M |
| google/gemma-4-26b-a4b-it (base) | 26B totales / 4B activos | no disponible | 7,80% | Apache-2.0 | Pesos completos en Hugging Face |
| Qwen3.8-27B | 27B | no disponible | 89,20% | no disponible | Frontera, pesos no disponibles en el repo |
| DeepSeek-V3.2 | no disponible | no disponible | 71,60% | no disponible | Frontera, pesos no disponibles en el repo |
| GPT-OSS-120B | 120B | no disponible | 39,20% | no disponible | Frontera, pesos no disponibles en el repo |

La comparativa se limita al benchmark de configuraciones NGINX de la model card; no hay datos de contexto ni de rendimiento general para los modelos frontera en la informacion disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador esta entrenado exclusivamente para NGINX en ingles; no debe esperarse que mejore tareas generales de codigo, razonamiento o conversacion, y puede degradarlas respecto al modelo base.
- Idioma: solo ingles; las peticiones o configuraciones con comentarios y documentacion en castellano no estan cubiertas.
- Sesgos: no se documentan sesgos conocidos, pero el corpus sintetico puede sobrerrepresentar ciertos patrones empresariales y no cubrir configuraciones exoticas (stream, mail, modulos de terceros).
- Riesgo de alucinacion: aunque el 98,40% de AST valido es alto, un 1,60% de salidas no parsea y un 1,60% falla en seguridad; en produccion es obligatorio validar con `crossplane` y revisar las cabeceras antes de aplicar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo base google/gemma-4-26b-a4b-it tiene su propia licencia de Google, que debe verificarse por separado y puede imponer condiciones adicionales no cubiertas por la licencia del adaptador.
- Dependencia del base: el adaptador no es autonomo; requiere descargar el modelo base de 26.000 millones de parametros o usar la variante GGUF publicada aparte.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de validacion independiente por terceros.
- No se documenta longitud de contexto, tipos de cuantizacion soportados por el adaptador ni compatibilidad con vLLM o TGI.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismNginx
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismNginx-Hard-Corpus
- Version GGUF Q4_K_M: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismNginx-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it
