# love8343923/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF

## Resumen
DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF es una cuantizacion GGUF en formato de 7 shards del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicada por el usuario love8343923 y construida por AtomicChat. El modelo incorpora una edicion "uncensored" (abliteration mediante un adaptador rank-one fusionado en los pesos) que elimina la direccion de rechazo en 82 de los 122 pares de tensores del modelo base, abarcando los 40 bloques del transformer. La cuantizacion GSQ-RCO emplea tablas "Engram" con precision variable y ofrece seis variantes que van de 222,88 GB a 303,70 GB por build.

Es relevante para desarrolladores que necesitan ejecutar localmente un modelo de la familia DeepSeek V4.1 con capacidades de vision (proyector opcional) y decodificacion especulativa (modelo borrador DSpark), pero con las restricciones de contenido reducidas. El repositorio ocupa 902,1 GB en total y no tiene descargas ni likes en el momento de la consulta. La licencia es MIT, igual que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con expertos enrutados (MoE) y proyecciones "engram_kv", segun los tensores descritos en la model card (40 bloques, `attn_output_b`, `ffn_down_shexp`, expertos enrutados) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (el ejemplo de ejecucion usa `-c 8192`) |
| Tipos de cuantizacion | IQ2_XXS-Engram-Q3_K, IQ1_M, IQ2_XS-Engram-Q2_K, IQ2_XXS, IQ2_XS, Q2_K-Fast (tablas Engram Q2_K, Q3_K o IQ4_NL) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (7 shards por build), mas LoRA GGUF opcional y proyector de vision opcional |

## Arquitectura y entrenamiento
El modelo base es deepseek-ai/DeepSeek-V4.1-Flash-1214, una arquitectura de tipo transformer con mezcla de expertos (MoE) segun los nombres de tensores que aparecen en la descripcion de la fusion: 40 bloques, 40 tensores `attn_output_b`, 40 `ffn_down_shexp`, dos proyecciones `engram_kv` y 40 tensores de expertos enrutados. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La edicion "uncensored" se realizo fusionando un adaptador rank-one (LoRA) sobre los pesos GSQ-RCO de AtomicChat con escala 2,0, aplicando 82 de los 122 pares de tensores del adaptador. La fusion usa aritmetica FP32 y reconvierte las filas editadas a Q5_K, mientras que los 40 tensores de expertos enrutados conservan sus bytes cuantizados originales. Los shards 1 a 3 no se modifican respecto al modelo base y los shards 4 a 7 contienen las ediciones. La cuantizacion GSQ-RCO introduce tablas "Engram" con precision variable (Q2_K, Q3_K o IQ4_NL segun el build) y el repositorio incluye componentes opcionales: un proyector de vision y un modelo borrador DSpark para decodificacion especulativa.

## Capacidades
- Generacion de texto en formato conversacional (`pipeline_tag: text-generation`).
- Capacidades de vision mediante el proyector opcional incluido en el repositorio ("Run DeepSeek V4.1 Flash 1214 locally with text and images").
- Decodificacion especulativa mediante el modelo borrador DSpark opcional.
- Edicion "uncensored" que reduce la direccion de rechazo en las capas de atencion y FFN, orientada a eliminar respuestas de negativa.
- Compatibilidad con `llama.cpp` y con el motor Atomic Engine (atomic-v0.1.66-r7).
- Soporte de plantilla de chat mediante `--jinja` en `llama-server`.
- Multilinguismo: no disponible (la unica prueba de generacion registro que un prompt inicial en ruso se respondio en ingles).
- Tool calling, function calling y uso de agentes: no disponible en la informacion proporcionada.

