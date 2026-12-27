# kingjones777/Qwen3.5-0.8B-ROCmFP4-GGUF

## Resumen

Qwen3.5-0.8B-ROCmFP4-GGUF es una cuantizacion comunitaria del modelo multimodal Qwen3.5-0.8B de Qwen, publicada por el usuario kingjones777. El repositorio ofrece cuatro variantes GGUF (mezclas de 4, 6 y 8 bits) construidas con los formatos propietarios ROCmFP4 y ROCmFPX, orientadas especificamente a GPUs AMD con arquitectura gfx1151 (Strix Halo, Ryzen AI MAX+ 395). El modelo base tiene 752.393.024 parametros y pipeline image-text-to-text, lo que implica soporte de entrada de imagen ademas de texto.

El problema que resuelve es la falta de cuantizaciones optimizadas para el stack ROCm en hardware AMD de consumo: los formatos ROCmFP4 y ROCmFPX estan disenados para GPUs AMD con escalas de dos niveles cada 32 pesos, algo que las herramientas GGUF estandar no generan. La relevancia actual radica en que permite ejecutar un modelo multimodal de menos de 1.000 millones de parametros con velocidades medidas de 138-171 tokens/s en un equipo de gama alta AMD, aunque con la restriccion critica de que requiere un fork especifico de llama.cpp.

El repositorio ocupa 3,0 GB e incluye un proyector multimodal `mmproj-BF16.gguf` de 0,21 GB necesario para la entrada de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer multimodal; el repositorio no detalla la arquitectura interna) |
| Parametros totales | 752.393.024 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (las mediciones se hicieron con `-c 4096`) |
| Tipos de cuantizacion | ROCmFP4 (4,5 bits), ROCmFPX 6 bits (6,5 bits), ROCmFPX 8 bits (8,25 bits), Q6_K (6,56 bits), Q8_0 (8,5 bits); cuatro variantes: Q4_0_ROCMFP4_COHERENT (5,22 bpp), Q6_0_ROCMFPX_AGENT (7,7 bpp), Q8_0_ROCMFPX (8,35 bpp), Q8_0_ROCMFPX_AGENT (8,44 bpp) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Qwen3.5-0.8B en la documentacion proporcionada, salvo que se trata de un modelo multimodal de pipeline image-text-to-text con embeddings atados (no existe tensor `output.weight`, lo que en la practica implica que la cabeza de salida comparte pesos con los embeddings de entrada). La cuantizacion es de tipo mixto: las capas feed-forward, de atencion y recurrentes se almacenan en ROCmFP4 (4,5 bits) o ROCmFPX (6,5 y 8,25 bits), mientras que los embeddings de entrada se mantienen en Q6_K o Q8_0 para proteger la cabeza de salida frente a degradaciones.

ROCmFP4 utiliza dos escalas por cada 32 pesos y esta disenado para GPUs AMD. Las cuantizaciones se generaron a partir del GGUF BF16 del Hub, sin reconversion intermedia. No se han publicado datos sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generacion de texto conversacional (el repositorio incluye el tag `conversational`).
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text, con proyector `mmproj-BF16.gguf`).
- Razonamiento con modo de pensamiento: la model card documenta etiquetas think y cadenas de razonamiento que, en algunos prompts, no terminan nunca.
- Ejecucion local en GPUs AMD Strix Halo mediante llama.cpp con soporte ROCmFPX.
- No se documentan capacidades de tool calling, function calling, agentes ni multilingues especificas.
- No se documentan capacidades de audio.

## Casos de uso

