# mradermacher/gemma4-e4b-vi-unslop-i1-GGUF

## Resumen

`mradermacher/gemma4-e4b-vi-unslop-i1-GGUF` es un repositorio de cuantizaciones GGUF generadas por mradermacher a partir del modelo base `manh231/gemma4-e4b-vi-unslop`, un ajuste fino de la familia Gemma 2 de Google etiquetado como `gemma2` en los metadatos. El modelo base tiene 7.518.069.290 parametros (aproximadamente 7.500 millones) y esta orientado a generacion de texto conversacional, con soporte declarado para transformers, text-generation-inference y llama.cpp a traves de los ficheros GGUF.

El repositorio ofrece una bateria amplia de cuantizaciones con calibracion imatrix (prefijo `i1-`), desde IQ1_S de 3,4 GB hasta Q6_K de 6,3 GB, lo que permite desplegar el modelo en hardware muy diverso, desde GPUs de consumo con 8 GB de VRAM hasta estaciones de trabajo. La licencia declarada es Apache 2.0 y el modelo base es un ajuste fino comunitario sobre Gemma 2, lo que resulta relevante para quienes necesitan ejecutar modelos de ~7B en local con cuantizacion agresiva y sin depender de infraestructura en la nube.

La informacion disponible sobre el ajuste fino concreto (`vi-unslop`, presumiblemente entrenado con Unsloth) es escasa: la model card del repositorio de cuantizacion no documenta el dataset, el proceso de entrenamiento ni resultados de evaluacion, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Gemma 2 (etiqueta `gemma2` en metadatos) |
| Parametros totales | 7.518.069.290 (~7,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K_S, Q2_K, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, IQ4_NL, Q4_0, Q4_K_S, Q4_K_M, Q4_1, Q5_K_S, Q5_K_M, Q6_K (todas con calibracion imatrix `i1`) |
| Idiomas soportados | Ingles declarado en la model card (`language: en`); el resto no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones) y safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 2, una arquitectura transformer decoder-only con atencion por ventanas deslizantes y atencion global alternada, disenada por Google para modelos de tamano medio. El repositorio aqui descrito no contiene pesos en precision completa, sino cuantizaciones GGUF generadas con el metodo imatrix de llama.cpp, que usa estadisticas de importancia de activaciones para reducir el error de cuantizacion en bit widths bajos.

El ajuste fino `gemma4-e4b-vi-unslop` fue realizado por el usuario `manh231` y, por la etiqueta `unsloth`, presumiblemente con la libreria Unsloth de entrenamiento eficiente. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni hiperparametros. Tampoco hay documentacion sobre innovaciones tecnicas especificas del ajuste. El sufijo `i1` en los ficheros indica cuantizacion con imatrix en la convencion de mradermacher.

## Capacidades

