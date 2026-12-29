# abacusai/Qwen4-35B-A3B-calibrated-GGUF

## Resumen

Qwen4-35B-A3B-calibrated-GGUF es la version cuantizada en formato GGUF de abacusai/Qwen4-35B-A3B-calibrated, un modelo derivado de Qwen/Qwen4-35B-A3B al que Abacus.AI ha integrado una DIAL (Dynamic Inference-Time Activation Levels), un fichero de niveles de activacion que modifica el comportamiento del modelo sin reentrenamiento, adaptador ni prompt de sistema. Estos archivos estan pensados para su uso en llama.cpp, Ollama y LM Studio.

El modelo base es un Mixture of Experts (MoE) de 35B parametros activos sobre un total de aproximadamente 55.500 millones de parametros de pesos. Segun la model card, la calibracion con DIAL eleva el indice AA-Omniscience de 2,2 a 8,0 sobre 300 preguntas publicas y reduce la tasa de alucinacion del 20,3 % al 15,0 %.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas (de IQ4_XS a Q8_0) con matriz de importancia, proyector multimodal y cabezas MTP para decodificacion especulativa, lo que permite ejecutar un MoE de este tamano en GPUs de consumo y servidores de una sola GPU con contexto de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; el repo incluye proyector multimodal y cabeza MTP |
| Parametros totales | 55.518.065.792 (metadatos del Hub) |
| Parametros activos | 3B (segun el nombre del modelo, "A3B") |
| Longitud de contexto | 32.768 tokens (valor de referencia usado en las mediciones de memoria de la model card) |
| Tipos de cuantizacion | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye imatrix, proyector F16 y drafts MTP en Q4_K_M y Q8_0 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de aproximadamente 55,5B parametros totales con unos 3B activos por token, heredada de Qwen/Qwen4-35B-A3B. Sobre ese peso base, Abacus.AI aplica DIAL (Dynamic Inference-Time Activation Levels), una tecnica que fusiona en los pesos un conjunto de niveles de activacion calibrados que altera el comportamiento del modelo en tiempo de inferencia sin necesidad de fine-tuning, adaptadores LoRA ni instrucciones en el prompt. La model card indica que los resultados principales se midieron con "reasoning effort" en nivel xhigh sobre los pesos bf16 del repositorio principal, no sobre los GGUF.

Los archivos GGUF se generaron con llama.cpp build b12969 a partir de los pesos bf16, usando una matriz de importancia (imatrix.gguf, 0,39 GB) incluida en el repositorio. Se incluyen ademas un proyector multimodal F16 (0,90 GB) para entrada de imagenes y dos cabezas de multi-token prediction (MTP) en Q4_K_M (1,29 GB) y Q8_0 (2,02 GB) que actuan como modelos borrador para decodificacion especulativa acelerada. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional y razonamiento, con modo de pensamiento (thinking) activable y parametro reasoning_effort (el valor xhigh es el usado para las cifras destacadas).
- Capacidad multimodal de entrada de imagenes mediante el proyector mmproj F16 (`--mmproj`).
- Soporte de tool calling / function calling (la model card indica que se probo una llamada a herramienta en cada archivo).
- Decodificacion especulativa con las cabezas MTP incluidas (`-md`).
- Compatible con plantilla de chat Jinja (`--jinja`) y endpoints compatibles.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- No se documentan capacidades de audio en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con hasta 32.768 tokens de contexto, con modo de pensamiento desactivable para respuestas rapidas y activable para consultas complejas.
- Asistentes de documentacion con imagenes: el proyector mmproj permite responder preguntas sobre capturas, diagramas o tablas en flujos de soporte tecnico.
- Agentes con tool calling: integracion en pipelines que requieren invocar APIs o funciones, apoyandose en la plantilla Jinja y el soporte de function calling de llama.cpp.
- Ejecucion local en estaciones de trabajo con GPU de consumo: las variantes IQ4_XS (19,5 GiB a 32K de contexto) y Q4_K_M (21,8 GiB) caben en GPUs de 24 GB como la RTX 4090.
- Servidores de inferencia en una sola GPU: Q5_K_M (25,0 GiB) y Q6_K (28,5 GiB) encajan en A6000/RTX 6000 Ada (48 GB) o A100 40 GB; Q8_0 (36,2 GiB) en A100 80 GB o H100.
- Despliegue rapido con Ollama o LM Studio: `ollama run hf.co/abacusai/Qwen4-35B-A3B-calibrated-GGUF:Q4_K_M` permite arrancar el modelo sin configuracion adicional.
- Aceleracion de generacion en produccion: con las cabezas MTP pasadas via `-md` se activa la decodificacion especulativa para reducir la latencia por token.
- Evaluacion comparativa de calibracion: el repositorio base sin DIAL (abacusai/Qwen4-35B-A3B-GGUF) permite comparativas lado a lado en el mismo nivel de cuantizacion.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de la model card principal, medidos sobre pesos bf16 (no sobre los GGUF):

