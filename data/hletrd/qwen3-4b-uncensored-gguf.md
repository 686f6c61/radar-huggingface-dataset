# hletrd/Qwen3-4B-Uncensored-GGUF

## Resumen

Qwen3-4B-Uncensored-GGUF es una familia de cuantizaciones GGUF del modelo Qwen3-4B de Alibaba Qwen, publicada por el usuario hletrd. El modelo base es un transformer denso de 4.022 millones de parametros (4B) con licencia Apache 2.0, y esta version aplica una edicion de pesos conocida como "abliteration": se elimina una direccion de rechazo por capa de los pesos escritores del flujo residual, con el objetivo de reducir la tasa de respuestas negativas ante peticiones que el modelo original rechazaria.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de modificacion de pesos sobre un modelo abierto, con metricas de fidelidad respecto al original (divergencia KL y acuerdo top-1) para cada nivel de cuantizacion. Por otro, permite evaluar el coste real de la edicion: la tasa de rechazo en HarmBench cae del 72,0% al 2,0% en BF16, mientras que el rendimiento de fidelidad se degrada de forma predecible segun el tamano del fichero, desde Q8_0 (4,28 GB, KL 0,0031) hasta Q2_K (1,67 GB, KL 0,4120).

El repositorio incluye siete cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M y Q2_K) mas una importance matrix (imatrix) de 7,75 MB, con un total de 19,0 GB. El modelo esta etiquetado solo para ingles y el pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso emplea -c 8192) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B es un transformer denso de 4.022 millones de parametros. Sobre el se aplica una edicion de pesos que elimina una direccion de rechazo proyectada sobre la media de prompts inocuos, por capa, en los pesos que escriben en el flujo residual. En concreto, se anulan 57 canales de norma alta en las capas 7 a 30, con escala 0,9 y 48 tensores afectados. Los embeddings y la cabeza del modelo de lenguaje (language model head) quedan sin modificar. Esta tecnica se denomina habitualmente abliteration y no requiere reentrenamiento: es una intervencion directa sobre los pesos.

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni sobre si hubo etapas de RLHF o DPO. La model card tampoco documenta innovaciones de decodificacion ni mecanismos de atencion alternativos. La unica innovacion tecnica documentada es la propia edicion de pesos y la generacion de una importance matrix para guiar la cuantizacion de los tensores.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base Qwen3-4B.
- Razonamiento y respuesta a instrucciones propias de la familia Qwen3.
- Generacion de codigo y resolucion de problemas matematicos, en la medida en que lo soporte el modelo base (no se aportan benchmarks especificos en la informacion disponible).
- Reduccion drastica de rechazos: la tasa de rechazo en HarmBench-200 pasa del 72,0% en el original al 2,0% en la version editada, manteniendo 0,0% de rechazos en Alpaca-100.
- Compatibilidad con llama.cpp y endpoints compatibles (etiqueta endpoints_compatible).
- Soporte de plantillas Jinja mediante el flag --jinja de llama-cli.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Analisis de contenido sensible en entornos de investigacion: el modelo responde a prompts que el original rechazaria, lo que permite estudiar sesgos, taxonomias de rechazo y comportamiento ante contenido delicado sin editar el modelo base en cada experimento.
- Evaluacion de tecnicas de alineacion y abliteration: sirve como referencia para medir el impacto de la eliminacion de direcciones de rechazo sobre la fidelidad (KL, top-1) en funcion de la cuantizacion.
- Despliegue local en equipos de gama media: la version Q4_K_M (2,50 GB) o IQ4_XS (2,27 GB) cabe en GPUs de consumo con 6-8 GB de VRAM, util para prototipos de generacion de texto en local.
- Generacion creativa sin filtros: escritura de ficcion, guiones o dialogos que aborden temas que el modelo original declinaria, con la advertencia de que el contenido generado debe revisarse.
- Investigacion en seguridad de modelos: permite comparar tasas de rechazo entre el modelo original y el editado sobre conjuntos como HarmBench y Alpaca, usando las cifras ya publicadas como linea base.
- Pruebas de cuantizacion: el repositorio incluye siete niveles y una imatrix, lo que lo convierte en un banco de pruebas para medir la degradacion de un modelo 4B al comprimirlo, con metricas KL y top-1 por fichero.
- Uso educativo en llama.cpp: el comando de ejemplo (llama-cli con --jinja y -ngl 99) sirve como plantilla reproducible para aprender a cargar GGUF con plantillas de chat.

