# AkagawaTsurunaki/ningyo-emotion-sae-models

## Resumen

`ningyo-emotion-sae-models` es un repositorio de pesos de tres autoencoders dispersos TopK (SAE, sparse autoencoder) entrenados por AkagawaTsurunaki en el marco del proyecto abierto ningyo, orientado a interpretabilidad de modelos de lenguaje. No es un modelo generativo: es un conjunto de adaptadores de interpretabilidad que se montan sobre la salida de una capa concreta del residual stream de tres modelos base distintos para descomponer sus activaciones en caracteristicas dispersas y auditables.

Los tres SAE cubren modelos de escalas diferentes: Qwen3.5-4B (capa 21, d_model 2560, d_sae 8192, ~160 MiB), GLM-4-9B-chat (capa 26, d_model 4096, d_sae 16384, ~512 MiB) y DeepSeek-R1-Distill-Qwen-1.5B (capa 12, d_model 1536, d_sae 8192, ~96 MiB). El repositorio completo ocupa 0,8 GB y no redistribuye los pesos base, solo las coordenadas y la capa de montaje.

Su relevancia ahora es metodologica: publica artefactos de interpretabilidad reproducibles bajo licencia MIT, con convenciones de layout y metrica de activacion documentadas, para proyectos de auditoria semantica y analisis de emociones en activaciones internas. El repositorio se creo el 23 de diciembre de 2026 y no registra descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso TopK (SAE) sobre el residual stream de un transformer; no es un modelo de lenguaje |
| Parametros totales | No aplica como modelo generativo; tres SAE de ~160 MiB, ~512 MiB y ~96 MiB en disco |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (el SAE opera sobre activaciones por token, no sobre contexto) |
| Tipos de cuantizacion | No disponible; pesos en safetensors, presumiblemente fp32/bf16 segun el repositorio |
| Idiomas soportados | No disponible (los modelos base soportan multilingue, el SAE no tiene idioma propio) |
| Licencia | MIT para los pesos SAE; los modelos base siguen sus licencias respectivas |
| Formato de pesos | safetensors (`sae.safetensors`) + `config.json` por subdirectorio |

Detalle por subdirectorio:

| Subdirectorio | Modelo base | Capa (0-based) | d_model | d_sae | Tamano | Uso previsto |
|---|---|---|---|---|---|---|
| `sae_qwen3_5_4b/` | Qwen/Qwen3.5-4B | 21 | 2560 | 8192 | ~160 MiB | Experimento principal |
| `sae_glm4_9b/` | THUDM/glm-4-9b-chat-hf | 26 | 4096 | 16384 | ~512 MiB | Auditoria semantica |
| `sae_deepseek_r1_qwen_1.5b/` | deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B | 12 | 1536 | 8192 | ~96 MiB | Ejecucion rapida en modelo pequeno |

## Arquitectura y entrenamiento

Cada SAE es un autoencoder disperso TopK con codificador y decodificador lineales. El layout documentado en la model card es: `W_enc` de forma `[d_sae, d_model]` (cada fila es una direccion de caracteristica), `W_dec` de forma `[d_sae, d_model]` (cada fila es la direccion de decodificacion de una caracteristica), `b_enc` de forma `[d_sae]` y `b_dec` de forma `[d_model]`, que almacena la media de las activaciones y se resta antes de codificar. El punto de montaje es la salida del bloque indicado (numeracion 0-based), es decir, el residual stream tras ese bloque.

La metrica de activacion empleada es `act_i = f_i * ||W_dec[i]||`, en lugar de la activacion cruda `f_i`, de modo que las activaciones son comparables entre caracteristicas y coherentes con la contribucion de cada caracteristica a la reconstruccion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el valor de k, la funcion de perdida ni si hubo ajuste posterior; estos datos figuran como no disponibles. El codigo de entrenamiento y experimentos esta en el repositorio GitHub del proyecto ningyo.

## Capacidades

- Extraccion de caracteristicas dispersas interpretables a partir del residual stream de tres modelos base concretos.
- Lectura de la activacion de cada caracteristica con la metrica normalizada `f_i * ||W_dec[i]||`.
- Analisis de emociones y auditoria semantica sobre activaciones internas, segun el proposito declarado del proyecto.
- Compatibilidad con la libreria `ningyo` (`load_sae`) y con `huggingface_hub.snapshot_download` para descarga selectiva por subdirectorio.
- No realiza generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni razonamiento multi-paso: depende del modelo base para producir las activaciones.
- No soporta agentes ni modo de pensamiento propio.

## Casos de uso

