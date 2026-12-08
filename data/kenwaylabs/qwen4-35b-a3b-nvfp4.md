# kenwaylabs/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision NVFP4 (formato de punto flotante de 4 bits con escalado por bloque) del modelo multimodal Qwen4-35B-A3B desarrollado por Alibaba Qwen. La publica el usuario independiente kenwaylabs como cuantizacion de la comunidad, sin afiliacion con Qwen. El objetivo es reducir el coste de memoria y el ancho de banda de lectura de pesos para servir el modelo en vLLM con mayor throughput sin reentrenar nada.

La particularidad tecnica es que la cuantizacion cubre los expertos del MoE, la atencion, la atencion lineal y el experto compartido, de modo que cada token lee unos 3,2 GB de pesos en lugar de los 6,7 GB de la version BF16. Se mantienen en BF16 el router, los embeddings, el `lm_head`, la capa MTP y el codificador de vision. El repo pesa 44,9 GB y declara 56.823.261.843 parametros en los safetensors, aunque el nombre comercial del modelo base hable de 35B.

Es relevante porque permite ejecutar un modelo MoE multimodal de gran tamano con un coste de memoria de pesos de aproximadamente 21,3 GiB en GPU (con la tabla n-gram de 20,5 GB volcada a disco), lo que lo acerca a hardware de una sola GPU de 24-48 GB. La licencia Apache-2.0 y el pipeline image-text-to-text lo hacen atractivo para prototipos de vision-lenguaje y para despliegues con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion lineal, capa MTP y codificador de vision |
| Parametros totales | 56.823.261.843 (safetensors); el nombre del modelo base indica 35B |
| Parametros activos | 3B (segun el sufijo A3B del nombre) |
| Longitud de contexto | Probado hasta 32K en la model card; contexto nativo no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits) en expertos, atencion, atencion lineal y experto compartido; BF16 en router, embeddings, lm_head, capa MTP y vision encoder; variante alternativa NVFP4-FP8-Attn |
| Idiomas soportados | No disponible (la model card solo documenta pruebas en ingles y aleman) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con transformers y vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) multimodal con atencion lineal, una capa de prediccion multi-token (MTP) para decodificacion especulativa y un codificador de vision para entrada image-text-to-text. Esta version no entrena nada: es una cuantizacion post-entrenamiento realizada con llm-compressor y el formato compressed-tensors, aplicando NVFP4 a los pesos de expertos, atencion, atencion lineal y experto compartido, y dejando en BF16 los componentes sensibles a la precision (router, embeddings, lm_head, MTP y vision encoder).

La innovacion practica es el equilibrio entre velocidad y fidelidad: al cuantizar todo el bloque de computo se reduce la lectura de pesos por token de 6,7 GB a 3,2 GB, lo que se traduce en mayor throughput. La model card reporta que la coincidencia de siguiente token con BF16 es del 87,9% en ingles y 85,4% en aleman, frente al 91,8% y 89,2% de la variante NVFP4-FP8-Attn. No se documentan detalles del dataset de entrenamiento del modelo base ni del proceso de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo "thinking" (parser `qwen4` en vLLM).
- Entrada multimodal image-text-to-text mediante el codificador de vision, que se mantiene en BF16.
- Tool calling y function calling nativos, con `--tool-call-parser qwen4` y `--enable-auto-tool-choice`.
- Soporte de agentes y razonamiento multi-paso gracias a la capa MTP y al modo de razonamiento.
- Capacidades multilingues: la model card solo verifica ingles y aleman; el resto no esta documentado.
- Decodificacion especulativa mediante MTP (no probada en esta cuantizacion segun la model card).
- Atencion lineal y KV cache en FP8 (`--kv-cache-dtype fp8`) para contextos largos.

## Casos de uso

- Asistente multimodal de vision-lenguaje en produccion: el modelo acepta imagenes y texto y mantiene el codificador de vision en BF16, por lo que sirve para descripcion de imagenes, extraccion de datos de documentos y respuesta a preguntas visuales con calidad cercana a BF16.
- Atencion al cliente automatizada multi-turno: con contexto probado hasta 32K y KV cache en FP8, puede gestionar conversaciones largas con historial extenso en una sola GPU.
- Agente con tool calling: el parser `qwen4` y el modo auto tool choice permiten integrarlo en orquestadores de agentes que invocan APIs, bases de datos o funciones externas.
- Generacion de codigo y razonamiento tecnico: el modo thinking y la capa MTP lo hacen adecuado para pipelines de CI/CD que necesitan explicaciones paso a paso, aunque la model card no reporta HumanEval.
- Despliegue de bajo coste en una sola GPU: con 21,3 GiB de pesos en GPU y la tabla n-gram de 20,5 GB en disco, encaja en GPUs de 24-48 GB para prototipos y entornos de investigacion.
- Evaluacion comparativa de cuantizaciones: sirve como referencia NVFP4 para medir degradacion frente a BF16 en tareas de razonamiento (GPQA, MMLU-Pro, MGSM) en ingles y aleman.
- Procesamiento de documentos en aleman: la model card valida MMLU-ProX y MGSM en aleman con perdidas pequenas frente a BF16, util para pipelines de extraccion y razonamiento en ese idioma.

