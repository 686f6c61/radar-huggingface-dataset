# mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step20

## Resumen

`wfr-klear8b-v12s40-tq38-27b-pstep-step20` es un checkpoint intermedio (step 20) de una ejecución de ajuste con aprendizaje por refuerzo guiado por profesor, denominada `wfr_klear8b_v12s40_tq38_27b_pstep`, propiedad del usuario de Hugging Face `mseo4`. El modelo base es de la familia Qwen3 (etiqueta `qwen3`), con 8.190.735.360 parámetros totales según los metadatos del Hub, y se distribuye bajo licencia Apache 2.0 en formato safetensors con pesos en fp32 exactamente como los escribió el entrenador (399 tensores repartidos en 7 shards).

El propósito de la publicación no es ofrecer un modelo listo para producción, sino archivar un checkpoint que no existía en ningún otro sitio: el directorio original contenía además los mismos pesos como shards FSDP de verl con world size 2 (`model_world_size_2_rank_{0,1}.pt`), verificados como idénticos tensor a tensor antes de eliminarlos, y el checkpoint no incluía estado del optimizador, por lo que no se pierde información. Los ficheros `data.pt`, `extra_state_world_size_2_rank_*.pt` y `fsdp_config.json` son estados auxiliares del entrenador conservados por trazabilidad.

Su relevancia es, por tanto, de tipo procedimental: documenta el estado intermedio de un experimento de RL de formato de plan sobre un modelo de ~8B, con el aviso importante de que los pesos están en precisión completa (fp32) y el repositorio ocupa 32,8 GB, lo que condiciona su despliegue. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (derivado de Qwen3, según la etiqueta `qwen3`; detalles internos no disponibles) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos publicados están en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (399 tensores, 7 shards, fp32) |

## Arquitectura y entrenamiento

El modelo se etiqueta como `qwen3`, por lo que se trata de un transformer de la familia Qwen3 con aproximadamente 8,2 mil millones de parámetros. El proceso de entrenamiento documentado es una ejecución de RL con plan de formato guiado por profesor (`wfr_klear8b_v12s40_tq38_27b_pstep`), correspondiente a la configuración interna `centralia` con fechas 12-20/12-21. El repositorio conserva estados del entrenador de verl (FSDP con world size 2, ficheros `fsdp_config.json`, `extra_state_world_size_2_rank_*.pt` y `data.pt`), lo que indica que el entrenamiento se hizo con FSDP en dos rangos, sin estado del optimizador en el checkpoint.

La model card no aporta número de tokens de entrenamiento, composición del dataset, uso de SFT/RLHF/DPO, ni innovaciones técnicas específicas más allá de la naturaleza de RL del run. Los pesos se publican en fp32 sin cuantizar, tal cual los generó el entrenador. Este checkpoint es el paso 20 de la ejecución, es decir, un punto intermedio y no final.

## Capacidades

- Generación de texto en modelos Qwen3 (capacidad inferida por la etiqueta de familia; no verificada en la model card).
- Razonamiento y seguimiento de formato de plan: el modelo proviene de un run de RL de formato de plan, lo que sugiere entrenamiento para seguir estructura de planificación, aunque no se detallan las capacidades resultantes.
- Capacidades multilingües: no disponibles (el Hub no lista idiomas).
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el run de RL de "plan-format" apunta a planificación, pero no hay descripción de resultados.
- Modo de pensamiento: no disponible (Qwen3 suele usar etiquetas think, pero no se documenta en este repo).
- Visión y audio: no disponibles.

## Casos de uso

