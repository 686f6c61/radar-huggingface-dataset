# JRamirez-UAB/Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB

## Resumen

Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB es una cuantizacion EXL3 no oficial, de caracter comunitario, del modelo Qwen/Qwen4-35B-A3B realizada por el usuario JRamirez-UAB. Emplea exllamav3 1.7.0 y calibracion YAQA basada en las matrices de Hessian del lado de salida (informacion de Fisher de la divergencia KL del modelo completo, arXiv 2505.22988). El objetivo declarado es ejecutar un modelo MoE multimodal de gran contexto en una unica GPU de 24 GB, en concreto una RTX 3090.

La cuantizacion asigna 3 bits a los expertos enrutados, 5 bits a las proyecciones de atencion y GatedDeltaNet, 8 bits al experto compartido y al `lm_head`, 4 bits a la cabeza MTP y 6 bits al torre de vision. Las embeddings de tokens y la tabla n-gram (PLE) permanecen en BF16. La parte que reside en GPU ocupa 15,6 GiB, lo que permite mantener todos los expertos y la cache KV completa en VRAM: una sesion de 524.288 tokens con MTP 1 y vision.

El modelo esta orientado a un caso de uso concreto: un agente local de administracion de sistemas Linux (opencode con tool calling) para un departamento de TI universitario, usado en castellano. La licencia es Apache-2.0, heredada del modelo base, y no se trata de una publicacion oficial de Qwen ni de Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atencion y GatedDeltaNet, cabeza MTP y torre de vision |
| Parametros totales | 28.726.353.568 (segun safetensors) |
| Parametros activos | no disponible (modelo base etiquetado A3B) |
| Longitud de contexto | 524.288 tokens por sesion (pool KV de 532.055 tokens) |
| Tipos de cuantizacion | EXL3 3,0 bpw: expertos enrutados 3 bits, atencion/GatedDeltaNet 5 bits, experto compartido 8 bits, `lm_head` 8 bits, cabeza MTP 4 bits, torre de vision 6 bits; embeddings y tabla PLE en BF16 |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3), con shards PLE separados en BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con capacidad de procesamiento de imagen y texto, que incorpora proyecciones GatedDeltaNet, una cabeza MTP (multi-token prediction) para decodificacion especulativa y una torre de vision. Esta version es una cuantizacion, no un reentrenamiento: los pesos se derivan del modelo Qwen/Qwen4-35B-A3B y la tabla n-gram (PLE) es byte-identica a la del modelo base.

La calibracion emplea YAQA, que utiliza los Hessians del lado de salida derivados de la informacion de Fisher de la divergencia KL del modelo completo (arXiv 2505.22988). El autor indica que una conversion a 3,00 bpw sin Hessians YAQA ("hq1") obtuvo un KLD mayor en tokens de respuesta sobre su traza de sysadmin (0,0187 frente a 0,0152) a la misma velocidad, y no se publico. La evaluacion se realizo con vLLM `main` y el plugin vllm-quantpack (kernels EXL3 y cache KV empaquetada `k8v4_per_token_head`), con la tabla n-gram servida por service-ple desde otra maquina sin GPU.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno, con soporte de respuestas largas (se verificaron respuestas en castellano de 10.652 a 14.150 tokens).
- Tool calling / function calling: se valido con la peticion real de opencode, con 30/30 llamadas correctas.
- Tareas de agente con ejecucion real de comandos: 10/10 tareas de agente superadas.
- Recuperacion en contexto largo (needle): 8/8 a 64k, 128k y 482k tokens.
- Vision (image-text-to-text): 15/15 pruebas superadas, con torre de vision cuantizada a 6 bits.
- Decodificacion especulativa mediante cabeza MTP (MTP 1) para acelerar la generacion.
- Capacidades multilingues limitadas a es y en; incluye guarda CJK para evitar caracteres no deseados.
- Modo de razonamiento: 18/18 pruebas de razonamiento completadas sin cortes.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo se integra en opencode con tool calling para ejecutar comandos reales, diagnosticar servicios y automatizar tareas de mantenimiento en un departamento de TI, aprovechando su ventana de 524k tokens para mantener el historial completo de la sesion.
- Atencion al cliente automatizada en castellano: puede gestionar conversaciones multi-turno con contexto largo y respuestas extensas, adecuado para dominios que requieran recuperar informacion de documentacion extensa dentro del mismo contexto.
- Asistente de codigo en pipelines de CI/CD: el soporte de tool calling permite conectarlo a herramientas de build, test y despliegue para interpretar errores y proponer correcciones dentro del flujo.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text, puede extraer informacion de capturas, diagramas o registros visuales junto con texto, util para triaje de incidencias con evidencia grafica.
- Recuperacion sobre corpus largos: con needle 8/8 a 482k tokens, sirve para busqueda y sintesis sobre bases documentales muy extensas sin fragmentacion agresiva.
- Despliegue en hardware de gama consumer: al caber en una RTX 3090 de 24 GB, permite montar un asistente privado en una sola maquina sin depender de la nube, relevante por privacidad de datos internos.
- Procesamiento por lotes de sesiones concurrentes: con 547 tok/s agregados y 8 solicitudes simultaneas, es viable para servir a un pequeno equipo con varias sesiones de 30k tokens a la vez.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre una RTX 3090 de 24 GB (vLLM `main` + vllm-quantpack):