## Casos de uso
- Ejecucion local de un modelo DeepSeek V4.1 en infraestructura propia: con los shards GGUF y `llama-server` se puede desplegar el modelo en un servidor con GPU de gran memoria (el autor lo probo en una A100 de 80 GB con offload a CPU), evitando dependencias de API externas.
- Investigacion sobre abliteration y direcciones de rechazo: el repositorio documenta la fusion de un adaptador rank-one sobre 82 pares de tensores y ofrece checksums SHA-256 y detalles de fusion (`cards/merge.json`), lo que permite reproducir y auditar el proceso.
- Evaluacion de cuantizaciones extremas (IQ1_M a Q2_K): las seis variantes permiten comparar calidad y tamano en un rango de 222,88 GB a 303,70 GB, util para estudiar el impacto de la cuantizacion en modelos MoE de gran escala.
- Procesamiento de texto e imagenes en local: el proyector de vision opcional permite alimentar imagenes al modelo junto con texto, adecuado para tareas de descripcion o analisis visual sin enviar datos a terceros.
- Generacion de texto con decodificacion especulativa: el modelo borrador DSpark incluido permite acelerar la inferencia en entornos donde la latencia es critica, siempre que el hardware lo soporte.
- Pruebas de robustez y seguridad de modelos: al eliminar la direccion de rechazo, el modelo sirve para estudiar comportamientos de modelos sin salvaguardas y disenar filtros o evaluaciones de seguridad en pipelines propios.
- Integracion en aplicaciones de chat con `--jinja`: el ejemplo de ejecucion con `llama-server` y plantilla Jinja permite montar un endpoint compatible con API de chat para prototipos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La unica prueba de generacion registrada en la model card corresponde al build `IQ2_XXS` con Atomic Engine atomic-v0.1.66-r7 en Linux CUDA 13 sobre una A100 de 80 GB con offload a CPU: el modelo identifico correctamente Paris pero respondio en ingles a un prompt inicial en ruso y se repitio. Los otros cinco builds no tienen prueba de generacion en esta revision.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita; los builds ocupan entre 222,88 GB y 303,70 GB en disco (sin contar el proyector de vision ni el modelo borrador DSpark), por lo que la inferencia completa requiere memoria agregada de GPU y CPU.
- GPU recomendadas: el autor probo una A100 de 80 GB con offload a CPU y librerias de compatibilidad CUDA 13. No se indican otras GPU recomendadas.
- GPU de consumo: no cabe en GPU de consumo (los builds minimos superan los 220 GB).
- Opciones de despliegue: `llama.cpp` (`llama-server` con `-ngl 99 --jinja -c 8192`), Atomic Chat y Atomic Engine atomic-v0.1.66-r7. Maya DS4 1.2.16 soporta tablas Engram IQ4_NL; para los dos builds compactos con tablas Q2_K o Q3_K hay que usar `llama.cpp`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF (este) | no disponible | no disponible | MIT | GGUF en Hugging Face, 6 builds de 222,88 a 303,70 GB |
| AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF | no disponible | no disponible | MIT (segun base) | GGUF en Hugging Face, version sin edicion uncensored |
| AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF | no disponible | no disponible | MIT (segun base) | GGUF en Hugging Face, version anterior |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MIT | Pesos originales en Hugging Face |

## Limitaciones y advertencias
- La edicion "uncensored" elimina la direccion de rechazo en 82 de 122 pares de tensores; esto puede aumentar la probabilidad de generar contenido danino o inapropiado y reduce las salvaguardas del modelo base.
- En la unica prueba de generacion registrada, el modelo respondio en ingles a un prompt en ruso y se repitio, lo que indica posibles problemas de calidad en los builds mas comprimidos y en el multilingue.
- Solo el build `IQ2_XXS` tiene prueba de generacion en esta revision; los otros cinco builds no estan verificados.
- Los builds con tablas Engram Q2_K o Q3_K requieren `llama.cpp`; Maya DS4 en la version probada solo soporta tablas IQ4_NL.
- El modelo no cabe en GPU de consumo: el build mas pequeno ocupa 222,88 GB.
- No se debe cargar el LoRA independiente (`lora/DeepSeek-V4.1-Flash-1214-Uncensored-LoRA.gguf`) sobre estos pesos, ya que la edicion esta fusionada y cargarlo de nuevo alteraria tambien los expertos enrutados.
- La carpeta `Q2_K-Fast/` duplica los siete archivos Q2_K-Fast de la raiz del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- No hay informacion sobre sesgos, limites de contexto o idiomas soportados.
- La licencia MIT permite uso comercial, pero el uso de un modelo sin salvaguardas en produccion exige controles adicionales por parte del operador.

## Enlaces
- Hugging Face: https://huggingface.co/love8343923/DeepSeek-V4.1-Flash-1214-Uncensored-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Pesos GSQ-RCO de AtomicChat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Version anterior uncensored: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-GGUF
- Guia de ejecucion: https://atomic.chat/blog/guides/how-to-run-deepseek-v4-1-flash-uncensored-locally
- Atomic Chat: https://atomic.chat/
- Atomic Engine: https://github.com/AtomicBot-ai/atomic-engine/releases/tag/atomic-v0.1.66-r7
- Repositorio Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- API uncensored: https://aimlapi.com/uncensored-ai-api