- Auditoria de caracteristicas en Qwen3.5-4B: montar `sae_qwen3_5_4b` en la capa 21 y examinar que caracteristicas se activan ante prompts concretos para identificar direcciones asociadas a emociones o sesgos. Adecuado por su tamano manejable (8192 caracteristicas) y por ser el experimento principal del autor.
- Analisis comparativo entre modelos: usar los tres SAE (1.5B, 4B y 9B) sobre prompts equivalentes para contrastar como se representan las mismas categorias semanticas a distintas escalas y capas.
- Investigacion academica reproducible: los pesos y convenciones de layout estan publicados bajo MIT, lo que permite replicar experimentos de interpretabilidad sin reentrenar los SAE.
- Desarrollo rapido de prototipos: `sae_deepseek_r1_qwen_1.5b` (~96 MiB) permite iterar sobre pipelines de analisis en una GPU de consumo pequena antes de escalar a GLM-4-9B.
- Monitorizacion de representaciones internas en un pipeline existente: cargar el SAE sobre un modelo base ya desplegado (Qwen3.5-4B o GLM-4-9B-chat) y registrar activaciones de caracteristicas seleccionadas durante la inferencia.
- Educacion y formacion en interpretabilidad: el repositorio ejemplifica un flujo completo de extraccion de residual stream, normalizacion de activaciones y evaluacion de caracteristicas con codigo abierto `ningyo`.
- Filtrado de caracteristicas para analisis de "circuitos" o direcciones especificas: utilizacion de `W_dec` y `b_dec` para proyectar estados ocultos hacia un espacio de caracteristicas interpretable y auditar que direcciones dominan en una generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El SAE de menor tamano (`sae_deepseek_r1_qwen_1.5b`, ~96 MiB) y el mediano (`sae_qwen3_5_4b`, ~160 MiB) caben en cualquier GPU de consumo con al menos 2-4 GB de VRAM libres tras cargar el modelo base.
- El SAE de mayor tamano (`sae_glm4_9b`, ~512 MiB) requiere una GPU con margen para GLM-4-9B (en fp16 en torno a 18-20 GB de VRAM para el base; cuantizaciones menores reducen el requisito). No hay datos oficiales de VRAM en la informacion proporcionada.
- No se indican GPU recomendadas ni latencias o throughput medidos; no disponibles.
- Opciones de despliegue: la model card solo documenta la carga mediante `ningyo.sae.load_sae` y la descarga selectiva con `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos artefactos (no son modelos generativos y no aplican directamente).
- El coste de inferencia dominante es el del modelo base (Qwen3.5-4B, GLM-4-9B-chat o DeepSeek-R1-Distill-Qwen-1.5B), no el del SAE.

## Comparativa con modelos similares

| Aspecto | ningyo SAE (este repo) | SAE genericos publicados | No disponible |
|---|---|---|---|
| Modelo base | Qwen3.5-4B, GLM-4-9B-chat, DeepSeek-R1-Distill-Qwen-1.5B | Variable segun coleccion | No se dispone de datos comparativos verificados |
| Tamano del SAE | 96 MiB - 512 MiB | Variable | No disponible |
| d_model / d_sae | 1536/8192, 2560/8192, 4096/16384 | Variable | No disponible |
| Licencia | MIT | Variable (MIT, Apache-2.0, otras) | No disponible |
| Idioma documental | Model card en chino, codigo en ningyo | Variable | No disponible |

No se dispone de datos publicados de benchmarks ni de modelos comparables verificados en la informacion proporcionada; la comparativa cuantitativa figura como no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni resuelve tareas; solo interpreta activaciones de los modelos base listados.
- Requiere descargar por separado los pesos base desde sus repositorios oficiales; el repositorio no los redistribuye.
- Cada SAE solo es valido para el modelo base y la capa indicados (capa 21 de Qwen3.5-4B, 26 de GLM-4-9B-chat, 12 de DeepSeek-R1-Distill-Qwen-1.5B); usar otra capa o modelo no es valido.
- No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el valor de k ni metricas de reconstruccion o interpretabilidad, lo que limita la reproducibilidad y la evaluacion objetiva.
- La model card esta en chino; no hay version en ingles ni en castellano en el momento de la consulta.
- No hay informacion sobre sesgos; cualquier sesgo proviene del modelo base y de los datos de entrenamiento del SAE (no disponibles).
- El proyecto es nuevo (creado el 23 de diciembre de 2026, cero descargas, dos likes) y no cuenta con validacion externa.
- Los pesos SAE estan licenciados bajo MIT, pero el uso de los modelos base y de las activaciones derivadas puede estar sujeto a las licencias de Qwen, GLM y DeepSeek, que deben verificarse antes de uso comercial.
- El tamaño total del repositorio (0,8 GB) y los pesos en safetensors no indican el dtype exacto; la model card no especifica si son fp32, bf16 o fp16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AkagawaTsurunaki/ningyo-emotion-sae-models
- Repositorio de experimentos: https://github.com/AkagawaTsurunaki/ningyo-emotion-sae-experiment
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Modelo base GLM-4-9B-chat: https://huggingface.co/THUDM/glm-4-9b-chat-hf
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