- Generacion de texto conversacional en ingles, segun la etiqueta `conversational` y el idioma declarado.
- Razonamiento y generacion de codigo heredados del modelo base Gemma 2 (capacidades no verificadas en este ajuste concreto).
- Compatibilidad con endpoints de text-generation-inference y con el ecosistema llama.cpp/Ollama gracias al formato GGUF.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; el resto no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en ingles: el modelo puede ejecutarse en una GPU de consumo con cuantizaciones Q4_K_M (5,4 GB) o Q5_K_M (5,9 GB), ofreciendo respuestas de un modelo de ~7,5B sin coste de API ni envio de datos a terceros.
- Prototipado rapido de aplicaciones de chat: con IQ3_M (4,8 GB) o Q4_K_S (5,3 GB) se puede levantar un servidor llama.cpp u Ollama en una maquina de desarrollo y validar flujos conversacionales antes de escalar a modelos mayores.
- Despliegue en entornos con VRAM limitada: las variantes IQ2_M (3,9 GB) e IQ3_XXS (4,1 GB) permiten ejecutar el modelo en GPUs de 6-8 GB o incluso en CPU con suficiente RAM, a costa de perdida de calidad.
- Evaluacion de ajustes finos comunitarios: investigadores que quieran comparar el efecto del ajuste `vi-unslop` frente al Gemma 2 original pueden usar estas cuantizaciones para pruebas de calidad percibida sin necesidad de descargar pesos completos.
- Generacion de texto por lotes en local: con Q4_K_M o Q5_K_M y llama.cpp se pueden procesar lotes de prompts en una unica GPU de 12-16 GB para tareas de resumen, clasificacion o reescritura en ingles.
- Integracion en pipelines de text-generation-inference: la etiqueta `endpoints_compatible` sugiere que el modelo puede servirse detras de una API compatible con TGI, util para entornos que ya usan ese stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto): entre 3,4 GB (IQ1_S) y 6,3 GB (Q6_K); para Q4_K_M, aproximadamente 5,4 GB de pesos mas KV cache.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090, A10, L4 o superiores para cuantizaciones Q4-Q6 con contexto comodo; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) admiten IQ3/IQ4 con contexto reducido.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con cuantizaciones IQ3/IQ4; en 6 GB solo con IQ2/IQ3_XXS y contexto corto.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-inference (etiqueta `endpoints_compatible`), y servidores compatibles con GGUF como llama-cpp-python o LM Studio.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Nota: el repositorio ocupa 111,7 GB en total porque incluye todas las cuantizaciones; en la practica solo se descarga el fichero GGUF deseado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| mradermacher/gemma4-e4b-vi-unslop-i1-GGUF | ~7,5B | No disponible | Apache 2.0 | GGUF (i1) | Ajuste fino comunitario de Gemma 2 con cuantizacion imatrix |
| google/gemma-2-9b-it | ~9B | No disponible en esta ficha | Gemma Terms of Use | safetensors, GGUF (comunidad) | Modelo oficial de Google; licencia distinta a Apache 2.0 |
| mradermacher/gemma4-e4b-vi-unslop-GGUF | ~7,5B | No disponible | Apache 2.0 | GGUF (estaticas) | Mismo modelo base con cuantizaciones sin imatrix |
| manh231/gemma4-e4b-vi-unslop | ~7,5B | No disponible | Apache 2.0 | safetensors | Modelo base sin cuantizar del que derivan estas GGUF |

La comparativa con modelos de terceros de tamano similar (por ejemplo, Mistral 7B o Llama 3 8B) no se incluye porque no hay datos de rendimiento del ajuste `vi-unslop` en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Gemma 2 y de un ajuste fino comunitario, es esperable heredar sesgos del modelo base y del dataset de ajuste, pero no hay evidencia publicada aqui.
- Riesgo de alucinacion: no cuantificado; los modelos de ~7B presentan riesgo notable en tareas factuales y de razonamiento largo.
- Limitaciones de contexto o idioma: solo ingles declarado; el contexto maximo no se especifica en la informacion proporcionada.
- Restricciones de licencia: la licencia del repositorio es Apache 2.0, pero el modelo base es un ajuste de Gemma 2, cuyos terminos originales de Google pueden aplicar al uso comercial; conviene revisar los terminos de Gemma antes de desplegar en produccion.
- Las cuantizaciones IQ1 e IQ2 degradan notablemente la calidad; la propia model card las etiqueta como "for the desperate" o "very low quality".
- El repositorio no incluye documentacion sobre el proceso de ajuste ni evaluaciones; no se recomienda su uso en produccion sin validacion propia.
- El sufijo `vi` en el nombre sugiere un ajuste orientado a vietnamita, pero la model card solo declara ingles; la calidad en vietnamita no esta documentada.
- La fecha de creacion (2026-12-09) y actualizacion (2026-12-18) son posteriores a la mayoria de referencias conocidas de Gemma 2; verificar la procedencia del modelo base antes de confiar en el.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-i1-GGUF
- Modelo base: https://huggingface.co/manh231/gemma4-e4b-vi-unslop
- Cuantizaciones estaticas: https://huggingface.co/mradermacher/gemma4-e4b-vi-unslop-GGUF
- Pagina de descargas de mradermacher: https://hf.tst.eu/model#gemma4-e4b-vi-unslop-i1-GGUF
- Guia de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica de calidad de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre cuantizaciones: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Preguntas frecuentes y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests
