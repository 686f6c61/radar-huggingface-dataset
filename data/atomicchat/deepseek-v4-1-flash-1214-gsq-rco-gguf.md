# AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214 es un modelo de lenguaje multimodal (texto e imagen) de tipo mixture-of-experts (MoE) desarrollado por DeepSeek, publicado en el Hub como `deepseek-ai/DeepSeek-V4.1-Flash-1214`. Esta ficha cubre la cuantizacion GGUF realizada por AtomicChat bajo el esquema propio GSQ-RCO, orientada a ejecucion local con llama.cpp y con la aplicacion Atomic Chat. El pipeline declarado es image-text-to-text, e incluye un proyector de vision separado en BF16 y un modelo borrador (DSpark) para decodificacion especulativa, ambos opcionales.

Los pesos completos del modelo base suman 748.494.643.824 parametros segun los metadatos del Hub, y el repositorio GGUF ocupa 902,1 GB en total, repartido en varias carpetas de cuantizacion de 7 shards cada una. Las build publicadas van desde 222,88 GB (IQ2_XXS con tabla Engram Q3_K) hasta 303,70 GB (Q2_K-Fast con Engram IQ4_NL), con precisiones globales declaradas entre 2,382 y 3,246 bits por peso.

Su relevancia para desarrolladores e investigadores radica en que permite ejecutar un MoE multimodal de ~748 B parametros en hardware local de alta gama (el autor reporta pruebas en 8 x A100 80 GB) manteniendo una tasa de coincidencia top-1 frente al modelo de referencia declarada entre el 81,957 % y el 89,611 % en texto y entre el 88,662 % y el 93,372 % en codigo, segun la cuantizacion elegida. La licencia MIT facilita su uso comercial sin restricciones de campo de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), multimodal (image-text-to-text); soporta tablas Engram y modelo borrador DSpark para decodificacion especulativa |
| Parametros totales | 748.494.643.824 (metadatos del Hub) |
| Parametros activos | No disponible (los metadatos no desglosan los expertos activos por token) |
| Longitud de contexto | No disponible (la guia de ejecucion usa `-c 8192` como valor de ejemplo, no como maximo declarado) |
| Tipos de cuantizacion | GGUF: IQ1_M, IQ2_XXS, IQ2_XS, Q2_K-Fast, con tablas Engram Q3_K, Q2_K e IQ4_NL; proyector de vision BF16 |
| Idiomas soportados | No disponibles (la model card no enumera idiomas) |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por carpeta de descarga), mas `mmproj-...-BF16.gguf` para vision y un modelo borrador DSpark opcional |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (las etiquetas del repositorio incluyen `moe`) y capacidad multimodal de entrada imagen-texto. La cuantizacion de AtomicChat introduce dos elementos propios: el esquema GSQ-RCO, que combina distinta precision para el backbone y para las tablas Engram, y un reparto de expertos ajustado por build. Las tablas Engram se cuantizan por separado (Q3_K, Q2_K o IQ4_NL) y, segun el autor, el runtime "Maya DS4 r7" admite tablas IQ4_NL Engram, mientras que las tablas de las carpetas `-Engram-Q3_K` y `-Engram-Q2_K` no estan soportadas por esa version; el autor indica haber verificado las cabeceras GGUF pero no haber probado esas descargas de extremo a extremo en Maya.

La cuantizacion se genero con matrices de importancia (etiqueta `imatrix`). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni otras innovaciones de entrenamiento del modelo base: la informacion proporcionada no los incluye. El autor si documenta comparaciones de fidelidad frente a la referencia (coincidencia top-1 y divergencia KL p99) para validar cada receta de cuantizacion.

## Capacidades

- Generacion de texto conversacional en formato de chat (la ejecucion de ejemplo usa `--jinja` para aplicar la plantilla de chat).
- Entrada multimodal de imagen y texto (pipeline `image-text-to-text`), mediante el proyector de vision BF16 distribuido aparte.
- Generacion de codigo, con una tasa de coincidencia top-1 declarada de hasta el 93,372 % en la build IQ2_XS con Engram IQ4_NL.
- Ejecucion local con llama.cpp / llama-server y con la aplicacion Atomic Chat.
- Simplificacion de descarga mediante subconjuntos preempaquetados por nivel de precision y tamano.
- Compatible con endpoints (etiqueta `endpoints_compatible`) y con el API no censurado de AIMLAPI mencionado por el autor.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni modo de razonamiento explicito.

