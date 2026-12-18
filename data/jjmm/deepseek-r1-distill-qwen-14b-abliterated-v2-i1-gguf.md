# jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF es una cuantizacion GGUF en formato imatrix (i1) del modelo huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2, un derivado del DeepSeek-R1-Distill-Qwen-14B de DeepSeek destilado sobre la base Qwen2.5-14B y posteriormente sometido a una tecnica de "abliteration" (eliminacion de direcciones de rechazo en los pesos) para retirar las capas de censura del modelo original. El repositorio lo publica el usuario jjmm y las cuantizaciones han sido generadas por mradermacher.

El modelo resuelve el problema de ejecutar un modelo de razonamiento de 14.770 millones de parametros en hardware de consumo o servidores modestos mediante cuantizaciones de 2 a 6 bits, manteniendo la capacidad de razonamiento del destilado de R1. Es relevante para desarrolladores que necesitan inferencia local sin restricciones de contenido y con soporte para llama.cpp y ecosistemas compatibles con GGUF.

El repositorio ocupa 9,0 GB e incluye un conjunto amplio de cuantizaciones desde i1-IQ1_S (3,7 GB) hasta i1-Q6_K (12,2 GB). La model card solo declara el idioma ingles y no especifica licencia del repositorio, aunque la model card original de mradermacher indica licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-14B, destilado de DeepSeek-R1) |
| Parametros totales | 14.770.033.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | i1-IQ1_S, i1-IQ1_M, i1-IQ2_XXS, i1-IQ2_XS, i1-IQ2_S, i1-IQ2_M, i1-Q2_K_S, i1-Q2_K, i1-IQ3_XXS, i1-IQ3_XS, i1-Q3_K_S, i1-IQ3_S, i1-IQ3_M, i1-Q3_K_M, i1-Q3_K_L, i1-IQ4_XS, i1-Q4_0, i1-IQ4_NL, i1-Q4_K_S, i1-Q4_K_M, i1-Q4_1, i1-Q5_K_S, i1-Q5_K_M, i1-Q6_K |
| Idiomas soportados | en |
| Licencia | no disponible en el repositorio; la model card original de mradermacher indica MIT |
| Formato de pesos | GGUF (imatrix, i1) |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-R1-Distill-Qwen-14B: un transformer decoder-only basado en Qwen2.5-14B que DeepSeek destilo a partir de datos generados por DeepSeek-R1 para transferir capacidades de razonamiento paso a paso (cadena de pensamiento). Sobre ese destilado, huihui-ai aplico abliteration en dos versiones (v2), una tecnica que identifica y suprime las direcciones latentes asociadas al rechazo de peticiones, reduciendo el comportamiento de censura sin reentrenar el modelo completo.

