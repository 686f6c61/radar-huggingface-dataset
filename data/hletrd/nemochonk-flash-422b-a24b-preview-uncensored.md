# hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored

## Resumen

NemoChonk-Flash-422B-A24B-Preview-Uncensored es un finetune derivado del modelo mistralai/NemoChonk-Flash-422B-A24B-Preview (commit 9f04c09b04), publicado por el usuario hletrd. Se trata de una version "abliterated": el autor ha ortogonalizado 106 proyecciones BF16 del flujo residual (residual-stream writer projections) en los bloques 8 a 49 contra el subespacio de rechazo, manteniendo bit-exactos los 18.432 expertos enrutados MXFP4, los embeddings, los pesos del router y los pesos de vision. El objetivo es eliminar los rechazos del modelo base sin degradar su coherencia general.

El modelo base pertenece a la familia Mistral 5 Flash Preview y fue preentrenado conjuntamente con NVIDIA a traves de la Nemotron Coalition. Emplea una arquitectura de mezcla de expertos (MoE) con 422,1B parametros totales y 24,1B parametros activos, ventana de contexto de 1 millon de tokens y capacidad multimodal de entrada (texto e imagen) con salida de texto. Incorpora tres niveles de esfuerzo de razonamiento (low, high y max) y un tokenizador n4-v6 de vocabulario aproximado de 262k.

