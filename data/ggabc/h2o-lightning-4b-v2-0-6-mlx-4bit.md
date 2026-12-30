# Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit

## Resumen

Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit es una conversion cuantizada en 4 bits para Apple Silicon (formato MLX) del modelo h2oai/h2o-lightning-4b v2.0.6, publicado por H2O.ai. Se trata de un modelo de decision tipado, ajustado sobre Qwen/Qwen3.5-4B, cuyo proposito no es la generacion libre de texto sino la lectura de probabilidades de log-probabilidad sobre un conjunto de 255 etiquetas de opcion entrenadas. El repo ocupa 3,0 GB en safetensors y combina una columna vertebral de lenguaje cuantizada de forma afin con un tower de vision preservado en bfloat16, lo que permite decisiones multimodales imagen-texto.

El modelo resulta relevante porque aplica un contrato de prompt muy restrictivo (enable_thinking=False, prefill vacio del asistente y lectura de siguiente token sobre etiquetas) que lo aleja del uso conversacional generico y lo especializa en tareas de clasificacion, calibracion y toma de decisiones evaluadas con jevbench. Al estar disponible en MLX 4 bits, se puede ejecutar en equipos con chip de Apple sin GPU dedicada, algo relevante para desarrolladores que quieren validar flujos de decision en local.

Es importante senalar que la informacion disponible es escasa: no se publican resultados de benchmarks, ni numero de parametros totales o activos, ni longitud de contexto. Esta ficha recoge solo lo que consta en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de lenguaje tipo transformer hibrido sobre Qwen3.5-4B (capas de atencion completa bidireccional con recurrencia causal GatedDeltaNet) mas tower de vision; modelo de decision tipado |
| Parametros totales | no disponible (la model card no declara el recuento; el tag indica 4B en el nombre pero no se verifica) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afin, group_size=64 para el backbone de lenguaje; tower de vision en bfloat16 |
| Idiomas soportados | no disponibles (la model card menciona 24 sondas multilingues de tokenizador sin enumerar idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), 3,03 GB; configuracion JSON/Jinja, sin codigo Python |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B (commit 851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a) y ha sido ajustado por H2O.ai como modelo de decision bajo el contrato Cygnet recortado. La arquitectura combina capas de atencion completa bidireccional con recurrencia causal GatedDeltaNet, un esquema hibrido que mezcla atencion y estado recurrente. El mecanismo de salida no es generativo: se lee la log-probabilidad del siguiente token sobre las 255 etiquetas de opcion entrenadas, con enable_thinking=False y prefill vacio del asistente.

La conversion a MLX la realiza de forma independiente Ggabc, no afiliada a H2O.ai. El backbone de lenguaje se cuantiza en 4 bits afin con group_size=64 y es compatible tanto con mlx-lm (decisiones de texto) como con mlx-vlm (decisiones multimodales). El tower de vision se conserva en bfloat16. Se verifica el contrato de tokenizador contra 24 sondas multilingues, de codigo y emoji, y contra las 255 etiquetas single-token de serve_config.json. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Toma de decisiones tipada mediante lectura de log-probabilidad sobre 255 etiquetas de opcion entrenadas.
- Clasificacion y calibracion: el modelo esta orientado a producir decisiones calibradas evaluables con jevbench.
- Decisiones multimodales imagen-texto a traves del tower de vision en bfloat16 (mlx-vlm).
- Decisiones solo de texto compatibles con mlx-lm mediante atencion completa bidireccional.
- Contrato de prompt estricto: sin modo de razonamiento (enable_thinking=False) y prefill vacio del asistente.
- Soporte multilingue parcial evidenciado por las sondas de tokenizador, aunque los idiomas no estan enumerados.
- No consta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Clasificacion de tickets de soporte: usar las 255 etiquetas de opcion como categorias de enrutamiento y tomar la decision por lectura de log-probabilidad, obteniendo una confianza calibrada para derivar casos ambiguos a revision humana.
- Enrutamiento de solicitudes en back-office: decidir entre opciones predefinidas en flujos de aprobacion, con la calibracion como senal para escalar decisiones de baja confianza.
- Revision multimodal en local: procesar capturas o imagenes junto con texto en Apple Silicon (mlx-vlm) para decisiones de moderacion de contenido o verificacion de formularios, sin sacar los datos del equipo.
- Validacion de modelos de decision en investigacion: emplear el checkpoint como linea base evaluable con jevbench para comparar contratos de prompt y calibracion.
- Prototipado offline en Mac: integrar el modelo en OpenDecision como checkpoint por defecto de Apple Silicon (lightning y lightning_vision) para pruebas de flujos de decision sin GPU dedicada.
- Automatizacion de encuestas o etiquetado asistido: transformar respuestas abiertas en una de las opciones entrenadas con un nivel de confianza medible para priorizar el etiquetado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card cita jevbench como marco de evaluacion y 255 etiquetas como conjunto de entrenamiento, pero no aporta puntuaciones numericas.

