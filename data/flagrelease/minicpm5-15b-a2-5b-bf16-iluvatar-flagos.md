# FlagRelease/MiniCPM5-15B-A2.5B-BF16-iluvatar-FlagOS

## Resumen

MiniCPM5-15B-A2.5B es un modelo de lenguaje de arquitectura MoE dispersa desarrollado por ModelBest, disenado como modelo base para agentes nativos en dispositivos de borde (smartphones, PCs y hardware ARM). Cuenta con 15.000 millones de parametros totales y 2.500 millones de parametros activos por token, lo que permite un equilibrio entre capacidad de razonamiento y eficiencia computacional en inferencia local.

La variante aqui documentada, publicada por la comunidad FlagRelease bajo el paraguas de Zhongzhi FlagOS, es una adaptacion cross-chip para la plataforma Iluvatar (aceleradores BIV150). Forma parte de un esfuerzo de adaptacion "Day 0" que cubre diez plataformas de hardware distintas (T-Head, NVIDIA, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Iluvatar, Mac M5 y CIX P1), con variantes BF16 para ocho plataformas de aceleradores y W4A8 para las plataformas CPU.

El modelo es relevante porque combina un indice de inteligencia competitivo (11 en el AA-Index, primer puesto entre modelos de menos de 20B parametros segun ModelBest) con capacidades de agente multi-paso, tool calling e integracion con frameworks como Codex y Claude Code, todo ello bajo licencia Apache 2.0 y con soporte de despliegue en entornos de centro de datos y de borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE dispersa (minicpm5_moe, custom_code) |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2.5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (variante documentada); W4A8 disponible para plataformas CPU (Mac M5, CIX P1) |
| Idiomas soportados | chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (6 shards, BF16) |

## Arquitectura y entrenamiento

MiniCPM5-15B-A2.5B emplea una arquitectura de mezcla de expertos (MoE) dispersa con 15B parametros totales y 2.5B activos por token. El identificador de arquitectura en el repositorio es `minicpm5_moe` y requiere `custom_code` para su carga, lo que implica que no es compatible directamente con implementaciones estandar de transformers sin el codigo especifico del modelo. Los pesos se distribuyen en seis shards safetensors en precision BF16, con un tamano total de repositorio de 30 GB.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona el uso de un enfoque de test-time scaling denominado "generate-verify-refine" (generar-verificar-refinar), que el modelo aprovecha para tareas de razonamiento matematico complejo. Esta variante concreta ha sido adaptada por FlagRelease para el stack de software multi-chip FlagOS, con soporte de vLLM 0.32.0 y un plugin especifico (`vllm-plugin-FL`) para la plataforma Iluvatar.

## Capacidades

- Generacion de texto y razonamiento general en chino e ingles.
- Razonamiento matematico avanzado: obtuvo 123/126 puntos en la final del Campeonato Chino de Matematicas (CMO 2026) con reconocimiento de medalla de oro, y 32 puntos en autoevaluacion de IMO 2026 (por encima del corte de oro de 29).
- Capacidades de agente multi-paso: puede ejecutar tareas como desarrollo de codigo y analisis de documentos mediante inferencia local y tool calling.
- Integracion con frameworks de agentes: compatible con Codex y Claude Code.
- Soporte de tool calling / function calling para orquestacion de herramientas externas.
- Capacidades multilingues limitadas a chino e ingles.
- Modo de razonamiento con test-time scaling mediante el ciclo generate-verify-refine.

## Casos de uso

- Agente de codigo en local: el modelo puede integrarse con frameworks como Codex o Claude Code para tareas de desarrollo multi-paso (generacion, revision y refactorizacion de codigo) ejecutandose en hardware de borde o en un nodo Iluvatar, sin depender de APIs externas.
- Asistente de analisis de documentos en PC: con 2.5B parametros activos, es viable ejecutarlo en un PC equipado con acelerador Iluvatar para resumir, extraer y razonar sobre documentos largos de forma local, manteniendo la confidencialidad de los datos.
- Razonamiento matematico asistido: su rendimiento en competiciones (CMO 2026, IMO 2026) lo hace adecuado para herramientas educativas de resolucion de problemas matematicos con verificacion paso a paso mediante el ciclo generate-verify-refine.
- Despliegue en centro de datos con paralelismo tensorial: la guia de la model card describe un despliegue con tensor parallel size 2 sobre dos aceleradores BIV150, adecuado para servir el modelo a multiples usuarios con vLLM 0.32.0.
- Agente de automatizacion de flujos de trabajo: mediante tool calling, puede orquestar llamadas a APIs, consultas a bases de datos y ejecucion de scripts en pipelines de automatizacion locales.
- Evaluacion y prototipado en hardware no-NVIDIA: gracias a la adaptacion FlagOS, permite a equipos con aceleradores Iluvatar, Ascend, Hygon, Kunlun, Metax o Moore Threads validar cargas de trabajo de agentes sin migrar a GPU NVIDIA.
- Despliegue en dispositivos ARM de borde: la variante W4A8 para plataformas CPU (Mac M5, CIX P1) habilita casos de uso en portatiles y dispositivos ARM con requisitos de memoria reducidos.

