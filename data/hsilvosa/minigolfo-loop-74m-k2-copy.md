# hsilvosa/minigolfo-loop-74m-k2-copy

## Resumen

`minigolfo-loop-74m-k2-copy` es un modelo de lenguaje de tipo looped transformer desarrollado por el usuario hsilvosa dentro del proyecto Parametro Golfo de Cervantes Labs. Cuenta con 73.662.722 parametros unicos y ejecuta 97.786.626 parametros por token mediante un esquema de reutilizacion de capas `2 + 4×2 + 2`: ocho capas fisicas que se ejecutan como doce capas efectivas con `K=2` repeticiones. El modelo se ha entrenado desde cero sobre 499,2 millones de tokens del dataset `rubenfb23/parametro-golfo-train`, con un presupuesto de computo de aproximadamente 3 × 10¹⁷ FLOPs.

Su relevancia es principalmente experimental: demuestra que un transformer con reutilizacion de bloques puede reducir un 24,6 % los parametros unicos respecto a un baseline denso de 97,6 millones manteniendo un coste de ejecucion por token equivalente. Esta orientado a las lenguas ibericas (castellano, catalan, gallego y euskera) y se distribuye bajo licencia Apache 2.0 en formato safetensors, orientado a investigacion sobre eficiencia arquitectonica y modelos de escala reducida.

El repositorio incluye cinco checkpoints intermedios (`ck_010` a `ck_100`) con su configuracion, codigo de modelado y tokenizador, lo que permite analizar la evolucion de la perdida a lo largo del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer `2 + 4×2 + 2` (8 capas fisicas, 12 ejecutadas, K=2); d=768, 12 cabezas, GQA-6, SwiGLU (d_ff=2048), QK-Norm, gated attention, XSA, SmearGate, BigramHash (65.536 × 64), embeddings atados, CausalCopyHead (copy_dim=128) |
| Parametros totales | 73.662.722 unicos (97.786.626 ejecutados por token) |
| Parametros activos | No disponible (no es un MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Castellano (es), catalan (ca), gallego (gl), euskera (eu) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `configuration_looped.py` y `modeling_looped.py`, requiere `trust_remote_code=True`, `transformers>=4.57,<5`) |

## Arquitectura y entrenamiento

El modelo emplea un transformer con reutilizacion de bloques: ocho capas fisicas organizadas como dos capas de entrada, un bloque central de cuatro capas que se ejecuta dos veces (`K=2`) y dos capas de salida, para un total de doce capas efectivas por token. Sobre la base estandar incorpora varias innovaciones: QK-Norm, atencion con compuertas (gated attention), Exclusive Self-Attention (XSA), SmearGate, hashing de bigramas con 65.536 entradas de 64 dimensiones, embeddings atados y una CausalCopyHead de dimension 128 con mascara causal intra-documento que se reinicia en `<eos>`, orientada a copiar tokens del contexto.

El entrenamiento cubre 499.200.000 tokens en 19.968 pasos (25 filas × 1.000 tokens por paso), semilla 101, sobre el dataset `rubenfb23/parametro-golfo-train`. El optimizador es Muon (lr 0.012, weight decay 0.04, warmup de momento de 0.85 a 0.95 en 100 pasos) combinado con AdamW para embeddings, cabeza y normalizacion (emb_lr 0.008, head_lr 0.002, norm_lr 0.002, beta2 0.99), con calendario wsd_linear (warmup de 50 pasos, cooldown lineal del 45 %, floor 0.02) y WeightEMA (min_alpha 0.005). No se menciona RLHF ni DPO.

## Capacidades

- Modelado de lenguaje y generacion de texto en castellano, catalan, gallego y euskera.
- Mecanismo de copia de contexto mediante CausalCopyHead con mascara causal reiniciada en `<eos>`, util en tareas de copia y continuacion fiel de fragmentos.
- Incorporacion de informacion de bigramas a traves de BigramHash, que ayuda en tareas dependientes de secuencias locales.
- Capacidad de reducir parametros unicos manteniendo profundidad efectiva mediante reutilizacion de capas (unica ventaja estructural frente a un modelo denso equivalente).
- Entrenamiento multilingue en lenguas ibericas de menor representacion (gl, eu).
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo de pensamiento explicito.

## Casos de uso

- Investigacion sobre reutilizacion de capas: comparar la perdida de `ck_010` a `ck_100` frente a un baseline denso de 97,6 millones para medir el coste real de reciclar bloques. Es el caso de uso principal para el que se publico el modelo.
- Modelado de lenguaje en lenguas ibericas de bajo recursos: evaluar la perplejidad o bits por byte (bpb) en castellano, catalan, gallego y euskera como referencia en la suite `spanislm_bpb_heldout`.
- Experimentos academicos de tokenizacion o analisis de FLOPs: el presupuesto exacto (`2,930 × 10¹⁷`) y la configuracion completa permiten reproducir experimentos de scaling laws a escala 74M.
- Prototipado educativo de looped transformers: el codigo `configuration_looped.py` y `modeling_looped.py` sirven para ensenar a estudiantes como se implementa un bloque reutilizable con `K=2` sin recurrir a modelos de miles de millones de parametros.
- Tareas de comprobacion rapida de generacion de texto en local: el tamano de 74M permite ejecutar inferencia en CPU o en GPU de consumo muy baja, aunque la utilidad practica esta limitada por la escala del entrenamiento (0,5 B tokens).
- Analisis de checkpoints intermedios como objeto de investigacion: los cinco puntos de control disponibles (10, 25, 50, 75 y 100 % del entrenamiento) permiten estudiar la dinamica de aprendizaje en modelos reutilizados.

