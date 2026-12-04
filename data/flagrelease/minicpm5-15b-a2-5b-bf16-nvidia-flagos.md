# FlagRelease/MiniCPM5-15B-A2.5B-BF16-nvidia-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE (mixture of experts) dispersa desarrollado por ModelBest, orientado a despliegue en el borde (smartphones, PCs y dispositivos ARM). Con 15.000 millones de parametros totales y solo 2.500 millones activos por token, busca ofrecer capacidades de razonamiento y de agente local sin depender de la nube. El repositorio analizado, FlagRelease/MiniCPM5-15B-A2.5B-BF16-nvidia-FlagOS, es una adaptacion del modelo original para plataformas NVIDIA realizada por la comunidad Zhongzhi FlagOS dentro de su iniciativa de portabilidad multi-chip.

La relevancia de este artefacto concreto reside en que forma parte de una adaptacion "Day 0" a diez plataformas de hardware distintas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1), con variantes BF16 para ocho plataformas de aceleradores y W4A8 para las plataformas CPU. Este repositorio en particular se presenta como la referencia byte-identica del port del plugin FlagOS para NVIDIA.

El modelo soporta marcos de agente como Codex y Claude Code, tool calling y tareas de multiples pasos (desarrollo de codigo, analisis documental) mediante inferencia local. Segun la model card, obtuvo 11 puntos en el Artificial Analysis Intelligence Index, liderando los modelos de menos de 20.000 millones de parametros, y logro reconocimiento de medalla de oro en la final del CMO 2026 con 123/126 puntos usando test-time scaling "generate-verify-refine".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (tipo `minicpm5_moe`, codigo personalizado) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.500 millones (2.5B) por token |
| Longitud de contexto | no disponible (el ejemplo de servicio usa `--max-model-len 8192`) |
| Tipos de cuantizacion | BF16 (este repo); W4A8 disponible para plataformas CPU (Mac M5, CIX P1) |
| Idiomas soportados | chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, ~28 GiB) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos dispersa con 15.000 millones de parametros totales y 2.500 millones activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card menciona explicitamente una correccion del router en FP32 incluida en el commit validado de vLLM, lo que sugiere que el enrutamiento de expertos se computa en precision completa para estabilidad numerica. El modelo esta disenado como "base model" nativo para agentes de borde y se integra en vLLM mediante un parche Python que anade `minicpm5_moe.py` al executor y al registro de configuraciones.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card si documenta el uso de test-time scaling "generate-verify-refine" durante la evaluacion en competiciones matematicas, una tecnica de inferencia que no modifica los pesos pero si el procedimiento de generacion. La innovacion tecnica destacable del artefacto es la portabilidad: adaptacion a diez plataformas de hardware mediante la pila unificada multi-chip FlagOS, con variantes de cuantizacion especificas por plataforma.

## Capacidades

- Generacion de texto y razonamiento general, con enfasis en tareas de agente.
- Razonamiento matematico avanzado: 96,40 en Math_500 y reconocimiento de medalla de oro en CMO 2026 (123/126) con test-time scaling.
- Razonamiento cientifico: 85,35 en GPQA_Diamond en este port (86,9 en el original).
- Soporte de tool calling y function calling para integrarse en marcos de agente.
- Compatibilidad con frameworks de agente mainstream, incluidos Codex y Claude Code.
- Ejecucion de tareas de multiples pasos: desarrollo de codigo y analisis de documentos.
- Capacidades multilingues limitadas a chino e ingles.
- Despliegue local en dispositivos de borde (smartphones, PCs, plataformas ARM).
- Inferencia en servidor mediante vLLM con soporte de plantilla de chat propia.

## Casos de uso

