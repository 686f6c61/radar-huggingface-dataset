# kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF

## Resumen

Ling-3.2-air-ROCmFP4-STRIX-GGUF es una cuantizacion de 4 bits del modelo inclusionAI/Ling-3.2-air, un mixture-of-experts de 124.000 millones de parametros (127.486.405.600 segun los metadatos del Hub) con 5,5.000 millones de parametros activos por token, capacidad de vision y 262.144 tokens de contexto. La publica el usuario kingjones777 y esta optimizada especificamente para las GPU integradas AMD Strix Halo (gfx1151), que equipan los Ryzen AI Max+ 395 con hasta 128 GB de memoria unificada.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 124.000 millones de parametros en hardware de consumo de gama alta, algo imposible en FP16 o BF16 (que requeririan del orden de 248 GB), gracias a una cuantizacion de aproximadamente 4,38 bits por peso que reduce el peso del archivo principal a 69,81 GB. Ademas, el autor publica mediciones reales de rendimiento sobre el chip objetivo: 597,3 tok/s de procesamiento de prompt y 44,7 tok/s de generacion.

La cuantizacion emplea el formato ROCmFP4, orientado a GPU AMD, junto con mezcla de precisiones: cabezas de salida y embeddings en Q6_K, el bloque de prediccion multi-token en Q8_0 y routers y convoluciones en FP32. El modelo se sirve con el runtime Super Roc (receta tuned) desde la version 0.25.0 y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bailingmoe3 (MoE con atencion lineal KDA + atencion multi-cabeza latente) |
| Parametros totales | 127.486.405.600 (124,000 millones aproximados; 127,49.000 millones segun metadatos) |
| Parametros activos | 5.500 millones por token (8 de 512 expertos + 1 experto compartido) |
| Longitud de contexto | 262.144 tokens (configurado a 32.768 en el comando de ejemplo) |
| Tipos de cuantizacion | ROCmFP4 (4,25-4,5 bpw), Q6_K, Q8_0, FP32 (4,38 bits por peso en promedio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safe tensors no disponible; proyector de vision GGUF BF16) |

## Arquitectura y entrenamiento

El modelo base utiliza la arquitectura `bailingmoe3`, la misma familia que Ling-3.0-flash. Consta de 42 capas organizadas en grupos de seis: cinco capas de atencion lineal KDA seguidas de una capa de atencion multi-cabeza latente (MLA). Las dos primeras capas son densas. El bloque MoE tiene 512 expertos, de los que se activan 8 por token, mas un experto compartido. El vocabulario es de 157.184 tokens. Incluye ademas una capa de prediccion multi-token (MTP) que puede usarse para decodificacion especulativa.

El repositorio no documenta detalles del entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es el proceso de cuantizacion: la receta `superroc-quant` STRIX parte del modelo en BF16 y emplea la matriz de importancia publicada en bartowski/Ling-3.2-air-GGUF. La salida y los embeddings se guardan en Q6_K, el bloque MTP en Q8_0 y los routers y pesos de convolucion en FP32, con el resto de pesos (expertos, atencion, capas recurrentes, expertos compartidos, capas feed-forward) en ROCmFP4.

## Capacidades

- Generacion de texto y razonamiento conversacional en entradas multimodales de texto e imagen.
- Comprension de imagenes (pipeline image-text-to-text) mediante el proyector de vision `mmproj-Ling-3.2-air-bf16.gguf`.
- Soporte de tool calling automatico: en las pruebas del autor, 6 de 6 llamadas con herramienta esperada fueron correctas.
- Soporte multilingue no disponible (no se declaran idiomas en los metadatos).
- Capa de prediccion multi-token (MTP) integrada en el archivo para decodificacion especulativa, aunque en las pruebas del autor empeorio la velocidad de generacion (37,5 frente a 44,7 tok/s).
- Contexto largo: el modelo declara 262.144 tokens; el comando de servicio de ejemplo usa 32.768.

## Casos de uso

