# azemel/Qwen3.5-2B-GGUF-4bit

## Resumen

`azemel/Qwen3.5-2B-GGUF-4bit` es una cuantización en formato GGUF (4 y 8 bits) de la parte textual del modelo `Qwen/Qwen3.5-2B`, publicada por el usuario azemel para su uso con llama.cpp y despliegue on-device. No es un modelo entrenado desde cero: es una conversión derivada del modelo base de Qwen, con licencia Apache 2.0 y 1.881.825.088 parámetros de pesos según los metadatos del Hub.

La conversión elimina la entrada de imagen y la cabeza de predicción multi-token, de modo que el modelo resultante es estrictamente text-generation. Emplea selección de pesos con GPTQ en grupos de 64, lo que permite reutilizar escalas de `Q4_0` y `Q8_0` (una escala por cada 32 pesos) sin una segunda ronda de redondeo. El repositorio ocupa 1,6 GB.

Su relevancia práctica es acotada pero concreta: ofrece una vía para ejecutar un modelo de 2B con cuantización 4/8 bits en hardware móvil, con cifras medidas de 8,5 tokens por segundo en un SoC Snapdragon SM6850 a cuatro hilos y un consumo de memoria de hasta 1,9 GB. La información disponible se limita a los metadatos del Hub y a la model card; no hay datos de benchmarks de rendimiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-2B; la cuantización conserva FFN, atención q/k/v/output y atención lineal qkv) |
| Parametros totales | 1.881.825.088 según metadatos del Hub |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF `Q4_0`, `Q8_0` y `F32` mezclados; selección de pesos con GPTQ en grupos de 64 |
| Idiomas soportados | en, pl, ru (declarados en el Hub y en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (librería `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La model card no documenta el entrenamiento del modelo base. Lo que sí describe es el proceso de cuantización aplicado: los pesos originales se seleccionan con GPTQ (arXiv:2210.17323) en grupos de 64 con una escala por grupo, y como `Q4_0` y `Q8_0` usan una escala por cada 32 pesos, cada escala se replica dos veces y los códigos se copian sin redondear de nuevo. La asignación de tipos es la siguiente:

| Parte | Tipo |
|---|---|
| `ffn_gate`, `ffn_up`, atención q/k/v/output, atención lineal qkv | Q4_0 |
| `ffn_down`, salida y gate de atención lineal, tabla de tokens | Q8_0 |
| normas, convoluciones y otros pesos pequeños | F32 (desde float16) |

Un grupo de ceros recibe la escala 2^-14 con códigos a cero; en el archivo Core ML, ese grupo tiene escala 0. El repo corresponde solo a la parte textual: no incluye entrada de imagen ni cabeza de predicción multi-token, y el autor señala que aún no hay adaptadores de traducción para este tamaño (los del 0.8B no encajan). No se indica si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto y conversación (pipeline `text-generation`, tag `conversational`).
- Traducción sin adaptador entre inglés, polaco y ruso, con calidad medida con chrF en frases de Tatoeba.
- Inferencia en llama.cpp sobre procesador y sobre dispositivos móviles Android (tags `android`, `on-device`).
- Cuantización 4/8 bits mixta con `Q4_0`, `Q8_0` y `F32`.
- Sin visión: la entrada de imagen se ha eliminado expresamente.
- Sin cabeza de predicción multi-token.
- Tool calling, agentes, razonamiento multi-paso, matemáticas y modo «thinking» no aparecen documentados en la información disponible.

## Casos de uso

- Traducción local en escritorio y móvil: usar el modelo con llama.cpp para traducir frases entre inglés, polaco y ruso sin conexión, aprovechando los valores de chrF medidos (49,0-77,6 según dirección) y el despliegue en Android.
- Asistente de escritura en Android: integrar el GGUF en una aplicación nativa mediante llama.cpp para generar texto breve en el dispositivo, con 8,5 tokens/s en Snapdragon SM6850 y un techo de memoria de 1,9 GB.
- Prototipado rápido de aplicaciones conversacionales en local: disponer de un modelo de 1,6 GB en el repo para pruebas de prompts y flujos de chat sin servidor GPU.
- Evaluación de cuantizaciones: usar el archivo como referencia para medir el impacto de `Q4_0`/`Q8_0` frente al modelo original en PyTorch, replicando la metodología de chrF de la model card.
- Extracción de texto y resumen de documentos en entornos aislados: ejecutar en máquinas sin GPU un pipeline de generación corta con llama.cpp como backend.
- Pruebas en CI de aplicaciones móviles basadas en llama.cpp: validar carga de pesos, consumo de memoria y velocidad en un perfil dado (cuatro hilos) antes de publicar builds.
- Experimentación con la arquitectura Qwen3.5 en un entorno limitado: cargar este archivo para comparar la parte textual frente a la versión completa con visión y multiplicación de tokens.

## Benchmarks y rendimiento

El autor publica una única medición de calidad como traductor, sin adaptador, con chrF de frase media en llama.cpp b13805 sobre procesador, con 50 frases de Tatoeba por dirección, comparado contra el modelo original en PyTorch. La propia ficha advierte de que la incertidumbre de una muestra tan pequeña es de varios puntos.

| Direccion | Este archivo | Original |
|---|---:|---:|
| Inglés a polaco | 49,0 | 51,1 |
| Polaco a inglés | 58,3 | 61,9 |
| Ruso a polaco | 56,0 | 53,8 |
| Polaco a ruso | 61,0 | 59,4 |
| Inglés a ruso | 59,6 | 62,0 |
| Ruso a inglés | 77,6 | 75,1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de rendimiento general en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 1,6 GB; la model card indica 1,56 GB para el archivo GGUF de 4 bits.
- Memoria máxima medida: hasta 1,9 GB en un teléfono con Snapdragon SM6850.
- Rendimiento medido: 8,5 tokens por segundo con cuatro hilos en el procesador de ese mismo teléfono.
- Peso mixto `Q4_0`/`Q8_0` más `F32` en normas y convoluciones, lo que exige poco más que el tamaño del archivo en RAM durante la carga.
- Opciones de despliegue: llama.cpp (versión de referencia b13805) y el ecosistema GGUF; también existe un archivo CoreML 4 bits del mismo autor con iguales números.
- No se documentan requisitos de VRAM para GPU ni throughput en A100, H100 o RTX 4090; por tamaño, cabe en GPUs de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| azemel/Qwen3.5-2B-GGUF-4bit | 1.881.825.088 | GGUF, Q4_0/Q8_0/F32 | en, pl, ru | apache-2.0 | Solo texto, sin adaptadores de traducción |
| Qwen/Qwen3.5-2B | no disponible | safetensors (repo original) | no disponible en esta ficha | apache-2.0 | Modelo base; incluye visión y cabeza multi-token |
| azemel/Qwen3.5-2B-CoreML-4bit | no disponible | Core ML | en, pl, ru (según el autor) | apache-2.0 | Mismos números de calidad; plataforma Apple |

No se dispone de datos para comparar rendimiento frente a otros modelos de 2B en esta información.

## Limitaciones y advertencias

- El autor documenta errores gramaticales y palabras inventadas, especialmente en polaco.
- Las demás tareas e idiomas no se comprobaron; la calidad medida se limita a traducción de frases cortas.
- La entrada de imagen y la cabeza de predicción multi-token han sido eliminadas: el modelo no es multimodal.
- No hay adaptadores de traducción para este tamaño todavía; los del 0.8B no son compatibles.
- No está afiliado ni respaldado por el equipo de Qwen.
- La licencia declarada es Apache 2.0 en el Hub, pero se recomienda verificar los términos del modelo base antes de uso comercial.
- Riesgo de alucinación no cuantificado; no hay benchmarks generales publicados.
- Las mediciones de chrF provienen de 50 frases por dirección, con una incertidumbre de varios puntos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/azemel/Qwen3.5-2B-GGUF-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Versión Core ML 4 bits del mismo autor: https://huggingface.co/azemel/Qwen3.5-2B-CoreML-4bit
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Paper de GPTQ: https://arxiv.org/abs/2210.17323
