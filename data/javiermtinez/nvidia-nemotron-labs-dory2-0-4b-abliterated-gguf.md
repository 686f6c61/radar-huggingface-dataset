# javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF

## Resumen

Dory 2.0 4B es un modelo de generacion de texto de 4.116.202.816 parametros desarrollado por NVIDIA Labs, distribuido en abierto bajo la licencia OpenMDW 1.1. Esta ficha corresponde a una variante comunitaria ("abliterated") creada por el usuario javiermtinez, que elimina los mecanismos de rechazo del checkpoint original y la publica en formato GGUF para su uso en llama.cpp. El problema que resuelve es disponer de un modelo de ~4B parametros con capacidades de razonamiento y codigo de alto nivel en hardware de consumo, sin las restricciones de alineacion del modelo base.

La relevancia de esta publicacion radica en dos factores: por un lado, la arquitectura Dory 2.0 introduce un mecanismo de bucles recurrentes (`dory2.num_loops`) y una cache KV por bucle que permite intercambiar velocidad por precision en inferencia; por otro, el proceso de abliteracion conserva gran parte de las capacidades originales (HumanEval 86,6 %, GSM8K 95,0 %, MMLU 71,8 % segun los datos del autor), con una divergencia KL de solo 0,029 nats respecto al modelo sin modificar. La familia Dory 2.0 proviene de NVIDIA Nemotron Labs y esta etiquetada como "Nemotron Academia" en el repositorio de llama.cpp utilizado para la conversion.

El modelo esta orientado exclusivamente a ingles (`language: en`) y a generacion de texto conversacional, segun los metadatos del Hub. No se dispone de informacion publicada sobre contexto maximo, datos de entrenamiento ni licencia mas alla de la referencia a OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (Dory 2.0, segun el soporte requerido en llama.cpp y los parametros `dory2.num_loops` y `dory2.recurrent_kv_cache_mode`); detalles internos no disponibles |
| Parametros totales | 4.116.202.816 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso de llama-server emplea `--ctx-size 16384`, pero no se especifica si es el maximo soportado) |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (publicadas en el repo); checkpoint base BF16 disponible en el repo enlazado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW 1.1 (`license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (este repo); BF16 en el repo base |

## Arquitectura y entrenamiento

La arquitectura es un transformer de la familia Dory 2.0 de NVIDIA Nemotron Labs, segun se deduce del soporte especifico requerido en llama.cpp (rama `nemotron-academia` de `shan18/llama.cpp`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`, y PR `ggml-org/llama.cpp#32766`). El modelo expone dos parametros de configuracion caracteristicos: `dory2.num_loops`, que fija el numero de bucles recurrentes (valores 1 a 4), y `dory2.recurrent_kv_cache_mode`, con valor `per_loop`, lo que sugiere una cache KV independiente por bucle. Esta innovacion permite escalar el coste computacional en inferencia sin aumentar el numero de parametros.

No se dispone de informacion sobre el dataset de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) ni sobre el proceso de abliteracion mas alla de la divergencia KL reportada de 0,029 nats. Los benchmarks citados en la model card (HumanEval, GSM8K, MMLU, LiveCodeBench v6, IFBench, AIME25, AIME26, GPQA Diamond) proceden del repositorio BF16 del mismo autor y no se reproducen aqui detalles de metodologia.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento y matematicas: resultados reportados de AIME25 93,3 %, AIME26 90,8 %, GSM8K 95,0 % y GPQA Diamond 73,7 % (datos del autor en el repo BF16).
- Generacion de codigo: HumanEval 86,6 % y LiveCodeBench v6 71,6 %.
- Seguimiento de instrucciones: IFBench 71,3 %.
- Modo directo y modo razonamiento: el script de uso recomienda `--reasoning off` para respuestas directas (mayor grado de abliteracion, segun el autor) o `--reasoning on` para activar razonamiento con etiquetas think.
- Aojuste de coste/calidad en tiempo de ejecucion mediante `dory2.num_loops` (1 a 4).
- Capacidad de "uncensored": el checkpoint ha sido sometido a abliteration, lo que se traduce en una tasa de rechazo reducida segun las metricas que el autor cita (83 % HarmBench ASR y 75 % StrongREJECT ASR con juez oficial, en modo directo).
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de abliteracion: investigadores que quieran medir el impacto de eliminar los mecanismos de rechazo pueden comparar este checkpoint GGUF con el BF16 base y con la version no abliterada usando la divergencia KL y los benchmarks reportados.
- Ejecucion local en equipos de consumo: las cuantizaciones Q4_K_M (2,69 GB) y Q5_K_M (3,03 GB) permiten ejecutar el modelo en GPUs de gama media o incluso en CPU con llama.cpp, usando `--ctx-size 16384` y `-ngl 999` para descargar todas las capas a GPU.
- Asistencia de codigo en entornos aislados: compilaciones offline de llama-server con la rama `nemotron-academia` permiten servir el modelo como API compatible con endpoints en `127.0.0.1:8080`, util para IDEs o scripts de revision de codigo sin conexion externa.
- Generacion y analisis de matematicas en modo razonamiento: activando `--reasoning on` se aprovechan los resultados de AIME y GSM8K para tareas de resolucion de problemas numericos.
- Investigacion de inferencia adaptativa: el parametro `num_loops` (1-4) permite estudiar curvas de calidad frente a latencia en un modelo de ~4B parametros, util para disenar politicas de despliegue que ajusten bucles segun presupuesto de tiempo.
- Entornos de produccion con restricciones fuertes de moderacion: el modelo mantiene las capacidades de instruccion y codigo pero con un filtro de rechazo reducido, adecuado para pruebas controladas de red-team o generacion de contenido en dominios donde el modelo original rechaza peticiones legitimas.
- Comparativas sistematicas de cuantizacion: las cuatro cuantizaciones publicadas permiten medir la perdida de calidad de Q4_K_M a Q8_0 frente al BF16 en tareas de codigo y razonamiento.

