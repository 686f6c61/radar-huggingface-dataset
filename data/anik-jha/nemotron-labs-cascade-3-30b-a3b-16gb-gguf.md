# anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF es una version podada por expertos del modelo NVIDIA Nemotron-Labs-Cascade-3-30B-A3B, empaquetada en formato GGUF para llama.cpp y dimensionada para caber en GPUs de 16 GB. El autor original del modelo base es NVIDIA (a traves de Nemotron Labs); esta revision la publica el usuario anik-jha. El problema que resuelve es concreto: el modelo original en Q4_K_M ocupa 24,5 GB y necesita unos 24,8 GB de GPU con 32K de contexto, lo que lo deja fuera de tarjetas de gama alta de consumo. Esta build reduce el archivo a 13,1 GB y el uso de GPU a 13,4 GB con 32K de contexto.

Se trata de un modelo de mezcla de expertos (MoE) de 31.600 millones de parametros totales con unos 3.000 millones activos por token. La poda elimina la mitad de los expertos: se conservan 1.472 de los 2.944 repartidos en 23 capas de expertos, manteniendo un router que sigue eligiendo 6 expertos por token. El coste medido es una perdida de calidad: en una prueba rapida de 25 problemas de LiveCodeBench resolvio 19 frente a 23 del modelo sin podar.

Su relevancia actual es practica: demuestra que es posible ejecutar un modelo MoE de 30B con razonamiento y tool calling en una GPU de 16 GB (por ejemplo, una RTX 4090 o 5080) y, segun las mediciones del autor en una DGX Spark, con un contexto de hasta 128K a un sobrecoste marginal de memoria gracias a la combinacion de capas Mamba y capas de atencion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of experts (MoE) hibrida: 23 capas de expertos, 23 capas Mamba y 6 capas de atencion |
| Parametros totales | 31,6B en el modelo base; 16.886.578.048 segun metadatos del Hub para esta build podada |
| Parametros activos | ~3B por token (nombre A3B); 6 expertos seleccionados por token |
| Longitud de contexto | 32.768 tokens en la configuracion probada; se reportan mediciones con 128K |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado en este repo); cache KV en q8_0 |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (OpenMDW-1.1 de NVIDIA, referenciada como "other") |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repo: tamano del repo 13,1 GB, 821 descargas, 1 like, creado en 2026-12-21, actualizado en 2026-12-21. Modelo base: nvidia/Nemotron-Labs-Cascade-3-30B-A3B (relacion quantized).

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de 31,6B parametros totales. Cada una de las 23 capas de expertos contiene 128 subredes expertas y un router que selecciona 6 por token y pondera su salida. Ademas de las capas de expertos, el modelo incorpora 23 capas Mamba, que mantienen un resumen de tamano fijo de la conversacion en lugar de una cache que crece, y solo 6 capas de atencion con cache KV; por eso el contexto de 128K anade apenas medio gigabyte frente a 32K. El archivo GGUF declara el numero de expertos por capa, de modo que llama.cpp lo lee sin compilaciones especiales ni flags adicionales.

La poda se realizo en tres pasos documentados en la model card. Primero, se puntuo cada experto con el metodo REAP, ejecutando dos colecciones de texto por los pesos originales de 16 bits: 3,09 millones de tokens de 2.047 conversaciones (35% instrucciones de codigo, 30% chat general, 17,5% function calling y 17,5% registros de sesiones de agentes de codigo) en el formato de chat del modelo, y 0,87 millones de tokens con el razonamiento y las respuestas del propio modelo a 120 problemas de LiveCodeBench (ninguno incluido en la prueba de 25). Ambas colecciones se ponderaron por igual, de modo que cada token de la segunda cuenta unas 3,6 veces mas. La puntuacion de un experto combina su peso de router con la magnitud de su salida, promediado sobre los tokens para los que fue seleccionado: mide cuanto aporta cuando se usa, no con que frecuencia. Segundo, se decidio cuantos expertos conserva cada capa evaluando capa a capa sobre los valores internos registrados en su entrada, probando top-40, 48, ..., 96 y midiendo el error de salida respecto a la capa sin podar. Las capas cuyo error crecia mas conservan hasta 96 expertos; las demas bajan hasta 40. Tercero, se genera el archivo GGUF con los 1.472 expertos retenidos y enrutado restringido al conjunto conservado por capa.

No hay informacion disponible sobre el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF o DPO) en la informacion proporcionada. La model card detalla unicamente el proceso de poda y cuantizacion de esta build.

## Capacidades