## Casos de uso

- Inferencia local de un MoE de gran escala: desplegar el modelo en un nodo con 8 x A100 80 GB ejecutando `llama-server` con `-ngl 99 -fa on`, usando la build IQ2_XXS-Engram-Q3_K (222,88 GB) como opcion mas compacta.
- Asistente de codigo en estacion de trabajo o servidor dedicado: la build IQ2_XS con Engram IQ4_NL alcanza la mayor coincidencia top-1 en codigo (93,372 %) entre las publicadas, adecuada para autocompletado y explicacion de codigo en entornos donde no se puede enviar codigo a un API externo.
- Analisis de imagenes con descripcion textual: descargando el proyector `mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf` junto a la build GGUF, se pueden procesar capturas, diagramas o documentos escaneados y obtener descripciones o extraccion de texto.
- Evaluacion de impacto de cuantizacion: investigadores que necesiten medir la degradacion de un modelo de ~748 B parametros pueden comparar las seis recetas publicadas (de 2,382 a 3,246 bits por peso) usando las metricas top-1 y KL p99 que el autor reporta.
- Prototipado de aplicaciones de chat con Atomic Chat: la integracion directa en la aplicacion de escritorio permite probar conversaciones multimodales sin montar infraestructura de servidor.
- Servicio de inferencia autoalojado con API compatible: `llama-server` expone un endpoint HTTP local (`--host 127.0.0.1 --port 8956`) que se puede integrar en pipelines internos sin dependencia de proveedores externos.
- Ajuste de compromiso tamano/fidelidad segun presupuesto de disco: el autor documenta que IQ2_XXS con Engram Q3_K ahorra 8,60 GB frente a IQ1_M y mejora la coincidencia top-1 en 3,196 puntos en texto y 1,401 en codigo, lo que permite elegir build segun el almacenamiento disponible.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a la referencia (top-1 y KL p99), no resultados de benchmarks estandar como MMLU o HumanEval:

| Build | Engram | Tamano | Bits/peso backbone | Bits/peso global | Texto top-1 | Codigo top-1 | Codigo p99 KL |
|---|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS-Engram-Q3_K | Q3_K | 222,88 GB | 2,006 | 2,382 | 85,153 % | 90,063 % | no disponible |
| IQ1_M | IQ4_NL | 231,47 GB | 1,752 | 2,474 | 81,957 % | 88,662 % | no disponible |
| IQ2_XS-Engram-Q2_K | Q2_K | 246,09 GB | 2,632 | 2,630 | 88,536 % | 91,300 % | 1,857 (codigo) |
| IQ2_XXS | IQ4_NL | 248,99 GB | 2,006 | 2,661 | 85,202 % | 90,258 % | 1,775 (codigo) |
| IQ2_XS | IQ4_NL | 292,17 GB | 2,632 | 3,123 | 88,980 % | 93,372 % | no disponible |
| Q2_K-Fast | IQ4_NL | 303,70 GB | 2,799 | 3,246 | 89,611 % | 93,344 % | no disponible |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM/RAM: el autor indica que la memoria en tiempo de ejecucion depende del contexto y de la configuracion de offload; las descargas van de 222,88 GB a 303,70 GB, mas el proyector de vision opcional.
- Pruebas del autor: generacion de texto validada en 8 x A100 80 GB con llama.cpp (commit a1029209).
- GPU recomendadas: A100 80 GB (multigrafica, 8 unidades segun el autor), H100 o configuraciones con 200 GB o mas de memoria agregada. No se documenta ejecucion en RTX 4090 ni en GPU de consumo.
- No cabe en una GPU de consumo individual dado el volumen de pesos (minimo publicado de 222,88 GB).
- Opciones de despliegue: llama.cpp / llama-server (documentado con `-ngl 99 -fa on -c 8192 -np 1 --jinja`), aplicacion Atomic Chat, runtime "Maya DS4 r7", y API de AIMLAPI que el autor enlaza.
- Latencia y throughput: no disponibles. El autor senala expresamente que la velocidad de inferencia no se ha medido y que "Fast" describe la receta de cuantizacion, no el rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | 748,49 B (metadatos Hub) | no disponible | referencia frente a la cual se mide | no disponible en esta ficha | Hub, modelo de origen |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF (IQ2_XXS) | 748,49 B cuantizado a 2,382 bits/peso | no disponible | 85,153 % texto top-1 / 90,063 % codigo top-1 | MIT | Hub, 222,88 GB |
| DeepSeek-V4.1-Flash-1214 GSQ-RCO GGUF (IQ2_XS) | 748,49 B cuantizado a 3,123 bits/peso | no disponible | 88,980 % texto top-1 / 93,372 % codigo top-1 | MIT | Hub, 292,17 GB |
| DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | no disponible en esta ficha | Hub, enlazado por el autor |

