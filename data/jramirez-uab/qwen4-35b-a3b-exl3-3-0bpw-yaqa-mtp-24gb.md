# JRamirez-UAB/Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB

## Resumen

Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB es una cuantizacion no oficial de tipo EXL3 del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario JRamirez-UAB (Universidad Autonoma de Barcelona). El objetivo es empaquetar un modelo MoE de vision y lenguaje de aproximadamente 28,7 mil millones de parametros reales en una unica GPU de 24 GB (RTX 3090), manteniendo sesiones de hasta 524.288 tokens, vision, cabecera MTP para decodificacion especulativa y llamadas a herramientas. La cuantizacion se genero con exllamav3 1.7.0 y se calibro con Hessianos del lado de salida YAQA (divergencia KL de Fisher, arXiv 2505.22988).

La receta de bits es mixta: expertos enrutados a 3 bits, proyecciones de atencion y GatedDeltaNet a 5 bits, experto compartido y `lm_head` a 8 bits, cabecera MTP a 4 bits y torre de vision a 6 bits. Los embeddings de tokens y la tabla n-gram (PLE) de 41 GB permanecen en BF16 y se sirven fuera de la GPU mediante el servidor `service-ple`. La parte que reside en GPU ocupa 15,6 GiB, lo que deja espacio para una poza KV de 532.055 tokens en 5,4 GB con cache `k8v4_per_token_head` (claves int8, valores int4).