- Asistente de analisis documental con contexto largo: procesar documentos tecnicos de decenas de miles de tokens en una sola pasada gracias a la ventana declarada de 262.144 tokens, siempre dentro de la plantilla de chat del modelo.
- Preguntas y respuestas sobre imagenes: el proyector de vision permite integrar capturas, diagramas o documentos escaneados en flujos conversacionales con turnos de seguimiento.
- Agente con tool calling en local: las seis llamadas correctas sobre seis esperadas en las pruebas del autor permiten usar el modelo como backend de agentes sobre hardware de consumo AMD.
- Despliegue de IA generativa en estacion de trabajo personal: un Ryzen AI Max+ 395 con 128 GB de memoria unificada puede servir el modelo con Super Roc a una unica peticion, con 597,3 tok/s de prompt y 44,7 tok/s de generacion en prompts cortos.
- Generacion de codigo local: el autor mide 42,8 tok/s de media en generacion de codigo (rango 42,8-42,9) con seis prompts de hasta 256 tokens.
- Servidor compatible con endpoints desde una maquina AMD: el comando `superroc serve` expone el modelo con `--served-model-name ling-3.2-air`, activado mediante la etiqueta `endpoints_compatible`.
- Evaluacion e investigacion de cuantizacion: el repositorio documenta perplexidad (5,8808 para ROCmFP4 frente a 5,8345 para Q4_0 stock sobre un documento de 11.467 tokens), lo que sirve como referencia para estudios de calidad por bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de evaluacion estandard (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de velocidad y fidelity de cuantizacion:

| Medicion | ROCmFP4 STRIX | Q4_0 stock |
|---|---|---|
| Procesamiento de prompt, 1.641 tokens | 597,3 tok/s | 612,5 tok/s |
| Procesamiento de prompt, 13.837 tokens | 534,5 tok/s | 563,1 tok/s |
| Procesamiento de prompt, 27.727 tokens | 463,3 tok/s | 483,8 tok/s |
| Generacion tras los prompts (hasta 256 tokens) | 44,7 / 39,1 / 36,0 tok/s | 36,1 / 32,5 / 30,2 tok/s |
| Generacion de codigo, 6 prompts, media (rango) | 42,8 tok/s (42,8-42,9) | 34,8 tok/s (34,7-34,8) |
| Tool calls con herramienta esperada, correctos | 6/6 | 6/6 |
| Perplexidad en documento tecnico de 11.467 tokens | 5,8808 | 5,8345 |

Hardware de medicion: AMD Ryzen AI Max+ 395 (Radeon 8060S, gfx1151), 128 GB, ROCm 7.2.4, Super Roc 0.25.0, una peticion a la vez, temperatura 0 y cache de prompt en frio.

## Requisitos de hardware

- El archivo principal ocupa 69,81 GB y el proyector de vision 0,88 GB; el repositorio completo suma 70,7 GB.
- GPU objetivo: AMD Ryzen AI Max+ 395 con GPU integrada Radeon 8060S (gfx1151). Con 128 GB de memoria unificada el modelo cabe entero en memoria.
- Otras GPU AMD: existe una build de vista previa (AMD Preview 1) para RDNA 3 (gfx1100, gfx1101, gfx1102, gfx1103), otras RDNA 3.5 (gfx1150, gfx1152) y RDNA 4 (gfx1200, gfx1201). Sin velocidades publicadas para esos chips.
- En GPU con menos memoria que el modelo, parte de las capas se pueden mantener en memoria del sistema, con velocidad reducida.
- GPU NVIDIA de consumo: no se publican requisitos ni pruebas; con RTX 4090 (24 GB) no cabe en una unica tarjeta.
- Opciones de despliegue: Super Roc (runtime probado, release 0.25.0); otros runtimes no se han probado con estos archivos.
- Latencia y throughput medidos en Strix Halo: 597,3 tok/s de prompt a 1.641 tokens, 44,7 tok/s de generacion maxima y 36,0 tok/s tras un prompt de 27.727 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|---|
| Ling-3.2-air-ROCmFP4-STRIX-GGUF | 127,49.000 millones | 5.500 millones | 262.144 | MIT | GGUF (ROCmFP4) | Repo principal |
| Ling-3.2-air (stock Q4_0 GGUF, misma familia) | 127,49.000 millones | 5.500 millones | 262.144 | MIT | GGUF (Q4_0) | Repo de comparacion del mismo autor |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | no disponible | comparte familia bailingmoe3 |
| inclusionAI/Ling-3.2-air (BF16 base) | 127,49.000 millones | 5.500 millones | 262.144 | MIT | safetensors | Modelo base |

En la comparativa, el archivo ROCmFP4 obtiene mayor velocidad de generacion que el Q4_0 stock (44,7 frente a 36,1 tok/s en el prompt corto) con una perplexidad marginalmente superior (5,8808 frente a 5,8345). No hay datos publicados de comparativas frente a otros modelos de referencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el repositorio no documenta analisis de sesgo.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- En lecturas largas de texto sin la plantilla de chat, ambos archivos pierden precision por encima de unos 7.000 tokens de lectura unica (puntuacion por ventanas independientes de 512 tokens: 12,37 frente a 12,54). Se recomienda usar siempre la plantilla de chat para entradas largas.
- Tool calling forzado no aplicado en esta familia: con `tool_choice: "required"` o funcion nombrada, si el modelo responde sin herramienta el servidor devuelve HTTP 502 con `tool_choice_unsatisfied`.
- La decodificacion especulativa con la capa MTP del propio modelo (`--speculative mtp -d 1`) ralentiza la generacion en Strix Halo (37,5 frente a 44,7 tok/s), por lo que el comando de servicio recomendado no la activa.
- Los archivos estan probados unicamente con Super Roc desde la release 0.25.0; no se garantiza compatibilidad con llama.cpp, Ollama, vLLM u otros runtimes.
- Las etiquetas de precision de Hugging Face pueden mostrar un valor distinto al real porque el Hub no reconoce aun los tipos de tensor ROCmFP4; los numeros de precision citados se leen directamente de las cabeceras de los archivos.
- El rendimiento en otras GPU AMD se ha marcado como vista previa y sin mediciones publicadas.
- La licencia MIT permite uso comercial, pero los archivos solo tienen garantia funcional en el hardware y runtime indicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kingjones777/Ling-3.2-air-ROCmFP4-STRIX-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Repositorio con matriz de importancia: https://huggingface.co/bartowski/Ling-3.2-air-GGUF
- Runtime Super Roc: https://github.com/kingjones30/superroc
- Release Super Roc 0.25.0: https://github.com/kingjones30/superroc/releases/tag/v0.25.0
- Build de vista previa AMD Preview 1: https://github.com/kingjones30/superroc/releases/tag/amd-preview-1
- Issues de compatibilidad AMD: https://github.com/kingjones30/superroc/issues/4
