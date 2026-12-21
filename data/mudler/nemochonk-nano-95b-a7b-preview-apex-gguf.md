# mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF es una coleccion de cuantizaciones GGUF del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo de mezcla de expertos (MoE) de 95.192.439.439 parametros totales con aproximadamente 7.000 millones de parametros activos por token (denominacion A7B). El trabajo lo publica el equipo de LocalAI, liderado por mudler, dentro del proyecto APEX (Adaptive Precision for EXpert Models), que asigna precision de forma diferenciada segun el rol del tensor y su posicion en la red.

La relevancia de esta ficha es practica: el checkpoint oficial ya almacena los expertos enrutados en MXFP4 (4 bits), por lo que las cuantizaciones de mayor calidad copian esos expertos bit a bit y solo recuantizan los pesos densos, mientras que las variantes Compact y Mini aplican una segunda cuantizacion sobre los expertos. El resultado son ficheros de entre 39,51 GB y 52,88 GB que permiten ejecutar un MoE de 95B en hardware de consumo o en estaciones de trabajo con memoria unificada, algo inviable con los pesos en BF16.

El repositorio incluye ademas un proyector de vision en BF16 (3,38 GB) y un modelo borrador de prediccion multi-token (5,11 GB) para decodificacion especulativa. Es una preview sin evaluar: no se han publicado benchmarks del modelo base ni de las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), segun los tags del repositorio; detalles internos no disponibles |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7.000 millones (denominacion A7B del nombre del modelo) |
| Longitud de contexto | No disponible en la model card; el ejemplo de uso de llama-server emplea `-c 32768` y se verifico recuperacion de hechos en prompts de unos 28.000 tokens |
| Tipos de cuantizacion | GGUF APEX en cuatro niveles (Quality, Balanced, Compact, Mini), con y sin importance matrix; expertos en MXFP4 (copiados o recuantizados a Q3_K / IQ3_XXS); pesos densos cuantizados |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (no es Apache 2.0) |
| Formato de pesos | GGUF (llama.cpp); ficheros separados de proyector de vision BF16 y borrador MTP |

## Arquitectura y entrenamiento

El modelo base es un MoE de 95B parametros totales con unos 7B activos por token, del que la model card no detalla numero de capas, dimension de atencion, numero de expertos ni funcion de enrutamiento. Lo que si se documenta es el esquema de almacenamiento: los expertos enrutados del checkpoint oficial ya estan guardados en MXFP4, es decir, en 4 bits, y constituyen la mayor parte del modelo. La cuantizacion APEX aprovecha esa estructura: los niveles Quality y Balanced copian los expertos MXFP4 bit a bit y solo cuantizan los pesos densos; Compact cuantiza los expertos de las capas externas en Q3_K y los intermedios en MXFP4; Mini pasa las capas externas a Q3_K y las intermedias a IQ3_XXS.

Las variantes con prefijo "I-" incorporan una importance matrix calculada sobre datos de calibracion diversos (chat, codigo, razonamiento, tool calling, trazas agenticas y Wikipedia). La matriz se calculo antes de un cambio final en la conversion de llama.cpp que modifico ligeramente algunos pesos densos, aunque los nombres y tamanos de tensor son identicos. No se indica en la documentacion disponible cuantos tokens de entrenamiento recibio el modelo base, ni si hubo RLHF, DPO o fases de ajuste por instrucciones.

## Capacidades

- Generacion de texto conversacional: la model card confirma que los siete niveles responden de forma coherente a dos prompts de chat a traves de la plantilla integrada.
- Capacidad multimodal (vision): mediante el proyector `mmproj-NemoChonk-Nano-95B-A7B-Preview-BF16.gguf`, que identifico formas, colores y texto en dos imagenes de prueba simples.
- Recuperacion de informacion en contexto largo: se encontraron tres hechos insertados en un prompt de aproximadamente 28.000 tokens; no se probaron contextos mayores.
- Decodificacion especulativa: existe un borrador MTP (`mtp-NemoChonk-Nano-95B-A7B-Preview.gguf`) para el modo `--spec-type draft-mtp` de llama-server.
- Tool calling y trazas agenticas: la importance matrix se calibro con datos de tool calling y trazas agenticas, lo que sugiere soporte en el modelo base, aunque la model card no detalla capacidades especificas de function calling.
- Multilingue: no disponible, no se documentan idiomas soportados.

## Casos de uso

- Despliegue local de un MoE de 95B en estacion de trabajo: con el nivel Mini (39,51 GB) o Compact (46,21 GB) el modelo cabe en GPUs de 48 GB o en sistemas de memoria unificada como el DGX Spark (122 GB) citado por el autor, permitiendo inferencia privada sin depender de API externa.
- Servidor de chat autoalojado con llama-server: el ejemplo oficial arranca con `llama-server -m ... --jinja -ngl 99 -c 32768`, lo que permite exponer una API compatible con OpenAI para aplicaciones conversacionales internas.
- Asistente multimodal ligero: cargando el proyector BF16 con `--mmproj` se obtiene descripcion de imagenes y lectura de texto en capturas, adecuado para tareas de extraccion visual sencilla en entornos con recursos limitados.
- Analisis de documentos largos: la ventana de 32.768 tokens configurada en el ejemplo y la verificacion de recuperacion de hechos a 28.000 tokens lo hacen util para resumen y preguntas sobre contratos, informes o documentacion tecnica.
- Investigacion sobre cuantizacion de MoE: los siete niveles con y sin importance matrix, junto con las metricas de perplejidad y KLD publicadas, sirven como banco de pruebas para estudiar el impacto de la cuantizacion en modelos de mezcla de expertos.
- Evaluacion de decodificacion especulativa: el borrador MTP incluido permite medir ganancias o perdidas de throughput en distintos hardwares; en la comprobacion del autor el borrador resulto mas lento (72-87 tokens/s frente a 102 tokens/s sin el).
- Prototipado de agentes con tool calling: al haberse calibrado con trazas agenticas y tool calling, es un candidato razonable para pipelines de agentes en local, siempre que se valide el comportamiento real antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que es una preview sin evaluar y que las comprobaciones realizadas son pequenas y no constituyen una evaluacion. Si se publican metricas de cuantizacion (perplejidad y divergencia KL sobre 40 fragmentos de wikitext-2 a contexto 512, con error estandar de aproximadamente 0,15 en PPL):