Es relevante porque demuestra que un MoE de este tamano puede ejecutarse en hardware de consumo con contexto extremo y capacidades de agente, a costa de un stack de software muy especifico (vLLM `main` con el plugin vllm-quantpack) y de un servidor auxiliar para la tabla n-gram. No es una publicacion oficial de Qwen/Alibaba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con atencion, GatedDeltaNet, torre de vision y cabecera MTP (etiqueta `qwen4_moe`) |
| Parametros totales | 28.726.353.568 (segun safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (indicado en el nombre del modelo base) |
| Longitud de contexto | 524.288 tokens por sesion (poza KV de 532.055 tokens) |
| Tipos de cuantizacion | EXL3 mixta: expertos 3 bits, atencion/GatedDeltaNet 5 bits, experto compartido 8 bits, `lm_head` 8 bits, MTP 4 bits, vision 6 bits; embeddings y tabla PLE en BF16 |
| Idiomas soportados | es, en |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (EXL3), 2 shards de modelo + 16 shards PLE + metadatos PLE |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con mezcla de expertos y componentes de atencion lineal tipo GatedDeltaNet, ademas de una torre de vision para entrada image-text-to-text y una cabecera MTP (multi-token prediction) que habilita decodificacion especulativa. Esta ficha corresponde a una cuantizacion, no a un entrenamiento nuevo: no se ha reentrenado el modelo, solo se han aproximado los pesos con EXL3.

La calibracion emplea Hessianos del lado de salida YAQA, derivados de la informacion de Fisher de la divergencia KL del modelo completo (arXiv 2505.22988), en lugar de la calibracion habitual. El autor indica que una conversion a 3,00 bpw sin Hessianos YAQA ("hq1") obtuvo peor KLD en tokens de respuesta sobre su traza de sysadmin (0,0187 frente a 0,0152) a la misma velocidad, y no se publico. Los datos de entrenamiento del modelo base no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-turno con contexto muy largo (hasta 524.288 tokens).
- Llamadas a herramientas (tool calling / function calling): 30/30 en la bateria del autor con la peticion real de opencode.
- Tareas de agente multi-paso con ejecucion real de comandos (10/10 en la bateria del autor).
- Vision image-text-to-text: 15/15 en las pruebas del autor.
- Recuperacion en contexto largo (needle): 8/8 a 64k, 128k y 482k tokens.
- Decodificacion especulativa mediante cabecera MTP (MTP 1).
- Capacidades multilingues en es y en, con respuestas largas en castellano (10.652-14.150 tokens) sin caracteres CJK.
- Modo de razonamiento: 18/18 sin truncamiento en la bateria del autor.

## Casos de uso

- Agente local de administracion de sistemas Linux: el modelo ejecuta comandos reales y encadena llamadas a herramientas via opencode; su contexto de 524k tokens permite mantener el historial completo de una sesion de diagnostico sin truncar.
- Atencion al cliente automatizada en castellano: gestiona conversaciones multi-turno largas con la poza KV de 532.055 tokens y respuestas extensas sin degradacion por corte de contexto.
- Generacion y revision de codigo en pipelines: el soporte de tool calling permite integrarlo en flujos de CI/CD que invocan compiladores, linters o tests como herramientas externas.
- Analisis de documentos extensos con vision: al combinar torre de vision y contexto largo, puede procesar capturas, diagramas y texto en una misma sesion.
- Recuperacion aumentada sobre corpus grandes: la needle 8/8 a 482k tokens lo hace apto para consultas sobre repositorios documentales muy extensos en una sola pasada.
- Despliegue en estaciones de trabajo con una sola RTX 3090: el consumo de 15,6 GiB de pesos deja margen para cache KV y permite servir varias sesiones cortas (hasta 8 concurrentes de 30k en las pruebas).
- Evaluacion de cuantizaciones y reproducibilidad de KLD: util como referencia para comparar recetas EXL3 frente a BF16 en dominios concretos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (RTX 3090 24 GB, vLLM `main` + vllm-quantpack, MTP 1, vision):

| Metrica | Resultado |
|---|---|
| Tool calls (peticion real opencode) | 30/30 |
| Razonamiento | 18/18 (0 cortes) |
| Vision | 15/15 |
| Needle 64k / 128k / 482k | 8/8 / 8/8 / 8/8 |
| Sesiones concurrentes de 30k | 8/8 |
| Tareas de agente | 10/10 |
| Respuestas largas en castellano | 3 completadas (10.652-14.150 tokens), 0 caracteres CJK |
| Decode, 1 peticion | ~140 tok/s (133 a 262k de profundidad) |
| Decode agregado, 1/2/4/8 peticiones | 141 / 213 / 281 / 547 tok/s |
| Prefill en frio | ~4.800 tok/s (71k), 4.670 tok/s (57k); 4.232 tok/s agregado con 8 sesiones de 30k |
| KLD vs BF16, media publica (top-128) | 0,0687 (mediana 0,0061) |
| KLD vs BF16, tokens de respuesta | 0,0363 (traza publica); 0,0159 (traza sysadmin) |
| VRAM libre en pico | 512-606 MiB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: 15,6 GiB de pesos en GPU mas poza KV de 5,4 GB para 524.288 tokens; 512-606 MiB libres en pico en RTX 3090.
- GPU probada: una NVIDIA RTX 3090 24 GB (Ampere, limite de potencia 350 W, driver 595.84).
- El autor remite a una variante GPTQ W4A16 para GPUs de 32-48 GB; esa configuracion no se ha probado con este paquete.
- La tabla n-gram (PLE) de 40,96 GB en BF16 no cabe en la GPU y debe servirse desde otra maquina con `service-ple` 0.3.1 (sin GPU).
- Despliegue: vLLM `main` (commit `a6e05c408` + PR #71659, #71980 y #72080) con el plugin vllm-quantpack 0.1.15/0.1.16, exllamav3 1.7.0, Python 3.12, PyTorch 2.14 y CUDA 13.2.
- Throughput: ~140 tok/s en decode con una peticion y 547 tok/s agregados con 8; prefill ~4.800 tok/s a 71k.
- Solo se ha validado este stack concreto; no se documentan resultados en llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (EXL3 3.0 bpw) | 28,7B totales / 3B activos | 524.288 | Apache-2.0 | Hugging Face (comunidad) |
| Qwen/Qwen4-35B-A3B (BF16) | 35B-A3B | 524.288 (heredado) | Apache-2.0 | Hugging Face (oficial) |
| Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB | 35B-A3B | no disponible | Apache-2.0 | Hugging Face (misma autoria) |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion no oficial: no es una publicacion de Qwen/Alibaba y puede diferir del modelo base en dominios y lenguas no evaluados.
- Solo se ha probado un stack muy concreto (vLLM `main` + vllm-quantpack + service-ple); fuera de el, el comportamiento no esta validado.
- La tabla n-gram de 41 GB requiere infraestructura adicional (otra maquina con `service-ple`); no es un despliegue de una sola maquina.
- La calibracion y las pruebas se centran en un caso de uso de sysadmin en castellano; los numeros de KLD y calidad pueden no extrapolarse a otros dominios.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta ficha.
- Sesgos conocidos del modelo base: no disponibles en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.
- El contexto maximo de 524.288 tokens consume casi toda la poza KV; sesiones multiples requieren contextos mas cortos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-EXL3-3.0bpw-YAQA-MTP-24GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante GPTQ W4A16 32-48 GB: https://huggingface.co/JRamirez-UAB/Qwen4-35B-A3B-GPTQ-W4A16-g64-MTP-32-48GB
- Plugin vllm-quantpack: https://github.com/jramirez-uab/vllm-quantpack
- Servidor de tabla n-gram service-ple: https://github.com/jramirez-uab/service-ple
- exllamav3: https://github.com/turboderp-org/exllamav3
- Paper YAQA: https://arxiv.org/abs/2505.22988
- PR vLLM #71659: https://github.com/vllm-project/vllm/pull/71659
- PR vLLM #71980: https://github.com/vllm-project/vllm/pull/71980
- PR vLLM #72080: https://github.com/vllm-project/vllm/pull/72080