## Requisitos de hardware

- Repo de 3,03 GB en safetensors, con backbone en 4 bits y tower de vision en bfloat16; la memoria de inferencia depende de la implementacion MLX y no se detalla.
- Disenado para Apple Silicon (chips M) mediante la libreria MLX; no se especifican modelos de chip concretos.
- No se indica compatibilidad con GPU NVIDIA (A100, H100, RTX 4090) al ser un formato MLX.
- Despliegue mediante mlx-lm para decisiones de texto y mlx-vlm para decisiones imagen-texto.
- Latencia y throughput no disponibles; no consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Carga segura: solo pesos safetensors y configuracion JSON/Jinja, con trust_remote_code=False y cero ficheros de codigo Python.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit | no disponible (nombre con 4B; recuento sin verificar) | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| h2oai/h2o-lightning-4b (v2.0.6) | no disponible en esta ficha | no disponible | sin datos en esta ficha | Apache-2.0 | Upstream en Hugging Face |
| Qwen/Qwen3.5-4B | no disponible en esta ficha | no disponible | sin datos en esta ficha | Apache-2.0 | Modelo base en Hugging Face |

No se dispone de datos de rendimiento para comparar las tres variantes; las alternativas listadas son el upstream y el modelo base citados en la model card.

## Limitaciones y advertencias

- Modelo de decision, no de generacion libre: usarlo como chat generico fuera del contrato de log-probabilidad sobre las 255 etiquetas puede dar resultados sin sentido.
- Requiere respetar el contrato de prompt (enable_thinking=False, prefill vacio del asistente); desviarse de el invalida la lectura.
- Sin informacion de sesgos conocidos ni de riesgos de alucinacion especificos fuera del ambito de clasificacion.
- No constan la longitud de contexto ni la lista de idiomas soportados, por lo que no se puede dimensionar su uso en entradas largas.
- El recuento de parametros no esta verificado y el tag del nombre (4B) no debe usarse para inferir memoria.
- La cuantizacion 4-bit puede degradar la calibracion de las log-probabilidades en comparacion con el upstream en precision completa; conviene revalidar contra jevbench.
- Compatibilidad limitada a MLX en Apple Silicon; no hay evidencia de ejecucion en CUDA o en servidores estandar.
- Repo con 0 descargas y 0 likes: no hay validacion comunitaria ni mantenimiento acreditado.
- Licencia Apache-2.0 permisiva para uso comercial, pero se deben conservar los avisos upstream (LICENSE, LICENSE-APACHE-2.0, LICENSE-cygnet, LICENSE-flexdm, LICENSE-wcole3 y NOTICE).

## Enlaces

- Hugging Face: https://huggingface.co/Ggabc/h2o-lightning-4b-v2.0.6-mlx-4bit
- Modelo upstream: https://huggingface.co/h2oai/h2o-lightning-4b
- Commit upstream v2.0.6: https://huggingface.co/h2oai/h2o-lightning-4b/tree/16910602afefc1ac381cc2a2e6f4fd51856b8ac4
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Commit base: https://huggingface.co/Qwen/Qwen3.5-4B/tree/851bf6e806efd8d0a36b00ddf55e13ccb7b8cd0a
- OpenDecision: https://github.com/GuilhermeBianeck/OpenDecision
