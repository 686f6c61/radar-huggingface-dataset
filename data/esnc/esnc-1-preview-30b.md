# ESNC/ESNC-1-Preview-30B

## Resumen

ESNC-1 Preview (30B) es un adaptador LoRA de tipo FFN publicado por ESNC sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` (revisión fijada `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`, licencia Apache 2.0). Su objetivo es la consolidación secuencial y acotada de conocimiento: compila un flujo de 10 episodios de reglas empresariales sintéticas versionadas dentro de los pesos del modelo, de modo que en inferencia no se necesita ningún token de contexto con las reglas.

El adaptador modifica únicamente las proyecciones MLP de las capas FFN: entrena `66,453,504` parámetros sobre los `29,843,080,192` del modelo base (`0.2227%`), repartidos en `156` proyecciones MLP y `312` tensores, con `0` violaciones fuera de FFN. Es una release de investigación bajo la estrategia "Path 3A (Open Research Toolkit, Closed Production Compiler)": se publican la model card, el informe técnico, los resúmenes de benchmarks verificados, los registros brutos de puntuación de la Stage 3, el verificador offline `verify_artifacts.py` y los pesos de referencia del adaptador de la Stage 4 (`adapter_seed42/`), mientras que el compilador wake-sleep de producción sigue siendo propietario.

La relevancia práctica es económica: al eliminar el contexto de reglas (hasta 33.7K tokens en los experimentos de serving), el modelo reduce el TTFT mediano 75.54 veces y el tamaño del KV cache por sesión 23.02 veces frente a in-context learning sin caché, con una precisión de `100.00%` (`80/80`) en el conjunto evaluado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (`r=16`, `alpha=32`) sobre transformer `meta-models/Muse-Glimmer-1.5-30B`; solo proyecciones MLP de capas FFN |
| Parametros totales | `29,843,080,192` en el modelo base; `66,453,504` entrenables en el adaptador (`0.2227%`) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible de forma explicita; se evaluo con recuperacion needle a 32K tokens (`needle_32k_23`) y con prefijos ICL de 33.7K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT, libreria `peft`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con `alpha=32` aplicado exclusivamente a las `156` proyecciones MLP de las capas FFN (`312` tensores en total), sin modificaciones en atencion ni en otras subcapas. El entrenamiento se basa en un proceso wake-sleep de consolidacion secuencial: un flujo de 10 episodios de reglas empresariales sinteticas versionadas se compila progresivamente en los pesos, con todas las puertas de episodio (`10/10`) comprometidas al `100.0%` en las tres semillas evaluadas (`30/30` episodios). El coste de compilacion medido en `2x A100 40GB` es de `6.46 h +/- 0.45 h` (semillas `42`, `43` y `44`: `6.38 h`, `6.94 h` y `6.05 h`).

No se dispone de datos sobre el numero de tokens de entrenamiento del modelo base ni sobre el uso de RLHF o DPO. La innovacion destacable es el funcionamiento con cero tokens de contexto de reglas en inferencia: el conocimiento compilado reside en los pesos del adaptador y los resultados se verifican con un compilador propietario no publicado. La Stage 3 (`N=200`, semilla 42, `4.26 h` de entrenamiento) sirve como apendice de depuracion previo a la Stage 4 (`N=500`). Los pesos de referencia se identifican con el hash SHA-256 `febfe9ad9e434a2325978f2cd57e81b68e9610fe710d29f96dcdbb7cc9892d1a`.

## Capacidades

- Consolidacion de conocimiento secuencial en pesos: compila reglas versionadas a traves de episodios sin necesidad de incluirlas en el prompt.
- Recuerdo procedimental de reglas: `99.83% +/- 0.29%` en la suite de Procedural Recall (`599/600` consultas agregadas).
- Generacion de codigo implicito a partir de reglas: `96.25% +/- 3.31%` en la suite Implicit Coding con coincidencia exacta `4/4`.
- Composicion multi-regla: `100.00% +/- 0.00%` en la suite Composition (coincidencia exacta `3/3`, `150/150`).
- Codigo general: `100.00%` en `coding_60` (`180/180` agregado en tres semillas).
- Recuperacion en contexto largo: `100.00%` en `needle_32k_23` (`69/69` agregado).
- Transferencia preliminar a prosa sintetica: `89.06%` procedimental, `75.00%` implicito y `66.67%` de composicion sobre el manual Northwind Cloud con `G22_add` (una sola semilla).
- Capacidades especiales: operacion con cero tokens de contexto de reglas en inferencia; soporte de tool calling, agentes y vision no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutamiento de alertas y politicas operativas: un sistema de despacho de alertas puede incorporar reglas de escalado y prioridad directamente en el adaptador, eliminando el prefijo de politicas en cada peticion y reduciendo el TTFT mediano de 12,054.62 ms a 159.58 ms respecto a ICL sin cache.
- Politicas de negocio versionadas en produccion: la consolidacion de un flujo de 10 episodios con puertas al 100% encaja con entornos donde las reglas cambian por versiones y debe auditarse el estado final compilado.
- Atencion al cliente con reglas internas: el adaptador mantiene reglas procedimentales (`99.83%` de recuerdo) sin ocupar ventana de contexto, lo que libera capacidad para el historial de conversacion.
- Generacion de codigo guiada por reglas internas: la suite Implicit Coding (`96.25%`) mide la correcta traduccion de reglas a codigo exacto `4/4`, aplicable a plantillas de servicio y validaciones.
- Servicios de alto volumen con restricciones de memoria: el KV cache por sesion baja a `22.04 MiB` frente a `507.47 MiB` con ICL sin cache, con una capacidad teorica de sesiones solo-KV de `1,091` frente a `47`.
- Recuperacion en documentos largos: la suite `needle_32k_23` al `100%` respalda tareas de extraccion de datos en contextos de 32K tokens.
- Evaluacion de transferencia de manuales: el resultado preliminar en el manual Northwind Cloud (`89.06%` procedimental) sirve como referencia para compilar documentacion humana y medir la tasa de reglas obsoletas (`7.69%`).

## Benchmarks y rendimiento

Stage 4 Bounded Sequential Consolidation (`N=500` reglas, 10 episodios, semillas `42`, `43`, `44`; media +/- desviacion tipica muestral con `ddof=1`):

| Suite | Seed 42 | Seed 43 | Seed 44 | Media 3 semillas +/- Std | Agregado |
|---|---:|---:|---:|---:|---:|
| Procedural Recall (`200` consultas/semilla) | 99.50% (`199/200`) | 100.00% (`200/200`) | 100.00% (`200/200`) | 99.83% +/- 0.29% | `599/600` |
| Implicit Coding (exacto `4/4`) | 98.75% (`79/80`) | 92.50% (`74/80`) | 97.50% (`78/80`) | 96.25% +/- 3.31% | `231/240` |
| Composition (exacto `3/3`) | 100.00% (`50/50`) | 100.00% (`50/50`) | 100.00% (`50/50`) | 100.00% +/- 0.00% | `150/150` |
| General Coding (`coding_60`) | 100.00% (`60/60`) | 100.00% (`60/60`) | 100.00% (`60/60`) | 100.00% +/- 0.00% | `180/180` |
| 32K Needle (`needle_32k_23`) | 100.00% (`23/23`) | 100.00% (`23/23`) | 100.00% (`23/23`) | 100.00% +/- 0.00% | `69/69` |
| Train Wall Time (`2x A100 40GB`) | `6.38 h` | `6.94 h` | `6.05 h` | `6.46 h +/- 0.45 h` | - |

Notas de la Stage 4: el intervalo de confianza al 95% Student-t (`df=2`) de Implicit Coding es `[88.03%, 100.00%]`; los 6 fallos de la semilla 43 se concentran en un unico arquetipo de servicio (`alert_dispatcher`: `4/10` = `40.0%`), mientras los otros 7 arquetipos obtuvieron `100.0%`. La Stage 3 (`N=200`, semilla 42, `4.26 h` de entrenamiento) obtuvo `100.0%` en las cinco suites: `200/200`, `80/80`, `50/50`, `60/60` y `23/23`.

Serving Economics (`N=500`, semilla 42, `2x A100-SXM4-40GB` a `$4.58/h`, 80 consultas, batch size 1, en HuggingFace `transformers` sin batching continuo):

| Metrica | ICL 33.7K sin cache | ICL 33.7K con prefix cache | ESNC-1 fusionado (0 ctx) | ESNC vs sin cache | ESNC vs prefix cache |
|---|---:|---:|---:|---:|---:|
| Precision (`80` consultas) | 97.50% (`78/80`) | 97.50% (`78/80`) | 100.00% (`80/80`) | +2.50 pts (`p=0.50`, no significativo) | +2.50 pts (`p=0.50`, no significativo) |
| p50 TTFT | 12,054.62 ms | 166.06 ms | 159.58 ms | 75.54x mas rapido | 1.041x mas rapido |
| p50 E2E | 15,583.19 ms | 3,632.52 ms | 3,601.06 ms | 4.327x mas rapido | 1.009x mas rapido |
| E2E medio | 17,394.94 ms | 5,489.95 ms | 5,401.86 ms | 3.220x mas rapido | 1.016x mas rapido |
| KV cache por sesion (MiB) | 507.47 MiB | 81.06 MiB (marginal, HF) | 22.04 MiB | 23.02x menor | 3.68x menor |
| Capacidad KV-only teorica | 47 | 291 | 1,091 | 23.21x (est.) | 3.75x (est.) |
| Coste por 1M consultas (bs=1) | $22,130.23 | $6,984.44 | $6,872.37 | 3.22x mas barato | 1.016x mas barato |

La compilacion previa de la semilla 42 (`6.38 h` a `$4.58/h` = `$29.21`) llega a punto de equilibrio en aproximadamente `1,915` consultas frente a ICL sin cache, y en unas `260,600` consultas a bs=1 frente a ICL con prefix cache al 100% de acierto, donde la latencia de un solo flujo y el coste son practicamente identicos.

Transferencia preliminar de prosa sintetica (manual Northwind Cloud, `G22_add`, una sola semilla 42, adaptador `G22_add_merged`, `1.22 h` de entrenamiento, prefijos de ~`1,874-1,878` tokens):

| Suite | Stock (0 ctx) | ICL manual completo | ESNC-1 (`G22_add`, 0 ctx) |
|---|---:|---:|---:|
| Procedural (`64`) | 0.00% (`0/64`) | 100.00% (`64/64`) | 89.06% (`57/64`) |
| Implicit (`24`) | 0.00% (`0/24`) | 95.83% (`23/24`) | 75.00% (`18/24`) |
| Composition (`36`) | 0.00% (`0/36`) | 66.67% (`24/36`) | 66.67% (`24/36`) |
| General Coding (`60`) | 100.00% (`60/60`) | 100.00% (`60/60`) | 98.33% (`59/60`) |

## Requisitos de hardware

- Entrenamiento del adaptador: medido en `2x A100 40GB` (`6.46 h +/- 0.45 h` en Stage 4; `4.26 h` en Stage 3; `1.22 h` en `G22_add`).
- Serving evaluado: `2x A100-SXM4-40GB` a `$4.58/h` en HuggingFace `transformers` con batch size 1.
- VRAM estimada para inferencia del modelo base de `29.84B` parametros: no disponible en la informacion proporcionada; no se publican cuantizaciones ni requisitos de VRAM para consumer GPU.
- GPU recomendadas: A100 40GB para reproducir el entrenamiento y el serving medidos; no hay recomendaciones publicadas para H100, RTX 4090 u otras.
- Despliegue: los experimentos se hicieron en HuggingFace `transformers`; no se evaluo vLLM/SGLang con batching continuo (el documento lo advierte explicitamente). El uso de llama.cpp, Ollama o TGI no se menciona.
- Latencia y throughput: p50 TTFT de `159.58 ms` y p50 E2E de `3,601.06 ms` con ESNC-1 fusionado a bs=1; coste de `$6,872.37` por millon de consultas.

## Comparativa con modelos similares

La informacion disponible solo permite comparar contra dos baselines del propio modelo y una variante previa del adaptador, no contra modelos alternativos de terceros:

| Enfoque | Parametros | Contexto inyectado | Precision (80 consultas) | p50 TTFT | KV por sesion | Coste/1M consultas | Licencia |
|---|---|---|---:|---:|---:|---:|---|
| ESNC-1 fusionado (0 ctx) | `29.84B` base + `66.45M` adaptador | 0 tokens de reglas | 100.00% | 159.58 ms | 22.04 MiB | $6,872.37 | Apache 2.0 |
| ICL 33.7K sin cache | mismo base | 33.7K tokens | 97.50% | 12,054.62 ms | 507.47 MiB | $22,130.23 | Apache 2.0 |
| ICL 33.7K con prefix cache | mismo base | 33.7K tokens | 97.50% | 166.06 ms | 81.06 MiB (marginal, HF) | $6,984.44 | Apache 2.0 |
| Stock sin adaptador (Northwind, 0 ctx) | `29.84B` base | 0 tokens | 0.00% en procedural, implicit y composition | no disponible | no disponible | no disponible | Apache 2.0 |

No se disponible informacion sobre modelos comparables de la misma categoria (consolidacion de conocimiento en pesos) de otros autores.

## Limitaciones y advertencias

- La release es una compilacion de conocimiento de investigacion acotada a reglas empresariales sinteticas; no se documentan capacidades generales adicionales ni datos de idiomas.
- El compilador wake-sleep de produccion es propietario y no se publica, por lo que no es posible reproducir el proceso de compilacion completo con las herramientas liberadas.
- Los resultados de la Stage 4 muestran `95%` Student-t CI `[88.03%, 100.00%]` en Implicit Coding, con los 6 fallos de la semilla 43 concentrados en `alert_dispatcher` (`40.0%`), lo que indica vulnerabilidad a nivel de arquetipo.
- La transferencia a prosa (Northwind Cloud) es preliminar, con una sola semilla y un adaptador anterior (`G22_add`), y retrocede `10.94 pts` en procedural con una tasa de reglas obsoletas del `7.69%` y `20.83 pts` en implicit frente a ICL con el manual completo.
- Las metricas de serving se midieron en HuggingFace `transformers` a batch size 1, no en vLLM/SGLang; el `81.06 MiB` de KV marginal con prefix cache refleja snapshots de 39 capas de ventana deslizante en HF, y la capacidad de `1,091` sesiones solo-KV es un limite superior de asignacion de memoria que la computacion satura mucho antes.
- La ganancia de precision frente a ICL (`+2.50 pts`, `p=0.50`) no es estadisticamente significativa; la ventaja demostrada es economica y de latencia.
- Licencia Apache 2.0 para el adaptador y el modelo base, con atribucion correspondiente; no se identifica ninguna restriccion comercial adicional en la informacion disponible.
- No se publican cuantizaciones, requisitos de VRAM para consumer GPU ni datos de sesgos o riesgo de alucinacion; al ser un release con `0` descargas y `0` likes en el momento de la captura, no existe validacion externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/ESNC/ESNC-1-Preview-30B
- Sitio del autor: https://esnc.me
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision fijada `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- Adaptador de referencia Stage 4: `adapter_seed42/` (SHA-256 `febfe9ad9e434a2325978f2cd57e81b68e9610fe710d29f96dcdbb7cc9892d1a`)
- Verificador offline: `verify_artifacts.py`
- Informe tecnico en Markdown y PDF: no disponible como URL directa en la informacion proporcionada
- Repositorio de codigo, paper y demo: no disponibles en la informacion proporcionada
