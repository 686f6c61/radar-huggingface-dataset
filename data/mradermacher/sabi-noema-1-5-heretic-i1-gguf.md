# mradermacher/sabi-noema-1.5-Heretic-i1-GGUF

## Resumen

`sabi-noema-1.5-Heretic-i1-GGUF` es un repositorio de cuantizaciones en formato GGUF generadas por mradermacher a partir del modelo `cleyesode/sabi-noema-1.5-Heretic`. No se trata de un modelo entrenado desde cero, sino de una reempaquetacion en cuantizacion con importancia (imatrix) de un modelo base de aproximadamente 26.900 millones de parametros segun los metadatos del Hub.

El problema que resuelve es la ejecucion local de un modelo de ~27B en hardware con VRAM limitada: ofrece 24 variantes de cuantizacion (desde Q2_K e IQ1_S hasta Q6_K y Q4_1) con la misma logica de pesos que el original, permitiendo elegir el compromiso entre memoria y calidad. El pipeline no esta declarado y el repo ocupa 51,1 GB, lo que corresponde al conjunto de todas las variantes publicadas.

El modelo esta etiquetado como conversacional (`conversational`) y compatible con endpoints, lo que sugiere un modelo afinado para dialogo. La model card apenas aporta informacion: no consta licencia, idiomas, arquitectura ni datos de entrenamiento del modelo original. Todo lo relativo a F1/open, capacidades y benchmarks debe considerarse no verificado a partir de la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 24 variantes: Q2_K, Q2_K_S, Q3_K_S, Q3_K_M, Q3_K_L, IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, small-IQ4_NL, IQ4_XS, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (quantize_version 2, salida con tensores cuantizados, convert_type hf) |

## Arquitectura y entrenamiento

No hay informacion sobre la arquitectura del modelo base `cleyesode/sabi-noema-1.5-Heretic`: la model card del repo solo documenta el proceso de cuantizacion. Los comentarios del README indican `quantize_version: 2`, `output_tensor_quantised: 1` y `convert_type: hf`, es decir, que los pesos originales estaban en formato Hugging Face y se convirtieron a GGUF con el pipeline de llama.cpp.

La cuantizacion se realizo con metodo tipo imatrix (cuantizacion ponderada por importancia), lo que suele mejorar la retencion de calidad en cuantizaciones agresivas (IQ2, IQ3 y Q2) respecto a la cuantizacion uniforme. No se mencionan datos de entrenamiento, tokens vistos, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo subyacente. El sufijo "Heretic" del nombre no se explica en la informacion disponible, por lo que no puede afirmarse nada sobre su significado ni sobre posibles modificaciones de seguridad.

## Capacidades

- Generacion de texto y conversacion multi-turno: el repo esta etiquetado como `conversational`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el formato GGUF puede servirse en servicios de inferencia compatibles.
- Soporte de cuantizacion con imatrix para degradacion controlada de calidad.
- Capacidades de codigo, matematicas, razonamiento, tool calling o vision: no disponible.
- Capacidades multilingues: no disponible (no se declaran idiomas).
- Modos especiales (thinking, vision, audio, decodificacion especulativa): no disponible.

## Casos de uso

