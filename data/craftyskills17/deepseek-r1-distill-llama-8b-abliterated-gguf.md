# Craftyskills17/DeepSeek-R1-Distill-Llama-8B-Abliterated-GGUF

## Resumen

DeepSeek-R1-Distill-Llama-8B-Abliterated-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo stepenZEN/DeepSeek-R1-Distill-Llama-8B-Abliterated, a su vez un derivado "abliterated" (es decir, con las direcciones de rechazo eliminadas mediante edición de pesos) del conocido DeepSeek-R1-Distill-Llama-8B. El repositorio lo publica el usuario Craftyskills17, mientras que las cuantizaciones estáticas las ha generado mradermacher con su infraestructura habitual.

El modelo subyacente es un transformer denso de 8.030.261.312 parámetros (aproximadamente 8B), destilado por DeepSeek a partir de su modelo de razonamiento R1 sobre la base de Llama 3.1 8B. La variante abliterated modifica los pesos para reducir la probabilidad de respuestas de rechazo, lo que cambia el perfil de seguridad respecto al original.

La relevancia de esta ficha radica en que combina tres elementos: un modelo de razonamiento pequeño y eficiente, una modificación de alineación no oficial y un empaquetado GGUF listo para inferencia local en hardware de consumo. Es un artefacto pensado para experimentación, no para despliegues de producción con requisitos de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama 3.1 8B, destilado de DeepSeek-R1) |
| Parametros totales | 8.030.261.312 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer denso decoder-only basado en Llama 3.1 8B, con 8.030 millones de parametros. El modelo original DeepSeek-R1-Distill-Llama-8B se obtuvo por destilacion: DeepSeek genero trazas de razonamiento con su modelo R1 y entreno al modelo pequeno para reproducir ese comportamiento, incluyendo el modo de razonamiento con etiquetas think. Sobre esa base, el autor stepenZEN aplico una tecnica de "abliteration", que consiste en identificar y restar las direcciones de activacion asociadas al rechazo para reducir la tendencia del modelo a negarse a responder.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en esta variante concreta. Las cuantizaciones GGUF las ha generado mradermacher con cuantizacion estatica (quantize_version 2, output_tensor_quantised 1, convert_type hf). Existen ademas cuantizaciones ponderadas/imatrix en el repositorio mradermacher/DeepSeek-R1-Distill-Llama-8B-Abliterated-i1-GGUF.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredado de la destilacion de DeepSeek-R1, con emision de cadenas de razonamiento mediante etiquetas think.
- Razonamiento matematico y resolucion de problemas tipo GSM8K, propia del modelo destilado original.
- Generacion de codigo y explicacion de codigo, aunque sin garantias de calidad de un modelo mayor.
- Conversacion multi-turno (tag conversational).
- Compatible con endpoints (tag endpoints_compatible).
- Capacidades multilingues limitadas: la model card declara unicamente ingles.
- No se documenta soporte de tool calling, function calling ni uso como agente en la informacion disponible.
- No se documenta vision ni audio.

## Casos de uso

- Experimentacion con razonamiento local: ejecutar el modelo en llama.cpp u Ollama para estudiar cadenas de razonamiento en un equipo de consumo, aprovechando las cuantizaciones Q4_K_M de 9,9 GB.
- Investigacion sobre alineacion y abliteration: comparar el comportamiento del modelo abliterated frente al DeepSeek-R1-Distill-Llama-8B original para medir el efecto de la eliminacion de direcciones de rechazo.
- Generacion de codigo en entornos aislados: usar el modelo como asistente de programacion en un sandbox sin conexion, con cuantizacion Q5_K_M o Q6_K para priorizar calidad.
- Prototipado de asistentes conversacionales en ingles: desplegar el modelo con llama.cpp server o Ollama para validar flujos de chat antes de migrar a un modelo mayor.
- Educacion y demostraciones: mostrar en talleres como funciona un modelo de razonamiento destilado de 8B ejecutandose en una GPU consumer.
- Evaluacion de cuantizaciones: comparar la degradacion de calidad entre Q2_K (6,5 GB), Q4_K_M (9,9 GB) y Q8_0 (17,2 GB) sobre las mismas tareas de razonamiento.
- Analisis de robustez y seguridad: emplear la variante abliterated como caso de estudio de respuestas no filtradas en pruebas de red teaming controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion: Q2_K ~6,5 GB; Q4_K_M ~9,9 GB; Q5_K_M ~11,6 GB; Q6_K ~13,3 GB; Q8_0 ~17,2 GB; f16 ~32,2 GB (mas overhead de contexto).
- GPU recomendadas: RTX 3090 o RTX 4090 (24 GB) para Q6_K y Q8_0 con contexto amplio; RTX 4060 Ti 16 GB o RTX 4070 para Q5_K_M; GPUs de 8-12 GB para Q3_K_M o IQ4_XS.
- Cabe en GPU consumer: si, desde Q2_K en tarjetas de 8 GB hasta Q8_0 en tarjetas de 24 GB.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, llama-cpp-python y servidores compatibles con GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el repo ocupa 143,6 GB porque incluye todas las cuantizaciones; conviene descargar solo el archivo necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Llama-8B-Abliterated (este) | 8,03B | no disponible | no disponible | GGUF | Variante abliterated, solo ingles |
| DeepSeek-R1-Distill-Llama-8B (original) | 8,03B | 128K (segun model card original de DeepSeek) | Licencia Llama 3.1 | safetensors, GGUF | Alineacion estandar, multilingue |
| Llama 3.1 8B Instruct | 8,03B | 128K | Licencia Llama 3.1 | safetensors, GGUF | Base sin destilacion de razonamiento |
| Qwen2.5 7B Instruct | 7,6B | 128K | Apache 2.0 | safetensors, GGUF | Alternativa permisiva con buen rendimiento en codigo |

Los datos de contexto y licencia de los modelos comparables provienen de sus model cards publicas; los de este repositorio no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration elimina direcciones de rechazo: el modelo puede generar contenido que el original rechazaria, con implicaciones legales y eticas en produccion.
- Riesgo elevado de alucinacion, comun en modelos de 8B destilados, especialmente en tareas factuales y contextos largos.
- Solo se declara soporte de ingles; el rendimiento en castellano no esta validado.
- Licencia no disponible: no se puede confirmar el uso comercial. Al derivar de Llama 3.1, probablemente hereda restricciones de la Llama Community License, pero debe verificarse.
- Repositorio sin descargas ni likes y creado y actualizado en la misma fecha: senal de artefacto reciente y sin validacion comunitaria.
- Las cuantizaciones de baja calidad (Q2_K, Q3_K_M) degradan notablemente el razonamiento; para uso serio se recomienda Q4_K_M o superior.
- No hay benchmarks publicados para esta variante concreta; el rendimiento debe medirse empiricamente.
- El modelo base declarado es stepenZEN/DeepSeek-R1-Distill-Llama-8B-Abliterated, no el DeepSeek-R1-Distill-Llama-8B oficial; conviene trazar la cadena de derivacion antes de confiar en el comportamiento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Craftyskills17/DeepSeek-R1-Distill-Llama-8B-Abliterated-GGUF
- Modelo base: https://huggingface.co/stepenZEN/DeepSeek-R1-Distill-Llama-8B-Abliterated
- Cuantizaciones imatrix: https://huggingface.co/mradermacher/DeepSeek-R1-Distill-Llama-8B-Abliterated-i1-GGUF
- Solicitudes de cuantizacion de mradermacher: https://huggingface.co/mradermacher/model_requests
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafico de calidad de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
