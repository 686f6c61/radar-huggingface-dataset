# Me-Daniel/Bienenelfe-Mini-5.4GB-GGUF

## Resumen

Bienenelfe-Mini es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por Aleph-Alpha, disenado para generacion de texto conversacional en aleman e ingles. El modelo cuenta con 11.924.513.024 parametros totales y aproximadamente 0,65B de parametros activos por token, lo que permite una inferencia eficiente en hardware con poca memoria. Su arquitectura MoE lo hace especialmente adecuado para despliegues en equipos con recursos limitados, como Macs con Apple Silicon y tarjetas graficas de gama media.

Esta ficha corresponde a la version cuantizada en formato GGUF publicada por el usuario Me-Daniel, que ofrece cuatro archivos de distintos tamanos (5.0 GB, 5.4 GB, 6.5 GB y 8.5 GB) optimizados mediante tecnicas de cuantizacion selectiva por capas. El trabajo destaca por lograr una deriva (KL divergence) significativamente menor respecto a los pesos originales en BF16 que las cuantizaciones estandar de Aleph-Alpha del mismo tamano, gracias a un reparto asimetrico de bits que prioriza atencion, experto compartido y embeddings.

La relevancia actual de esta ficha radica en que demuestra que es posible ejecutar un modelo MoE de casi 12B parametros en GPU de 8 GB o Macs de 12 GB con una calidad cercana al modelo original, lo que amplia el acceso a modelos de calidad a entornos de desarrollo y produccion con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 11.924.513.024 (aproximadamente 11,9B) |
| Parametros activos | 0,65B por token (aproximadamente) |
| Longitud de contexto | 32K (mencionado en la tabla de memoria GPU a 32K de contexto) |
| Tipos de cuantizacion | IQ3_XS (5.0 GB), IQ3_M (5.4 GB), IQ4_XS (6.5 GB), Q5_K_M (8.5 GB); atencion, experto compartido y embeddings en Q8_0 o Q6_K segun archivo; proyecciones gate/up en IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS o Q5_K; proyecciones down en MXFP4 o Q5_0 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

Bienenelfe-Mini emplea una arquitectura de mezcla de expertos (MoE) con 11,9B parametros totales y aproximadamente 0,65B activos por token. La model card de esta ficha no proporciona detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos corresponden al modelo base Aleph-Alpha/Bienenelfe-Mini y no estan disponibles en la informacion proporcionada.

La innovacion tecnica principal de esta ficha reside en el proceso de cuantizacion disenado por Me-Daniel. En lugar de aplicar una receta uniforme, se asigna un presupuesto de bits asimetrico: la atencion y el experto compartido (solo unos 0,34 GB a 8 bits) se mantienen en Q8_0 o Q6_K, mientras que los expertos enrutados (gate y up) se cuantizan de forma agresiva con IQ2_S, IQ3_XXS o IQ3_S segun la capa, seleccionado mediante una lista de precios medida por grupos de cinco capas. Las proyecciones down de los expertos, que tienen filas de 192 valores y no son compatibles con los tipos K e IQ (que requieren multiplos de 256), se recodifican en MXFP4 (4,25 bits) con un codificador propio que elige la escala de cada bloque usando la matriz de importancia, algo que llama.cpp estandar ignora para MXFP4. La matriz de importancia se calibra en ingles y aleman. El resultado es una deriva KL hasta un 63% menor que la cuantizacion IQ3_XXS estandar del mismo tamano.

## Capacidades

