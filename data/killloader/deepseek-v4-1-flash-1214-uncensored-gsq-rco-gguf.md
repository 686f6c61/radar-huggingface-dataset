# KillLoader/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion en formato GGUF del modelo DeepSeek-V4.1-Flash-1214 (desarrollado por DeepSeek) con las direcciones de rechazo eliminadas —"uncensored"/"abliterated"— mediante la fusion de un adaptador LoRA de rango uno. La publica KillLoader, mientras que el trabajo de cuantizacion, fusion y verificacion lo firma AtomicChat. El objetivo practico es ofrecer una version sin los filtros de negativa del modelo base, distribuida en seis builds GGUF de entre 222,88 GB y 303,70 GB repartidos en siete shards cada uno.

La relevancia de esta ficha es sobre todo operativa: el repositorio ocupa 902,1 GB, cada build ronda los 223-304 GB y la unica prueba de generacion reportada en la revision actual se hizo con un A100 de 80 GB y descarga a CPU, con resultados parcialmente insatisfactorios (identifico "Paris" correctamente pero respondio en ingles a un prompt inicial en ruso y se repitio). Se trata, por tanto, de un artefacto experimental de laboratorio, no de un modelo listo para produccion.

La model card no publica arquitectura detallada, numero de parametros, longitud de contexto ni datos de entrenamiento; todo ello se marca como "no disponible" en la ficha. El tamano del recuento de parametros aparece sin verificar y no debe usarse para inferir pesos ni VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1214; la model card menciona "40 bloques", proyecciones `engram_kv` y tensores de expertos enrutados, sin detallar el tipo de arquitectura) |
| Parametros totales | no disponible (el recuento de parametros de Hugging Face figura como sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | GGUF: IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XS-Engram-Q2_K, IQ2_XXS, IQ2_XS, Q2_K-Fast; tablas Engram en Q2_K, Q3_K e IQ4_NL |
| Idiomas soportados | no disponibles (la model card no declara lista de idiomas; en la prueba se observo respuesta en ingles a un prompt en ruso) |
| Licencia | MIT |
| Formato de pesos | GGUF, en 7 shards por build; incluye adaptador LoRA GGUF (`lora/DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) y SHA-256 por fichero |

## Arquitectura y entrenamiento

No hay informacion sobre arquitectura, tokens de entrenamiento, composicion del dataset ni metodos de alineacion (RLHF, DPO) del modelo base DeepSeek-V4.1-Flash-1214 en la documentacion proporcionada. Lo unico que describe la model card es el proceso de edicion posterior.

El peso modificado se genero fusionando un adaptador de rango uno en los pesos GSQ-RCO de AtomicChat, a escala 2.0. Se aplicaron 82 de sus 122 pares de tensores sobre los 40 bloques: 40 `attn_output_b`, 40 `ffn_down_shexp` y dos proyecciones `engram_kv`. La fusion se hizo en aritmetica FP32 y las filas editadas se reconvirtieron a Q5_K; los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1-3 no difieren del base y los shards 4-7 contienen las ediciones. La model card advierte de que cargar el adaptador completo sobre el modelo original tambien modifica esos expertos, por lo que no debe volver a cargarse el LoRA standalone sobre los builds ya fusionados.

Se declaran verificaciones de hashes de fichero, disposicion de tensores y pesos fusionados. La unica prueba de generacion se ejecuto sobre el build IQ2_XXS con Atomic Engine atomic-v0.1.66-r7 (Linux, CUDA 13, Maya DS4 1.2.16). Los otros cinco builds no tienen prueba de generacion en esta revision, y los dos builds compactos con tablas Engram Q2_K o Q3_K requieren llama.cpp porque Maya DS4 de esa version solo admite tablas IQ4_NL.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`), con soporte declarado de plantilla Jinja (`--jinja` en `llama-server`).
- Eliminacion de direcciones de rechazo ("refusal-direction") mediante abliteration, orientada a reducir negativas del modelo base.
- Capacidad vision mencionada de forma implicita: la model card indica que se puede ejecutar "con texto e imagenes" y existe un proyector visual opcional fuera de los tamanos de build listados.
- Decodificacion especulativa mediante un modelo borrador opcional DSpark, no incluido en los tamanos indicados.
- Soporte de tool calling, agentes, razonamiento multi-paso, capacidades matematicas y modo de pensamiento: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la unica observacion documentada es que el modelo respondio en ingles a un prompt en ruso.

## Casos de uso

El modelo no esta pensado para uso general en produccion: sus tamanos de 223-304 GB, la ausencia de benchmarks y la advertencia del propio autor sobre generaciones repetitivas o fuera de idioma limitan los escenarios realistas.

- Investigacion sobre alineacion y rechazo: comparar el comportamiento del modelo base frente a la version con abliteration para medir que tipos de peticiones cambian de respuesta, usando los shards 1-3 (intactos) como referencia frente a los 4-7.
- Evaluacion de tecnicas de fusion de adaptadores: el repositorio documenta la fusion de 82 pares de tensores a escala 2.0 con conversion a Q5_K y `cards/merge.json` con revisiones y checksums, util como caso reproducible de merge de LoRA en modelos cuantizados.
- Infraestructura de inferencia con llama.cpp: es una de las pocas herramientas recomendadas por el autor (`llama-server -m ... -ngl 99 --jinja -c 8192`), lo que permite integrar el modelo en servidores existentes con API compatible con OpenAI y evaluar el comportamiento de kernels CUDA 13.
- Estudio de cuantizacion extrema de baja precision: los seis builds permiten comparar IQ1_M, IQ2_XXS, IQ2_XS y Q2_K-Fast sobre el mismo modelo, incluyendo el efecto de cuantizar tablas Engram a Q2_K/Q3_K frente a IQ4_NL.
- Analisis de fidelidad de idioma y de repeticion: la propia model card reporta un fallo concreto (respuesta en ingles a un prompt en ruso y autocompletado repetitivo), lo que convierte al modelo en caso de prueba para metricas de degeneracion en cuantizaciones de ~2 bits.
- Pruebas de despliegue heterogeneo con descarga a CPU: el autor verifico la carga en un A100 de 80 GB con offload a CPU y librerias de compatibilidad CUDA 13, util como referencia de configuracion para pesos que no caben en una sola GPU.
- Uso no recomendado: atencion al cliente, generacion de codigo en produccion o cualquier aplicacion con requisito de trazas auditadas, dada la ausencia de datos de rendimiento y la licencia MIT con un modelo cuyo origen y parametros no estan verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato empirico es la prueba de generacion sobre IQ2_XXS: el modelo identifico "Paris" correctamente, pero respondio en ingles a un prompt inicial en ruso y se repitio. No hay cifras de MMLU, HumanEval, GSM8K u otras, ni mediciones de latencia o throughput.

| Prueba | Build | Herramienta | Resultado |
|---|---|---|---|
| Identificacion de capital | IQ2_XXS (248,99 GB) | Atomic Engine atomic-v0.1.66-r7, Maya DS4 1.2.16 | Correcto |
| Prompt inicial en ruso | IQ2_XXS | misma | Respondio en ingles |
| Degeneracion | IQ2_XXS | misma | Repeticion de texto observada |
| Resto de builds | IQ1_M, IQ2_XS, Q2_K-Fast, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K | no ejecutado | Sin prueba en esta revision |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como dato oficial. Como orden de magnitud, los ficheros de pesos van de 222,88 GB (IQ2_XXS-Engram-Q3_K) a 303,70 GB (Q2_K-Fast), y a ellos deben sumarse la cache KV para el contexto elegido (el ejemplo usa 8192).
- GPU recomendadas: el autor solo documento una ejecucion en una A100 de 80 GB con descarga a CPU. No hay recomendaciones para H100, RTX 4090 u otras.
- GPU de consumo: no cabe en ninguna GPU de consumo, ni en RTX 4090, por el tamano de los shards (minimo 222,88 GB).
- Despliegue: llama.cpp / `llama-server` es la ruta recomendada y obligatoria para los builds con tablas Engram Q2_K y Q3_K. Atomic Chat se anuncia como la via principal. Maya DS4 solo admite tablas IQ4_NL en la version probada.
- Descarga con `hf download` filtrando por patron de shard, p. ej. `--include "DeepSeek-V4.1-Flash-1214-GSQ-RCO-Q2_K-Fast-*-of-00007.gguf"`.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 902,1 GB; descargar un solo build requiere entre 223 y 304 GB libres.
- Componentes opcionales no incluidos en los tamanos: proyector visual y modelo borrador DSpark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KillLoader/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF | no disponible (sin verificar) | no disponible | sin benchmarks; prueba de humo con fallos de idioma y repeticion | MIT | Hugging Face, 0 descargas, 0 likes |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | MIT (segun base) | Hugging Face; version de referencia sin abliteration |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | no disponible | MIT (segun base) | Hugging Face; version anterior del mismo linaje |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | no disponible | no disponible en la informacion | Modelo base oficial en Hugging Face |

No se dispone de datos de parametros, contexto ni benchmarks de ninguno de los modelos comparados, por lo que la comparativa se limita a disponibilidad, licencia y linaje.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; la eliminacion de direcciones de rechazo aumenta la probabilidad de respuestas a peticiones que el modelo base rechazaria, sin evaluacion de seguridad publicada.
- Riesgo de alucinacion: no cuantificado; no hay benchmarks que permitan estimarlo y las cuantizaciones de 1-2 bits suelen degradar la fidelidad.
- Limitaciones de idioma: la model card no lista idiomas y la unica prueba registrada mostro respuesta en ingles a un prompt en ruso.
- Degeneracion: se observo repeticion de texto en el build IQ2_XXS, lo que indica inestabilidad en generacion larga.
- Verificacion parcial: solo un build de seis tiene prueba de generacion en esta revision; los resultados de la revision anterior no son aplicables a los pesos actuales.
- Riesgo de uso incorrecto del adaptador: no debe cargarse el LoRA standalone sobre los builds ya fusionados; hacerlo sobre el modelo original altera tambien los 40 tensores de expertos enrutados.
- Integridad: los tamanos indicados excluyen el proyector visual y el borrador DSpark; el repositorio completo son 902,1 GB, por lo que conviene comprobar los SHA-256 antes de usar.
- Licencia MIT heredada del modelo base, con la advertencia de que los datos de origen y parametros del modelo base no estan verificados en la ficha; conviene revisar la licencia del modelo oficial antes de uso comercial.
- Estado del repositorio: creado y actualizado el 2026-12-31, con 0 descargas y 0 likes; no hay evidencia de uso o mantenimiento.
- No existe soporte documentado de tool calling, agentes ni modo de pensamiento, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/KillLoader/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos de referencia sin abliteration: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Revision concreta de esos pesos citada en el merge: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/tree/b2a70d8f89091a067b597504f0c937904c83813a
- Version anterior: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Resultados de la revision anterior: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/4f0023f5b4b80535cbcd73b75e12c07b648fca89/README.md
- Guia de ejecucion local: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Repositorio de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Motor de inferencia Atomic Engine (release usada): https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Discord: https://discord.gg/8wGSsvmg4V
- X/Twitter: https://x.com/atomic_chat_hq
- Acceso por API: https://aimlapi.com/deepseek-v4-1-flash-1214-uncensored
- Checksums del repo: https://huggingface.co/KillLoader/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/SHA256SUMS
- Detalle del merge: https://huggingface.co/KillLoader/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF/blob/main/cards/merge.json