Las cuantizaciones de este repositorio son de tipo i1 (imatrix), generadas por mradermacher a partir del modelo abliterated-v2 en formato Hugging Face y convertidas a GGUF. El uso de matrices de importancia (imatrix) permite asignar menos bits a pesos poco relevantes y preservar mejor la calidad en cuantizaciones bajas (IQ2, IQ3), comparado con cuantizaciones estaticas del mismo tamano. No se dispone de informacion detallada sobre el dataset de destilacion, numero de tokens de entrenamiento ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles con soporte de razonamiento paso a paso (cadena de pensamiento, etiquetas think del destilado de R1).
- Razonamiento matematico y logico derivado del proceso de destilacion de DeepSeek-R1.
- Generacion de codigo y asistencia de programacion (heredada de Qwen2.5-14B).
- Comportamiento "uncensored" o abliterated: menor tasa de rechazo ante peticiones que el modelo original rechazaria.
- Capacidad multilingue limitada: la model card solo declara ingles.
- Soporte de conversacion multi-turno mediante plantillas de chat (formato conversational).
- Compatible con endpoints y librerias de inferencia que consumen GGUF (llama.cpp, Ollama, etc.).
- No se documenta soporte explicito de tool calling, function calling, vision ni audio en la informacion disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: con cuantizaciones Q4_K_M (9,1 GB) o IQ4_XS (8,2 GB) el modelo cabe en GPUs de consumo de 12-16 GB de VRAM, permitiendo ejecutar un modelo de razonamiento de 14B sin depender de la nube.
- Analisis y generacion de codigo en entornos aislados: al ejecutarse con llama.cpp u Ollama sobre hardware local, es adecuado para pipelines de revision de codigo o generacion de pruebas en entornos con requisitos de privacidad.
- Investigacion sobre alineacion y abliteration: el modelo sirve como caso de estudio para medir el efecto de la eliminacion de direcciones de rechazo sobre calidad, seguridad y tasas de respuesta en benchmarks de razonamiento.
- Prototipado de asistentes conversacionales sin filtros editoriales: util para exploracion creativa, generacion de escenarios o redaccion tecnica donde las restricciones del modelo original resultan limitantes.
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece 24 variantes GGUF que permiten medir el compromiso calidad/tamano entre IQ2, IQ3, Q4, Q5 y Q6 en una misma tarea.
- Despliegue en servidores con una sola GPU de 16-24 GB: las variantes Q5_K_M (10,6 GB) o Q6_K (12,2 GB) permiten maxima fidelidad respecto al modelo en precision completa cuando hay VRAM suficiente.
- Razonamiento matematico asistido en local: el destilado de R1 conserva capacidad de resolver problemas paso a paso, adecuado para tutoria o generacion de explicaciones tecnicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion): i1-IQ1_S ~3,7 GB; i1-IQ2_M ~5,5 GB; i1-IQ3_M ~7,0 GB; i1-IQ4_XS ~8,2 GB; i1-Q4_K_M ~9,1 GB; i1-Q5_K_M ~10,6 GB; i1-Q6_K ~12,2 GB (anadir 1-2 GB para contexto KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4080 16 GB, RTX 4090 24 GB para cuantizaciones Q4-Q6; A100 40 GB o H100 para precision completa o contextos largos.
- Cabe en GPU de consumo: si, desde cuantizaciones IQ2/IQ3 en GPUs de 6-8 GB (con calidad reducida) hasta Q4_K_M/Q5_K_M en GPUs de 12-16 GB.
- Opciones de despliegue: llama.cpp, Ollama, koboldcpp, LM Studio y cualquier runtime compatible con GGUF; tambien puede servirse mediante endpoints compatibles con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF (este) | 14,77B | no disponible | no disponible | no disponible (original MIT) | GGUF, 24 cuantizaciones |
| DeepSeek-R1-Distill-Qwen-14B (original) | 14,77B | no disponible | no disponible | MIT | Hugging Face, safetensors y GGUF |
| huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2 (base) | 14,77B | no disponible | no disponible | no disponible | Hugging Face, safetensors |
| DeepSeek-R1-Distill-Qwen-7B | 7,6B | no disponible | no disponible | MIT | Hugging Face, safetensors y GGUF |

La diferencia principal frente al original es la abliteration (menos rechazos) y la cuantizacion imatrix; frente al base de huihui-ai, este repositorio ofrece pesos GGUF listos para llama.cpp en lugar de safetensors.

## Limitaciones y advertencias

- La abliteration reduce los mecanismos de rechazo del modelo, lo que incrementa el riesgo de generar contenido inapropiado, peligroso o no alineado; no es adecuado para despliegues orientados al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a los modelos destilados de 14B, especialmente en tareas de conocimiento factual y contextos largos.
- La model card solo declara ingles como idioma; el rendimiento en castellano no esta documentado y probablemente sea inferior al del modelo original Qwen2.5-14B.
- La licencia del repositorio no esta declarada explicitamente; la model card original de mradermacher indica MIT, pero conviene verificar la cadena de licencias (DeepSeek-R1, Qwen2.5, huihui-ai, mradermacher) antes de uso comercial.
- Las cuantizaciones IQ1 e IQ2 tienen calidad notablemente reducida (la propia model card las etiqueta como "for the desperate" o "very low quality"); para produccion se recomienda Q4_K_M o superior.
- La longitud de contexto no esta documentada en la informacion proporcionada; no asumir contextos superiores a los del Qwen2.5-14B base sin verificar.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion comunitaria.
- Modelo de 14B: no compite en razonamiento complejo con modelos de 70B o superiores, aunque el destilado de R1 mejora su desempeno en tareas de cadena de pensamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jjmm/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF
- Modelo base (huihui-ai): https://huggingface.co/huihui-ai/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2
- Repositorio original de cuantizaciones (mradermacher): https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-i1-GGUF
- Cuantizaciones estaticas (mradermacher): https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Qwen-14B-abliterated-v2-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