## Benchmarks y rendimiento

Resultados de la model card sobre subconjuntos pequenos, con thinking activado y hasta 30K tokens por respuesta. El numero entre parentesis es el tamano del subconjunto.

| Benchmark | BF16 | NVFP4 (esta) | NVFP4-FP8-Attn | RadixArk NVFP4 |
|---|---|---|---|---|
| GPQA Diamond, ingles (40) | 77,5 | 70,0 | 75,0 | 75,0 |
| GPQA Diamond, aleman (40) | 87,5 | 80,0 | 87,5 | 82,5 |
| MMLU-Pro (70) | 82,9 | 81,4 | 78,6 | 81,4 |
| MMLU-ProX, aleman (70) | 74,3 | 72,9 | 74,3 | 74,3 |
| MGSM, aleman (50) | 94,0 | 92,0 | 92,0 | 92,0 |
| Correctas de 270 | 223 | 214 | 218 | 218 |

Throughput con `vllm bench serve` y prompts aleatorios de 1.024 tokens, sin decodificacion especulativa:

| Metrica | NVFP4 (esta) | NVFP4-FP8-Attn | RadixArk NVFP4 |
|---|---|---|---|
| Tokens de salida/s, 1 peticion | 53,2 | 48,2 | 38,9 |
| Tokens de salida/s, 32 peticiones | 376,5 | 357,7 | 348,3 |
| Coincidencia de siguiente token con BF16, ingles | 87,9% | 91,8% | 92,3% |
| Coincidencia de siguiente token con BF16, aleman | 85,4% | 89,2% | 89,7% |

La propia model card advierte que, con tan pocas preguntas, las diferencias de pocos puntos son ruido estadistico.

## Requisitos de hardware

- VRAM de pesos: aproximadamente 21,3 GiB en GPU con `--engram-config '{"disk_offload": true}'`, que mantiene la tabla n-gram de 20,5 GB en disco.
- Sin offload de la tabla n-gram, habria que sumar esos 20,5 GB, lo que exige GPUs de 48 GB o mas.
- GPU recomendadas: A100 40/80 GB, H100, L40S y, en el limite, RTX 4090 24 GB si se acepta el offload a disco y se limita el numero de secuencias.
- Cabe en GPU consumer de 24 GB (RTX 4090) solo con la configuracion de offload documentada y contexto moderado.
- Despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (Qwen4 aun no esta en una release estable de vLLM). No se documenta soporte en llama.cpp, Ollama ni TGI.
- Throughput reportado: 53,2 tok/s con 1 peticion y 376,5 tok/s con 32 peticiones en la maquina de prueba del autor.
- KV cache en FP8 y `indexer_kv_dtype` en FP8 para reducir memoria en contexto largo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (esta) | 56,8B totales, 3B activos | Probado 32K | 214/270 correctas; 53,2 tok/s a 1 peticion | Apache-2.0 | Hugging Face, vLLM imagen qwen4 |
| Qwen4-35B-A3B-NVFP4-FP8-Attn | 56,8B totales, 3B activos | Probado 32K | 218/270 correctas; 48,2 tok/s a 1 peticion | Apache-2.0 | Hugging Face, vLLM imagen qwen4 |
| RadixArk NVFP4 (solo expertos) | 56,8B totales, 3B activos | Probado 32K | 218/270 correctas; 38,9 tok/s a 1 peticion | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 56,8B totales, 3B activos | Probado 32K | 223/270 correctas; referencia de fidelidad | Apache-2.0 | Hugging Face |

Las tres cuantizaciones pierden entre 5 y 9 aciertos sobre 270 frente a BF16. La variante NVFP4 completa es la mas rapida a un solo request pero la que mas se aleja de BF16; la FP8-Attn y la de RadixArk (solo expertos) conservan mejor la fidelidad a costa de velocidad.

## Limitaciones y advertencias

- Solo se probo texto, en una unica maquina y hasta 32K de contexto; el rendimiento multimodal no esta validado en la model card.
- La decodificacion especulativa con MTP no se probo en esta cuantizacion.
- Perdida de fidelidad medible frente a BF16: 87,9% de coincidencia de siguiente token en ingles y 85,4% en aleman, con caidas de hasta 7,5 puntos en GPQA Diamond en ingles.
- Los benchmarks usan subconjuntos muy pequenos (40-70 preguntas); las diferencias de pocos puntos no son concluyentes.
- Idiomas: solo se validan ingles y aleman; el resto de idiomas no esta documentado y puede degradarse mas.
- Es una cuantizacion de la comunidad, no oficial de Qwen; no hay garantia de soporte ni de mantenimiento.
- Requiere una imagen de vLLM no estable (`vllm/vllm-openai:qwen4`) porque Qwen4 no esta en una release publica de vLLM.
- La tabla n-gram de 20,5 GB debe residir en disco con `disk_offload`; sin esa opcion el requisito de VRAM crece sustancialmente.
- Riesgo de alucinacion y sesgos heredados del modelo base; no se documentan evaluaciones de seguridad ni de sesgo en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-FP8-Attn: https://huggingface.co/kenwaylabs/Qwen4-35B-A3B-NVFP4-FP8-Attn
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
