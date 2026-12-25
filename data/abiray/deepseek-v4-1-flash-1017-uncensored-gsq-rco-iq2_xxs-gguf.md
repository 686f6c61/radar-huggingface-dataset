# Abiray/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-IQ2_XXS-GGUF

## Resumen

DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-IQ2_XXS-GGUF es una cuantizacion GGUF en formato IQ2_XXS de un modelo de la familia DeepSeek V4.1 (variante Flash, revision 1017) distribuida por el usuario Abiray. El modelo parte del checkpoint cuantizado GSQ-RCO publicado por ISTA-DASLab y aplica sobre el una modificacion de tipo "abliterated" (eliminacion de la direccion de rechazo en los pesos residuales) para obtener un modelo sin censura, con los tensores de abliteracion integrados directamente en los pesos cuantizados, sin necesidad de cargar LoRA en tiempo de ejecucion.

El repositorio se distribuye como un backbone de cinco shards GGUF (00001 a 00005) mas un proyector de vision BF16 y requiere enlazar como sexto shard una tabla de lookup "Engram" de 110,6 GB en IQ4_NL alojada en el repositorio base de ISTA-DASLab. El tamano total del repo es de 139,6 GB, lo que da una idea de la escala del modelo, aunque la model card no publica el numero de parametros. Es relevante porque muestra un caso extremo de cuantizacion agresiva (1 bit y 2 bits por peso en capas de expertos) combinada con una tecnica de abliteracion que preserva el rendimiento del modelo base segun las metricas de divergencia KL reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de expertos enrutados (MoE) y modulos adicionales tipo Engram; no se detalla la arquitectura exacta en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ2_XXS (cuerpo principal), IQ1_M (28 capas de expertos enrutados GSQ), IQ4_NL (tabla Engram), Q6_K (tensores de abliteracion), BF16 (proyector de vision mmproj) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (6 shards: 5 backbone + 1 Engram enlazado), mmproj BF16 para vision |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base pertenece a la familia DeepSeek V4.1 en su variante Flash, con una arquitectura de mezcla de expertos (MoE) en la que 28 capas de expertos enrutados estan cuantizadas a 1 bit mediante IQ1_M con calibracion GSQ, y un modulo adicional denominado Engram que actua como tabla de lookup de 110,6 GB en IQ4_NL. El backbone consta de 40 capas (blk.0 a blk.39). No se detallan en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica principal de esta publicacion es el proceso de abliteracion "baked" en pesos: se modifican 86 tensores residuales de escritura (80 densos en `attn_output_b.weight` y `ffn_down_shexp.weight`, mas 6 capas de expertos de 2 bits) y se cuantizan a Q6_K, mientras se preservan intactas las 28 capas de expertos enrutados de 1 bit. El autor reporta una correlacion de log-perplejidad del 99,84% frente al modelo base, un acuerdo Top-1 del 98,425% sobre un vocabulario de 129.280 tokens y una divergencia KL mediana de 0,000421 nats, lo que sugiere que la modificacion no degrada de forma apreciable la distribucion de salida del modelo original.

## Capacidades