- Archivo y trazabilidad de experimentos: el caso de uso principal es conservar el checkpoint intermedio del run `wfr_klear8b_v12s40_tq38_27b_pstep` con sus ficheros de estado de verl, de modo que se pueda reproducir el estudio de RL más adelante.
- Análisis post-mortem de RL: reanudar o comparar el paso 20 frente a pasos posteriores para estudiar la evolución del aprendizaje en un escenario de RL de formato de plan sobre un modelo Qwen3.
- Investigación sobre seguimiento de formato de plan: evaluar si el RL de formato de plan produce mejor adherencia a esquemas de planificación que el modelo base, idealmente solo tras cuantizar o exportar los pesos en un formato de inferencia.
- Conversión a GGUF u otros formatos: servir los pesos fp32 de safetensors como entrada para pipelines de conversión y cuantización a formatos de despliegue como GGUF, dada la disponibilidad en safetensors estándar.
- Docencia y experimentación en RL con FSDP/verl: usar el checkpoint, junto a `fsdp_config.json`, como ejemplo real de configuración de entrenamiento con world size 2 en verl.
- Benchmarking interno de checkpoints intermedios: medir calidad en ese punto del entrenamiento frente a versiones del modelo base Qwen3 de tamaño similar, con la caveat de que los pesos están en fp32 y el despliegue es pesado.

Advertencia: el modelo está en un paso intermedio de RL (step 20) y en fp32, por lo que no se recomienda usarlo directamente como modelo final en producción sin evaluar su estabilidad y sin cuantizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8.190.735.360 parámetros en fp32 se requieren aproximadamente 33 GB solo para los pesos (más memoria para activaciones y KV cache), lo que hace inviable la inferencia directa en GPU consumer con 24 GB o menos.
- GPU recomendadas: A100 40/80 GB o H100 80 GB para cargar los pesos en fp32 sin cuantizar; para cuantización a 8 o 4 bits habría que convertir antes a un formato de inferencia (GGUF, AWQ, etc.), no disponible en el repo.
- GPU consumer: no cabe en RTX 4090 (24 GB) ni similares en fp32; solo tras cuantización a ~4-8 bits podría encajar en GPUs de 24 GB (consumo aproximado de 5-9 GB para los pesos, según el esquema).
- Opciones de despliegue: vLLM, TGI o llama.cpp/Ollama tras conversión de safetensors; no se documenta en la model card una ruta de despliegue concreta ni hay ningún formato cuantizado pregenerado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado de publicacion |
|---|---|---|---|---|
| wfr-klear8b-v12s40-tq38-27b-pstep-step20 | 8,19 B | No disponible | Apache 2.0 | Checkpoint intermedio de RL (step 20), fp32, 0 descargas |
| Modelos Qwen3 de ~8B | No disponible en esta ficha | No disponible | No disponible | No disponible en la informacion proporcionada |
| Otros checkpoints derivados de Qwen3 con RL | No disponible | No disponible | No disponible | No disponible en la informacion proporcionada |

No se dispone de datos comparativos de benchmarking de este checkpoint frente a alternativas; la comparativa se limita a la ficha disponible en el Hub.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un checkpoint Qwen3, hereda los sesgos del modelo base y del dataset de RL, que no se especifica.
- Riesgo de alucinación: no evaluado; al ser un checkpoint intermedio de RL (step 20), su calidad puede ser inestable y no está validada.
- Contexto e idiomas: la longitud de contexto y los idiomas soportados no están disponibles en la información del Hub.
- Licencia: Apache 2.0, sin restricciones comerciales documentadas, pero conviene revisar también las condiciones del modelo base Qwen3.
- Pesos en fp32: el repositorio ocupa 32,8 GB y la inferencia directa requiere ~33 GB de VRAM, por lo que exige hardware de clase A100/H100 o una conversión previa a un formato cuantizado.
- Carácter intermedio: es el step 20 de un run de RL, no un modelo final; no usar sin evaluación en producción.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, sin versión cuantizada ni pipeline declarado en el Hub.
- Tipos de cuantización no especificados: no se incluyen ni las herramientas de cuantización ni los formatos en los que se puede servir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mseo4/wfr-klear8b-v12s40-tq38-27b-pstep-step20
- Repositorio del hub del autor: https://huggingface.co/mseo4
- No hay papers, blogs, reposiciones de código o demos adicionales en la información proporcionada.
