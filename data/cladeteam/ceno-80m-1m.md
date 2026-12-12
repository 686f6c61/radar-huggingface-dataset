# CladeTeam/CENO-80M-1m

## Resumen

CENO-80M-A30M-1m es un modelo fundacional de ADN desarrollado por CladeTeam, disenado como modelo de lenguaje causal sobre secuencias genomicas. Se trata del checkpoint de contexto largo (hasta 1.048.576 tokens de entrenamiento) de la familia CENO de 80M de parametros, construido sobre una arquitectura hibrida Nemotron-H que combina capas Mamba, atencion y mezcla de expertos (MoE). No requiere alineamientos multiples de secuencia (MSA) como entrada, lo que simplifica su uso en comparacion con modelos genomicos que dependen de MSA.

El modelo totaliza 79.290.560 parametros, de los cuales 28.958.912 estan activos por token gracias a su configuracion MoE con 8 expertos y top-2 por token. Utiliza un tokenizador a nivel de caracter (byte/ASCII) que mapea las bases de ADN a sus codigos de byte, con un vocabulario de solo 512 entradas. Esta orientado a generacion de secuencias genomicas y extraccion de embeddings, asi como a adaptacion posterior (fine-tuning, probing) para tareas de genomica.

Su relevancia actual radica en la combinacion de contexto extremadamente largo (1M tokens) con una arquitectura eficiente en computo (solo 29M parametros activos), lo que permite modelar regiones genomicas extensas sin la explosion de coste de un transformer denso equivalente. La licencia Apache-2.0 y la inclusion del codigo del modelo en el repositorio facilitan su adopcion en investigacion y produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba / Attention / Mixture-of-Experts (Nemotron-H) |
| Parametros totales | 79.290.560 (79,3M) |
| Parametros activos | 28.958.912 (29,0M) |
| Longitud de contexto | 1.048.576 tokens de entrenamiento (sin ventana fija por la arquitectura Mamba; `max_position_embeddings` nominal y no restrictivo) |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (modelo de secuencias de ADN, no de lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Capas ocultas | 9 |
| Tamano oculto | 512 |
| Cabezas de atencion | 8 |
| Tamano intermedio | 2048 |
| Expertos (MoE) | 8 (top-2 por token) |
| Vocabulario | 512 (byte / caracter) |
| Precision | bfloat16 |
| `model_type` | `ceno` |
| Clase de arquitectura | `CENOForCausalLM` |

## Arquitectura y entrenamiento

El backbone es una arquitectura hibrida Nemotron-H que intercala capas Mamba (modelos de espacio de estados), capas de atencion y capas de mezcla de expertos. Con solo 9 capas ocultas y un tamano oculto de 512, el modelo es compacto pero aprovecha el enrutamiento MoE (8 expertos, top-2 por token) para aumentar la capacidad efectiva manteniendo bajo el coste de inferencia (29M parametros activos). El tokenizador es a nivel de caracter, mapeando las bases de ADN a sus codigos ASCII de byte, lo que evita dependencias de vocabularios biologicos especializados.

El entrenamiento se realizo en cuatro etapas con un total acumulado de 500.000 millones de tokens (499.975.716.864). Las etapas 1 y 2 usaron contexto de 8.192 y batch global de 1.024 (200.000M + 100.000M tokens); la etapa 3 uso contexto de 131.072 y batch global de 16 (100.000M tokens); la etapa 4, correspondiente a este checkpoint, uso contexto de 1.048.576 y batch global de 8, con 100.000M tokens adicionales (95.360 muestras en 11.920 iteraciones). El computo acumulado estimado es de 8,69e+19 FLOPs (convencion 6ND sobre parametros activos). No se documenta en la informacion disponible el uso de RLHF o DPO. El checkpoint actual corresponde a la iteracion final 11.920; los pesos de la iteracion 9.500 siguen disponibles en la etiqueta de revision `i9500`.

## Capacidades

- Generacion de secuencias genomicas de ADN a nivel de caracter.
- Extraccion de embeddings de secuencias genomicas para tareas posteriores.
- Modelado de contexto extremadamente largo (hasta 1M tokens de entrenamiento; sin ventana fija rigida por la arquitectura Mamba).
- Adaptacion mediante fine-tuning y probing para tareas de genomica.
- Prediccion de efectos de variantes (VEP) mediante puntuacion de log-verosimilitud diferencial entre secuencia wild-type y variante (a traves de los checkpoints MSA `CENO-P-*` y el pipeline VEP del repositorio).
- No soporta tool calling ni function calling (no documentado; modelo de secuencias biologicas).
- No soporta agentes ni razonamiento multi-paso en el sentido de los LLM de proposito general.
- Capacidades multilingues no aplicables (opera sobre alfabeto de ADN, no lenguaje natural).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Modelado de regiones genomicas extensas: gracias a su contexto de entrenamiento de 1M tokens y a la ausencia de ventana fija, permite procesar regiones cromosomicas largas en una sola pasada, util para estudiar elementos regulatorios distantes.
- Extraccion de embeddings para clasificacion downstream: se pueden obtener representaciones de secuencias de ADN y entrenar clasificadores ligeros (probes) para tareas como prediccion de regiones codificantes o elementos regulatorios.
- Prediccion de efectos de variantes (VEP): mediante el pipeline VEP del repositorio CENO, se puntua la diferencia de log-verosimilitud entre secuencia wild-type y variante para priorizar variantes funcionalmente relevantes.
- Fine-tuning para tareas genomicas especificas: al ser un checkpoint base con licencia Apache-2.0, se puede adaptar a tareas como anotacion de secuencias o prediccion de estructura secundaria.
- Generacion de secuencias sinteticas de ADN: el modelo puede generar secuencias con patrones aprendidos, util en diseno experimental o aumento de datos, con las cautelas de validez biologica.
- Investigacion en modelos fundacionales genomicos: su arquitectura hibrida Mamba/Attention/MoE de bajo coste activo (29M) lo hace adecuado para experimentos academicos con recursos limitados.
- Analisis de contexto largo en estudios de regulacion genica: la ventana de 1M tokens permite correlacionar elementos distantes en el genoma sin truncar la secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que las cifras de benchmark publicadas para CENO-80M antes de la revision se midieron sobre la iteracion 9.500, pero no se incluyen los valores numericos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bfloat16 ocupan aproximadamente 0,16 GB (79,3M parametros x 2 bytes), mas overhead de activaciones y kernels; el repo completo pesa 0,3 GB. El consumo real de VRAM dependera de la longitud de secuencia y del estado de las capas Mamba.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA para los kernels de Mamba (mamba-ssm 2.2.4, causal-conv1d 1.2.2.post1, FlashAttention 2.7.3). Se ha probado con el stack PyTorch 2.7.0a0 (NVIDIA 25.03) y Transformers 4.48.3.
- Cabe en GPU consumer: si, dado el reducido tamano de pesos; la limitacion principal es la memoria para secuencias largas y la necesidad de kernels CUDA compatibles.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (ruta de precision single-GPU, sin padding, maximo 131.072 tokens por prefill); el repositorio CENO incluye una entrada para vLLM que permite prefills mayores. La carga de config, tokenizer y pesos es segura en CPU, pero el forward y la generacion requieren GPU por los kernels Mamba.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CENO-80M-A30M-1m | 79,3M totales / 29,0M activos | 1.048.576 (entrenamiento) | Hibrida Mamba/Attention/MoE | Apache-2.0 | Hugging Face |
| Evo2 (Arc Institute) | no disponible en la informacion | no disponible | no disponible | Apache-2.0 (tokenizer derivado) | Hugging Face |
| Nemotron-H (NVIDIA) | no disponible en la informacion | no disponible | Mamba/Attention/MoE | Apache-2.0 (codigo base) | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a la relacion arquitectonica: el codigo de CENO deriva de la implementacion Nemotron-H de NVIDIA y el tokenizador del `CharLevelTokenizer` de Evo2.

## Limitaciones y advertencias

- La correccion numerica no garantiza generacion libre de repeticiones ni biologicamente funcional; las secuencias generadas deben validarse experimentalmente.
- Riesgo de alucinacion en el sentido de generar secuencias plausibles pero no funcionales; no debe interpretarse la salida como ADN valido sin verificacion.
- Sesgos: no documentados en la informacion disponible; al entrenarse sobre datos genomicos, puede reflejar sesgos de composicion del dataset de entrenamiento.
- Limitaciones de contexto: aunque la arquitectura no tiene ventana fija, la ruta de precision de HF permite como maximo 131.072 tokens por prefill; para prefills mayores hay que usar la entrada vLLM del repositorio.
- Requiere GPU con kernels CUDA (Mamba) para forward y generacion; no es viable en CPU para inferencia.
- Licencia Apache-2.0 permite uso comercial, pero el codigo del modelo deriva de Nemotron-H (Apache-2.0) y el tokenizador de Evo2 (Apache-2.0); deben conservarse las atribuciones de los ficheros LICENSE y NOTICE.
- Las cifras de benchmark previas a la revision corresponden a la iteracion 9.500; para reproducirlas hay que cargar la revision `i9500`.
- Idiomas no aplicables: el modelo opera sobre alfabeto de ADN, no sobre lenguaje natural; no debe usarse como modelo de texto general.

## Enlaces

- Hugging Face: https://huggingface.co/CladeTeam/CENO-80M-1m
- Repositorio de codigo CENO: https://github.com/CladeTeam/CENO
- Revision i9500 (pesos previos): https://huggingface.co/CladeTeam/CENO-80M-1m/tree/i9500
- Implementacion Nemotron-H de NVIDIA (codigo base): no disponible en la informacion
- Evo2 / CharLevelTokenizer (Arc Institute): no disponible en la informacion
