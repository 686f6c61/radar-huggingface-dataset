# FlagRelease/Qwen4-35B-A3B-W8A8-amd-FlagOS

## Resumen

Qwen4-35B-A3B-W8A8-amd-FlagOS es una distribucion del modelo Qwen4-35B-A3B (arquitectura Mixture of Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la nomenclatura A3B) cuantizado a W8A8 (pesos y activaciones en 8 bits) y empaquetado por FlagRelease para su despliegue sobre aceleradores AMD mediante la pila de software FlagOS. El repositorio no contiene un modelo entrenado desde cero, sino un artefacto de ingenieria: pesos cuantizados y un entorno de ejecucion preconfigurado que permite lanzar inferencia en hardware AMD en cuestion de minutos.

FlagRelease es la plataforma de publicacion automatizada del ecosistema FlagOS, un stack de codigo abierto disenado para unificar las capas de modelo, sistema y chip. Su propuesta es "desarrollar una vez, ejecutar en cualquier acelerador": traduce modelos de pesos abiertos a combinaciones <chip + modelo> validadas, apoyandose en FlagScale (orquestacion de entrenamiento e inferencia), FlagGems (biblioteca de operadores en Triton), FlagTree (compilador unificado) y FlagCX (comunicacion entre chips). Este checkpoint concreto es relevante porque demuestra la viabilidad de ejecutar un MoE multimodal de 35B en silicio AMD sin reescribir el stack de inferencia.

La model card reporta evaluaciones comparativas frente a la version nativa en NVIDIA, con resultados cercanos (Math_500 95 frente a 90,98; GPQA_Diamond 81,31 frente a 82,65; Mmbench_en 92,3 frente a 91,8; MmStar 75,05 frente a 78,53), lo que sugiere que la migracion a AMD preserva buena parte del rendimiento del modelo original. La licencia es Apache 2.0 y los idiomas declarados son chino e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) tipo transformer, segun la nomenclatura A3B del nombre; detalles de capas no disponibles |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A8 (pesos y activaciones en 8 bits); no se detallan esquemas adicionales |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se descarga via ModelScope; no se especifica safetensors, GGUF ni otro contenedor) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts: de los 35.000 millones de parametros totales solo se activan aproximadamente 3.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo mucho mayor. La model card no detalla el numero de expertos, la estrategia de enrutamiento, el numero de capas ni la dimension oculta. Tampoco se documentan el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica de este artefacto no esta en el entrenamiento sino en la capa de despliegue. La cuantizacion W8A8 reduce el footprint de memoria y acelera las operaciones matriciales en aceleradores AMD, mientras que FlagOS aporta un backend multi-chip sobre vLLM (vllm-plugin-fl), operadores portables en Triton (FlagGems), un compilador unificado (FlagTree) y una biblioteca de comunicacion colectiva (FlagCX). El resultado es un contenedor FlagOS-AMD con scripts de inferencia preconfigurados y una API compatible con el endpoint `/v1/chat/completions` de OpenAI. La validacion de consistencia se realizo comparando el stack FlagOS frente al stack nativo en benchmarks publicos.

## Capacidades

- Generacion de texto y razonamiento en chino e ingles.
- Razonamiento matematico: la evaluacion Math_500 (95 en la version AMD) indica competencia solida en problemas aritmeticos y algebraicos de varios pasos.
- Razonamiento cientifico de nivel experto: GPQA_Diamond con 81,31 sugiere capacidad para preguntas de posgrado en fisica, quimica y biologia.
- Capacidades multimodales: la presencia de Mmbench_en y MmStar en la evaluacion implica entrada de imagen, aunque la model card no detalla la arquitectura del encoder visual.
- Servicio mediante API compatible con OpenAI (`/v1/chat/completions`), lo que facilita la integracion con clientes existentes.
- Integracion documentada con AnythingLLM para interfaces de chat y RAG.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de Math_500 con una tasa de acierto del 95 % en la variante AMD, lo que lo hace util para tutoria automatica, verificacion de calculos en hojas de calculo o generacion de problemas con solucion.
- Analisis de documentacion cientifica: con GPQA_Diamond por encima del 81 %, es adecuado para responder preguntas tecnicas de nivel posgrado, resumir articulos y extraer conclusiones de literatura especializada.
- Procesamiento de documentos con imagenes: las puntuaciones en Mmbench_en (92,3) y MmStar (75,05) indican capacidad para interpretar graficos, tablas e ilustraciones, util en digitalizacion de informes, inspeccion de facturas o extraccion de datos de capturas.
- Despliegue soberano en hardware AMD: organizaciones con clusters AMD (por ejemplo, Instinct MI300X) pueden servir el modelo sin depender de CUDA, usando el contenedor FlagOS-AMD y la API compatible con OpenAI para migrar aplicaciones existentes.
- Chatbot interno multilingue chino-ingles: el modelo cubre ambos idiomas de forma nativa, apropiado para empresas con operaciones en China y mercados angloparlantes que necesiten atencion interna o busqueda sobre documentacion corporativa.
- Integracion en AnythingLLM para RAG: la guia de la model card describe el flujo completo (descarga, configuracion del endpoint, nueva conversacion), lo que permite montar un asistente sobre una base documental propia en pocas horas.
- Evaluacion comparativa de stacks: investigadores que midan el impacto de la migracion de NVIDIA a AMD pueden usar este checkpoint como referencia, ya que la propia model card publica la comparacion de metricas entre ambos entornos.