| Metrica | Modelo base Qwen4-35B-A3B | Con DIAL calibrado |
|---|---|---|
| AA-Omniscience Index (300 preguntas publicas) | 2,2 | 8,0 |
| Tasa de alucinacion | 20,3 % | 15,0 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia a 32.768 tokens de contexto, con todas las capas en GPU y sin proyector (cifras de la model card): IQ4_XS 19,5 GiB; Q4_K_M 21,8 GiB; Q5_K_M 25,0 GiB; Q6_K 28,5 GiB; Q8_0 36,2 GiB.
- Cabe en GPU de consumo: IQ4_XS y Q4_K_M en una RTX 4090 o RTX 3090 (24 GB); Q5_K_M queda por encima de 24 GB y requiere 32 GB o mas.
- GPUs recomendadas para servidor: A100 40 GB, RTX 6000 Ada (48 GB) o A100/H100 80 GB para Q8_0.
- Opciones de despliegue: llama.cpp (`llama-server -hf ...`), Ollama y LM Studio; el formato GGUF no es directamente compatible con vLLM ni TGI sin conversion.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card solo indica que las cabezas MTP (`-md`) aceleran la decodificacion.
- Parametros recomendados por el autor: `--jinja -c 32768 --temp 1.0 --top-p 0.95 --top-k 20` y reasoning_effort en xhigh para los resultados destacados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| abacusai/Qwen4-35B-A3B-calibrated-GGUF | 55,5B totales / ~3B activos | 32.768 (referencia) | Apache 2.0 | GGUF | DIAL fusionada; indice AA-Omniscience 8,0; alucinacion 15,0 % |
| abacusai/Qwen4-35B-A3B-GGUF | 55,5B totales / ~3B activos | no disponible | no disponible | GGUF | Modelo base sin DIAL, para comparativa lado a lado |
| abacusai/Qwen4-35B-A3B-calibrated | 55,5B totales / ~3B activos | no disponible | Apache 2.0 | bf16 (repo principal) | Pesos originales; sobre el se midieron las cifras destacadas |
| Qwen/Qwen4-35B-A3B | 55,5B totales / ~3B activos | no disponible | no disponible | no disponible | Modelo origen sin calibracion DIAL |

No se dispone de datos de rendimiento comparado con otros modelos de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Las cifras destacadas (AA-Omniscience 2,2 a 8,0 y alucinacion del 20,3 % al 15,0 %) se midieron sobre los pesos bf16 del repositorio principal, no sobre los GGUF; la propia model card advierte de que los archivos cuantizados pueden comportarse de forma ligeramente distinta.
- Tasa de alucinacion del 15,0 % incluso tras la calibracion: sigue siendo un modelo no fiable para tareas factuales sin verificacion humana.
- El indice AA-Omniscience se calcula sobre 300 preguntas publicas, una muestra pequena; los resultados pueden no generalizar.
- Idiomas soportados no documentados en la informacion disponible; no se garantiza cobertura multilingue.
- La cuantizacion IQ4_XS y Q4_K_M reducen la VRAM necesaria a costa de posible perdida de calidad frente a Q8_0 o bf16.
- Licencia Apache 2.0 con ficheros LICENSE y NOTICE del repositorio principal; revisar los avisos antes de uso comercial.
- El nombre lo etiqueta como modelo conversacional; no se documenta su uso para embeddings ni como modelo de reranking.
- Las cabezas MTP anaden complejidad al despliegue y solo funcionan con clientes que soporten `-md` (llama.cpp actual).

## Enlaces

- Hugging Face (repositorio GGUF): https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated-GGUF
- Repositorio principal (bf16): https://huggingface.co/abacusai/Qwen4-35B-A3B-calibrated
- Repositorio base sin DIAL (comparativa): https://huggingface.co/abacusai/Qwen4-35B-A3B-GGUF
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Abacus.AI (proveedor de la DIAL): https://abacus.ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
