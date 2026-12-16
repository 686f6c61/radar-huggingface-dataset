# mradermacher/IteraCoder-9B-Adaptive-GGUF

## Resumen

IteraCoder-9B-Adaptive es un modelo de lenguaje de 9.000 millones de parametros orientado a programacion, agentes de software (SWE-agent), uso de herramientas y razonamiento adaptativo, desarrollado por IteraCompute. Esta ficha corresponde a la version cuantizada en GGUF publicada por mradermacher, que facilita su ejecucion en hardware de consumo mediante llama.cpp y herramientas compatibles.

El modelo se construye sobre una base etiquetada como qwen3.5 (arquitectura de la familia Qwen 3.5) y ha sido ajustado mediante LoRA y ORPO sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO. Incorpora capacidades multimodales (archivos mmproj) y una funcion de razonamiento adaptativo que permite ajustar el esfuerzo de inferencia segun la tarea. Su licencia Apache 2.0 y su disponibilidad en multiples niveles de cuantizacion lo hacen relevante para equipos que necesitan desplegar un agente de codigo local sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen 3.5 (etiqueta qwen3.5 / qwen3_5); detalles internos no disponibles |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16; mmproj en Q8_0 y f16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (static quants); el modelo base esta en formato transformers |

## Arquitectura y entrenamiento

El modelo base IteraCoder-9B-Adaptive emplea una arquitectura transformer de la familia Qwen 3.5, con soporte multimodal (archivos mmproj separados en las cuantizaciones GGUF) y una funcion de razonamiento adaptativo. El ajuste se realizo mediante LoRA sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, combinando SFT con ORPO (Odds Ratio Preference Optimization) para alinear el comportamiento del agente. Las etiquetas del modelo mencionan tambien MTP (multi-token prediction) y etiquetas think para el modo de razonamiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni los hiperparametros del ajuste. La cuantizacion GGUF ha sido generada por mradermacher con quantize_version 2 y output_tensor_quantised 1; existe ademas una variante con cuantizaciones ponderadas/imatrix en el repositorio IteraCoder-9B-Adaptive-i1-GGUF.

## Capacidades

- Generacion de texto y codigo en ingles y chino.
- Razonamiento adaptativo: el modelo puede ajustar el esfuerzo de razonamiento segun la complejidad de la tarea (etiquetas think).
- Uso de herramientas y function calling, orientado a flujos de agente.
- Soporte para agentes de software (SWE-agent) y razonamiento multi-paso.
- Capacidades multimodales mediante los archivos mmproj (proyeccion multimodal separada).
- Conversacional multi-turno (tag conversational).
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Agente de resolucion de incidencias en repositorios: el modelo puede recibir el estado de un repositorio, ejecutar llamadas a herramientas (lectura de archivos, ejecucion de tests) y proponer parches, gracias a su entrenamiento especifico en SWE-agent y function calling.
- Asistente de programacion integrado en IDE: con cuantizaciones Q4_K_M o Q5_K_M (5,9-6,8 GB) puede ejecutarse en una GPU de consumo y ofrecer autocompletado y explicacion de codigo en local.
- Automatizacion de pipelines CI/CD: el modelo puede interpretar logs de fallo y generar diagnosticos o sugerencias de correccion mediante tool calling contra el sistema de build.
- Generacion de codigo en produccion con verificacion: su modo de razonamiento adaptativo permite activar cadenas de razonamiento largas solo en tareas complejas, reduciendo coste en tareas triviales.
- Chat tecnico bilingue ingles-chino: adecuado para equipos con documentacion o usuarios en ambos idiomas.
- Analisis de capturas o diagramas tecnicos: los archivos mmproj habilitan entrada multimodal para interpretar imagenes junto con texto.
- Prototipado de agentes multi-paso: util como base para experimentar con orquestacion de herramientas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): Q2_K ~4,1 GB; Q3_K_M ~4,9 GB; IQ4_XS ~5,5 GB; Q4_K_M ~5,9 GB; Q5_K_M ~6,8 GB; Q6_K ~7,7 GB; Q8_0 ~9,9 GB; f16 ~18,5 GB. Añadir 1-2 GB adicionales para KV cache y buffers segun contexto.
- GPU recomendadas: RTX 3060 12 GB o superior para Q4_K_M/Q5_K_M; RTX 4070/4080/4090 para Q6_K/Q8_0; A100/H100 solo si se requiere f16 o alto throughput.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4 o inferiores; con 12 GB se pueden usar Q5_K_M o Q6_K con contexto moderado.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, text-generation-webui y cualquier runtime compatible con GGUF; el modelo base en transformers puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive (GGUF) | 9B | no disponible | Codigo, agentes, tool use, multimodal | Apache 2.0 | GGUF en HF |
| Qwen2.5-Coder-7B | 7B | 32K (segun version) | Codigo | Apache 2.0 | HF, GGUF |
| DeepSeek-Coder-V2-Lite | 16B (MoE, 2,4B activos) | 128K | Codigo | Licencia propia | HF, GGUF |

La comparativa se basa en caracteristicas publicas de modelos de la misma categoria; no se dispone de datos de rendimiento del modelo evaluado para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta garantizado.
- No se han publicado benchmarks, por lo que el rendimiento real frente a alternativas no puede verificarse.
- Riesgo de alucinacion en generacion de codigo y en llamadas a herramientas, especialmente sin validacion posterior.
- El recuento de parametros no esta verificado y procede del nombre del modelo.
- La cuantizacion Q2_K y Q3_K_M pueden degradar notablemente la calidad; se recomienda Q4_K_M o superior para uso en produccion.
- Aunque la licencia es Apache 2.0, conviene revisar los terminos del modelo base Qwen 3.5 del que deriva.
- El modelo esta etiquetado como multimodal, pero requiere cargar los archivos mmproj adicionales; sin ellos, la entrada de imagenes no funciona.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-GGUF
- Modelo base: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/IteraCoder-9B-Adaptive-i1-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Pagina de descargas del cuantizador: https://hf.tst.eu/model#IteraCoder-9B-Adaptive-GGUF
- Guia de uso de GGUF (referencia): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- FAQ de peticiones de cuantizacion: https://huggingface.co/mradermacher/model_requests
