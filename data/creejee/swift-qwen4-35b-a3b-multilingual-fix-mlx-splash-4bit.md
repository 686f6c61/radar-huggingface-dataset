# CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit

## Resumen

Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit es una compilacion cuantizada a 4 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con arquitectura hibrida Gated DeltaNet + atencion dispersa. La publica el usuario CreeJee sobre el checkpoint de razonamiento eficiente de UkisAI (Swift), al que se le ha fusionado un adaptador LoRA de correccion multilingue de LPFchan directamente en la cabeza de salida (`lm_head`). El resultado es un modelo que conserva los pesos de razonamiento y codigo del MoE original, pero suprime la fuga de caracteres chinos simplificados (CJK) y otras escrituras extranjeras durante la generacion en coreano y otros idiomas no ingleses.

El modelo resuelve un problema concreto de produccion: los checkpoints Qwen multilingues tienden a mezclar caracteres CJK en respuestas en coreano o en otros idiomas, lo que rompe la calidad percibida. Ademas, esta build incorpora correcciones de formato de tensor y normalizacion de tipos (`float16` a `bfloat16`, reordenacion de `conv1d.weight`) para que el modelo cargue correctamente en el motor de inferencia Splash sobre oMLX en Apple Silicon.

Es relevante ahora porque demuestra el patron de reempaquetado comunitario para despliegue local en Mac: cuantizacion 4-bit, fusion de adaptadores correctivos y ajustes de compatibilidad con runtimes especificos. El contexto nativo declarado es de 1M tokens y el modelo mantiene vision (pipeline image-text-to-text), lo que lo situa en la categoria de modelos multimodales MoE de gran contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido Gated DeltaNet + atencion dispersa (familia Qwen4) |
| Parametros totales | 56.823.261.843 (segun safetensors; la model card declara 35B nominales) |
| Parametros activos | 3B por token (A3B) |
| Longitud de contexto | 1M tokens nativo declarado; en la practica se recomienda 32K-64K en 64 GB de memoria unificada |
| Tipos de cuantizacion | 4-bit affine con `group_size=64`; pesos empaquetados en `uint32`; escalas y sesgos en `bfloat16` |
| Idiomas soportados | No disponible de forma explicita; la build esta orientada a coreano y generacion multilingue con supresion de fuga CJK |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (MLX), repo de 34,8 GB; tag `gguf` presente pero sin artefacto GGUF descrito |

## Arquitectura y entrenamiento

La arquitectura base es Qwen4-35B-A3B, un MoE con 35B parametros nominales y 3B activos por token, que combina capas Gated DeltaNet (un mecanismo de estado lineal) con atencion dispersa. Esta hibridacion busca reducir el coste computacional del contexto largo manteniendo capacidad de recuperacion, y es la razon por la que el modelo declara una ventana nativa de 1M tokens. El checkpoint de UkisAI (Swift) reduce aproximadamente a la mitad el numero de tokens de razonamiento (thinking) respecto al modelo original, preservando rendimiento en tareas de codigo y agenticas.

Sobre esa base, LPFchan entrena un adaptador LoRA de correccion multilingue que actua sobre la cabeza de salida. CreeJee fusiona ese adaptador directamente en los pesos 4-bit de `lm_head` con `group_size=64`, de modo que no hay coste de inferencia adicional por el adaptador. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en ninguna de las etapas. Las modificaciones de esta build son puramente de empaquetado: normalizacion de `float16` a `bfloat16` en escalas, sesgos y tensores no cuantizados, transposicion de `linear_attn.conv1d.weight` de `(C, 1, K)` a `(C, K, 1)` y sincronizacion de `torch_dtype` en `config.json`.

## Capacidades

- Generacion de texto y razonamiento en modo thinking y non-thinking, con parametros de muestreo recomendados distintos para cada modo.
- Capacidades multimodales de imagen a texto (pipeline `image-text-to-text`), heredadas de la arquitectura Qwen4.
- Generacion de codigo y tareas agenticas, segun la model card del checkpoint Swift base.
- Razonamiento multi-paso con reduccion de tokens de pensamiento respecto al modelo stock.
- Soporte multilingue con correccion especifica de fuga de caracteres CJK en generacion en coreano y otros idiomas no ingleses.
- Contexto largo nativo de hasta 1M tokens, con recomendacion practica de limitar `max_model_len` a 32K-64K en equipos de 64 GB.
- Compatibilidad con el motor Splash sobre oMLX en Apple Silicon (M5 Max probado).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.

## Casos de uso