- Inferencia local en equipos con Ryzen AI MAX+ 395: el modelo se ejecuta integramente en la GPU gfx1151 con 128 GB de memoria unificada, a 138-171 tokens/s, ideal para prototipado offline sin depender de la nube.
- Analisis de imagenes con descripcion textual: gracias al proyector `mmproj-BF16.gguf` y al pipeline image-text-to-text, el modelo puede recibir una imagen y generar una descripcion o respuesta en texto, siempre con `-fa off` en llama.cpp.
- Chat conversacional de baja latencia: la variante Q4_0_ROCMFP4_COHERENT alcanza 171,38 tokens/s con solo 0,49 GB de pesos, adecuada para asistentes interactivos locales donde prima la velocidad.
- Experimentacion con cuantizaciones AMD: util para investigadores que necesitan evaluar el impacto de ROCmFP4 y ROCmFPX frente a Q8_0 en calidad y velocidad, con artefactos auditados por nombre de tensor.
- Prototipos educativos multimodales: un modelo de menos de 800 millones de parametros y menos de 1 GB en 4 bits permite demostrar tecnicas de vision-lenguaje en portatiles o mini-PCs.
- Evaluacion de fallos de razonamiento: la documentacion del repositorio identifica explicitamente un fallo de terminacion de la cadena de pensamiento en la version base; el modelo sirve como caso de estudio para estrategias de control de presupuesto de tokens en despliegues reales (manejo de `content: ""` y `finish_reason: "length"`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Si se documentan mediciones de velocidad en hardware AMD Strix Halo (Ryzen AI MAX+ 395, gfx1151, 128 GB unificados, `-ngl 999 -c 4096 -fa on -fit off`, 300 tokens, mediana de 3 ejecuciones tras descartar arranque):

| Fichero | ftype | Tamano | Decodificacion (tokens/s) | Correctitud (max_tokens 1024) |
|---|---:|---:|---:|---:|
| Qwen3.5-0.8B-Q4_0_ROCMFP4_COHERENT.gguf | 102 | 0,47 GiB | 171,38 | 2/3 |
| Qwen3.5-0.8B-Q6_0_ROCMFPX_AGENT.gguf | 114 | 0,68 GiB | 138,81 | 3/3 |
| Qwen3.5-0.8B-Q8_0_ROCMFPX.gguf | 111 | 0,74 GiB | 142,38 | 2/3 |
| Qwen3.5-0.8B-Q8_0_ROCMFPX_AGENT.gguf | 115 | 0,75 GiB | 142,30 | 2/3 |

La dispersion entre ejecuciones es inferior al 0,4 % (spread 1,001-1,004). El repositorio no incluye drafter MTP/EAGLE, por lo que la decodificacion especulativa no es posible. La variante Q6_0_ROCMFPX_AGENT se identifica en la model card como la peor opcion: es mas grande que la de 4 bits y mas lenta que la de 8 bits, y la mejora de aceptacion de borrador especulativo del recipe AGENT no aplica sin drafter.

## Requisitos de hardware

- VRAM estimada: entre 0,49 GB y 0,79 GB para los pesos GGUF, mas 0,21 GB del proyector multimodal BF16. En total, menos de 1,1 GB para pesos y proyector.
- GPU recomendadas: AMD Ryzen AI MAX+ 395 (Strix Halo, gfx1151) es el hardware objetivo validado. No hay datos de ejecucion en A100, H100 ni RTX 4090.
- Caben en GPU de consumo con soltura (por debajo de 2 GB en cualquier cuantizacion), pero requieren soporte de los tipos tensoriales ROCmFP4/ROCmFPX.
- Opciones de despliegue: exclusivamente mediante el fork de llama.cpp con soporte ROCmFPX (github.com/charlie12345/ROCmFPX). Los ficheros no cargan en llama.cpp estandar, Ollama ni LM Studio, segun advierte la propia model card.
- Latencia y throughput medidos: 171,38 tokens/s con la variante de 4 bits y 138,81-142,38 tokens/s con las de 6 y 8 bits en Strix Halo.
- Para entrada de imagen se debe desactivar el flash attention (`-fa off`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Compatibilidad de despliegue |
|---|---:|---|---|---|---|
| Qwen3.5-0.8B-ROCmFP4-GGUF (este) | 752,4 M | No disponible | ROCmFP4, ROCmFPX, Q6_K, Q8_0 | Apache-2.0 | Solo llama.cpp fork ROCmFPX |
| Qwen/Qwen3.5-0.8B (base, BF16) | 752,4 M | No disponible | BF16 | Apache-2.0 | Ecosistema estandar (transformers, vLLM, llama.cpp) |
| Cuantizaciones GGUF estandar de Qwen3.5-0.8B | 752,4 M | No disponible | Q4_0, Q8_0, etc. | Apache-2.0 | llama.cpp estandar, Ollama, LM Studio |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La ventaja diferencial de esta version es la velocidad en AMD Strix Halo con formatos optimizados para ROCm; la desventaja es la incompatibilidad con las herramientas GGUF generalistas.

## Limitaciones y advertencias

- El modelo puede no emitir nunca una respuesta final en ciertos prompts: se documenta un caso con la pregunta "How many days were there in the year 2024?" en el que 8000 tokens de presupuesto generaron 18.588 caracteres de razonamiento y ningun contenido final (`finish_reason: "length"`, `content: ""`). El comportamiento se reproduce en el BF16 original, no es dano de cuantizacion.
- Los clientes deben manejar explicitamente respuestas con contenido vacio y considerar limitar o desactivar la plantilla de pensamiento en consultas factuales cortas.
- Requiere un fork especifico de llama.cpp; no funciona en llama.cpp estandar, Ollama ni LM Studio.
- Los tipos tensoriales ROCmFP4/ROCmFPX no se reconocen en el Hub, por lo que la etiqueta de precision del repositorio puede mostrar un numero incorrecto.
- El modelo base tiene embeddings atados, por lo que `--output-tensor-type` es un no-op silencioso; la proteccion de la cabeza debe hacerse con `--token-embedding-type`.
- No se dispone de informacion sobre idiomas soportados, sesgos conocidos ni alucinacion fuera de los casos documentados.
- Licencia Apache-2.0 permisiva para uso comercial, pero la model card del modelo base (no analizada aqui) podria anadir restricciones adicionales que conviene verificar.
- La variante Q6_0_ROCMFPX_AGENT es redundante y peor rendimiento que la de 8 bits, segun la propia documentacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kingjones777/Qwen3.5-0.8B-ROCmFP4-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Fork ROCmFPX de llama.cpp: https://github.com/charlie12345/ROCmFPX
- No se han encontrado otros enlaces (papers, blogs, demos) en la informacion proporcionada.
