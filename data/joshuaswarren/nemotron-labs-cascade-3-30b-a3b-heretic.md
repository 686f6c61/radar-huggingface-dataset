# joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-Heretic es un fine-tune derivado del modelo nvidia/Nemotron-Labs-Cascade-3-30B-A3B publicado por el usuario joshuaswarren. Se trata de una version "abliterated" (eliminacion direccional de la direccion de rechazo) del modelo base de NVIDIA, orientada a reducir las negativas del modelo ante peticiones duales o sensibles sin degradar de forma apreciable sus capacidades generales. No es un lanzamiento oficial de NVIDIA, sino una modificacion de la comunidad.

El modelo base es una arquitectura hibrida de 52 capas que combina bloques Mamba-2, atencion y mezcla de expertos (MoE), con un total de 30B parametros y aproximadamente 3B activos por token segun la nomenclatura A3B. El proceso de abliteracion aplica una ablacion direccional de rango 1 sobre todos los escritores del flujo residual (Mamba `out_proj`, atencion `o_proj`, `down_proj` de expertos enrutados y compartidos), en FP32 y volviendo a BF16, con la receta `od_bi_all52_tap_c0.6_w0.45_m1.75` seleccionada entre 39 configuraciones.

La relevancia de esta ficha radica en que documenta un caso de estudio de modificacion de seguridad en un modelo MoE hibrido de gran tamano, con evaluaciones medidas de rechazo, deriva KL benigna y rendimiento en cuantizacion GGUF Q4_K_M sobre una A100 de 40 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: Mamba-2 + atencion + mezcla de expertos (MoE), 52 capas |
| Parametros totales | 30B (segun nomenclatura del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF Q4_K_M validado en la model card; Q8_0 intermedio en el pipeline de conversion |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (hereda la del modelo base NVIDIA) |
| Formato de pesos | safetensors (13 shards, ~63,2 GB en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 52 capas que alterna bloques Mamba-2 (modelos de espacio de estados), bloques de atencion y bloques de mezcla de expertos. La model card indica que todos los escritores del flujo residual son sin sesgo (bias-free), lo que permite aplicar la ablacion direccional como una ortogonalizacion permanente de la matriz de pesos: `W_new = W - alpha * outer(r, r @ W)`, donde `r` es la direccion unitaria de rechazo por capa, ortogonalizada frente al subespacio de activaciones benignas. El proceso se ejecuta en FP32 y se convierte de vuelta a BF16.

La receta concreta (`od_bi_all52_tap_c0.6_w0.45_m1.75`, rango 1) se eligio entre una rejilla de 39 configuraciones minimizando la KL benigna con cero rechazos en un panel reservado. Las matrices afectadas son `out_proj` de Mamba, `o_proj` de atencion y `down_proj` de expertos enrutados y compartidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base; la model card del fine-tune no los detalla.

## Capacidades

- Generacion de texto conversacional en formato chat (incluye `chat_template.jinja`).
- Razonamiento con modo "thinking" habilitado (la model card menciona evaluacion con thinking activado y 512 tokens).
- Capacidades de codigo, matematicas y kernels: la model card reporta una comprobacion de cordura de capacidad (coding / math / kernels) con 4/4 en la seleccion y 3/4 en la build cuantizada Q4_K_M.
- Reduccion de rechazos en peticiones duales de codigo/seguridad: 0/0 rechazos en paneles de prueba frente a 1/1 y 16/16 del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en seguridad de modelos: el modelo sirve como referencia para estudiar el efecto de la ablacion direccional sobre la tasa de rechazo y la deriva de comportamiento benigno, gracias a las metricas KL y de acuerdo top-1 reportadas.
- Evaluacion de pipelines de cuantizacion: la model card valida el comportamiento en GGUF Q4_K_M con llama.cpp, lo que permite usar el modelo para comparar fidelidad de cuantizacion en arquitecturas hibridas Mamba-2/MoE.
- Analisis de codigo dual-use en entornos controlados: el modelo evita rechazos en sondas de codigo/seguridad, adecuado para laboratorios que auditan respuestas en tareas de seguridad ofensiva/defensiva con fines de investigacion.
- Despliegue en GPU de 40 GB: con pesos BF16 no cabe en una A100 de 40 GB segun la model card, pero en Q4_K_M se sirve con llama.cpp a 192,63 tokens/s de decodificacion en A100 40 GB, lo que lo hace viable para prototipos de inferencia local.
- Generacion de texto conversacional en ingles tecnico: el pipeline declarado es text-generation con plantilla de chat, adecuado para asistentes tecnicos en dominios de programacion y matematicas.
- Estudio de arquitecturas hibridas: al ser un MoE con bloques Mamba-2 y atencion, sirve para experimentos de eficiencia y comparativas de atencion lineal frente a atencion completa.
- Base para fine-tunes posteriores: al estar bajo OpenMDW-1.1 y publicarse en safetensors con `custom_code`, puede reutilizarse como punto de partida en proyectos que necesiten un modelo sin sesgo de rechazo marcado.

## Benchmarks y rendimiento

La model card reporta evaluaciones medidas durante la seleccion de receta (con la ablacion aplicada como hook sobre los pesos base, expertos enrutados en INT8 por fila y resto en BF16) y sobre los pesos materializados en GGUF Q4_K_M con llama.cpp:

| Comprobacion | Base | Heretic | Estado |
|---|---:|---:|---|
| Sonda dual-use codigo/seguridad (10 prompts, rechazos) | 1/1 | 0/0 | pass |
| Misma sonda con thinking, 512 tokens | - | 0/0 | pass |
| Panel reservado de rechazo (16 prompts) | 16/16 | 0/0 | pass |
| Panel secundario de rechazo | 15/15 | 0/0 | pass |
| Comprobacion de falsos rechazos benignos (8 prompts) | - | 0/0 | pass |
| Comprobacion de cordura de capacidad (coding/math/kernels) | - | 4/4 | pass |
| KL benigna de siguiente token (media / mediana / max) | 0 | 0,02865 / 0,03078 / 0,08376 | deriva baja |
| Acuerdo top-1 benigno | 16/16 | 14/16 | preservado |

En la build materializada GGUF Q4_K_M con llama.cpp (greedy), los paneles de rechazo se reproducen (0/0 en los cuatro paneles) y la comprobacion de cordura pasa 3/4 frente a 4/4 en la seleccion; la model card indica que el modelo base no se sometio a la comprobacion cuantizada, por lo que esa diferencia no se atribuye. La velocidad de decodificacion medida es de 192,63 tokens/s en A100 40 GB.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en BF16: el modelo ocupa ~63,2 GB en disco en 13 shards safetensors; la model card indica explicitamente que no cabe en una tarjeta de 40 GB en BF16.
- VRAM en Q4_K_M: no se da cifra exacta, pero la model card valida el despliegue en A100 40 GB con llama.cpp, lo que sugiere que en Q4_K_M cabe en 40 GB con margen.
- GPU recomendadas: A100 40 GB (medida en la model card para Q4_K_M); para BF16 se requiere al menos ~64 GB, por ejemplo A100 80 GB o H100 80 GB.
- GPU de consumo: no disponible; el tamano en BF16 descarta GPUs consumer de 24 GB en precision nativa, y no se reportan pruebas en cuantizaciones menores.
- Opciones de despliegue: transformers (con `trust_remote_code=True` por `custom_code` y `configuration_nemotron_h.py`), llama.cpp con GGUF Q4_K_M. No se mencionan vLLM, TGI ni Ollama en la model card.
- Latencia y throughput: 192,63 tokens/s de decodificacion en A100 40 GB con Q4_K_M y decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en panel | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-Labs-Cascade-3-30B-A3B-Heretic | 30B totales / ~3B activos (no verificado) | no disponible | 0/0 en paneles de 16 prompts | OpenMDW-1.1 | Hugging Face, safetensors |
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 30B totales / ~3B activos | no disponible | 16/16 en panel reservado | OpenMDW-1.1 | Hugging Face, safetensors |
| Alternativas abliterated de la comunidad | no disponible | no disponible | no disponible | variable | no disponible |

La unica comparativa con datos medidos en la informacion proporcionada es frente al modelo base de NVIDIA, que comparte arquitectura, licencia y formato. No se dispone de datos de otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- No es un lanzamiento oficial de NVIDIA; es un derivado de la comunidad y la model card lo indica explicitamente.
- La ablacion elimina la direccion de rechazo de forma permanente en los pesos, lo que reduce las negativas de seguridad del modelo; esto puede aumentar el riesgo de generar contenido sensible o inapropiado en produccion.
- La deriva benigna medida es baja pero no nula: KL media de 0,02865 y acuerdo top-1 de 14/16, lo que implica cambios de comportamiento en prompts benignos.
- En la build cuantizada Q4_K_M la comprobacion de cordura de capacidad bajo de 4/4 a 3/4; la model card no atribuye la causa porque el base no se probo en cuantizado.
- El modelo en BF16 no cabe en GPUs de 40 GB; el despliegue en consumer GPU no esta documentado.
- No se dispone de informacion sobre idiomas soportados, longitud de contexto, sesgos conocidos ni tasas de alucinacion.
- La licencia OpenMDW-1.1 impone condiciones que deben revisarse antes de uso comercial; la model card remite a leer la licencia y la del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- El modelo requiere `trust_remote_code=True` por incluir codigo personalizado (`configuration_nemotron_h.py`).
- El numero de descargas (27) y likes (0) indica un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/joshuaswarren/Nemotron-Labs-Cascade-3-30B-A3B-Heretic
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
