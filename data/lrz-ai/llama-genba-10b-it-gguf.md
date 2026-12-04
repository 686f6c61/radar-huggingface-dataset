# LRZ-ai/Llama-GENBA-10B-it-GGUF

## Resumen

Llama-GENBA-10B-it es un modelo de lenguaje de aproximadamente 10.000 millones de parametros, ajustado por instrucciones, desarrollado por LRZ-ai (Leibniz Supercomputing Centre). Es un modelo trilingue centrado en aleman, bavaro y ingles, construido sobre Llama-GENBA-10B-base y entrenado mediante ajuste supervisado de instrucciones. Resuelve la necesidad de un modelo abierto con cobertura real del aleman y de una variedad dialectal (el bavaro) habitualmente infrarepresentada en los corpus de entrenamiento.

El repositorio que nos ocupa contiene unicamente las versiones cuantizadas en formato GGUF para inferencia local con llama.cpp, no el checkpoint original de Hugging Face. La arquitectura es un transformer decoder-only de tipo Llama con 40 capas, hidden size de 4.096, 32 cabezas de atencion y 8 cabezas clave-valor (GQA), con un vocabulario de 153.853 tokens y una ventana de contexto de 8.192 tokens.

Es relevante por tres motivos: es una distribucion de investigacion de un modelo trilingue poco comun, incluye una correccion del tokenizador Unicode que afecta a caracteres alemanes como las dieresis y la ß, y documenta explicitamente una limitacion de paridad de tokenizacion entre Hugging Face y llama.cpp. El articulo asociado es arXiv:2509.05668.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only causal, basada en Llama |
| Parametros totales | 9.984.847.936 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens en total |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M |
| Idiomas soportados | aleman (de), bavaro (bar), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); el checkpoint original en safetensors no se distribuye en este repo |

Detalles adicionales de arquitectura: 40 capas de transformer, hidden size 4.096, tamano feed-forward 14.336, 32 cabezas de atencion, 8 cabezas clave-valor, vocabulario de 153.853 tokens, RoPE con receta estilo Llama-3 y base 500.000. El contexto original de entrenamiento es 8.192.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only causal de tipo Llama, con atencion de consultas agrupadas (GQA, 32 cabezas de atencion y 8 cabezas clave-valor), lo que reduce el coste de la cache KV frente a atencion multi-cabeza completa. Usa RoPE con la receta de Llama-3 y base 500.000. El post-entrenamiento consistio en ajuste supervisado de instrucciones (supervised instruction tuning); la model card no menciona RLHF ni DPO.

Un detalle tecnico relevante: el checkpoint original de Hugging Face serializa los pesos en FP32 aunque su configuracion declara BF16. Los autores convirtieron esos pesos FP32 a F16 para generar el GGUF F16 y verificaron el resultado contra el checkpoint fuente. La etiqueta "F16" describe el almacenamiento de tensores en GGUF, no la acumulacion en tiempo de ejecucion. Las cuantizaciones GGUF se crearon despues de la publicacion del articulo y no estan evaluadas en el. La receta Q4_K_M contiene 241 tensores Q4_K, 41 tensores Q6_K y 82 tensores F32.

## Capacidades