- Generacion de texto conversacional en formato chat, con configuración Jinja incluida en el GGUF.
- Modo de razonamiento activado por defecto: el contenido de pensamiento se devuelve en el campo independiente `reasoning_content` de la respuesta de la API, separado de la respuesta final.
- Generacion de codigo y razonamiento sobre problemas de programacion (evaluado en problemas estilo competicion de LiveCodeBench).
- Tool calling / function calling: la model card confirma que, con una herramienta dada, el modelo la invoco correctamente, gestionado por el formato de chat embebido.
- Razonamiento multi-paso: el modo de pensamiento y el soporte de herramientas permiten flujos de agente, aunque no se documentan evaluaciones especificas de agentes.
- Contexto largo: hasta 32K en la configuracion recomendada y mediciones con 128K con un sobrecoste minimo de memoria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Asistente de codigo en local para desarrolladores con GPU de 16 GB: con 13,4 GB de VRAM ocupados a 32K de contexto y un archivo de 13,1 GB, es posible mantener el modelo cargado permanentemente en una RTX 4090 o similar y usarlo para autocompletado, explicacion y refactorizacion de codigo sin depender de la nube. El modo de pensamiento mejora el razonamiento sobre problemas complejos.
- Agentes de programacion con llamada a herramientas: el soporte de tool calling verificado en llama.cpp permite integrarlo en agentes que ejecutan busquedas, compilacion o tests mediante function calling, con el razonamiento separado en `reasoning_content` para auditar las decisiones del modelo.
- Asistente de atencion al cliente con contexto largo: las 23 capas Mamba mantienen un resumen de tamano fijo de la conversacion, lo que hace viable gestionar sesiones extensas (hasta 32K tokens en la configuracion probada) sin que la cache KV crezca de forma proporcional; las capas de atencion son solo 6 y la cache cuantizada a 8 bits mantiene bajo el coste de memoria.
- Prototipado e investigacion de MoE y poda de expertos: el repositorio publica el JSON exacto de expertos conservados por capa (`selections/cascade3-50-x50r2.json`) y la procedencia de la evaluacion (`eval/provenance.json`), lo que permite reproducir la poda, comparar estrategias alternativas y estudiar el impacto de REAP sobre el rendimiento.
- Despliegue en hardware de borde o estaciones de trabajo con poca VRAM: 13,4 GB de GPU a 32K encaja en equipos como la DGX Spark donde se hicieron las mediciones, o en estaciones con GPUs de 16 GB, para entornos sin acceso a clusters.
- Evaluacion de la perdida de calidad por poda: la comparacion de 19/25 frente a 23/25 en LiveCodeBench sirve como referencia para equipos que planean podar otros modelos MoE y quieren una estimacion realista del impacto en tareas de codigo.
- Generacion asistida con function calling en pipelines internos: la configuracion de llama-server documentada (paralelismo 1, contexto q8_0, flash attention, sampling de NVIDIA) sirve como receta para desplegar el modelo detras de una API compatible con endpoints conversacionales.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son una prueba rapida propia del autor en 25 problemas faciles y medios de LiveCodeBench y una evaluacion cualitativa en tres tests de un problema de palindromos:

| Metrica | Q4_K_M sin podar | Esta build podada |
|---|---|---|
| Tamano del archivo | 24,5 GB | 13,1 GB |
| Memoria GPU, 32K de contexto | 24,8 GB | 13,4 GB |
| Memoria GPU, 128K de contexto | 25,2 GB | 13,8 GB |
| LiveCodeBench, 25 problemas (resueltos) | 23 | 19 |

Notas de la evaluacion: el modelo sin podar resolvio 4 problemas que esta build fallo y ninguno al reves. Esta build es la cuarta variante a media escala probada por el autor sobre esos 25 problemas (las otras tres resolvieron 8, 14 y 16), por lo que el 19 puede ser ligeramente favorable. En un prompt de codigo corto (encontrar el palindromo mas largo en una cadena), la respuesta de esta build fallo en cadenas de una letra y suspendo 1 de 3 tests, mientras que la del modelo sin podar paso los 3.

El autor indica que las mediciones completas (LiveCodeBench sobre 130 problemas y HumanEval+ y MBPP+ en Python) se estan realizando y se anadiran al repositorio. No se han publicado resultados de benchmarks en la informacion disponible para MMLU, GSM8K u otros estandares del modelo base ni de esta build. Las cifras de memoria se midieron con nvidia-smi en una NVIDIA DGX Spark.

## Requisitos de hardware

