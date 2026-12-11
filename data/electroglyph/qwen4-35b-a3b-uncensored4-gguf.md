# electroglyph/Qwen4-35B-A3B-uncensored4-GGUF

## Resumen

Qwen4-35B-A3B-uncensored4-GGUF es una coleccion de cuantizaciones GGUF del modelo electroglyph/Qwen4-35B-A3B-uncensored4, un derivado afinado del modelo base Qwen4-35B-A3B en su variante MoE (Mixture of Experts) de 35.037.607.040 parametros totales, de los cuales aproximadamente 3.000 millones estarian activos por token segun la nomenclatura A3B. El autor, electroglyph, publica aqui los pesos cuantizados en formato llama.cpp empleando las recetas de cuantizacion por tensor e importance matrix de Unsloth, con el objetivo de permitir la inferencia local en hardware de consumo.

La particularidad tecnica mas relevante de esta publicacion es que los ficheros GGUF contienen unicamente el backbone linguistico: la inferencia requiere descargar por separado una tabla de engramas (engram table) del directorio oficial de Unsloth y ejecutar llama.cpp con soporte para Qwen4 y la bandera `--ple`. Se ofrecen cuatro variantes de cuantizacion (UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL y UD-Q4_K_XL), todas bajo licencia Apache 2.0 y con 3.617 descargas en el momento de la consulta.

El modelo resulta relevante para desarrolladores que quieran desplegar un MoE de 35B en local sin depender de infraestructura cloud, si bien la necesidad de emparejar backbone y tabla de engramas anade un paso operativo que conviene planificar. No se dispone de informacion sobre composicion del dataset de entrenamiento, idiomas soportados ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE tipo qwen4_moe (transformer con mezcla de expertos) |
| Parametros totales | 35.037.607.040 |
| Parametros activos | ~3B (según nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-IQ4_NL, UD-IQ4_XS, UD-Q3_K_XL, UD-Q4_K_XL |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repositorio | 84,3 GB |
| Requiere tabla de engramas | Si (descarga separada) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura de mezcla de expertos (MoE) identificada en los tags como `qwen4_moe`, con 35.037.607.040 parametros totales y una designacion A3B que sugiere aproximadamente 3.000 millones de parametros activos por token. La model card no detalla el numero de expertos, la estrategia de enrutamiento ni la longitud de contexto nativa.

El proceso de publicacion de esta ficha GGUF aplica las recetas de cuantizacion por tensor (per-tensor) e importance matrix de Unsloth, que permiten preservar mejor la calidad en bits bajos asignando precision de forma no uniforme segun la importancia de cada tensor. Un aspecto estructural distintivo es la separacion entre el backbone linguistico (incluido en estos GGUF) y una tabla de engramas externa, lo que implica que el modelo no es autocontenido: el binario de llama.cpp debe compilarse con soporte Qwen4 y `--ple` para cargar ambos artefactos. No se dispone de informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el afinado `uncensored4`.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational`.
- Razonamiento multi-paso y respuesta a instrucciones, heredado del modelo base Qwen4.
- Capacidad de mezcla de expertos con activacion dispersa (~3B activos), orientada a eficiencia en inferencia.
- Ejecucion local mediante llama.cpp con soporte de GPU offload (`-ngl`).
- Compatibilidad declarada con endpoints (`endpoints_compatible`), lo que facilita su exposicion como API compatible con OpenAI.
- Afinado orientado a reducir restricciones de rechazo (variante `uncensored`), sin detalle publico del metodo.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local de un asistente conversacional: gracias a su naturaleza MoE con ~3B parametros activos, el modelo puede servir conversaciones multi-turno en una estacion de trabajo con GPU de consumo, reduciendo costes frente a APIs cloud.
- Prototipado de agentes y pipelines: la compatibilidad con endpoints permite integrarlo en frameworks tipo LangChain o LlamaIndex como backend local compatible con la API de OpenAI.
- Investigacion sobre alineacion y censura: la variante `uncensored` resulta util para estudiar el comportamiento del modelo ante prompts sensibles y comparar con el modelo base sin afinado.
- Generacion de texto creativo y role-play: el caracter conversacional y el afinado sin restricciones lo hacen adecuado para narrativa y personajes, siempre con las advertencias de contenido.
- Evaluacion comparativa de cuantizaciones: al ofrecer cuatro variantes (IQ4_NL, IQ4_XS, Q3_K_XL, Q4_K_XL), permite medir la degradacion de calidad frente a tamano en un mismo hardware.
- Experimentacion academica con arquitecturas MoE: util para estudiar el comportamiento de un modelo de 35B con activacion dispersa en entornos con VRAM limitada.
- Despliegue en entornos air-gapped: al ejecutarse integramente en local con llama.cpp, encaja en escenarios sin conectividad externa ni exposicion de datos a terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para la variante IQ4_NL e IQ4_XS, el backbone de 35B en ~4 bits ocupa del orden de 18-20 GB, a lo que se suma la tabla de engramas Q8_0 (varios GB adicionales, tamano exacto no disponible).
- La variante Q3_K_XL reduce el peso del backbone a aproximadamente 14-16 GB, a costa de mayor perdida de calidad.
- GPU recomendadas: RTX 4090 (24 GB) para IQ4_NL/IQ4_XS con offload parcial; A100 40/80 GB, H100 o RTX 6000 Ada para despliegue holgado y contexto largo.
- En GPU de consumo: cabe en RTX 4090 y, con offload a RAM/CPU, en GPUs de 12-16 GB mediante llama.cpp con `-ngl` parcial.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte Qwen4 y `--ple`; Ollama o vLLM solo si incorporan soporte para el formato de engramas (no confirmado).
- Latencia y throughput: no disponibles; dependen fuertemente del reparto entre GPU y CPU y del numero de capas offloaded.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-uncensored4 (esta ficha) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base, via Unsloth) | 35B | ~3B | no disponible | Apache 2.0 | GGUF |
| Modelos MoE de ~30-40B de otras familias | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- La variante `uncensored` reduce los filtros de rechazo: puede generar contenido sensible, ofensivo o inseguro, lo que exige moderacion adicional en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad.
- El modelo no es autocontenido: requiere una tabla de engramas externa compatible y un build especifico de llama.cpp, lo que complica el despliegue y la reproducibilidad.
- No hay informacion sobre idiomas soportados; el rendimiento en castellano no esta verificado.
- Longitud de contexto no documentada; conviene validarla empiricamente antes de usarla en tareas de contexto largo.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado y sobre el cumplimiento normativo recae en el desplegador.
- Al ser un derivado afinado por un tercero, no existe garantia de calidad equivalente al modelo oficial de Qwen.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored4-GGUF
- Modelo base del afinado: https://huggingface.co/electroglyph/Qwen4-35B-A3B-uncensored4
- Directorio de engramas de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