- Generacion de contenido en coreano en produccion: la fusion del adaptador en `lm_head` elimina la mezcla de caracteres chinos simplificados, lo que permite servir respuestas limpias a usuarios coreanos sin postprocesado de filtrado.
- Agentes concurrentes en Mac local: con `max_num_seqs` de 3-4 y `max_model_len` de 32K-64K, el modelo puede atender varios flujos agenticos en un M5 Max de 64 GB sin presion de memoria.
- Analisis de documentos largos: la ventana nativa de 1M tokens permite procesar contratos, informes o bases de codigo extensas, aunque en 64 GB conviene acotar a 512K como maximo.
- Asistente de codigo en local: el checkpoint Swift conserva el rendimiento en codigo del MoE original con la mitad de tokens de razonamiento, lo que reduce latencia y coste por respuesta en pipelines de autocompletado o revision.
- Procesamiento de imagenes con descripcion textual: el pipeline image-text-to-text permite extraer texto de capturas, diagramas o documentos escaneados y generar resumenes.
- Razonamiento con modo thinking controlado: usar temperatura 1.0 y top_p 0.95 en thinking, y temperatura 0.7 con presence_penalty 1.5 en non-thinking, para alternar entre tareas analiticas y conversacionales.
- Despliegue en estaciones de trabajo Apple Silicon: al ser una build MLX con correcciones para Splash, encaja en entornos de desarrollo sin GPU dedicada donde se quiera evitar la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repo pesa 34,8 GB en 4 bits; se recomienda un minimo de 48-64 GB de memoria unificada para inferencia comoda con contexto moderado.
- Entorno probado: Apple Silicon M5 Max con 64 GB, oMLX 0.86rc1, MLX 0.32.2 y Splash 1.7.6.
- GPU dedicadas: no se documenta soporte CUDA en esta build; el formato MLX esta orientado a Apple Silicon. Para NVIDIA habria que recurrir al checkpoint original en safetensors o a una conversion GGUF.
- Cabe en GPU de consumo: no aplicable a esta build concreta; en Apple Silicon requiere configuraciones de gama alta (64 GB unificados).
- Opciones de despliegue: oMLX con motor Splash (entorno validado); MLX como libreria; el tag `gguf` sugiere compatibilidad potencial con llama.cpp, pero no se describe artefacto GGUF en el repo.
- Latencia y throughput: no disponibles. La model card solo indica que limitar `max_model_len` y `max_num_seqs` mantiene alto el throughput en 64 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit | 35B nominales / 3B activos | 1M nativo | Apache-2.0 | MLX 4-bit, repo 34,8 GB |
| ukisai/Swift-Qwen4-35B-A3B-MLX-4bit | 35B nominales / 3B activos | 1M nativo | Apache-2.0 | MLX 4-bit, sin correccion multilingue |
| Qwen/Qwen4-35B-A3B (stock) | 35B nominales / 3B activos | 1M nativo | Apache-2.0 | Safetensors original, mayor overhead de thinking |
| LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA | 35B nominales / 3B activos | 1M nativo | Apache-2.0 | Adaptador LoRA, requiere fusion |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: no documentados en la informacion disponible; al ser un fine-tune comunitario sin evaluacion publicada, no hay analisis de sesgo.
- Alucinacion: riesgo inherente a modelos generativos de este tamano; no hay evaluacion especifica de factualidad en esta build.
- Contexto e idioma: aunque declara 1M tokens nativos, en 64 GB de memoria unificada el contexto practico se reduce a 32K-64K para agentes concurrentes; la correccion multilingue esta orientada a coreano y no se garantiza para todos los idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero al ser una cadena de derivados (Qwen, UkisAI, LPFchan, CreeJee) conviene verificar que cada eslabon respeta la licencia original.
- Compatibilidad: las correcciones de tensor estan pensadas para Splash 1.7.6 y oMLX 0.86rc1; otras versiones o runtimes pueden requerir ajustes.
- Parametros: la model card declara 35B pero safetensors reporta 56,8 mil millones, discrepancia que conviene verificar antes de dimensionar el hardware.
- Sin benchmarks ni evaluaciones independientes publicadas, lo que impide validar las afirmaciones de rendimiento del checkpoint Swift.
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/CreeJee/Swift-Qwen4-35B-A3B-Multilingual-Fix-MLX-Splash-4bit
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Version MLX 4-bit base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-MLX-4bit
- Adaptador de correccion multilingue: https://huggingface.co/LPFchan/Qwen4-35B-A3B-Multilingual-Fix-LoRA
- Arquitectura original Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