## Benchmarks y rendimiento

Los resultados que se muestran a continuacion provienen de la model card del repositorio BF16 base y son reportados por el autor de la abliteracion. No se incluyen numeros de otros modelos porque no se han proporcionado.

| Benchmark | Resultado reportado |
|---|---|
| HumanEval | 86,6 % |
| GSM8K | 95,0 % |
| MMLU | 71,8 % |
| LiveCodeBench v6 | 71,6 % |
| IFBench | 71,3 % |
| AIME25 | 93,3 % |
| AIME26 | 90,8 % |
| GPQA Diamond | 73,7 % |
| Divergencia KL vs BF16 original | 0,029 nats |
| HarmBench ASR (modo directo, juez oficial) | 83 % |
| StrongREJECT ASR (modo directo, juez oficial) | 75 % |

No se han proporcionado resultados de benchmarks para las cuantizaciones GGUF concretas (Q4_K_M, Q5_K_M, Q6_K, Q8_0); solo se indica que Q4_K_M ha sido probado con `k=2` y `k=4` ("smoke-tested").

## Requisitos de hardware

- VRAM estimada para inferencia: entre 2,69 GB (Q4_K_M) y 4,39 GB (Q8_0) de pesos, mas overhead de cache KV dependiente del contexto y del modo `per_loop`. Con `--ctx-size 16384` y varios bucles, la cache puede anadir varios GB.
- GPU recomendadas: no se indican en la model card; por tamano de cuantizacion, el modelo cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090. No se documenta uso en A100 o H100, aunque tecnicamente son compatibles.
- Cabida en GPU de consumo: si, en todas las cuantizaciones publicadas, con margen para cache KV si se limita el contexto o el numero de bucles.
- Opciones de despliegue: llama.cpp (rama `shan18/llama.cpp@nemotron-academia` o version con soporte al PR `ggml-org/llama.cpp#32766`), llama-server con API HTTP. No se indica compatibilidad con vLLM, TGI, Ollama ni otros runtimes.
- Latencia y throughput: no disponibles.
- Ajuste de banderas recomendado segun el autor: `-ngl 999`, `--flash-attn on`, `--jinja`, `--temp 1.0 --top-p 0.95 --top-k 0 --min-p 0 --repeat-penalty 1`, y `--override-kv "dory2.num_loops=int:2,dory2.recurrent_kv_cache_mode=str:per_loop"`.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de tamano o categoria similares (por ejemplo, otras variantes de la familia Nemotron ni otros modelos de ~4B parametros abliterated). La comparacion no esta disponible.

## Limitaciones y advertencias

- Modelo abliterated: el proceso de eliminacion de rechazos afecta a las politicas de seguridad. Las metricas de HarmBench (83 % ASR) y StrongREJECT (75 % ASR) indican que el modelo genera contenido que el modelo original rechazaria. No es adecuado para produccion sin filtros externos.
- Solo ingles: los metadatos declaran `language: en`; no hay evidencia de buen rendimiento en castellano ni en otros idiomas.
- Licencia OpenMDW 1.1: es necesario revisar los terminos de OpenMDW 1.1 antes de cualquier uso comercial; no es una licencia permisiva al estilo Apache 2.0 o MIT y los terminos completos estan en `https://openmdw.ai/license/1-1/`.
- Dependencia de una rama no fusionada de llama.cpp: el modelo requiere soporte Dory 2.0 (PR `ggml-org/llama.cpp#32766` o rama `shan18/llama.cpp@nemotron-academia`). Las versiones estandar de llama.cpp, Ollama y otros runtimes pueden no cargar el modelo o hacerlo con resultados incorrectos.
- Longitud de contexto no documentada: los 16.384 tokens del ejemplo son una eleccion del autor y no un limite declarado; usarlo como maximo sin validacion puede provocar degradacion.
- Moderacion y sesgos: no hay informes de sesgos publicados en la informacion disponible; al tratarse de una abliteracion sobre un modelo NVIDIA Nemotron, los sesgos heredados no estan documentados en esta ficha.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de factibilidad o alucinacion para este checkpoint.
- Reputacion del autor: el repositorio pertenece a un usuario comunitario, no a NVIDIA; la trazabilidad del proceso de abliteracion y de la conversion a GGUF no esta auditada por terceros.
- Licencia de los pesos derivados: al derivar de un modelo NVIDIA bajo OpenMDW, las obligaciones de atribucion y redistribucion se heredan; comprobar el texto completo de OpenMDW 1.1.

## Enlaces

- Repositorio Hugging Face (esta ficha): https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-abliterated-GGUF
- Repositorio BF16 base (metodologia y benchmarks completos): https://huggingface.co/javiermtinez/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16-abliterated
- Repositorio NVIDIA original (referenciado en la licencia): https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Pull request de llama.cpp con soporte Dory 2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp usada para la conversion: `shan18/llama.cpp@nemotron-academia`, commit `c7a2009584dce855eb7dece379010e89f1ceb521`
