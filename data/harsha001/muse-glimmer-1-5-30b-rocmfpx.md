# Harsha001/Muse-Glimmer-1.5-30B-ROCmFPX

## Resumen

Muse-Glimmer-1.5-30B-ROCmFPX es una cuantización GGUF del modelo denso de 30B Muse-Glimmer-1.5-30B de Meta, preparada por el usuario Harsha001 para el fork de llama.cpp denominado ROCmFPX, orientado a GPUs AMD mediante Vulkan y HIP/ROCm. El modelo base es un transformer denso de razonamiento con ventana de contexto de 1M de tokens y capacidades de visión; la cuantización conserva esas capacidades y añade formatos de peso específicos para AMD (ROCmFPX de 8 bits y ROCmFP4 Strix de 4 bits).

La relevancia de esta ficha radica en que ofrece una vía para ejecutar un modelo de 30B con razonamiento y visión en hardware AMD, en particular en el APU Strix Halo (gfx1151), donde la build de 4 bits de 15,2 GB permite una decodificación aproximadamente el doble de rápida que la de 8 bits. No obstante, el autor advierte de que solo se ha probado en CPU, de que las GPUs AMD aún no están verificadas y de que se requiere una build concreta del fork (commit `a0a784bbf` o posterior); llama.cpp estándar, LM Studio y Ollama no pueden leer estos formatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.605 (según metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M tokens (según model card del modelo base) |
| Tipos de cuantizacion | Q8_0_ROCMFPX (8 bits), Q4_0_ROCMFP4_STRIX (4 bits, receta Strix), mmproj F16 para visión |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (requiere fork ROCmFPX de llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parámetros con capacidad de razonamiento explícito (etiquetas think) y visión, según la model card. Al ser denso, cada token generado requiere leer la totalidad de los pesos, lo que determina el rendimiento de decodificación en función del tamaño del fichero. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada.

La cuantización se realizó en cuatro pasos documentados: conversión de los pesos BF16 de Meta a GGUF con el conversor del fork; generación de la build de 8 bits con `llama-quantize` a `Q8_0_ROCMFPX` con escalas de tensor ROCmFPX (`LLAMA_ROCMFPX_TENSOR_SCALE=1`) y embedding de tokens en 8 bits estándar; generación de la build Strix de 4 bits a partir de una importance matrix construida con 163 chats de razonamiento y tool calling renderizados con la plantilla del modelo, con embedding `Q6_K` y escalas de tensor; y conversión del codificador de imagen a F16 para el fichero `mmproj`. La innovación técnica principal es el uso de escalas de tensor ROCmFPX en las capas feed-forward, que exige el commit `a0a784bbf` del fork; sin él, los ficheros producen salida corrupta.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`, `xhigh`; por defecto `xhigh`).
- Tool calling y function calling, siempre que se active la plantilla de chat propia del modelo con `--jinja`.
- Razonamiento multi-paso orientado a agentes, calibrado específicamente en chats de razonamiento y tool calling.
- Capacidad de visión: entrada de imágenes mediante el fichero `mmproj-Muse-Glimmer-1.5-30B-F16.gguf` (lectura de documentos escaneados, titulares y texto pequeño con algunos errores en el texto más fino).
- Contexto largo de hasta 1M de tokens en el modelo base.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Conversacional, con plantilla de chat propia incluida en el GGUF.

## Casos de uso

- Agentes de razonamiento y tool calling en local: el modelo está calibrado con chats de razonamiento y llamadas a herramientas, y admite `reasoning_effort` para ajustar el coste de cómputo por consulta; es adecuado para pipelines de agentes que necesitan decidir qué herramienta invocar antes de responder.
- Procesamiento de documentos escaneados en hardware AMD: combinando la build Strix de 4 bits con el fichero de visión, el modelo lee titulares, cabeceras y texto de cuerpo de periódicos o formularios escaneados; el autor reporta lectura correcta de la cabecera y los titulares con algunos errores en el texto más pequeño.
- Asistente conversacional de contexto largo en un APU Strix Halo: con 1M de tokens de contexto y una build de 15,2 GB que cabe en la memoria unificada del APU, permite mantener sesiones extensas con historial completo sin truncar.
- Despliegue de un modelo de 30B en estaciones de trabajo con GPU AMD (RX 7900, gfx1100): la build de 8 bits de 28,8 GB ofrece calidad casi idéntica al modelo completo (KL de 0,095 en chats de agente, 0,002 en texto inglés) para entornos donde la fidelidad prima sobre la velocidad.
- Evaluación comparativa de cuantizaciones: los datos de perplejidad, divergencia KL y coincidencia de token superior frente a BF16 y frente a `Q4_K_M` estándar permiten usar estos ficheros como referencia en estudios de degradación por cuantización.
- Servidor local con `llama-server`: el comando documentado con `-ngl 999 -fa on --jinja -c 65536` y los parámetros de muestreo recomendados por Meta (temperatura 1.0, top-p 0.95, top-k 64) permite exponer el modelo como endpoint compatible con la API de llama.cpp.

## Benchmarks y rendimiento

La model card proporciona métricas de calidad de cuantización frente al modelo BF16 (medidas en CPU), no benchmarks de tareas estándar:

| Fichero | Tamaño | Perplejidad (agente) | KL div. (agente) | Mismo top token (agente) | Perplejidad (texto inglés) | KL div. (texto inglés) | Mismo top token (texto inglés) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 completo | 59,6 GB | 6,353 | 0 | 100% | 4,084 | 0 | 100% |
| Q8_0_ROCMFPX | 28,8 GB | 6,269 | 0,095 | 94,3% | 4,098 | 0,002 | 98,8% |
| Q4_0_ROCMFP4_STRIX | 15,2 GB | 6,330 | 0,269 | 88,1% | 4,184 | 0,035 | 93,5% |
| Q4_K_M estándar (referencia, no distribuido) | 16,9 GB | 6,072 | 0,219 | 89,7% | 4,117 | 0,022 | 95,2% |

El test de agente usa chats de tool calling con razonamiento reservados, no empleados en la calibración. El `Q4_K_M` estándar presenta una deriva ligeramente menor que la build Strix, pero ocupa 1,7 GB más y no usa los kernels ROCmFP4 rápidos.

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 28,8 GB para la build de 8 bits, 15,2 GB para la build Strix de 4 bits y 3,8 GB adicionales para el fichero de visión F16. El modelo BF16 de referencia ocupa 59,6 GB.
- GPUs objetivo: AMD con soporte Vulkan o HIP/ROCm; el autor menciona Strix Halo (gfx1151) y RX 7900 (gfx1100) en las instrucciones de compilación.
- Cabe en consumer GPU: la build de 4 bits (15,2 GB) está pensada para la memoria unificada de un APU Strix Halo; la de 8 bits requiere 28,8 GB, fuera del alcance de GPUs de consumo típicas.
- Despliegue: exclusivamente mediante el fork HV3002/ROCmFPX de llama.cpp (`llama-server`); llama.cpp estándar, LM Studio y Ollama no pueden leer los formatos de peso.
- Estado de pruebas: solo probado en CPU; las GPUs AMD no están verificadas todavía.
- Latencia y throughput: no se publican cifras medidas; el autor estima que en Strix Halo la build de 4 bits decodifica aproximadamente el doble de rápido que la de 8 bits, al ser un modelo denso que lee el fichero completo por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ROCmFPX (esta ficha) | 27,85B (denso) | 1M | GGUF ROCmFPX (8 bits y 4 bits Strix) | Apache 2.0 | Hugging Face, requiere fork ROCmFPX |
| Muse-Glimmer-1.5-30B (base, BF16) | 30B (denso) | 1M | BF16 | Apache 2.0 | Hugging Face (meta-models) |
| Cuantización Q4_K_M estándar del mismo modelo | 30B (denso) | 1M | GGUF estándar, 16,9 GB | Apache 2.0 | Referencia citada en la model card, no distribuida en este repo |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Requiere una build del fork HV3002/ROCmFPX `main` del 19 de diciembre de 2026 o posterior (commit `a0a784bbf`); builds anteriores cargan los ficheros pero producen salida corrupta.
- Incompatible con llama.cpp estándar, LM Studio y Ollama.
- Solo probado en CPU: el rendimiento y la corrección en GPUs AMD no están verificados.
- Es una cuantización no oficial de Meta; el autor declara que todo el crédito del modelo corresponde a Meta.
- La build Strix de 4 bits tiene mayor deriva respecto al BF16 que el `Q4_K_M` estándar (KL de 0,269 frente a 0,219 en chats de agente; 88,1% frente a 89,7% de coincidencia de token superior).
- En visión, el autor reporta errores en algunas palabras del texto más pequeño de documentos escaneados.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de razonamiento con modo de pensamiento por defecto en `xhigh`, el coste de cómputo por respuesta puede ser elevado si no se ajusta `reasoning_effort`.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero la cuantización concreta no cuenta con soporte oficial ni garantías del autor del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Harsha001/Muse-Glimmer-1.5-30B-ROCmFPX
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Fork ROCmFPX: https://github.com/HV3002/ROCmFPX