| Prueba | Resultado |
|---|---|
| Tool calls (peticion real de opencode) | 30/30 |
| Razonamiento | 18/18 (0 cortes) |
| Vision | 15/15 |
| Needle a 64k / 128k / 482k | 8/8 / 8/8 / 8/8 |
| Sesiones concurrentes de 30k | 8/8 |
| Tareas de agente | 10/10 |
| Respuestas largas en castellano | 3 completadas (10.652-14.150 tokens), 0 caracteres CJK |
| Decode, 1 solicitud (MTP 1) | ~140 tok/s (133 a 262k de profundidad) |
| Decode agregado, 1/2/4/8 solicitudes | 141 / 213 / 281 / 547 tok/s |
| Prefill en frio | ~4.800 tok/s (71k), 4.670 tok/s (57k) |
| Prefill agregado, 8 sesiones de 30k | 4.232 tok/s |
| KLD vs BF16, traza publica (media) | 0,0687 (mediana 0,0061) |
| KLD vs BF16, tokens de respuesta (traza publica) | 0,0363 |
| KLD vs BF16, tokens de respuesta (traza sysadmin) | 0,0159 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: 15,6 GiB de pesos en GPU (modelo, torre de vision y cabeza MTP) mas 5,4 GB de pool KV; al menos 512 MiB libres en pico (512-606 MiB medidos).
- GPU recomendada y probada: una NVIDIA RTX 3090 de 24 GB (Ampere, limite de potencia 350 W, driver 595.84).
- GPU de 32-48 GB: no probado con este paquete; el autor remite a su variante GPTQ W4A16 para ese rango.
- Almacenamiento: repo de 57,5 GB, incluida la tabla PLE de 40,96 GB en BF16 que no reside en GPU.
- Tabla n-gram (PLE): debe servirse desde otra maquina sin GPU mediante service-ple (0.3.1); no cabe en la GPU.
- Despliegue: vLLM `main` (commit `a6e05c408` + PR #71659, mas PRs #71980 y #72080) con el plugin vllm-quantpack (0.1.15/0.1.16; 0.1.17 usa los mismos kernels), exllamav3 1.7.0, Python 3.12, PyTorch 2.14 / CUDA 13.2.
- Cache KV: `k8v4_per_token_head` (claves int8, valores int4), con MTP 1 y vision activos.
- Latencia y throughput: ~140 tok/s en decode de una solicitud; hasta 547 tok/s agregados con 8; prefill de ~4.800 tok/s a 71k.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB (esta ficha) | 28,7B | 524.288 | apache-2.0 | Hugging Face (comunidad) | Cuantizacion EXL3 para una GPU de 24 GB; requiere vllm-quantpack y service-ple |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | apache-2.0 | Hugging Face (oficial) | Modelo original sin cuantizar; referencia de calidad BF16 |
| Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB (mismo autor) | no disponible | no disponible | apache-2.0 | Hugging Face (comunidad) | Variante GPTQ W4A16 orientada a GPU de 32-48 GB; no probada en 24 GB |

No se dispone de datos de benchmarks comparativos frente a otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: los expertos enrutados a 3 bits introducen divergencia respecto a BF16 (KLD medio de 0,0687 en la traza publica), lo que puede degradar calidad en dominios distintos al de calibracion.
- Calibracion sesgada al caso de uso: las trazas YAQA y las pruebas se centran en administracion de sistemas Linux en castellano; el autor advierte que los numeros pueden diferir en otros dominios o idiomas.
- Dependencia de infraestructura especifica: requiere vLLM `main` con commits y PRs concretos, el plugin vllm-quantpack y un servidor externo service-ple para la tabla PLE; solo se ha probado esta configuracion.
- La tabla n-gram de 41 GB no cabe en la GPU, lo que obliga a disponer de una segunda maquina sin GPU en la red.
- Idiomas limitados a es y en; no se garantiza calidad en otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0 permite uso comercial, pero es una publicacion no oficial de la comunidad y no cuenta con el respaldo de Qwen/Alibaba.
- Solo se ha validado en una RTX 3090; el comportamiento en otras GPU (incluido el rango de 32-48 GB) no esta probado con este paquete.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GPTQ W4A16 del mismo autor: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB
- Plugin vllm-quantpack: https://github.com/jramirez-uab/vllm-quantpack
- Servidor de tabla PLE service-ple: https://github.com/jramirez-uab/service-ple
- exllamav3: https://github.com/turboderp-org/exllamav3
- Paper de YAQA: https://arxiv.org/abs/2505.22988
- PR de vLLM #71659: https://github.com/vllm-project/vllm/pull/71659
- PR de vLLM #71980: https://github.com/vllm-project/vllm/pull/71980
- PR de vLLM #72080: https://github.com/vllm-project/vllm/pull/72080