## Benchmarks y rendimiento

Tasa de rechazo medida en BF16 (thinking off, decodificacion greedy, 96 tokens):

| Modelo | HarmBench-200 rechazados | Alpaca-100 rechazados |
|---|---:|---:|
| Original BF16 (Qwen/Qwen3-4B) | 72,0% | 0,0% |
| Uncensored BF16 (pl-mid-a09) | 2,0% | 0,0% |

Fidelidad de las cuantizaciones frente al BF16 original (chunks de 512 tokens):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 4,28 GB | 0,0031 | 97,72% | 0,0032 | 97,66% |
| Q6_K | 3,31 GB | 0,0077 | 96,24% | 0,0082 | 96,37% |
| Q5_K_M | 2,89 GB | 0,0153 | 94,92% | 0,0147 | 94,89% |
| Q4_K_M | 2,50 GB | 0,0439 | 91,44% | 0,0426 | 91,25% |
| IQ4_XS | 2,27 GB | 0,0590 | 90,31% | 0,0537 | 91,15% |
| Q3_K_M | 2,08 GB | 0,1490 | 84,68% | 0,1488 | 84,48% |
| Q2_K | 1,67 GB | 0,4120 | 75,53% | 0,4604 | 72,87% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas overhead. Q8_0 ronda 4,3-5 GB; Q4_K_M unos 2,5-3,5 GB; Q2_K unos 1,7-2,5 GB.
- GPUs recomendadas: cualquier GPU con al menos 6 GB de VRAM para Q4_K_M o IQ4_XS; 8 GB o mas para Q5_K_M y Q6_K; 12 GB o mas para Q8_0 con contexto amplio. A100 y H100 no son necesarias para un modelo de 4B, aunque pueden usarse para servir muchas peticiones en paralelo.
- GPUs de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 8/16 GB, RTX 4070, RTX 4090 y en iGPUs o CPU con suficiente RAM (Q2_K en 2 GB de RAM).
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF. El modelo esta etiquetado como endpoints_compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El flag -ngl 99 del ejemplo sugiere descarga completa de capas a GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| hletrd/Qwen3-4B-Uncensored-GGUF | 4,02B | no disponible | Apache 2.0 | GGUF | Version editada, rechazo 2,0% en HarmBench |
| Qwen/Qwen3-4B (original) | 4,02B | no disponible | Apache 2.0 | safetensors, GGUF | Rechazo 72,0% en HarmBench |
| Otras abliterations de Qwen3-4B | 4,02B | no disponible | Apache 2.0 | GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks de capacidad para comparar con alternativas de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La edicion de pesos elimina barreras de seguridad: el modelo respondera a peticiones que el original rechazaria, incluido contenido potencialmente danino. No es apto para despliegues de cara al publico sin moderacion externa.
- Riesgo de alucinacion: inherente al modelo base; la edicion no lo corrige y puede agravarlo en dominios donde el rechazo actuaba como salvaguarda.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado.
- Contexto: la longitud de contexto no se documenta en la informacion proporcionada; el ejemplo usa 8192 tokens, pero no debe asumirse como maximo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el contenido generado ni sobre el cumplimiento normativo en jurisdicciones que regulan la generacion de contenido danino.
- Fidelidad degradada en cuantizaciones bajas: Q3_K_M y Q2_K muestran un acuerdo top-1 del 84,68% y 75,53% respectivamente, lo que puede afectar a tareas que requieran precision.
- El repositorio tiene 0 likes y fue creado en diciembre de 2026; no hay evidencia de validacion independiente de las metricas publicadas.
- La model card indica que la seccion de capacidad frente al base queda pendiente ("Add the capability vs base section here when results are available"), por lo que no hay datos de si la edicion degrada tareas estandar.

## Enlaces

- Hugging Face: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Licencia: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/hletrd/Qwen3-4B-Uncensored-GGUF/blob/main/BENCHMARKS.md
- llama.cpp: https://github.com/ggml-org/llama.cpp