- Generacion de texto conversacional con plantilla de chat Jinja embebida.
- Razonamiento explicito con modo de pensamiento controlable (`--reasoning on` y `--reasoning-effort` como parametros de inferencia en llama.cpp).
- Capacidades de vision mediante el proyector `mmproj-DeepSeek-V4.1-Flash-1017-BF16.gguf` y el servidor `llama-server`.
- Comportamiento "uncensored": el modelo no aplica el filtro de rechazo del modelo base, segun la descripcion del autor.
- Soporte de inferencia en `llama.cpp` (build b11870+ / b12017+) y en el runtime `strata-dsv41`.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio ni multilingueses especificas.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion en modelos de gran escala comparando directamente las metricas de divergencia KL y el acuerdo Top-1 frente al modelo base, sin necesidad de gestionar adaptadores LoRA.
- Evaluacion de cuantizacion extrema en produccion: util para medir el impacto real de cuantizaciones IQ1_M e IQ2_XXS en tareas de razonamiento y generacion, dado que el autor proporciona un protocolo de auditoria reproducible con `llama-perplexity --kl-divergence`.
- Despliegue local en entornos con recursos limitados: al ser un GGUF compatible con llama.cpp, puede servirse con `llama-server` en configuraciones de memoria muy ajustadas, aunque el backbone completo y la tabla Engram siguen requiriendo un volumen de almacenamiento considerable.
- Generacion de texto sin restricciones de contenido: orientado a casos donde el filtro de rechazo del modelo base interfiere con la tarea (por ejemplo, analisis de contenido sensible en investigacion academica), siempre bajo responsabilidad del operador.
- Experimentos de multimodalidad con vision: el proyector BF16 permite usar el modelo como asistente visual en pipelines de descripcion de imagenes o analisis de documentos, aunque no se detallan capacidades concretas.
- Reproduccion de benchmarks de calibracion GSQ: las 28 capas IQ1_M preservadas permiten reproducir los resultados de calibracion AIME25 y GPQA-D reportados por ISTA-DASLab.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica metricas de fidelidad frente al modelo base:

| Metrica | Resultado |
|---|---|
| Correlacion de log-perplejidad | 99,84% |
| Perplejidad del modelo cuantizado | 2,4857 ± 0,5017 |
| Perplejidad del modelo base | 2,3538 ± 0,4522 |
| Acuerdo Top-1 sobre vocabulario de 129.280 tokens | 98,425% ± 1,109% |
| Divergencia KL mediana | 0,000421 nats |
| Divergencia KL media | 0,009546 ± 0,001921 nats |
| Similitud coseno del subespacio no-rechazo | 0,999609 |
| Tensores verificados | 1.043 / 1.043 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 139,6 GB y la tabla Engram enlazada anade 110,6 GB, por lo que el despliegue completo exige al menos ~250 GB de almacenamiento y una cantidad de VRAM o memoria de sistema proporcional al offload configurado.
- GPU recomendadas: no se especifican en la informacion disponible; por el volumen de pesos, el modelo no cabe en GPUs de consumo (RTX 4090 de 24 GB) ni en una unica GPU profesional de 80 GB sin offload a CPU o memoria de sistema.
- Cabe en consumer GPU: no, con los datos disponibles.
- Opciones de despliegue: `llama.cpp` (build b11870+ / b12017+), `llama-cli`, `llama-server` y el runtime `strata-dsv41`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (mismo tamano o misma tarea) para construir una comparativa fiable. Los unicos datos de referencia son los del modelo base `ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF`, frente al cual se reportan las metricas de fidelidad de la seccion anterior.

## Limitaciones y advertencias

- La abliteracion elimina el filtro de rechazo del modelo base; el operador asume la responsabilidad sobre el contenido generado y debe evaluar su adecuacion a politicas de uso y marcos regulatorios aplicables.
- No se documentan sesgos conocidos ni evaluaciones de seguridad del modelo modificado en la informacion disponible.
- El riesgo de alucinacion no esta cuantificado; las cuantizaciones IQ1_M e IQ2_XXS pueden degradar tareas de razonamiento de forma no uniforme pese a las metricas de perplejidad reportadas.
- La longitud de contexto y los idiomas soportados no estan documentados, lo que impide garantizar su comportamiento en contextos largos o en idiomas distintos del ingles.
- El despliegue requiere enlazar manualmente un shard externo (la tabla Engram de ISTA-DASLab) mediante symlink o hardlink; un error en este paso impide la carga del modelo.
- La licencia MIT se aplica al repositorio publicado, pero no se aclaran las condiciones del modelo base de DeepSeek ni las implicaciones de la abliteracion sobre los terminos de uso originales.
- El recuento de parametros no esta verificado y no debe inferirse el tamano del modelo a partir de los tags.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Abiray/DeepSeek-V4.1-Flash-1017-Uncensored-GSQ-RCO-IQ2_XXS-GGUF
- Modelo base: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF
- Tabla Engram IQ4_NL: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF/blob/main/DeepSeek-V4.1-Flash-Engram-IQ4_NL.gguf
