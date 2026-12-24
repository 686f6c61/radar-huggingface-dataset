# karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4

## Resumen

BX-Gemma-4-12B-it-Uncensored-NVFP4 es una distribucion de pesos cuantizados en NVFP4 del modelo huihui-ai/Huihui-gemma-4-12B-it-abliterated, una variante "abliterated" (censura eliminada mediante intervencion en las direcciones de rechazo) de Gemma 4 12B IT. La publica el usuario karwin7664 como parte del proyecto BlackwellXceed-Dense (bxd), una libreria de inferencia orientada a GPUs Blackwell con cuantizacion nativa FP4 y decodificacion especulativa. El repositorio se creo el 21 de diciembre de 2026 y acumula 899 descargas.

El modelo base es un transformer denso de 11.907.350.649 parametros (unos 11,9 mil millones). Esta conversion no cambia la arquitectura: adapta los pesos a un formato GGUF con precision nativa NVFP4 (FP4 E2M1 con micro-escalas FP8 E4M3), pensado para ejecutarse integramente en VRAM en GPUs de consumo Blackwell con 12-16 GB. Segun el autor, el contexto de inferencia documentado en el ejemplo de arranque es de 32.768 tokens.

Su relevancia practica es doble: por un lado, permite ejecutar un modelo de casi 12B con calidad casi BF16 en tarjetas de gama consumer recientes (RTX 5060 Ti 16 GB, 5070 12 GB, 5080, 5090); por otro, incorpora un drafter especulativo DFlash de 5 capas y bloque 16, tambien en NVFP4, que el autor reporta con una aceptacion media E[tau] de 7,73 tokens en codigo y 10,20 en salidas estructuradas, verificado en V100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Gemma 4 12B IT, variante abliterated) |
| Parametros totales | 11.907.350.649 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de `bxd serve --ctx 32768`) |
| Tipos de cuantizacion | NVFP4 nativo: FP4 E2M1 con micro-escalas FP8 E4M3 |
| Idiomas soportados | No disponible en metadatos; el autor reporta generacion coherente en ingles y coreano |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (pesos principales de 6,25 GiB y drafter DFlash de 390 MiB) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento de Gemma 4 12B IT en la informacion proporcionada. Por los metadatos del Hub, el modelo es denso, con 11.907.350.649 parametros, y deriva de huihui-ai/Huihui-gemma-4-12B-it-abliterated, que a su vez parte del Gemma 4 12B IT oficial de Google. La variante abliterated aplica una tecnica de eliminacion de direcciones de rechazo sobre los pesos, orientada a reducir los bloqueos de contenido del modelo original.

La innovacion tecnica de este repositorio no esta en el entrenamiento, sino en el despliegue. Por un lado, la cuantizacion a NVFP4 nativo reduce el peso de 6,25 GiB, algo imposible en BF16 con casi 12B de parametros. Por otro, se incluye un drafter especulativo z-lab/gemma4-12B-it-DFlash (DFlash de 5 capas, bloque 16, NVFP4) que permite decodificacion especulativa con verificacion sin perdida. El autor indica que todos los artefactos fueron verificados de extremo a extremo en GPU fisica, con sumas de comprobacion en SHA256SUMS.txt, incluida la generacion en ingles y coreano y la verificacion sin perdida de la decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles y coreano verificada por el autor; el soporte para otros idiomas no esta documentado.
- Generacion de codigo: el autor reporta un E[tau] de 7,73 tokens en tareas de codigo.
- Salidas estructuradas: E[tau] de 10,20 tokens en tareas de estructuracion, lo que sugiere buen comportamiento en formatos tipo JSON o similares.
- Decodificacion especulativa integrada mediante el drafter DFlash incluido en el repositorio.
- Modo "uncensored": la variante abliterated reduce los rechazos del modelo original ante peticiones sensibles.
- Tool calling, razonamiento multi-paso, vision, audio y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU Blackwell de consumo: el archivo principal de 6,25 GiB cabe integro en VRAM en una RTX 5060 Ti 16 GB, una 5070 12 GB, una 5080 o una 5090, lo que permite ejecutar un modelo de casi 12B en equipos de escritorio sin recurrir a servidores.
- Generacion de codigo en local para desarrolladores con GPU consumer: el modelo reporta un E[tau] de 7,73 en tareas de codigo, de modo que la decodificacion especulativa con el drafter reduce la latencia por token en flujos de autocompletado o generacion de funciones.
- Generacion de JSON y salidas estructuradas: el E[tau] de 10,20 en tareas de estructuracion indica que el modelo mantiene bien el formato en listas o esquemas, util para extraccion de datos y parseo automatizado.
- Experimentos de investigacion sobre modelos sin censura: la variante abliterated permite estudiar el comportamiento del modelo ante contenido sensible sin que los guardarrailes del Gemma original interfieran, en entornos de investigacion controlados.
- Servidor local HTTP: la herramienta bxd serve expone el modelo en un puerto HTTP (por ejemplo 8080) con contexto de 32.768 tokens, util para integrarlo en prototipos de aplicaciones o en copilotos locales de escritorio.
- Evaluacion de tecnicas de cuantizacion FP4: el repositorio sirve como caso de referencia para comparar calidad y throughput entre NVFP4, BF16 y otras cuantizaciones en GPUs sm_120a.
- Generacion de texto en ingles y coreano en aplicaciones multilingues ligeras, siempre que el caso de uso no requiera idiomas adicionales no documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica tabla de rendimiento publicada por el autor corresponde al throughput y a la aceptacion del drafter especulativo en su suite propia (sparkDash EN y sparkDash-KO, mejor de 3):

