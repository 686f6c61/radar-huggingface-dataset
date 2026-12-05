# Atomic-Germ/Ornith-1.5-35B-A3B-REAP50-GGUF

## Resumen

Ornith-1.5-35B-A3B-REAP50-GGUF es una distribucion en formato GGUF de una version podada del modelo Ornith-1.5-35B-A3B, desarrollado originalmente por ornith-ai. La poda se ha realizado con la tecnica REAP (Router-weighted Expert Activation Pruning), que reduce el numero de expertos del bloque MoE de 256 a 128, es decir, un 50% menos, y elimina la cabeza MTP (multi-token prediction) y la torre de vision. El resultado es un modelo de aproximadamente 19.000 millones de parametros totales con unos 3.000 millones activos por token, lo que lo mantiene en la categoria de MoE eficiente.

La relevancia de esta ficha radica en que se trata, segun el autor, del primer GGUF publicado de un modelo podado con REAP al 50%, lo que permite ejecutar en hardware de consumo un modelo hibrido Gated-DeltaNet + MoE derivado de la familia Qwen 3.5. El repositorio incluye cuatro cuantizaciones (Q4_K_M, Q5_K_M, Q6_K y Q8_0) pensadas para ajustarse a distintos presupuestos de VRAM, desde 16 GB hasta mas de 20 GB.

La licencia es MIT, heredada del modelo base, y el idioma declarado es unicamente el ingles. Los pesos se distribuyen en formato GGUF para llama.cpp y derivados, aunque el autor tambien publica una version NVFP4A16 para vLLM y una fuente bf16 podada para re-cuantizar o fusionar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Gated-DeltaNet + MoE (tag `qwen3_5_moe`), transformer con mezcla de expertos |
| Parametros totales | 18.543.997.568 (~18,5 B; el autor redondea a ~19 B tras la poda) |
| Parametros activos | ~3 B por token (segun el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K, Q8_0 (GGUF); NVFP4A16 en el repo hermano para vLLM |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); bf16 safetensors en el repo fuente podado |

## Arquitectura y entrenamiento

El modelo base es un hibrido que combina capas Gated-DeltaNet (una variante de atencion lineal con estado recurrente) con bloques MoE de 256 expertos y una cabeza MTP para prediccion multi-token. Sobre esa base, el pipeline de poda aplica REAP con renombrado del router (router-renormalization fix) para reducir de 256 a 128 expertos, elimina la cabeza MTP (verificado con recarga) y retira la torre de vision (333 tensores). El resultado se cuantiza a NVFP4A16 con GPTQ en unas 5,5 horas, ocupando 12,47 GiB, y desde la fuente bf16 podada se generan las cuantizaciones GGUF.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion tecnica destacable es la propia aplicacion de REAP a un MoE hibrido de esta familia y la publicacion de un GGUF funcional, que exige una version reciente de llama.cpp con soporte para la arquitectura `qwen35moe`.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles.
- Generacion de codigo, con resultados medidos en HumanEval+ y MBPP+.
- Razonamiento de varios pasos, con modo de pensamiento activado por defecto en la plantilla de chat.
- Capacidad de desactivar el modo thinking mediante `chat_template_kwargs` con `enable_thinking: false` para obtener salidas mas ancladas al contexto.
- Inferencia eficiente en CPU y Apple Silicon gracias a los ~3 B de parametros activos.
- No incluye vision: la torre de vision fue eliminada durante la poda.
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.
- Idiomas: unicamente ingles declarado.

## Casos de uso

- Asistencia de codigo en estaciones de trabajo con 16 GB de VRAM: con Q4_K_M (11,4 GB) cabe en una RTX 4060 Ti, 4070 o 5070 Ti y permite autocompletado y generacion de funciones en local sin depender de la nube.
- Agentes de refactorizacion en CI/CD: los resultados de SWE-bench Verified (44,0%) y HumanEval+ (84,2%) lo hacen util para tareas de parcheo de codigo acotadas, ejecutadas con llama-server en un runner con GPU.
- Prototipado rapido en portatiles Apple Silicon: al tener ~3 B de parametros activos, la inferencia en CPU/Metal es fluida para el tamano del modelo, lo que permite iterar sobre prompts y plantillas sin GPU dedicada.
- Despliegue en entornos air-gapped: al ser MIT y distribuirse en GGUF, se puede empaquetar en una imagen interna con llama.cpp o LM Studio y operar sin conexion.
- Evaluacion de tecnicas de poda: sirve como referencia practica para comparar el impacto de REAP al 50% frente al modelo base completo en tareas de codigo y razonamiento.
- Servicio de chat en ingles con presupuesto de memoria ajustado: Q5_K_M (13,3 GB) o Q6_K (15,3 GB) ofrecen mayor calidad con un consumo de VRAM contenido para un unico usuario o pocos concurrentes.
- Re-cuantizacion y experimentacion: la fuente bf16 podada permite generar variantes propias con `convert_hf_to_gguf.py --no-mtp` para ajustar el equilibrio calidad/tamano.