- Agente de codigo en local: el modelo puede conectarse a Codex o Claude Code y ejecutar tareas de desarrollo de multiples pasos en la maquina del desarrollador, sin enviar codigo a la nube, gracias a sus 2.500 millones de parametros activos que reducen los requisitos de computo.
- Asistente de analisis documental en PC: con tool calling y contexto suficiente para documentos, puede leer, resumir y extraer datos de ficheros locales en flujos de varios pasos.
- Razonamiento matematico asistido: el modo de test-time scaling "generate-verify-refine" permite usarlo como verificador y refinador de soluciones en entornos educativos o de investigacion, con resultados documentados en competiciones tipo CMO/IMO.
- Despliegue en smartphones y dispositivos ARM: las variantes W4A8 para Mac M5 y CIX P1 y las BF16 para plataformas de aceleradores permiten ejecutar el modelo en hardware de borde con la misma base de pesos.
- Servicio de inferencia en centro de datos: con vLLM 0.32.0 y una sola GPU H20 de 143 GB se puede servir el modelo en BF16 con `--tensor-parallel-size 1`, util para prototipos y entornos de evaluacion.
- Evaluacion de portabilidad multi-chip: el repo sirve como referencia byte-identica para validar ports de FlagOS en otras plataformas, util para equipos que necesitan verificar la fidelidad numerica de sus adaptaciones.
- Backend de agentes para automatizacion de oficina: combinando tool calling con contexto multi-turno, puede encadenar busquedas, edicion de documentos y generacion de informes en local.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-Nvidia-FlagOS (este repo) |
|---|---|---|
| Math_500 | 96,40 | 96,40 |
| GPQA_Diamond | 86,9 | 85,35 |

Datos adicionales de la model card (sin tabla comparativa): Artificial Analysis Intelligence Index de 11 puntos, primer puesto entre modelos de menos de 20B; CMO 2026 final 123/126 con reconocimiento de medalla de oro; auto-evaluacion IMO 2026 de 32 puntos frente a un corte de oro de 29. No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 30 GB de pesos (28 GiB en disco), mas overhead de KV cache y activaciones; el ejemplo de la model card usa `--gpu-memory-utilization 0.80`.
- GPU de referencia documentada: NVIDIA H20-3e de 143 GB (una sola GPU, tensor-parallel 1).
- GPU recomendadas: H20, H100, A100 80 GB para BF16; en consumer GPU no cabe en BF16 con comodidad, y no se documentan variantes GGUF ni cuantizaciones de menor precision para GPU en este repo.
- Opciones de despliegue: vLLM 0.32.0 con parche Python (PR #68748), transformers 5.19.0; imagen Docker oficial de FlagRelease. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: al menos 100 GB de disco recomendados segun la model card (pesos de 28 GiB).

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (este) | 15B / 2,5B | no disponible | Apache 2.0 | Hugging Face, ModelScope, 10 plataformas |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos verificables de modelos comparables en la informacion proporcionada; la model card solo afirma el primer puesto en AA-Index entre modelos de menos de 20B, sin listar los rivales.

## Limitaciones y advertencias

- Solo soporta chino e ingles; no hay evidencia de capacidades en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan mitigaciones especificas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye con `custom_code` y requiere `--trust-remote-code`, lo que implica ejecutar codigo del autor.
- El despliegue en vLLM depende de un parche Python sobre una version concreta (0.32.0) de un PR cerrado; actualizaciones de vLLM pueden romper la integracion.
- El contexto maximo real no esta documentado; el ejemplo de servicio limita a 8192 tokens, lo que puede ser insuficiente para tareas de agente con documentos largos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se indica pipeline; es un artefacto de port comunitario, no la publicacion principal del modelo.
- Los benchmarks de CMO e IMO se obtuvieron con test-time scaling y auto-evaluacion, no en condiciones de generacion directa; no son directamente comparables con resultados de un solo paso.
- La fecha de creacion (2026-11-30) y las referencias a CMO 2026 e IMO 2026 indican que los datos proceden del autor y no han sido verificados de forma independiente en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-nvidia-FlagOS
- PR de vLLM #68748: https://github.com/vllm-project/vllm/pull/68748
- ModelScope (portal FlagRelease, mencionado en la model card): no disponible URL directa
- Repositorio FlagOS: no disponible en la informacion proporcionada
- Blog o paper de ModelBest sobre MiniCPM5: no disponible en la informacion proporcionada