| Fichero | Tamano | Perplejidad | KLD media frente a referencia |
|---|---|---|---|
| Referencia (no publicada) | - | 6,09 | 0 |
| I-Quality | 52,88 GB | 6,09 | 0,044 |
| I-Balanced | 51,92 GB | 6,06 | 0,049 |
| I-Compact | 46,21 GB | 6,21 | 0,068 |
| I-Mini | 39,51 GB | 6,68 | 0,127 |
| Quality | 52,88 GB | 6,07 | 0,045 |
| Balanced | 51,92 GB | 6,09 | 0,049 |
| Compact | 46,21 GB | 6,25 | 0,075 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 39,51 GB (Mini) y 52,88 GB (Quality / I-Quality) solo para pesos, mas overhead de contexto KV; con contexto de 32.768 tokens y el proyector de vision hay que sumar varios GB adicionales.
- GPU recomendadas: H100 (80 GB), H200 o Blackwell para los niveles mayores con contexto largo; A100 de 80 GB es suficiente para Quality con contexto moderado; el autor cita un DGX Spark con 122 GB de memoria unificada como su hardware local para MoEs de 30-50B.
- GPU de consumo: los niveles Mini (39,51 GB) y Compact (46,21 GB) no caben en una RTX 4090 de 24 GB; requieren configuraciones multi-GPU, offload a RAM del sistema o GPUs de 48 GB como RTX A6000 o RTX 6000 Ada.
- Opciones de despliegue: llama.cpp y llama-server (se requiere el commit `80ca635e1` o posterior, donde se fusiono el PR #35028), con soporte de `--jinja`, `-ngl 99`, `--mmproj` y `--spec-type draft-mtp`; al ser GGUF, es compatible con el ecosistema llama.cpp (Ollama, LocalAI, entre otros).
- Latencia y throughput estimados: en la comprobacion del autor, el nivel I-Quality genero aproximadamente 102 tokens por segundo sin borrador y entre 72 y 87 tokens por segundo con el borrador MTP en la GPU empleada (modelo de GPU no especificado).

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el unico punto de comparacion documentado es el propio checkpoint original mistralai/NemoChonk-Nano-95B-A7B-Preview, del que estas cuantizaciones derivan: mismo numero de parametros totales (95.192.439.439), mismos expertos MXFP4 en los niveles Quality y Balanced, y una reduccion de tamano de aproximadamente 40 GB (Mini) frente a los pesos completos del repositorio base. Cualquier comparacion con otros MoE de tamano similar (por ejemplo, familias de 70-100B con 6-8B activos) requeriria datos de evaluacion que no estan disponibles.

## Limitaciones y advertencias

- Preview sin evaluar: no existen benchmarks publicados del modelo base ni de las cuantizaciones; las pruebas realizadas (dos prompts de chat, recuperacion de hechos a 28.000 tokens, dos imagenes) son insuficientes para estimar calidad en produccion.
- Riesgo de alucinacion: no cuantificado; al no haber evaluacion, no hay datos sobre tasas de error factual en tareas abiertas.
- Perdida de precision en niveles bajos: Mini presenta la mayor divergencia (KLD 0,127) y perplejidad (6,68 frente a 6,09 de referencia), con degradacion esperable en tareas sensibles a precision; Compact tambien acumula error al recuantizar expertos ya en 4 bits.
- Decodificacion especulativa contraproducente: el borrador MTP redujo el throughput en la prueba del autor (72-87 frente a 102 tokens/s), por lo que no debe activarse sin medir en el hardware objetivo.
- Contexto no verificado mas alla de 28.000 tokens: la longitud de contexto oficial no esta documentada en la model card y no se probaron ventanas mayores.
- Idiomas no documentados: no se especifica que idiomas soporta el modelo base, lo que impide asumir buen rendimiento en castellano sin prueba previa.
- Restricciones de licencia: Mistral 5 Ecosystem Open-Weight License no es Apache 2.0; los negocios de Model-as-a-Service y las organizaciones con mas de 1.000 millones de dolares de ingresos anuales necesitan un acuerdo separado con Mistral.
- Requisito de version de llama.cpp: los ficheros se convirtieron con el commit `80ca635e1` o posterior (PR #35028); versiones anteriores pueden no cargarlos correctamente.
- Importance matrix desactualizada respecto a la conversion final: se calculo antes de un cambio en llama.cpp que altero ligeramente algunos pesos densos, aunque los tensores conservan nombres y tamanos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mudler/NemoChonk-Nano-95B-A7B-Preview-APEX-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia del modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Proyecto LocalAI: https://github.com/mudler/LocalAI
- Proyecto APEX: https://github.com/localai-org/apex-quant
- Commit de llama.cpp usado en la conversion: https://github.com/ggml-org/llama.cpp/commit/80ca635e13fe0baadbb82861e5937b0400ce7ba2
- Pull request de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Patreon del autor: https://www.patreon.com/cw/mudler
- Buy Me a Coffee del autor: https://www.buymeacoffee.com/mudler
- GitHub Sponsors del autor: https://github.com/sponsors/mudler
