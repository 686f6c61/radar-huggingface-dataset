# abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FAF

## Resumen

Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FAF es una cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por abliter8-ai el 26 de diciembre de 2026. Se trata de un empaquetado en formato propietario `.faf` v7 con el esquema de cuantizacion FITQ 2.0 a 3,15 bits por peso (bpw nominales; 3,4276 bpw reales incluyendo cabezales y embeddings en Q8), que reduce el peso en disco y en memoria residente a 37,99 GiB, 12,35 GiB menos que la variante speedy-ht4 del mismo autor.

El modelo base es Mixture-of-Experts con 95.000 millones de parametros totales y 7.000 millones activos (A7B), disenado para generacion de texto. Esta version esta optimizada para ejecutar el modelo en sistemas AMD Strix Halo con memoria unificada LPDDR5X, mediante el motor fastasfuck compilado para gfx1151 (ROCm/HIP). La relevancia actual reside en que permite cargar un MoE de 95B en 64 GB de memoria unificada con margen para cache KV en Q8, algo imposible con el peso en precision nativa (52,01 GiB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 512 expertos seleccionados por capa segun la model card |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (7.000 millones) |
| Longitud de contexto | No especificada en la model card; validada con recuperacion needle-in-a-haystack a 16K y 32K |
| Tipos de cuantizacion | FITQ 2.0 a 3,15 bpw (3,4276 bpw efectivos contando cabezales/embeddings en Q8); variante alternativa speedy-ht4 en el mismo ecosistema |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | FAF v7 (`.faf`), fichero unico de 37,99 GiB; `FafEncoding::FITQ2 = 12` |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de tipo Mixture-of-Experts con 95B parametros totales y 7B activos. La model card menciona explicitamente una seleccion de 10 expertos de entre 512 por capa, lo que confirma un enrutamiento tipo top-10 sobre un banco amplio de expertos. No se aporta informacion sobre el numero de capas, dimension oculta, atencion utilizada (lineal, GQA, MLA, etc.), datos de entrenamiento (tokens, composicion), ni sobre fases de RLHF, DPO o pretraining especifico; estos datos no estan disponibles en la informacion proporcionada.

La innovacion tecnica destacable de esta publicacion no es el entrenamiento del modelo, sino el esquema de cuantizacion FITQ 2.0 y su empaquetado en el formato `.faf` v7, introducido por el fork abliter8-ai de `fastasfuck` (rama `feat/fitq2-wmma`, commit `cec37ad13`). Segun las mediciones del autor, esta cuantizacion mantiene una divergencia KL mediana de 0,01279 (91,02% de acuerdo top-1) frente al fichero near-native (52,01 GiB), comparable a speedy-ht4 (0,01317, 90,82%), a costa de una cola mas ancha (KL medio 0,03061 frente a 0,02038) y un coste ALU mayor en el kernel de prefill. La comparacion KLD se realizo con la herramienta `eval_mistral5_kld` sobre 512 tokens con atencion exacta. La version base también soporta vision mediante el fichero opcional `vision.faf`, aunque las pruebas de esta ficha son solo texto.

## Capacidades

- Generacion de texto autoregresiva en ingles tecnico y de codigo, con buen rendimiento en tareas de razonamiento STEM y matematicas segun las pruebas del autor.
- Soporte de instrucciones complejas y uso de herramientas (function calling), validado con 10/10 en el benchmark IFEval + Tool del conjunto Uniform 4K.
- Razonamiento matematico, con 10/10 en MATH-500 dentro del mismo conjunto de pruebas.
- Generacion de codigo, con 8/10 en LiveCodeBench v6.
- Recuperacion de informacion en contexto largo, verificada con needle-in-a-haystack a 16K y 32K.
- Capacidad multimodal de vision en el modelo base (via `vision.faf`), aunque la model card indica que las pruebas de esta version no han cubierto vision.
- Multilingue: no disponible (no se declaran idiomas soportados).

## Casos de uso

- Extraccion estructurada sobre diffs y funciones: el modelo puede analizar un fragmento de codigo y enumerar condiciones de borde, identificar casos faltantes y proponer un test de regresion minimo, tal como sugiere el autor y respalda su 8/10 en LiveCodeBench v6.
- Asistencia a la programacion en local sobre estacion de trabajo con graficos integrados: con 37,99 GiB residentes en memoria unificada, es viable en equipos AMD Strix Halo de 64 GB y permite trabajar sin GPU discreta.
- Razonamiento cientifico y matematico asistido: 10/10 en MMLU-Pro STEM y 10/10 en MATH-500 sugieren uso para resolucion de problemas tecnicos y validacion de derivaciones en entornos de investigacion.
- Procesamiento de documentos tecnicos largos: la ventana validada al menos hasta 32K por needle-in-a-haystack permite usarlo para resumenes, extraccion y preguntas sobre manuales, informes o repositorios extensos.
- Pipelines de agentes y tool calling: 10/10 en IFEval + Tool indica que puede encadenar instrucciones y llamadas a herramientas dentro de flujos automatizados de extraccion o consulta.
- Coexistencia con un segundo modelo en 128 GB: al ocupar 12,35 GiB menos que speedy-ht4, libera memoria para cache KV en Q8 o para cargar otro modelo auxiliar en paralelo en sistemas de 128 GB.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a la suite Uniform 4K (4 categorias x 10 preguntas, zero-shot, temperatura 0) ejecutada sobre AMD Radeon 8060S (Strix Halo, 128 GB UMA) con fastasfuck `feat/fitq2-wmma`:

| Categoria | 3,15 bpw |
|---|---|
| Seguimiento de instrucciones y uso de herramientas (IFEval + Tool) | 10/10 |
| Conocimiento cientifico y tecnico (MMLU-Pro STEM) | 10/10 |
| Matematicas (MATH-500) | 10/10 |
| Codigo (LiveCodeBench v6) | 8/10 |
| Total | 38/40 (95,0%) |

Otras mediciones reportadas:

| Metrica | FITQ2 3,15 bpw | speedy-ht4 |
|---|---|---|
| Tamano en memoria/disco | 37,99 GiB | 50,34 GiB |
| Decode solo texto | 52,6 tok/s | 94,0 tok/s |
| Cold prefill | 1.543 tok/s | ~2.128 tok/s |
| KL mediana (frente a near-native) | 0,01279 (91,02% top-1) | 0,01317 (90,82% top-1) |
| KL media | 0,03061 | 0,02038 |

Velocidad pico medida: 80,96 tok/s escribiendo 512 tokens tras leer 8192 en AMD Radeon 8060S (128 GB).

## Requisitos de hardware

- VRAM/memoria unificada estimada: 37,99 GiB residentes en memoria unificada (gfx1151, ROCm/HIP); con cache KV en Q8 cabe holgadamente en sistemas Strix Halo de 64 GB.
- GPU recomendadas: AMD Radeon 8060S (Strix Halo, `gfx1151`); no se documentan pruebas en NVIDIA (A100, H100, RTX 4090) ni en otras arquitecturas, y el formato FAF v7 solo lo lee actualmente el fork fastasfuck.
- En consumer GPU discreta: no disponible; el empaquetado esta orientado a APUs Strix Halo, no a GPUs de escritorio.
- Motores de despliegue: `abliter8-ai/fastasfuck` (rama `feat/fitq2-wmma`, commit `cec37ad13de40756782aed11d64aa85d34a0cd8a`) compilado para `gfx1151`; instalacion via `eurokitty install --engine faf --quant fitq2-3.15bpw`. El paquete upstream `Cheblan/faf` no puede leer v7 FITQ 2.0. vLLM, llama.cpp, Ollama o TGI no estan soportados segun la informacion disponible.
- Latencia y throughput estimados: 80,96 tok/s en prefill 8192 + decode 512 sobre 128 GB UMA; 52,6 tok/s en decode de prosa sola y 1.543 tok/s en cold prefill, medidos por el autor en Radeon 8060S con 256 GB/s de ancho de banda LPDDR5X-8533.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FAF | 95B totales / 7B activos | 32K validados (NIAH) | 38/40 Uniform 4K; 52,6 tok/s decode; KL 0,01279 | mistral-5-ecosystem-open-weight-license | Hugging Face, formato FAF v7 |
| Mistral5-Nemochonk-Nano-speedy-ht4-faf | 95B totales / 7B activos | no disponible | 50,34 GiB; decode 94,0 tok/s; cold prefill ~2.128 tok/s; KL 0,01317 | misma licencia base | Hugging Face, formato FAF |
| weights_near_native.faf (referencia) | 95B totales / 7B activos | no disponible | 52,01 GiB; referencia KLD | misma licencia base | Hugging Face |

Las tres variantes comparten el modelo base, por lo que la diferencia se reduce a tamano residente, velocidad y fidelidad numerica frente al original. No se dispone de comparacion con modelos de otros fabricantes de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no declara sesgos conocidos ni composicion de datos de entrenamiento; no es posible evaluar sesgos de origen.
- Riesgo de alucinacion: el rendimiento en tareas verificables es alto (95% en Uniform 4K), pero se trata de una muestra de 40 preguntas; en tareas abiertas y generacion larga no hay datos publicados.
- La cuantizacion introduce una cola de divergencia KL mayor (KL medio 0,03061 frente a 0,02038 en speedy-ht4), lo que puede degradar la fidelidad en tokens poco probables.
- Longitud de contexto maxima: la model card no la declara; solo se ha verificado recuperacion a 16K y 32K, por lo que no conviene asumir ventanas mayores.
- Idiomas soportados: no disponibles; las pruebas documentadas son en ingles.
- Restricciones de licencia: mistral-5-ecosystem-open-weight-license, etiquetada como "other"; conviene revisar los terminos del modelo base antes de uso comercial.
- Dependencia tecnica fuerte: requiere el fork `abliter8-ai/fastasfuck` en una rama concreta compilada para `gfx1151`; el paquete upstream `Cheblan/faf` no lee la version 7 del formato.
- La variante de 64 GB Strix Halo esta marcada como objetivo pero no se ha medido en hardware fisico de 64 GB.
- Capacidad de vision no probada en este empaquetado.

## Enlaces

- Hugging Face: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FAF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- GitHub fastasfuck (rama fitq2-wmma): https://github.com/abliter8-ai/fastasfuck/tree/cec37ad13de40756782aed11d64aa85d34a0cd8a
- GitHub euroKitty: https://github.com/abliter8-ai/euroKitty
- Informe de resultados Uniform 4K: https://artifacts.abliter8.ai/reports/fitq2-nemochonk-nano-95b.html
- Fichero principal: https://huggingface.co/abliter8-ai/Mistral5-Nemochonk-Nano-FITQ2-3.15bpw-FAF/blob/874b91862e0f6aeee06a24aae93e4a1042453aa0/nemochonk-95b-fitq2-3.15bpw.faf
- Vision adicional (fichero `vision.faf`): https://huggingface.co/abliter8-ai/Mistral-NanoChonk-95B-A7B-GSQ-RCO-faf