| Configuracion | Suite | Temp | Throughput (tok/s) | Notas |
|---|---|---|---|---|
| Blackwell sm_120a (NVFP4 nativo + DFlash) | Full-VRAM 6.25 GiB + 391 MiB DFlash | 0.0 / 0.7 | No cuantificado numericamente en la model card | Compatible con RTX 5060 Ti 16G / 5070 12G / 5080 / 5090 |
| DFlash drafter (verificacion en V100) | sparkDash EN + KO | No disponible | No disponible | E[tau] = 7,73 (codigo) / 10,20 (estructurado) |

## Requisitos de hardware

- VRAM para inferencia: 6,25 GiB para el modelo principal en NVFP4, mas 390 MiB para el drafter DFlash; en total, unos 6,65 GiB, lo que deja margen para KV cache y contexto de 32.768 tokens en GPUs de 12 GB o mas.
- GPUs recomendadas: RTX 5060 Ti 16 GB, RTX 5070 12 GB, RTX 5080 y RTX 5090 (todas Blackwell, sm_120a). El autor no documenta compatibilidad con Ampere, Ada, Hopper ni GPUs no NVIDIA salvo la verificacion del drafter en V100.
- Cabe en GPU consumer: si, en Blackwell consumer con 12 GB o mas de VRAM, segun el autor.
- Opciones de despliegue: servidor bxd (`bxd serve --model ... --drafter ... --ctx 32768 --port 8080`). El formato es GGUF, pero la cuantizacion NVFP4 nativa depende del runtime bxd; no se documenta compatibilidad con llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: el autor no publica cifras de tok/s en la model card; solo la aceptacion del drafter (E[tau] de 7,73 en codigo y 10,20 en estructurado).
- Verificacion: el autor reporta comprobacion de coherencia y de verificacion sin perdida de la decodificacion especulativa en GPU fisica, con sumas SHA256.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BX-Gemma-4-12B-it-Uncensored-NVFP4 | 11,9B denso | 32.768 | NVFP4 nativo (GGUF) | gemma | Hub de Hugging Face (899 descargas) |
| huihui-ai/Huihui-gemma-4-12B-it-abliterated | 11,9B denso (mismo base) | No disponible | No disponible | gemma | Hub de Hugging Face |
| z-lab/gemma4-12B-it-DFlash | Drafter especulativo de 5 capas | No disponible | NVFP4 | No disponible | Hub de Hugging Face |
| Gemma 4 12B IT original | 11,9B denso | No disponible | No disponible | gemma | Canal oficial de Google |

La comparativa se limita a los modelos referenciados en la model card, porque no se dispone de datos de terceros con la misma combinacion de tamano, cuantizacion y caracteristicas.

## Limitaciones y advertencias

- Licencia Gemma: el uso comercial y la redistribucion estan sujetos a los Gemma Terms of Use, que incluyen obligaciones de comparticion de condiciones; conviene revisarlos antes de integrar el modelo en produccion.
- Modelo uncensored: la variante abliterated reduce los bloqueos de contenido, lo que incrementa el riesgo de generar respuestas inapropiadas, sesgadas o daninas. No es adecuado para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay benchmarks oficiales publicados que cuantifiquen la fidelidad factual tras la cuantizacion NVFP4 ni tras la abliteracion.
- Compatibilidad restringida: la cuantizacion NVFP4 nativa y el drafter DFlash estan disenados para Blackwell (sm_120a) y para el runtime bxd; no se documenta funcionamiento en otros backends ni en GPUs no Blackwell, salvo la verificacion del drafter en V100.
- Idiomas: solo se ha verificado generacion coherente en ingles y coreano; el resto de idiomas no esta documentado.
- Calidad de la cuantizacion: el autor afirma "lossless" en la decodificacion especulativa, pero no presenta evaluaciones de perplejidad ni comparativas contra BF16 que permitan medir la perdida real de calidad.
- Repositorio reciente y de autor unico: apenas 48 horas de antiguedad y 0 likes en el momento de la consulta, lo que supone un riesgo de mantenimiento y trazabilidad no verificable de forma independiente.

## Enlaces

- https://huggingface.co/karwin7664/BX-Gemma-4-12B-it-Uncensored-NVFP4
- https://huggingface.co/huihui-ai/Huihui-gemma-4-12B-it-abliterated
- https://huggingface.co/z-lab/gemma4-12B-it-DFlash
- https://github.com/wjsghk7664/BlackwellXceed-Dense