## Benchmarks y rendimiento

Resultados de la metrica `spanislm_bpb_heldout` v1.2 (`prefix_token_id=1`):

| Corte | ES | CA | GL | EU | Ponderado |
|---|---|---|---|---|---|
| `ck_010` | 1.1646 | 1.3051 | 1.3621 | 1.5174 | 1.3028 |
| `ck_025` | 1.0805 | 1.2134 | 1.2673 | 1.4128 | 1.2109 |
| `ck_050` | 1.0412 | 1.1619 | 1.2191 | 1.3528 | 1.1632 |
| `ck_075` | 1.0031 | 1.1169 | 1.1772 | 1.3005 | 1.1202 |
| `ck_100` | 0.9591 | 1.0644 | 1.1223 | 1.2335 | 1.0677 |

No hay datos publicados de MMLU, HumanEval, GSM8K ni de comparacion con modelos de la misma categoria en la informacion disponible. Los resultados de bpb no se acompanan de resultados equivalentes para un baseline denso, por lo que no es posible concluir cuanto del rendimiento se debe a la reutilizacion de capas en comparacion con un modelo denso de 97,6M.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Con 73,7 millones de parametros unicos en fp32 (~295 MB), bf16/fp16 (~147 MB) o int8/int4 es inferior a 100 MB, asumiendo pesos safetensors descomprimidos.
- GPU recomendadas: cualquier GPU consumer actual (RTX 3060, RTX 4070, RTX 4090) es sobradamente suficiente; tambien cabe en CPU.
- Cabe en GPU consumer: si, con margen amplio; incluso en tarjetas con 4 GB o menos.
- Opciones de despliegue: inferencia en Python con `transformers` (`>=4.57,<5`) y `trust_remote_code=True`; el formato safetensors y el codigo custom no vienen acompanados de pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion manual. No se documenta integracion con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada. Con 97,8 millones de parametros ejecutados por token las latencias esperadas en GPU consumer son sub-milisegundo por token por peticion, aunque no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parametros unicos | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `minigolfo-loop-74m-k2-copy` | 73,66 M (97,79 M ejecutados) | No disponible | bpb ponderado 1,0677 en `spanislm_bpb_heldout` | Apache 2.0 | Hugging Face |
| Baseline denso de referencia (mismo autor) | 97,64 M | No disponible | No disponible | No disponible | No disponible |
| Otros modelos del proyecto Parametro Golfo | No disponible | No disponible | No disponible | No disponible | Repositorio cervanteslabs |
| Modelos comparables de lenguas ibericas de 70-100 M | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparacion cuantitativa disponible es con el baseline denso de 97.638.912 parametros mencionado por el autor, respecto al cual el modelo reduce un 24,6 % los parametros unicos. No se publican resultados de ese baseline ni comparaciones con otros modelos de la misma escala en lenguas ibericas.

## Limitaciones y advertencias

- Escala muy reducida y presupuesto de entrenamiento de solo 499,2 millones de tokens: el rendimiento en tareas abiertas (generacion libre, razonamiento, codigo) sera limitado y con riesgo alto de alucinacion y de coherencia pobre mas alla de unas pocas frases.
- No se ha publicado la longitud de contexto soportada; saberlo es critico antes de usarlo en produccion.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo arbitrario del autor al cargar el modelo. Conviene auditar `modeling_looped.py` y `configuration_looped.py` antes de desplegar.
- No hay pesos GGUF ni cuantizaciones oficiales; para despliegue se necesitaria exportar manualmente o convertir cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero el modelo no tiene datos de benchmarks estandar (MMLU, HumanEval, GSM8K) y su calidad en produccion no esta validada.
- Solo cubre castellano, catalan, gallego y euskera; no se documenta rendimiento en otros idiomas.
- El repositorio tiene 0 descargas y 0 likes y se ha publicado el 2026-12-29, sin adopcion externa; cualquier decision de uso en produccion deberia considerar que es un modelo experimental.
- El tamano del repositorio (1,5 GB) es mucho mayor que los 73,7 millones de parametros implicarian; probablemente incluye los cinco checkpoints y el tokenizador, pero esto no se documenta.

## Enlaces

- Hugging Face: https://huggingface.co/hsilvosa/minigolfo-loop-74m-k2-copy
- Repositorio Parametro Golfo: https://github.com/cervanteslabs/parametro-golfo
- Codigo del entrenamiento (commit): https://github.com/hsilvosa/loop/commit/b22e64ff398cc5ff1051726731dff6e7725a37ac
- Pull request base: https://github.com/cervanteslabs/loop/pull/1
- Dataset: `rubenfb23/parametro-golfo-train` (revision `afaac338583a34e7437504a26f2bfb12f7424285`)