- Generacion de texto conversacional en aleman e ingles.
- Razonamiento matematico: evaluado con MGSM en ingles (94,0% en BF16, hasta 95,2% en cuantizaciones) y aleman (88,4% en BF16, hasta 87,2% en cuantizaciones).
- Soporte de tool calling / function calling: evaluado con BFCL simple tool calls (88,5% en BF16, hasta 90,5% en cuantizaciones).
- Capacidad de razonamiento multi-paso con "reasoning effort low" segun el harness de evaluacion.
- Capacidades multilingues limitadas a aleman e ingles.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se mencionan capacidades de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en aleman e ingles: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto, adecuado para historiales largos de soporte tecnico o consultas de pedidos, con un consumo de memoria de 5,6 GB en GPU para el archivo de 5.0 GB.
- Generacion de codigo asistida en entornos con poca memoria: el archivo de 5.0 GB cabe en GPU de 8 GB y mantiene una KL de 0,083 en codigo, lo que permite usarlo en portatiles o estaciones de trabajo modestas para autocompletado y generacion de fragmentos.
- Agentes con tool calling: el modelo alcanza un 90,0% en BFCL simple tool calls con el archivo de 5.0 GB, por lo que es adecuado para pipelines de agentes que invocan APIs externas en produccion con restricciones de VRAM.
- Procesamiento de documentos en aleman: con 32K de contexto y buen rendimiento en MGSM aleman (86,4-87,2%), sirve para resumen y extraccion de informacion de contratos o informes tecnicos en aleman.
- Despliegue en Macs con Apple Silicon: los archivos de 5,4 GB y 8,5 GB estan pensados para Macs de 12 GB y 16 GB respectivamente, lo que permite ejecutar el modelo localmente en portatiles Apple sin GPU dedicada.
- Prototipado rapido de chatbots bilingues: la licencia Apache-2.0 y el formato GGUF facilitan la integracion con llama.cpp, Ollama o servidores locales para pruebas de concepto en aleman e ingles.
- Evaluacion de cuantizaciones en investigacion: los datos de KL divergence por conjunto de texto (Wikipedia inglesa y alemana, codigo, prosa, chats de tool calls) permiten usar esta ficha como referencia para estudiar el impacto de la cuantizacion selectiva en modelos MoE.

## Benchmarks y rendimiento

La model card proporciona resultados de KL divergence respecto a los pesos BF16 originales (menor es mejor) y de tareas (MGSM y BFCL). No se han publicado resultados de benchmarks clasicos como MMLU o HumanEval en la informacion disponible.

**KL divergence (16 chunks de 2.048 tokens por conjunto, llama.cpp b13186, 12 dic 2026):**

| Archivo | Tamano | Wikipedia EN | Wikipedia DE | Codigo | Prosa | Tool-call chats |
|---|---|---|---|---|---|---|
| Este 5.0 GB | 4,99 GB | 0,077 | 0,086 | 0,083 | 0,074 | 0,210 |
| Este 5.36 GB | 5,36 GB | 0,059 | 0,063 | 0,067 | 0,056 | 0,197 |
| Este 6.5 GB | 6,53 GB | 0,035 | 0,037 | 0,044 | 0,031 | 0,149 |
| Este 8.5 GB | 8,45 GB | 0,021 | 0,021 | 0,031 | 0,019 | 0,120 |
| IQ3_XXS (Aleph-Alpha) | 5,37 GB | 0,171 | 0,156 | 0,153 | 0,159 | 0,329 |
| IQ4_XS (Aleph-Alpha) | 6,57 GB | 0,070 | 0,074 | 0,072 | 0,066 | 0,211 |
| Q4_K_M (Aleph-Alpha) | 8,00 GB | 0,062 | 0,058 | 0,066 | 0,056 | 0,190 |
| Q6_K (Aleph-Alpha) | 10,77 GB | 0,032 | 0,031 | 0,041 | 0,028 | 0,151 |

**Benchmarks de tarea (llama-server, plantilla de chat propia, decodificacion greedy, reasoning effort low, 12 dic 2026):**

| Archivo | MGSM EN (250) | MGSM DE (250) | BFCL simple tool calls (400) |
|---|---|---|---|
| Original (BF16), referencia | 94,0% | 88,4% | 88,5% |
| Este 5.0 GB | 94,8% | 86,4% | 90,0% |
| Este 5.36 GB | 95,2% | 86,8% | 88,2% |
| Este 6.5 GB | 95,2% | 86,4% | 89,0% |
| Este 8.5 GB | 94,4% | 87,2% | 87,8% |
| IQ3_XXS (Aleph-Alpha, 5,37 GB) | 90,4% | 83,6% | 89,5% |
| IQ4_XS (Aleph-Alpha, 6,57 GB) | 95,2% | 86,4% | 90,5% |

Los cuatro archivos estan a nivel del original en las tres tareas (test pareado por item, p >= 0,22). El IQ3_XXS, del mismo tamano que el archivo de 5,4 GB, es inferior en matematicas en ambos idiomas (p = 0,022 en ingles, p = 0,017 en aleman). Los errores estandar son de aproximadamente +/-1,5 a +/-2 puntos.