- VRAM estimada para inferencia: 13,4 GB con 32K de contexto y cache KV en q8_0; 13,8 GB con 128K de contexto, segun las mediciones del autor con nvidia-smi en una DGX Spark.
- Tamano en disco: 13,1 GB para el unico archivo GGUF publicado (Q4_K_M).
- GPU recomendadas: el rango objetivo son GPUs de 16 GB de VRAM; el autor midio en una NVIDIA DGX Spark. No hay mediciones publicadas para A100, H100 u otras GPUs de datacenter.
- GPUs de consumo: si cabe en GPUs de 16 GB (por ejemplo RTX 4090 o 5080), ya que el consumo medido es de 13,4 GB a 32K de contexto. No se han publicado mediciones en GPUs de 12 GB ni inferiores.
- Opciones de despliegue: llama.cpp con llama-server, verificado con la build 13472 (commit `630552ef9`) sin modificar; al ser GGUF, es compatible con el ecosistema llama.cpp (incluido Ollama) y con endpoints conversacionales.
- Configuracion recomendada por el autor: `llama-server -m Nemotron-Labs-Cascade-3-30B-A3B-16GB-Q4_K_M.gguf -ngl 99 -c 32768 --parallel 1 -ctk q8_0 -ctv q8_0 -fa on --jinja --temp 1.0 --top-p 0.95 --top-k 0 --min-p 0`.
- Latencia y throughput: no disponibles. La model card no publica tokens por segundo; solo indica que se sirve una conversacion a la vez con `--parallel 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad en codigo (25 problemas LCB) | Memoria / archivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (Cascade-3-30B-A3B-16GB-GGUF) | 31,6B totales / ~3B activos (16,9B en pesos del GGUF podado) | 32K configurado; mediciones a 128K | 19/25 | 13,1 GB archivo / 13,4 GB GPU a 32K | OpenMDW-1.1 | GGUF en Hugging Face |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (Q4_K_M sin podar) | 31,6B totales / ~3B activos | 32K configurado; mediciones a 128K | 23/25 | 24,5 GB archivo / 24,8 GB GPU a 32K | OpenMDW-1.1 | Disponible como modelo base en Hugging Face |
| Otras tres variantes a media escala probadas por el autor | no disponible | no disponible | 8, 14 y 16 (de 25) | no disponible | no disponible | No publicadas (el autor libera la mejor) |

No se dispone en la informacion proporcionada de comparaciones con otros modelos MoE de 30B de otros fabricantes, ni de sus resultados de benchmarks en las mismas condiciones. Las tres variantes alternativas de poda mencionadas no tienen nombre ni ficha publicada en el material disponible.

## Limitaciones y advertencias

- Perdida de calidad por poda: en la prueba de 25 problemas de LiveCodeBench, esta build resuelve 19 frente a 23 del modelo sin podar; los 4 problemas perdidos son un indicador de degradacion en codigo de competicion. En la prueba manual de palindromos fallo un caso de borde (cadenas de un caracter) que el modelo sin podar resolvia.
- Sesgo de seleccion de la variante publicada: se libera la mejor de cuatro variantes a media escala probadas sobre esos 25 problemas (8, 14, 16 y 19), por lo que el resultado de 19 puede estar ligeramente inflado respecto al rendimiento esperado en problemas no vistos.
- Evaluacion incompleta: no hay resultados publicados de MMLU, GSM8K, HumanEval+ ni MBPP+ en la informacion disponible; la medicion sobre LiveCodeBench completo (130 problemas) esta pendiente.
- Riesgo de alucinacion: inherente a los modelos de generacion de texto; el modo de pensamiento puede aumentar el consumo de tokens y la model card no documenta mitigaciones especificas en esta build.
- Comportamiento en llamadas a herramientas: la model card solo verifica un caso con una herramienta; no se documenta fiabilidad en funcion calling con multiples herramientas ni en cadenas largas de agente.
- Concurrencia limitada en la configuracion recomendada: `--parallel 1` significa una conversacion a la vez; no se han medido rendimientos con peticiones concurrentes.
- Idiomas: no disponibles en la informacion proporcionada; no se puede confirmar calidad fuera de ingles.
- Licencia: OpenMDW-1.1 (etiquetada como "other" en el Hub); es necesario revisar LICENSE.md del repositorio antes de uso comercial, pues la model card no detalla las condiciones de explotacion.
- Procedencia y reproducibilidad: las mediciones de memoria y de la prueba de codigo son del autor de la build, no de una evaluacion independiente; el archivo `eval/provenance.json` recoge hashes, version de llama.cpp y resultados, pero no se ha auditado externamente.
- Requisito estricto de contexto: para usar la cache KV en q8_0 es necesario activar flash attention (`-fa on`), y la configuracion recomendada depende de un build de llama.cpp especifico (13472, commit `630552ef9`).

## Enlaces

- Repositorio de esta build en Hugging Face: https://huggingface.co/anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia del modelo (LICENSE.md en el repositorio): https://huggingface.co/anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF/blob/main/LICENSE.md
- Seleccion de expertos conservados: https://huggingface.co/anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF/blob/main/selections/cascade3-50-x50r2.json
- Procedencia de la evaluacion: https://huggingface.co/anik-jha/Nemotron-Labs-Cascade-3-30B-A3B-16GB-GGUF/blob/main/eval/provenance.json
- llama.cpp (build 13472, commit 630552ef9 citado por el autor): https://github.com/ggml-org/llama.cpp