## Benchmarks y rendimiento

| Benchmark | Qwen4-35B-A3B-Nvidia-Origin | Qwen4-35B-A3B-AMD-FlagOS |
|---|---|---|
| Math_500 | 90,98 | 95,00 |
| GPQA_Diamond | 82,65 | 81,31 |
| Mmbench_en | 91,80 | 92,30 |
| MmStar | 78,53 | 75,05 |

Los datos provienen de la model card del autor. No se especifican las condiciones exactas de evaluacion (temperatura, numero de muestras, version del harness) ni se aportan resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: con cuantizacion W8A8, los pesos ocupan aproximadamente 35 GB (35.000 millones de parametros a 1 byte por parametro), mas overhead de activaciones, cache KV y buffers del runtime. Un presupuesto realista de memoria se situa entre 40 y 50 GB para contexto moderado, aunque la model card no publica cifras exactas.
- GPU recomendadas: aceleradores AMD con al menos 48-64 GB de memoria, como Instinct MI300X o MI250; el artefacto esta empaquetado especificamente para el stack FlagOS-AMD.
- GPU de consumo: no cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, RX 7900 XTX con 24 GB) sin cuantizaciones mas agresivas no incluidas en este repositorio.
- Opciones de despliegue: contenedor FlagOS-AMD con servidor compatible con la API de OpenAI en el puerto 8000; internamente emplea vLLM mediante vllm-plugin-fl. La descarga de pesos se realiza con `modelscope download`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Requisitos de entorno documentados: Docker 20.10.12 y sistema operativo Ubuntu 22.04 LTS.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W8A8-amd-FlagOS | 35B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (FlagRelease) | Cuantizado W8A8, optimizado para AMD via FlagOS |
| Qwen4-35B-A3B-Nvidia-Origin | 35B totales / ~3B activos | no disponible | Apache 2.0 | Referenciado en la model card | Version nativa para NVIDIA; sirve de baseline en los benchmarks |
| Otros MoE de escala similar (por ejemplo, Mixtral 8x7B o Qwen MoE previos) | 40-50B totales / 12-13B activos | 32K-128K en generaciones previas | Apache 2.0 en la mayoria | Hugging Face | No se dispone de comparacion directa de rendimiento con este checkpoint en la informacion proporcionada |

La comparacion cuantitativa solo es posible frente al baseline NVIDIA incluido en la propia model card; no se han publicado tablas cruzadas con otras familias de modelos en la informacion disponible.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, datos de entrenamiento ni procesos de alineacion; no es posible evaluar riesgos de sesgo de forma informada.
- Riesgo de alucinacion inherente a los modelos generativos; en dominios cientificos o legales se recomienda verificacion humana.
- Idiomas limitados a chino e ingles; el rendimiento en castellano no esta validado y probablemente sea inferior.
- Longitud de contexto no declarada, lo que impide planificar cargas con documentos largos sin pruebas previas.
- El artefacto esta atado al stack FlagOS-AMD; no es portable directamente a CUDA sin recurrir al checkpoint original.
- La cuantizacion W8A8 puede degradar ligeramente tareas sensibles a la precision numerica; los benchmarks muestran caidas en MmStar (75,05 frente a 78,53) y GPQA_Diamond (81,31 frente a 82,65).
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen4-35B-A3B por si existieran terminos adicionales de uso aceptable.
- La documentacion de despliegue contiene bloques de comandos vacios (descarga de imagen, arranque de contenedor y servidor), lo que exige consultar la documentacion de FlagOS para completar la puesta en marcha.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FlagRelease/Qwen4-35B-A3B-W8A8-amd-FlagOS
- AnythingLLM (cliente de chat y RAG): https://anythingllm.com/
- Triton (base de FlagGems): https://github.com/openai/triton
- Megatron-LM (base de FlagScale): https://github.com/NVIDIA/Megatron-LM
- vLLM (motor de inferencia subyacente): https://github.com/vllm-project/vllm
