# Cyber-Maphian/qwen_speaks_pidgin_instruct

## Resumen

`Cyber-Maphian/qwen_speaks_pidgin_instruct` es un modelo de lenguaje causal de tipo instructivo, derivado de `Qwen/Qwen2.5-0.5B` mediante un proceso en dos fases: primero un entrenamiento continuado (continued pretraining) sobre nigerian pidgin que produjo el checkpoint intermedio `Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt`, y despues un ajuste supervisado (SFT) con LoRA sobre el conjunto de datos `rufatronics/mt5_nigerian_pidgin`. Lo desarrolla el usuario Cyber-Maphian y esta pensado para responder instrucciones y preguntas en nigerian pidgin (`pcm`) y en ingles (`en`).

El modelo parte de una base de 0,5 mil millones de parametros de la familia Qwen2.5, una arquitectura transformer causal con ventana de contexto original amplia, aunque el ajuste se ha realizado con una longitud maxima de secuencia de 512 tokens. Su relevancia practica es la adaptacion de un modelo pequeno y desplegable en hardware modesto a una lengua de bajos recursos como el nigerian pidgin, con licencia Apache 2.0 y pesos en formato safetensors, lo que facilita su integracion en pipelines de `transformers` y en endpoints compatibles con text-generation-inference.

El repositorio ocupa 2,5 GB y el adaptador LoRA ya esta fusionado con el modelo base, de modo que se carga como un unico checkpoint. El modelo se publico en diciembre de 2026 y cuenta con 107 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5), adaptado mediante continued pretraining y SFT con LoRA |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; el modelo base declarado es Qwen2.5-0.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia usada en el entrenamiento SFT) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | Nigerian pidgin (`pcm`) e ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal de la familia Qwen2.5, con el modelo base `Qwen/Qwen2.5-0.5B`. El autor encadena dos etapas: un continued pretraining sobre nigerian pidgin que da lugar a `Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt`, y posteriormente un ajuste supervisado con LoRA sobre el dataset `rufatronics/mt5_nigerian_pidgin`. El adaptador LoRA usa rango `r=16` y `lora_alpha=32`, con modulos objetivo todas las capas lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`), y el entrenamiento se realizo durante 2 epocas con una longitud maxima de secuencia de 512 tokens y la plantilla de chat de Qwen (etiquetas `im_start` e `im_end`).

Los datos de entrenamiento no incluyen un desglose de composicion ni el numero de tokens del dataset. Las metricas de entrenamiento publicadas son: perdida media final de 0,9353, tiempo total de entrenamiento de 4.999,75 segundos (aproximadamente 1 hora 23 minutos y 20 segundos), 16,419 muestras por segundo, 0,513 pasos por segundo y 6,772e15 FLOPs totales. No se documenta el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal. El adaptador se entrega ya fusionado con los pesos del modelo, por lo que no es necesario cargarlo por separado.

## Capacidades

- Generacion de texto y respuesta a instrucciones en nigerian pidgin e ingles, con la plantilla de chat de Qwen.
- Preguntas y respuestas conversacionales (pipeline declarado: `question-answering`).
- Razonamiento basico y explicaciones sencillas, limitado por el tamano de 0,5B y por la ventana de 512 tokens.
- Soporte multilingue restringido a `pcm` y `en`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Atencion al cliente en nigerian pidgin: el modelo puede gestionar conversaciones de varios turnos en `pcm` con respuestas breves, aunque la ventana de 512 tokens limita el historial que se puede mantener en contexto.
- Traduccion y adaptacion de contenidos entre ingles y nigerian pidgin: util para localizar avisos, formularios o textos divulgativos a una lengua de bajos recursos.
- Asistentes educativos de bajo coste: explicaciones simples de conceptos en pidgin, desplegables en CPU o GPU de gama baja por el tamano reducido del modelo.
- Clasificacion y extraccion de informacion en textos en pidgin: tareas de etiquetado o respuesta a preguntas sobre documentos cortos.
- Prototipado de chatbots para comunidades locales: integracion mediante `transformers` o endpoints compatibles con text-generation-inference.
- Investigacion en NLP de bajos recursos: punto de partida para experimentos de fine-tuning adicional con LoRA sobre otras lenguas o dominios.
- Generacion de contenido divulgativo en redes sociales: borradores de mensajes cortos en pidgin con ajuste de temperatura para variar el estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamano del repositorio (2,5 GB) y el modelo base de 0,5B, cabe en GPUs consumer de gama media y en CPU con cuantizacion, pero no se documentan cifras concretas.
- GPU recomendadas: no disponibles; el modelo es lo suficientemente pequeno para ejecutarse en GPUs consumer como RTX 3060 o superiores, aunque no hay datos oficiales.
- Cabe en consumer GPU: si, previsiblemente en GPUs con 4-8 GB de VRAM, sin cifras oficiales publicadas.
- Opciones de despliegue: `transformers` (documentado en la model card), endpoints compatibles con text-generation-inference; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cyber-Maphian/qwen_speaks_pidgin_instruct | No disponible (base Qwen2.5-0.5B) | 512 tokens (SFT) | pcm, en | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B | 0,5B | Contexto amplio de Qwen2.5 (no detallado aqui) | Multilingue | Apache 2.0 | Hugging Face |
| Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt | No disponible (base Qwen2.5-0.5B) | No disponible | pcm, en | Apache 2.0 | Hugging Face |

La comparativa se limita a los modelos enlazados en la model card; no se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; al derivar de Qwen2.5-0.5B y de un dataset concreto de pidgin, puede heredar sesgos del modelo base y del corpus de entrenamiento.
- Riesgo de alucinacion: elevado por el tamano reducido (0,5B) y por el ajuste sobre un dataset especifico; no se han publicado evaluaciones de fidelidad.
- Limitaciones de contexto: la longitud maxima de secuencia usada en el entrenamiento es de 512 tokens, lo que restringe conversaciones largas y documentos extensos.
- Limitaciones de idioma: solo se declaran `pcm` y `en`; el rendimiento fuera de estas lenguas no esta evaluado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del dataset `rufatronics/mt5_nigerian_pidgin` y del modelo base Qwen2.5-0.5B.
- Caveats para produccion: no hay benchmarks publicados, el recuento de parametros del repositorio no esta verificado, el pipeline declarado es `question-answering` aunque el modelo es un causal LM instructivo, y no se documentan cuantizaciones ni soporte de tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Cyber-Maphian/qwen_speaks_pidgin_instruct
- Modelo base intermedio (continued pretraining): https://huggingface.co/Cyber-Maphian/qwen_2.5_0b_speakes_pidgin_cpt
- Modelo fundacional: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset de entrenamiento: https://huggingface.co/datasets/rufatronics/mt5_nigerian_pidgin
