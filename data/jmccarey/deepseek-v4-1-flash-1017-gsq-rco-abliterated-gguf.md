# jmccarey/DeepSeek-V4.1-Flash-1017-GSQ-RCO-abliterated-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-GSQ-RCO-abliterated-GGUF es una distribucion cuantizada en formato GGUF del modelo base DeepSeek-V4.1-Flash-1017, publicada por el usuario jmccarey. El modelo resultante combina dos fuentes: por un lado, la cuantizacion GSQ-RCO publicada por ISTA-DASLab, y por otro, un parche de tensores procedente de la variante "abliterated" de huihui-ai, que elimina parcialmente los mecanismos de rechazo del modelo. El resultado es un modelo de aproximadamente 196.600 millones de parametros en formato GGUF, pensado para inferencia con llama.cpp.

La relevancia de esta publicacion es acotada: no se trata de un modelo nuevo ni de un entrenamiento original, sino de una reempaquetado de tensores sobre una cuantizacion existente. El autor sustituye 40 tensores in situ (en las capas 0 a 40, afectando a las proyecciones de atencion de salida y a las capas de bajada del feed-forward, incluidos los expertos) manteniendo intacto el resto del archivo, cabecera incluida. La licencia declarada es MIT, heredada del modelo base.

Por el tamano (196,6 mil millones de parametros) y el formato (GGUF en cuantizacion IQ2_XS, aproximadamente 2 bits por peso), el modelo esta orientado a despliegues con gran cantidad de memoria, no a equipos de consumo. La informacion disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada: solo se dispone de los metadatos del repositorio y de la model card, por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base DeepSeek-V4.1-Flash-1017; estructura interna no detallada en la informacion proporcionada) |
| Parametros totales | 196.613.849.600 (aprox. 196,6 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XS (6 shards) e IQ4_NL (archivo Engram, compartido entre shards) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base DeepSeek-V4.1-Flash-1017 en la documentacion proporcionada. Los metadatos indican un total de 196.613.849.600 parametros, lo que situa al modelo en la categoria de los modelos de gran escala. La nomenclatura de las capas afectadas por el parche (attn_output_b, ffn_down, ffn_down_shexp, ffn_down_exps) sugiere la presencia de componentes de atencion y de feed-forward con expertos (ffn_down_exps) y expertos compartidos (ffn_down_shexp), lo que apunta a una arquitectura de mezcla de expertos (MoE), aunque no se confirma de forma explicita en la informacion disponible.

Esta publicacion no entrena el modelo: parte de la cuantizacion GSQ-RCO de ISTA-DASLab y aplica un parche de tensores de la variante abliterated de huihui-ai. Concretamente, se sustituyen 40 tensores in situ en las capas 0 a 40, con el patron `blk\.(\d+)\.(attn_output_b|ffn_down|ffn_down_shexp|ffn_down_exps)\.weight$`, sin modificacion por clave (keyed: no). El resto de bytes del archivo, incluida la cabecera, se conserva del archivo base. No se detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base DeepSeek-V4.1-Flash-1017, si bien no se detallan en la informacion disponible.
- Codigo y matematicas: no se confirma de forma explicita en la documentacion proporcionada.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (los idiomas no se declaran en el repositorio).
- Modo "abliterated": el parche de huihui-ai elimina parcialmente los mecanismos de rechazo, lo que altera el comportamiento del modelo ante determinadas peticiones.
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como la eliminacion de tensores concretos (40 tensores en capas 0 a 40) afecta al comportamiento de rechazo del modelo base, comparando directamente con la version no parcheada.
- Experimentacion con cuantizaciones extremas: la cuantizacion IQ2_XS permite ejecutar un modelo de 196,6 B en entornos con memoria limitada, lo que resulta util para estudiar la degradacion de calidad a 2 bits por peso frente a IQ4_NL.
- Despliegue local con llama.cpp: al estar en formato GGUF, se puede servir con `llama-server` en infraestructura propia con suficiente memoria, sin depender de APIs externas.
- Evaluacion de tecnicas de parcheo de tensores: el repositorio documenta el procedimiento de sustitucion in situ, lo que sirve como referencia metodologica para replicar o auditar el parche.
- Pruebas de robustez y seguridad: al ser una variante abliterated, es adecuado para auditar como responde el modelo a peticiones que el modelo base rechazaria, en un entorno controlado.
- Comparativas de pipelines de cuantizacion: permite contrastar el resultado de combinar una cuantizacion GSQ-RCO con un parche de otra variante, util para quienes investigan tecnicas de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 265,8 GB; la cuantizacion IQ2_XS implica una huella de memoria del orden de decenas de GB por shard, pero no se dispone de una cifra exacta de VRAM necesaria.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo se requiere hardware de clase profesional con gran cantidad de memoria (varias GPU o configuraciones multi-GPU).
- Compatibilidad con GPU de consumo: no confirmada; el tamano del modelo y el numero de shards hacen improbable su ejecucion en una unica GPU de consumo.
- Opciones de despliegue: llama.cpp (`llama-server`). El autor indica que antes de cargar hay que enlazar el archivo Engram compartido: `ln -s DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ2_XS-00006-of-00006.gguf`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este modelo (jmccarey, abliterated GGUF) | 196,6 B | no disponible | GGUF (IQ2_XS / IQ4_NL) | MIT | Parche abliterated sobre cuantizacion GSQ-RCO |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | mismo base | no disponible | GGUF | MIT (segun base) | Cuantizacion original sin parche abliterated |
| huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF | mismo base | no disponible | GGUF | MIT (segun base) | Variante abliterated de origen del parche |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "abliterated": el parche elimina parcialmente los mecanismos de rechazo, lo que puede producir respuestas que el modelo base bloquearia. No es recomendable para produccion orientada al publico sin filtros adicionales.
- La cuantizacion IQ2_XS (aprox. 2 bits por peso) introduce una degradacion de calidad significativa frente a precisiones mayores; no se han publicado evaluaciones que cuantifiquen esa perdida.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas soportados: no declarados; no se puede garantizar el comportamiento multilingue.
- Restricciones de licencia: se declara MIT, pero conviene verificar la licencia del modelo base DeepSeek-V4.1-Flash-1017 antes de uso comercial, ya que la licencia del derivado puede estar condicionada por la del original.
- El repositorio depende de un archivo compartido (Engram IQ4_NL) que debe enlazarse manualmente antes de cargar; un uso incorrecto produce errores de carga.
- El modelo tiene 0 likes y 225 descargas en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/jmccarey/DeepSeek-V4.1-Flash-1017-GSQ-RCO-abliterated-GGUF
- Cuantizacion base: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Variante abliterated de origen del parche: https://huggingface.co/huihui-ai/Huihui-DeepSeek-V4.1-Flash-1017-abliterated-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