## Requisitos de hardware

- VRAM estimada para inferencia a 32K de contexto: 5,6 GB (archivo 5.0 GB), 5,9 GB (5,4 GB), 7,1 GB (6,5 GB), 9,0 GB (8,5 GB).
- GPU recomendadas: el archivo de 5.0 GB cabe en GPU de 8 GB; el de 6,5 GB en GPU de 10 GB; el de 8,5 GB en GPU de 12 GB. No se especifican modelos concretos como A100, H100 o RTX 4090 en la informacion disponible.
- Macs con Apple Silicon: el archivo de 5,4 GB esta pensado para Macs de 12 GB; el de 8,5 GB para Macs de 16 GB.
- Cabe en GPU consumer: si, en tarjetas de 8 GB (archivo 5.0 GB), 10 GB (archivo 6,5 GB) y 12 GB (archivo 8,5 GB).
- Opciones de despliegue: llama.cpp (formato GGUF nativo), llama-server; compatible con endpoints. No se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La comparativa natural es con las cuantizaciones estandar de Aleph-Alpha del mismo modelo base, ya que no se proporcionan datos de otros modelos de la misma categoria.

| Modelo / archivo | Parametros | Contexto | KL (Wikipedia EN) | MGSM EN | BFCL tool calls | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Este 5.0 GB (IQ3_XS) | 11,9B totales / 0,65B activos | 32K | 0,077 | 94,8% | 90,0% | Apache-2.0 | GGUF en HF |
| Este 5.36 GB (IQ3_M) | 11,9B / 0,65B | 32K | 0,059 | 95,2% | 88,2% | Apache-2.0 | GGUF en HF |
| Este 6.5 GB (IQ4_XS) | 11,9B / 0,65B | 32K | 0,035 | 95,2% | 89,0% | Apache-2.0 | GGUF en HF |
| Este 8.5 GB (Q5_K_M) | 11,9B / 0,65B | 32K | 0,021 | 94,4% | 87,8% | Apache-2.0 | GGUF en HF |
| IQ3_XXS (Aleph-Alpha) | 11,9B / 0,65B | 32K | 0,171 | 90,4% | 89,5% | Apache-2.0 | GGUF en HF |
| IQ4_XS (Aleph-Alpha) | 11,9B / 0,65B | 32K | 0,070 | 95,2% | 90,5% | Apache-2.0 | GGUF en HF |
| Q6_K (Aleph-Alpha) | 11,9B / 0,65B | 32K | 0,032 | no disponible | no disponible | Apache-2.0 | GGUF en HF |

No se dispone de datos de modelos comparables de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al estar entrenado principalmente en aleman e ingles, puede presentar sesgos culturales y linguisticos de esos idiomas.
- Riesgo de alucinacion: no se proporcionan datos especificos; como todo modelo generativo, existe riesgo de alucinacion, especialmente en contextos largos o tareas fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: el modelo solo soporta aleman e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas. El contexto maximo documentado es de 32K tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion; no se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: los resultados de benchmarks tienen errores estandar de +/-1,5 a +/-2 puntos; las metricas de tool-call chats en KL divergence estan infladas por un limite de llama-perplexity que puntua los tokens especiales de la plantilla como texto plano, lo que afecta a todos los archivos por igual. El archivo de 5.0 GB usa atencion y embeddings en Q6_K en lugar de Q8_0, lo que segun la model card mide mejor a ese tamano pero puede implicar una deriva mayor en tareas sensibles a la atencion.
- La cuantizacion MXFP4 de las proyecciones down usa un codificador propio del autor; aunque los bloques son MXFP4 estandar, la seleccion de escalas con la matriz de importancia no es la que aplica llama.cpp estandar, lo que puede afectar a la reproducibilidad con herramientas estandar.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Me-Daniel/Bienenelfe-Mini-5.4GB-GGUF
- Modelo base: https://huggingface.co/Aleph-Alpha/Bienenelfe-Mini
- Repositorio llama.cpp (mencionado como libreria): no se proporciona URL en la informacion disponible
- Paper, blog o demo: no disponibles en la informacion proporcionada