- Generacion de texto conversacional en aleman, bavaro e ingles, con plantilla de chat embebida en cada archivo GGUF.
- Ajuste por instrucciones: responde a peticiones directas de usuario en modo single-turn o interactivo.
- Capacidad multilingue trilingue con enfasis en aleman estandar y en la variedad dialectal bavara.
- Manejo correcto de caracteres Unicode alemanes (dieresis, ß, terminos como "Ministerpräsident") sin caracteres de reemplazo U+FFFD, gracias a la correccion del tokenizador incluida en esta release.
- Inferencia local via llama.cpp con plantilla de chat automatica (delimitadores de rol, marcadores de fin de turno y prefijo de generacion del asistente).
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistencia conversacional en aleman para atencion al cliente: el modelo gestiona dialogos multi-turno dentro de su ventana de 8.192 tokens, adecuada para conversaciones de soporte de longitud moderada con historial incluido.
- Procesamiento de texto en bavaro: traduccion, resumen o normalizacion de contenido dialectal bavaro hacia aleman estandar, un caso poco cubierto por modelos generalistas.
- Generacion aumentada por recuperacion (RAG) sobre documentacion en aleman: con 8.192 tokens de contexto puede incorporar varios fragmentos recuperados junto con la pregunta del usuario en una sola llamada.
- Despliegue en hardware de consumo: la variante Q4_K_M (5,69 GiB en disco) permite ejecucion local en equipos con GPU de gama alta de consumo o incluso CPU, para prototipos y demos.
- Investigacion linguistica sobre variedades dialectales: evaluacion comparativa de competencia en bavaro frente a aleman estandar, usando las distintas precisiones (F16, Q8_0, Q4_K_M) para medir sensibilidad a la cuantizacion.
- Generacion de contenido editorial en aleman en entornos con requisitos de privacidad: al ejecutarse localmente con llama.cpp, los datos no salen del equipo, lo que encaja en flujos con datos sensibles.
- Referencia de precision para validacion de pipelines: el archivo F16 sirve como referencia numerica frente a la cual comparar salidas de Q8_0 y Q4_K_M en pruebas de regresion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las cuantizaciones GGUF se crearon despues del articulo y no fueron evaluadas en el, y que Q4_K_M mostro regresiones factuales documentadas en pruebas dirigidas, sin aportar cifras.

## Requisitos de hardware

- VRAM estimada: los tamanos en disco son F16 18,61 GiB, Q8_0 9,89 GiB y Q4_K_M 5,69 GiB. No son requisitos de memoria GPU; el consumo real depende de la longitud de contexto, la precision de la cache KV, el backend y el offloading CPU/GPU.
- Con contexto completo de 8.192 tokens y cache KV en F16, la memoria adicional sobre los pesos puede ser significativa dado el modelo de 40 capas con 8 cabezas KV; conviene reservar margen sobre el tamano del archivo.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, F16 y Q8_0 requieren GPUs de datacenter (A100, H100) o varias GPU; Q4_K_M puede caber en GPUs de consumo de gama alta con VRAM suficiente, aunque no se confirma en la model card.
- Opciones de despliegue: llama.cpp (llama-cli y frontends compatibles). No se documentan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria ni datos de rendimiento que permitan establecer una comparativa fundamentada.

## Limitaciones y advertencias

- Es una distribucion experimental orientada a investigacion; no se presenta como modelo listo para produccion.
- Puede producir hechos incorrectos, como otros modelos generativos; la model card lo advierte explicitamente.
- Las variantes cuantizadas pueden divergir del F16. Q4_K_M mostro mayor variacion numerica y de respuestas, con regresiones factuales documentadas en pruebas dirigidas; no debe asumirse equivalente en calidad al F16.
- Limitacion de paridad de tokenizacion: el tokenizador nativo de llama.cpp no reproduce todas las coincidencias solapadas de AddedToken de Hugging Face. Hugging Face selecciona la coincidencia que empieza antes; llama.cpp puede seleccionar un token mas largo que empieza despues. El mismo prompt puede producir IDs de token y texto generado distintos entre ambos runtimes. Para tokenizacion de referencia exacta hay que usar el tokenizador de Hugging Face. Esta release no incluye un parche de llama.cpp.
- Contexto limitado a 8.192 tokens en total (prompt mas generacion); hay que mantener la suma dentro de ese limite.
- No se debe anadir un segundo token BOS ni concatenar manualmente cabeceras de chat cuando el runtime ya aplica la plantilla embebida.
- Diferentes revisiones de llama.cpp y frontends de terceros pueden mostrar comportamientos distintos de linea de comandos o de plantilla de chat.
- Cobertura linguistica restringida a aleman, bavaro e ingles; el rendimiento fuera de estos idiomas no esta documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar antes de cualquier despliegue productivo.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/LRZ-ai/Llama-GENBA-10B-it-GGUF
- Articulo: Llama-GENBA-10B: A Trilingual Large Language Model for German, English and Bavarian — https://arxiv.org/abs/2509.05668
- Checkpoint original de referencia: no disponible en la informacion proporcionada (la model card remite al release principal de Hugging Face de Llama-GENBA-10B-IT sin enlace explicito)
- Repositorio llama.cpp: no disponible en la informacion proporcionada
- Demos: no disponible