- Despliegue local en estacion de trabajo: descargando una de las variantes medias como Q4_K_M o Q5_K_M se puede ejecutar el modelo con llama.cpp u Ollama en equipos con 16-24 GB de VRAM, manteniendo calidad razonable.
- Inferencia en servidores con A100/H100: sirviendo la variante Q6_K o Q5_K_M mediante llama.cpp o servidores compatibles con GGUF, aprovechando la etiqueta de compatibilidad con endpoints.
- Prototipado de asistentes conversacionales: el modelo esta marcado como conversacional, por lo que encaja en cliente de chat local (por ejemplo, interfaces tipo llama.cpp server con plantilla de chat) para validar respuestas antes de pasar a un modelo mayor.
- Evaluacion comparativa de cuantizaciones: el repo publica 24 variantes, lo que permite medir perplejidad o calidad de respuesta frente a memoria usada y elegir el punto de operacion optimo para un hardware concreto.
- Pruebas en hardware con poca memoria: variantes IQ2_XXS, IQ2_XS o Q2_K permiten ejecutar un modelo de ~27B en GPU de 8-12 GB o en CPU con RAM suficiente, a costa de perdida de calidad.
- Integracion en pipelines offline: al ser GGUF y ejecutable con llama.cpp, puede integrarse en entornos sin acceso a GPUs de datacenter para tareas de generacion de texto por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada (inferencia con pesos en memoria, sin contar overhead de contexto): ~5-6 GB para IQ1/IQ2, ~7-8 GB para Q2/Q3, ~14-16 GB para Q4, ~18-20 GB para Q5 y ~21-23 GB para Q6. Son estimaciones basadas en los ~26,9B de parametros y la profundidad de bits nominal de cada cuantizacion.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para servir Q5/Q6 con contexto largo; RTX 4090 (24 GB) para Q4_K_M/Q5_K_M con contexto moderado; RTX 3090 (24 GB) equivalente.
- Cabe en GPU de consumo: si en RTX 4090/3090 para Q4 ei incluso Q5 con contextos moderados; en GPUs de 12 GB solo con cuantizaciones Q2/Q3 o descarga parcial a RAM; en GPUs de 8 GB es recomendable usar offload a CPU.
- Opciones de despliegue: llama.cpp (binario principal para GGUF), Ollama (requiere Modelfile), servidores compatibles con GGUF y endpoints, y cualquier runtime que consuma GGUF. vLLM puede admitir GGUF de forma parcial, pero no es el camino recomendado para estas variantes.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento |
|---|---|---|---|---|---|
| mradermacher/sabi-noema-1.5-Heretic-i1-GGUF | ~26,9B | no disponible | no disponible | GGUF | no disponible |
| cleyesode/sabi-noema-1.5-Heretic (modelo base) | ~26,9B | no disponible | no disponible | safetensors en Hub (formato HF) | no disponible |
| Otras cuantizaciones de modelos de ~27B (por ejemplo Mistral-2x 8x7B, Gemma-3-27B) | ~27B | 32K-128K en sus respectivas cards, no confirmado aqui | modelo abierto comercial en algunos casos, no confirmado aqui | GGUF | no disponible |

No hay datos de rendimiento para este modelo; la comparativa solo puede establecerse a nivel de parametros y formato.

## Limitaciones y advertencias

- La informacion publicada es minima: no consta licencia, idiomas, contexto, ni datos de entrenamiento. No es posible evaluar riesgo legal de uso comercial ni cumplimiento regulatorio sin revisar el modelo base `cleyesode/sabi-noema-1.5-Heretic`, no disponible aqui.
- Riesgo de degradacion de calidad significativo en variantes IQ1, IQ2 y Q2_K: al reducir a menos de 3 bits por peso, es esperable mayor tendencia a alucinaciones, repeticiones y perdida de razonamiento frente a Q4/Q5.
- La cuantizacion es cuantizacion: puede introducir surcos de error acumulables frente al modelo original en exactitud, por ejemplo en tareas matematicas o de codigo.
- No se dispone de evaluacion de alineacion ni de red teaming. Un modelo sin filtros de seguridad publicados, y con un sufijo "Heretic" sin explicar, debe tratarse con precaucion especial en aplicaciones de cara al usuario.
- La cantidad de variantes (24) multiplica el espacio de disco: el repo completo son 51,1 GB; descargar solo la variante necesaria.
- No hay informacion sobre sesgos de idioma, cultura o genero; asumir sesgos habituales de modelos entrenados mayoritariamente en ingles.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sabi-noema-1.5-Heretic-i1-GGUF
- Modelo base (referenciado en la card): https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic
- Perfil del autor: https://huggingface.co/mradermacher