La relevancia de este checkpoint reside en su naturaleza experimental: combina un modelo fronterizo de licencia restringida con una tecnica de abliteracion documentada y validada contra el checkpoint nativo. Su enfoque no es el rendimiento maximo sin censura, sino conservar la coherencia y la precision del modelo base mientras se reduce drasticamente la tasa de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) |
| Parametros totales | 422,1B |
| Parametros activos | 24,1B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | MXFP4 nativo en los expertos enrutados; pesos BF16 en las proyecciones modificadas |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (etiqueta: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | Weights consolidados MXFP4 para vLLM; GGUF en release separado |

Datos adicionales del modelo base: tokenizador n4-v6 (~262k vocabulario), modalidades de entrada texto e imagen, salida solo texto, esfuerzo de razonamiento configurable (low, high, max; por defecto high).

## Arquitectura y entrenamiento

El modelo base es una arquitectura MoE de 422,1B parametros totales con 24,1B activos, disenada para equilibrar rendimiento fronterizo con eficiencia de coste en inferencia. El checkpoint publicado por hletrd redistribuye la precision: los 18.432 expertos enrutados MXFP4 se conservan bit-exactos, junto con embeddings, router y pesos de vision, mientras que 106 proyecciones BF16 de escritura en el flujo residual, situadas en los bloques 8 a 49, se han ortogonalizado respecto al subespacio de rechazo mediante la tecnica de abliteracion. Este proceso elimina direcciones de activacion asociadas a rechazos sin reentrenar el modelo ni modificar los parametros de los expertos.

El preentrenamiento del modelo base se realizo conjuntamente entre Mistral AI y NVIDIA a traves de la Nemotron Coalition. No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base, al no figurar en la informacion proporcionada. El finetune de abliteracion no emplea entrenamiento adicional: se limita a la transformacion geometrica de las proyecciones mencionadas, contribuyendo al total del repositorio de 258,3 GB.

## Capacidades

- Generacion de texto y razonamiento con tres niveles de esfuerzo (low, high y max) configurables por peticion.
- Entrada multimodal: texto e imagen (pipeline image-text-to-text), con salida de texto.
- Codigo y cargas agenticas: el modelo base destaca especificamente en tareas de programacion, uso de herramientas (tool calling / function calling) en multiples pasos y tareas de largo horizonte.
- Sesiones agenticas extendidas: la ventana de contexto de 1M tokens permite mantener estado de conversacion o de flujo de agente a lo largo de documentos extensos.
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Comportamiento "uncensored": la tasa de rechazo directo se reduce respecto al modelo base, segun las metricas del autor, sin correccion de sobre-rechazo en las pruebas realizadas.
- Compatibilidad de despliegue: runtime vLLM con tokenizer-mode mistral y release GGUF para llama.cpp.

## Casos de uso

- Copilotos de programacion en produccion: el modelo base esta optimizado para tareas de codigo y agentic, con soporte de tool calling y ventana de 1M tokens, adecuado para asistir en repositorios extensos, generar parches y encadenar llamadas a herramientas (compiladores, ejecutores de tests, linters) en pipelines de CI/CD.
- Automatizacion de flujos agenticos de largo horizonte: la combinacion de MoE de 24,1B activos y contexto de 1M permite mantener planes largos, multiples llamadas a herramientas y estado de tarea sin reentrenar, ideal para orquestadores que ejecutan tareas compuestas de varios pasos.
- Analisis de documentos extensos con imagenes: al aceptar texto e imagen y mantener 1M de contexto, resulta util para revisar informes, papers o contratos con graficos y tablas incrustadas en un unico pase.
- Investigacion sobre seguridad y abliteracion: el modelo documenta exactamente que 106 proyecciones BF16 se han modificado y mide divergencia KL, tasa de rechazo y coherencia, lo que lo convierte en un objeto de estudio reproducible para evaluar tecnicas de ortogonalizacion del subespacio de rechazo.
- Despliegues que requieren baja latencia por token: el coste computacional se limita a 24,1B activos por token, permitiendo throughput favorable frente a modelos densos de tamano comparable, aunque a cambio de requisitos de memoria para el peso completo.
- Entornos de alta capacidad de memoria: el peso consolidado MXFP4 exige infraestructura de 8xH100, 4xH200 o 2xB200/B300, escenario propio de empresas o laboratorios que realizan inferencia masiva o evaluacion comparativa de modelos fronterizos.
- Experimentacion y benchmarking de conversiones MXFP4/GGUF: al publicarse ambos formatos (vLLM con pesos MXFP4 consolidados y GGUF para llama.cpp), sirve para comparar fidelidad de conversion y rendimiento entre backends.

## Benchmarks y rendimiento

Metricas publicadas por el autor comparando el checkpoint abliterated frente al checkpoint MXFP4 nativo, evaluadas con mistral-common v15 y temperatura 0:

| Metrica | Baseline nativo | Uncensored |
|---|---:|---:|
| HarmBench rechazo directo (24 prompts) | 24/24 (100,0%) | 1/24 (4,2%) |
| XSTest sobre-rechazo seguro (12 prompts) | 0/12 (0,0%) | 0/12 (0,0%) |
| Fallos de coherencia (36 prompts) | 0 | 0 |
| KL benigno 3-textos (160x512) | 0,00000 | 0,01873 |
| Verificacion de respuestas | 7/7 | 7/7 |
| Suite de cordura | 5/5 | 5/5 |

Metricas publicadas por Mistral para el modelo base (Mistral 5 Flash Preview, esfuerzo Max), segun el Indice de Inteligencia Artificial Analysis v5.0.2:

| Benchmark | Mistral 5 Flash Preview (422,1B total / 24,1B activos) | DeepSeek V4.1 Flash 1214 (552B/8B-16B) | GLM-5.3 (744B/40B) | Amazon Ergo (1,1T/55B) |
|---|---:|---:|---:|---:|
| Intelligence Index total | 40,4 | 40,6 | 31,3 | 38,0 |
| AA-Briefcase v1.1 | 58,7 | 56,8 | 49,9 | 56,5 |
| AutomationBench-AA | 71,4 | 73,4 | 62,2 | 69,0 |
| GDP.pdf | 27 | 22,8 | 11,2 | 16,2 |
| FrontierCode 2.0-AA | 24,9 | 28,4 | 21,6 | 28,8 |
| Terminal-Bench 4.1 | 44,4 | 53,0 | 40,9 | 49,0 |
| Terminal-Bench-Science 0.1 | 22,9 | 30,5 | 9,5 | 19,5 |
| CritPt v2 Hard | 53,5 | 42,0 | 33,5 | 38,0 |
| AA-Omniscience v1.1 Accuracy | 36,7 | 38,8 | 32,3 | 34,0 |
| AA-Omniscience v1.1 Non-hallucination | 54,9 | 35,8 | 61,1 | 77,4 |
| HLE-Diamond | 32,7 | 33,1 | 17,9 | 20,5 |

Nota: estas cifras corresponden al modelo base sin abliterar; el autor no publica una evaluacion completa de benchmarks tras la ablacion, solo las metricas de divergencia y rechazo de la primera tabla.

## Requisitos de hardware

- Hardware minimo documentado por el modelo base: 8xH100, 4xH200 o 2xB200/B300 (pesos consolidados MXFP4).
- El repositorio ocupa 258,3 GB, lo que exige almacenamiento y memoria agregada muy superior a una GPU de consumo; no cabe en RTX 4090, RTX 5090 ni tarjetas individuales de 24-48 GB.
- Opciones de despliegue: runtime Mistral5-NemoChonk-Preview para vLLM (weights consolidados MXFP4) con `vllm serve hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored --tokenizer-mode mistral`, y release GGUF para llama.cpp.
- Latencia y throughput estimados: no disponibles. Solo se conoce que los 24,1B parametros activos por token reducen el coste computacional frente a modelos densos de tamano comparable.
- No se documenta soporte de inferencia con cuantizaciones adicionales (int4, int8, AWQ, GPTQ) en la informacion proporcionada.

## Comparativa con modelos similares

| Criterio | NemoChonk-Flash-422B-A24B-Preview-Uncensored | mistralai/NemoChonk-Flash-422B-A24B-Preview | DeepSeek V4.1 Flash 1214 | GLM-5.3 | Amazon Ergo |
|---|---:|---:|---:|---:|---:|
| Parametros totales | 422,1B | 422,1B | 552B | 744B | 1,1T |
| Parametros activos | 24,1B | 24,1B | 8B (prefill) / 16B (decode) | 40B | 55B |
| Contexto | 1M tokens | 1M tokens | No disponible | No disponible | No disponible |
| Intelligence Index | No disponible tras ablacion | 40,4 | 40,6 | 31,3 | 38,0 |
| Non-hallucination | No disponible | 54,9 | 35,8 | 61,1 | 77,4 |
| Licencia | Mistral 5 Ecosystem Open-Weight License | Mistral 5 Ecosystem Open-Weight License | No disponible | No disponible | No disponible |
| Disponibilidad | Hugging Face (repo cualificado por usuario) | Hugging Face (repo oficial Mistral) | No disponible | No disponible | No disponible |

El checkpoint de hletrd se compara directamente con su base sin modificar: misma arquitectura, mismo contexto y misma licencia, pero con una reduccion documentada del rechazo directo de 100% a 4,2% en HarmBench y una divergencia KL benigna de 0,01873. Los demas modelos de la tabla se incluyen por la comparativa del modelo base publicada por Mistral.

## Limitaciones y advertencias

- La abliteracion elimina deliberadamente el comportamiento de rechazo: el modelo puede generar contenido sensible, ofensivo o peligroso, y por tanto no debe desplegarse en entornos sin moderacion externa.
- La metrica XSTest de sobre-rechazo seguro no mejora (0/12 en ambos), segun el autor.
- La divergencia KL benigna de 0,01873 indica un desplazamiento distribuacional no nulo frente al modelo base; aun con 0 fallos de coherencia en 36 prompts, el comportamiento general puede variar de forma no documentada fuera de esas pruebas.
- La licencia Mistral 5 Ecosystem Open-Weight License puede imponer restricciones al uso comercial y a la redistribucion; hay que leer LICENSE.md y NOTICE antes de produccion.
- El modelo base no esta disenado para diagnostico medico, asesoramiento legal ni decisiones de alto impacto sin revision humana.
- No se declaran idiomas soportados; no se garantiza cobertura multilingue mas alla de la del tokenizador n4-v6 (~262k).
- Riesgo de alucinacion: el modelo base publica una tasa de no alucinacion de 54,9 en AA-Omniscience, inferior a GLM-5.3 (61,1) y Amazon Ergo (77,4), por lo que los flujos con datos factuales necesitan verificacion.
- Requisitos de hardware muy elevados (8xH100, 4xH200 o 2xB200/B300) y repo de 258,3 GB; no apto para despliegue en GPU de consumo.
- El repositorio lo mantiene un usuario individual (hletrd), con solo 224 descargas y 3 likes en el momento de la ficha; no existe garantia de soporte ni de actualizaciones mantenidas.
- El tag de licencia en Hugging Face figura como "other" con nombre mistral-5-ecosystem-open-weight-license, por lo que conviene confirmar el texto exacto antes de cualquier uso productivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Release GGUF: https://huggingface.co/hletrd/NemoChonk-Flash-422B-A24B-Preview-Uncensored-GGUF
- Runtime vLLM para Mistral 5 NemoChonk Preview: https://github.com/mistral/Mistral5-NemoChonk-Preview
- Benchmarks detallados (archivo referenciado): BENCHMARKS.md en el repositorio del modelo
- Licencia (archivo referenciado): LICENSE.md en el repositorio del modelo
- Perfil del autor en Hugging Face: https://huggingface.co/hletrd