No se dispone de datos de modelos alternativos de terceros para una comparativa cuantitativa.

## Limitaciones y advertencias

- No hay datos sobre sesgos del modelo base ni sobre su comportamiento multilingue; la model card no enumera idiomas soportados.
- La cuantizacion extrema (IQ1_M: 81,957 % top-1 en texto) conlleva una degradacion significativa frente a las recetas de mayor precision (hasta 89,611 % en texto con Q2_K-Fast).
- La build IQ2_XS-Engram-Q2_K presenta un intervalo de confianza al 95 % emparejado en codigo de -0,554 a +2,614 puntos frente a IQ2_XXS con Engram IQ4_NL, es decir, la ventaja en codigo no esta estadisticamente garantizada; ademas su KL p99 empeora de 1,775 a 1,857.
- Compatibilidad del runtime: las carpetas `-Engram-Q3_K` y `-Engram-Q2_K` no estan soportadas por Maya DS4 r7, y el autor no ha probado esas descargas de extremo a extremo en Maya.
- Cada carpeta requiere descargar los siete shards completos; la ejecucion depende de apuntar llama.cpp al primer shard.
- El proyector de vision y el modelo borrador DSpark son descargas separadas no incluidas en los tamanos indicados; sin el proyector no hay capacidad de imagen.
- La velocidad de inferencia no esta medida: no hay garantias de latencia o throughput en produccion.
- La etiqueta MIT aplica a este repositorio de cuantizacion; no se dispone de informacion en esta ficha sobre terminos adicionales del modelo base.
- Riesgo de alucinacion no evaluado: la model card no reporta evaluaciones de factualidad.

## Enlaces

- [Hugging Face: AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF)
- [Guia de ejecucion local de DeepSeek V4.1 Flash 1214](https://atomic.chat/blog/guides/how-to-run-deepseek-locally)
- [Sitio de Atomic Chat](https://atomic.chat/)
- [GitHub de Atomic Chat](https://github.com/AtomicBot-ai/Atomic-Chat)
- [Discord de Atomic Chat](https://discord.gg/8wGSsvmg4V)
- [Perfil en X de Atomic Chat](https://x.com/atomic_chat_hq)
- [Version IQ2_XXS-Engram-Q3_K](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main/IQ2_XXS-Engram-Q3_K)
- [Version IQ1_M](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main/IQ1_M)
- [Version IQ2_XS-Engram-Q2_K](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main/IQ2_XS-Engram-Q2_K)
- [Version IQ2_XXS](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main/IQ2_XXS)
- [Version IQ2_XS](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main/IQ2_XS)
- [Version Q2_K-Fast](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/main/Q2_K-Fast)
- [Proyector de vision BF16](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/resolve/main/mmproj-DeepSeek-V4.1-Flash-1214-BF16.gguf)
- [DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF)
- [API no censurado de AIMLAPI](https://aimlapi.com/uncensored-ai-api)
- [llama.cpp, commit a1029209 usado en las pruebas](https://github.com/ggml-org/llama.cpp/tree/a10292098171621ff1daae85e880f6db0c0aeea4)
- [Ejemplos de ejecucion](https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/examples.md)
