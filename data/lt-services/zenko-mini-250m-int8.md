# LT-services/Zenko-mini-250m-int8

## Resumen
Zenko-mini-250m-int8 es la version cuantizada a 8 bits del asistente bilingue (frances e ingles) Zenko mini 250M desarrollado por LT Services. Se trata de un modelo de generacion de texto de tipo decoder-only con 249.631.232 parametros, disenado para conversacion y con soporte de un modo de razonamiento mediante etiquetas `reflexion`. La version int8 mantiene exactamente la misma plantilla de chat y calidad que el modelo base, pero reduce el tamano del repositorio de 999 MB en float32 a 326 MB.

Este checkpoint resulta relevante porque permite desplegar un asistente conversacional compacto con pesos de solo 8 bits mediante `compressed-tensors`, manteniendo una perdida practicamente identica al modelo en bfloat16 (1,849 frente a 1,845 sobre 24 conversaciones de validacion). Las capacidades de memoria en inferencia no se reducen con la cuantizacion porque `transformers` expande los pesos a bfloat16 al cargar el modelo; la ganancia se concentra en la descarga y el almacenamiento.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`) |
| Parametros totales | 249.631.232 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 weight-only, simetria, una escala por canal de salida (`compressed-tensors`) |
| Idiomas soportados | frances, ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`), 326 MB |

## Arquitectura y entrenamiento
Zenko mini 250M sigue una arquitectura de transformer decoder-only denominada `qwen3_5_text` en los metadatos, con 22 bloques y 154 capas lineales (aproximadamente 174 M de parametros) que son las que se cuantizan a int8. Las embeddings ligadas (tied embeddings) y la cabeza de salida junto con las normas se mantienen en bfloat16. El checkpoint hereda arquitectura y plantilla de chat del modelo base `LT-services/Zenko-mini-250m`; la cuantizacion se aplica sin reentrenar, con una perdida media sobre las respuestas del asistente de 1,849 frente a 1,845 en bfloat16, y una tasa de tokens correctamente predichos de 57,1 % frente a 57,3 %.

El modelo base emplea un modo de razonamiento con etiquetas `reflexion`, admite mensajes de sistema y esta orientado a conversacion. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades
- Generacion de texto y conversacion multi-turno en frances e ingles.
- Modo de razonamiento mediante etiquetas `reflexion`.
- Soporte de mensajes de sistema y una plantilla de chat propia compatible con `apply_chat_template`.
- Compatibilidad con `transformers >= 5.2` y la libreria `compressed-tensors`.
- Etiquetado como `conversational` y `endpoints_compatible` en el Hub.
- No se documentan capacidades de vision, audio, tool calling ni agentes multi-paso en la informacion disponible.

## Casos de uso
- Despliegue ligero en endpoints de inferencia: el modelo ocupa 326 MB, por lo que puede servirse en instancias pequenas o entornos con almacenamiento limitado manteniendo la plantilla de chat del modelo base.
- Asistente conversacional bilingue frances/ingles en aplicaciones web o moviles: con 250 M de parametros y pesos int8 cabe en entornos modestos y responde con el mismo formato que el modelo base.
- Generacion de respuestas con razonamiento explicito: el modo de etiquetas `reflexion` permite exponer al usuario cadenas intermedias de razonamiento antes de la respuesta final.
- Pruebas A/B y prototipado rapido: al reducirse a un tercio el tamano del repo respecto a float32, se acelera la descarga y el almacenamiento en pipelines de evaluacion.
- Integracion en sistemas de procesamiento de texto en frances con requisitos de licencia permisiva: al ser Apache 2.0, puede incluirse en productos comerciales.
- Demos interactivas en entornos con memoria limitada de disco (no de VRAM): es adecuado para aplicaciones de ejemplo o notebooks con espacio reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos son las metricas internas de la cuantizacion sobre 24 conversaciones de validacion:

| Metrica | bfloat16 | int8 |
|---|---|---|
| Perdida en respuestas del asistente | 1,845 | 1,849 |
| Tokens correctamente predichos | 57,3 % | 57,1 % |
| Tamano de pesos | 999 MB (float32) | 326 MB |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Con 249 M de parametros en bfloat16, la carga en VRAM ronda aproximadamente 0,5 GB mas overhead de KV cache; la version int8 no reduce la VRAM porque `transformers` expande los pesos a bfloat16 al cargar.
- GPU recomendadas: no disponibles. Por tamano, cabe en cualquier GPU consumer, incluidas GTX/RTX de gama media y entrada (p. ej. RTX 3060 o superiores); en CPU tambien es viable.
- Opciones de despliegue: `transformers >= 5.2` con `compressed-tensors`. No se documentan exportaciones GGUF, vLLM, TGI ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Comentarios |
|---|---|---|---|---|
| LT-services/Zenko-mini-250m-int8 | 249,6 M | no disponible | Apache 2.0 | Version cuantizada int8 de Zenko mini |
| LT-services/Zenko-mini-250m | 249,6 M | no disponible | Apache 2.0 | Modelo base en bfloat16/float32 |
| Qwen 3 0.5B (referencia de familia) | 0,5 B | no disponible | Apache 2.0 | Misma familia `qwen3_5`, mayor tamano |

No se dispone de datos comparativos de rendimiento entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; la model card remite a la del modelo base.
- Riesgo de alucinacion: inherente a un modelo de 250 M en tareas complejas; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: solo frances e ingles; no se garantiza rendimiento en castellano u otros idiomas.
- Limitacion de contexto y tokens de entrenamiento: no disponibles en la informacion.
- Advertencia de cuantizacion: con `transformers` los pesos se expanden a bfloat16 al cargar, por lo que la cuantizacion no reduce la memoria de inferencia, solo la descarga y almacenamiento.
- Requisitos de entorno: `transformers >= 5.2` y `compressed-tensors` son imprescindibles; versiones anteriores no cargaran el checkpoint.
- Licencia: Apache 2.0, sin restricciones conocidas para uso comercial; verificar terminos en el repositorio original.

## Enlaces
- Hugging Face: https://huggingface.co/LT-services/Zenko-mini-250m-int8
- Modelo base: https://huggingface.co/LT-services/Zenko-mini-250m