## Benchmarks y rendimiento

| Metrica | MiniCPM5-15B-A2.5B-Nvidia-Origin | MiniCPM5-15B-A2.5B-BF16-iluvatar-FlagOS |
|---|---:|---:|
| Math_500 | 96,40 | 93,20 |
| GPQA_Diamond | 86,9 | 84,85 |

La referencia NVIDIA corresponde a vLLM 0.32.0 nativo sobre H100. La variante Iluvatar muestra una degradacion de aproximadamente 3,2 puntos en Math_500 y 2,05 puntos en GPQA_Diamond respecto a la referencia. Segun ModelBest, el modelo obtiene 11 puntos en el Artificial Analysis Intelligence Index (AA-Index), primer puesto entre modelos de menos de 20B parametros. No se han publicado en la informacion disponible resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 30 GB solo para pesos, mas overhead de KV cache y activaciones; con tensor parallel size 2 sobre dos aceleradores BIV150 el modelo se reparte entre ambos.
- La guia oficial emplea dos aceleradores Iluvatar BIV150 con 32 GiB de memoria compartida (`--shm-size 32g`) y vLLM 0.32.0.
- GPU recomendadas: aceleradores Iluvatar BIV150 (plataforma documentada); la referencia de rendimiento usa NVIDIA H100. El ecosistema FlagOS cubre tambien T-Head, Huawei Ascend, Hygon, Kunlun, Metax, Moore Threads, Mac M5 y CIX P1.
- Viabilidad en GPU de consumo: no confirmada en la informacion disponible; los 30 GB en BF16 exceden la VRAM de una RTX 4090 (24 GB), por lo que requeriria cuantizacion o reparto entre varias GPU.
- Opciones de despliegue: vLLM 0.32.0 con el plugin `vllm-plugin-FL`; la imagen Docker oficial esta publicada en `harbor.baai.ac.cn/flagrelease-public/`. No se mencionan llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (Iluvatar FlagOS) | 15B / 2,5B | no disponible | Apache 2.0 | Hugging Face, ModelScope, imagen Docker FlagOS |
| MiniCPM5-15B-A2.5B (NVIDIA Origin) | 15B / 2,5B | no disponible | Apache 2.0 | Referencia de rendimiento en H100 |
| Alternativas de menos de 20B | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (tamano o tarea) para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; los resultados en matematicas se obtuvieron con test-time scaling (generate-verify-refine), por lo que el rendimiento en una sola pasada puede ser inferior.
- La variante Iluvatar presenta una degradacion medible frente a la referencia NVIDIA (hasta 3,2 puntos en Math_500), por lo que conviene validar el rendimiento en el hardware objetivo antes de produccion.
- Requiere `custom_code` y un plugin especifico de vLLM; no es un modelo plug-and-play con transformers estandar.
- Los 30 GB de pesos en BF16 implican requisitos de memoria considerables; el despliegue en hardware de consumo requiere cuantizacion no documentada para esta variante.
- La model card esta truncada en la informacion disponible; no se detallan sesgos conocidos, limitaciones de contexto ni terminos adicionales de uso comercial mas alla de la licencia Apache 2.0.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una validacion comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/FlagRelease/MiniCPM5-15B-A2.5B-BF16-iluvatar-FlagOS
- ModelScope (portal FlagRelease): mencionado en la model card, URL no especificada
- Imagen Docker FlagOS: `harbor.baai.ac.cn/flagrelease-public/minicpm5-15b-a2.5b-iluvatar001-gems5.5.0-tree0.7.0-cxnone-plugin0.5.0-vllm0.32.0-sglangnone-sglangflnone-cp312-pt210-ixml44-x64-4.5.0:202611271712`
- Repositorio de ModelBest (MiniCPM5): no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