## Benchmarks y rendimiento

Los datos publicados corresponden a la version NVFP4A16 antes de la cuantizacion GGUF, con decodificacion greedy unica. No se han publicado resultados especificos para los ficheros GGUF.

| Benchmark | Resultado (NVFP4A16, pre-GGUF) |
|---|---|
| HumanEval+ | 84,2% |
| MBPP+ | 89,2% |
| SWE-bench Verified | 44,0% |

El autor advierte de que son ejecuciones unicas y remite a la model card de NVFP4A16 para consultar la dispersion entre ejecuciones. No hay comparacion directa con el modelo base sin podar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M 11,4 GB; Q5_K_M 13,3 GB; Q6_K 15,3 GB; Q8_0 19,7 GB. Hay que sumar el espacio de la cache KV segun contexto.
- GPU consumer: Q4_K_M cabe en 16 GB con margen para contexto (RTX 4060 Ti 16 GB, 4070 Ti Super, 5070 Ti, 4080, 4090). Q6_K deja poco margen en 16 GB. Q8_0 requiere mas de 16 GB o descarga parcial a CPU.
- GPU profesional: A100, H100 y L40S sin problema; para maximizar throughput conviene la version NVFP4A16 en vLLM.
- CPU y Apple Silicon: viables por los ~3 B activos, con velocidad notable para el tamano total.
- Despliegue: llama.cpp (`llama-server -m <file>.gguf -ngl 99`), LM Studio, koboldcpp, Jan, text-generation-webui. Ollama queda pendiente de que su llama.cpp incluya la arquitectura `qwen35moe`.
- Requisito critico: version reciente de llama.cpp con soporte para la arquitectura hibrida `qwen35moe`; verificado con compilacion desde fuente.
- Latencia y throughput: no disponibles de forma medida en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-REAP50 (este) | ~18,5 B | ~3 B | no disponible | MIT | GGUF, NVFP4A16, bf16 | Podado REAP 50%, sin vision ni MTP |
| Ornith-1.5-35B-A3B (base) | no disponible (256 expertos) | ~3 B | no disponible | MIT | bf16 | Modelo original sin podar, con vision y MTP |
| Alternativas MoE ~20-30 B | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion |

La comparacion cuantitativa con otras familias MoE de tamano similar no esta disponible en la informacion proporcionada; el unico contraste documentado es frente al modelo base sin podar, del que no se publican benchmarks en esta ficha.

## Limitaciones y advertencias

- Solo ingles declarado; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- La poda al 50% de expertos puede degradar capacidades respecto al modelo base; no se ofrece comparacion cuantitativa con el original.
- Eliminacion de la torre de vision: no admite entrada de imagenes.
- Eliminacion de la cabeza MTP: no se puede usar decodificacion especulativa basada en MTP.
- Modo thinking activado por defecto; en produccion conviene desactivarlo para evitar respuestas menos ancladas.
- Riesgo de alucinacion inherente a los modelos generativos; los benchmarks de codigo son ejecuciones unicas y con dispersion no cuantificada.
- Requiere llama.cpp reciente; Ollama y otras herramientas con llama.cpp embebido pueden fallar hasta que actualicen.
- Licencia MIT permite uso comercial, pero conviene conservar los avisos de copyright y verificar la licencia del modelo base enlazada por el autor.
- Repositorio con pocas descargas (228) y sin likes: menor validacion comunitaria que modelos establecidos.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Atomic-Germ/Ornith-1.5-35B-A3B-REAP50-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Version NVFP4A16 para vLLM: https://huggingface.co/Ttimms/Ornith-1.5-35B-A3B-REAP-50-NVFP4A16
- Fuente bf16 podada: https://huggingface.co/Ttimms/Ornith-1.5-35B-A3B-REAP-50-bf16
- Pipeline y benchmarks: https://github.com/t-timms/ornith-nvfp4
- Implementacion de REAP: https://github.com/CerebrasResearch/reap
- llama.cpp: https://github.com/ggml-org/llama.cpp
- LM Studio: https://lmstudio.ai/
- koboldcpp: https://github.com/LostRuins/koboldcpp
- Jan: https://jan.ai/
- text-generation-webui: https://github.com/oobabooga/text-generation-webui
