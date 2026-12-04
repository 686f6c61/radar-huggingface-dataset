# AIHeikki/mishra-grid-5m

## Resumen

Mishra-Grid-5M es un modelo experimental de 5.000.043 parámetros desarrollado por AIHeikki, diseñado específicamente para la toma de decisiones en el despacho de energía de microredes. No es un modelo de lenguaje: se trata de un transformer temporal especializado que opera exclusivamente sobre tensores numéricos estructurados, sin tokens de texto, para decidir la asignación de carga crítica y opcional y la gestión de baterías (BESS) a lo largo de 12 intervalos temporales. Forma parte de la trilogía de especialistas Mishra-Class 5M, junto con modelos para rescate de edificios y ajedrez.

El modelo resuelve un problema concreto: dado un horizonte de predicción de 12 intervalos con precios tarifarios, generación solar, cortes de red y ciclos de excedente, selecciona la acción óptima entre 10 posibles en cada paso. Su relevancia radica en que demuestra que un transformer minúsculo, entrenado íntegramente en local sobre un Apple M3 con MLX, puede superar a modelos genéricos de miles de millones de parámetros en una tarea de decisión acotada, con latencias de 0,53–0,55 ms p50 y coste cero de GPU en la nube.

La arquitectura es un transformer de horizonte temporal de 7 capas y 12 intervalos, con pesos en FP16 (9,56 MiB). Se distribuye bajo licencia Apache-2.0 y está compilado a un motor C++17 con Apple Accelerate AMX para inferencia local en Apple Silicon.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de horizonte temporal (7 capas, 12 intervalos) |
| Parámetros totales | 5.000.043 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 12 intervalos temporales (horizonte discreto) |
| Tipos de cuantización | FP16 (safetensors y NPZ); FP32 (binario AMX) |
| Idiomas soportados | No aplica (cero tokens de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, NPZ (MLX), binario AMX contiguo FP32 |

## Arquitectura y entrenamiento

El modelo es un transformer de 7 capas diseñado para procesar un horizonte temporal discreto de 12 intervalos. La entrada son tensores numéricos estructurados (predicciones de generación solar, precios tarifarios, estado de carga de la batería, demanda crítica y opcional), y la salida es una distribución sobre 10 acciones discretas de despacho. No procesa texto libre: ante una petición exclusivamente textual devuelve HTTP 400. El dominio del simulador es discreto (capacidad=6, tasa=2, 10 acciones).

El entrenamiento se realizó íntegramente en local sobre un Apple M3 usando MLX. La versión 2.0 (Gen-1 RSI) incorpora una corrección de causa raíz: afinar la temperatura de los objetivos suaves (tau de 1,2 a 0,22) y minar 7.581 estados sintéticos de frontera dk=1, con 0,0% de solapamiento respecto a los 152 calendarios de evaluación. Todas las evaluaciones se aislaron por tupla canónica de calendario y SHA-256 para garantizar cero fuga de datos. El modelo incluye un modo 0 (pasada neural pura) y un modo 1 (neural más escudo de seguridad de un paso), con una diferencia máxima de validación de 7,15e-07 frente a MLX en el motor AMX.

## Capacidades

- Toma de decisiones de despacho de energía en microredes sobre un horizonte de 12 intervalos.
- Gestión de baterías (BESS) bajo ciclos de excedente, precios altos y cortes de red.
- Asignación de carga crítica y opcional con priorización de servicio.
- Invariancia estructural verificada: reversión de menú (24/24), permutación de opciones y eliminación de opciones (288/288) según reglas de Luce IIA.
- Modo 0 (pasada neural pura) y modo 1 (neural más escudo de seguridad de un paso).
- Inferencia local en Apple Silicon mediante motor C++17 con Apple Accelerate AMX.
- No soporta tool calling, agentes, razonamiento multi-paso en lenguaje natural ni capacidades multilingües.
- No procesa texto libre: requiere JSON o tensores numéricos estructurados.

## Casos de uso

- Despacho de microredes en simulador: el modelo selecciona la acción óptima en cada uno de los 12 intervalos a partir de predicciones numéricas, con latencia de 0,53 ms p50, adecuado para bucles de control en tiempo real sobre hardware Apple.
- Investigación en control de BESS: sirve como banco de pruebas para comparar estrategias de despacho bajo precios, solar y cortes, dado su dominio discreto y sus métricas de optimalidad verificadas.
- Prototipado de sistemas de decisión local sin nube: al ejecutarse en Apple Silicon con coste cero de GPU, permite iterar sobre políticas de energía en un portátil.
- Validación de invariantes de decisión: sus garantías de reversión de menú y permutación de opciones lo hacen útil para estudiar consistencia de políticas en entornos discretos.
- Educación e investigación en transformers especializados: ejemplo de modelo minúsculo entrenado en local con MLX y compilado a un motor C++ nativo.
- Base para reentrenamiento en dominios físicos: el mismo backbone puede reentrenarse sobre datos continuos de 96 intervalos (por ejemplo, mercado Nord Pool de 15 minutos) para despliegues industriales reales.
- Evaluación comparativa de agentes de decisión: sirve como referencia de línea base frente a modelos genéricos de miles de millones de parámetros en tareas acotadas.

## Benchmarks y rendimiento

Benchmark Frozen 24 episodios Jevlab (288 decisiones):

| Contendiente | Parámetros | p50 | Episodios óptimos (/24) | Servicio crítico óptimo (/24) | Acciones óptimas (/288) | Déficit crítico evitable |
|---|---|---|---|---|---|---|
| Mishra-Grid-5M modo 0 | 5,00M | 0,53 ms | 24/24 (100,0%) | 24/24 (100,0%) | 288/288 (100,0%) | 0 unidades |
| Mishra-Grid-5M modo 1 | 5,00M | 0,55 ms | 24/24 (100,0%) | 24/24 (100,0%) | 288/288 (100,0%) | 0 unidades |
| Jev 1.13.0 alojado | — | 151,7 ms (HTTP) | 4/24 (16,7%) | 13/24 | 196/288 (68,1%) | 30 |
| Brainsurged 4B v4 (GPU L4) | 4.660M | 253,6 ms | 0/24 (0,0%) | 13/24 (54,2%) | 125/288 (43,4%) | 19 unidades |

Generalización fuera de muestra (Unseen-100, 1.200 decisiones):

| Modo | v1 | v2.0 |
|---|---|---|
| Modo 0 (pasada pura) | 90/100 (1.188/1.200) | 95/100 (1.194/1.200 = 99,50%) |
| Modo 1 (con escudo) | 91/100 (1.189/1.200) | 95/100 (1.194/1.200 = 99,50%) |

En la auditoría independiente de 24 calendarios frescos (20261129xx), v1 logró 24/24 de servicio crítico y opcional óptimo y 21/24 de coste mínimo exacto (285/288 acciones; las 3 fallas con crédito extra_cost=1). En JevBench, la invariancia de reversión de menú fue 24/24 y las reglas de permutación y eliminación de opciones 288/288 en ambos modos.

## Requisitos de hardware

- VRAM estimada: 9,56 MiB en FP16 para los pesos; 19,07 MiB en el binario AMX FP32. Huella total mínima, inferior a 1 GB incluyendo runtime.
- GPU recomendadas: no requiere GPU dedicada; está optimizado para Apple Silicon (M3 y superiores) mediante Apple Accelerate AMX.
- Cabe en cualquier GPU de consumo y en CPU; no obstante, el motor compilado está orientado a Apple Silicon.
- Opciones de despliegue: motor C++17 propio con Apple Accelerate (compilación con clang++ -std=c++17 -O3 -mcpu=native -flto -DACCELERATE_NEW_LAPACK), MLX para inferencia en Python, y safetensors para carga nativa en Hugging Face.
- Latencia: 0,53–0,55 ms p50 en Apple M3; 311 veces más rápido que Jev 1.13.0 alojado (151,7 ms vía HTTP). Throughput no publicado explícitamente, pero consistente con latencias sub-milisegundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (Frozen-24) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mishra-Grid-5M | 5,00M | 12 intervalos | 24/24 episodios, 288/288 acciones | Apache-2.0 | Hugging Face (local) |
| Jev 1.13.0 (alojado) | No disponible | No disponible | 4/24 episodios, 196/288 acciones | No disponible | Servicio alojado |
| Brainsurged 4B v4 | 4.660M | No disponible | 0/24 episodios, 125/288 acciones | No disponible | GPU L4 en nube |
| Mishra-Rescue-5M (misma trilogía) | 5,000.672 | No disponible | 3/3 Jevlab oficial, 60/60 Holdout-60 | Apache-2.0 | Hugging Face |
| Mishra-Chess-5M (misma trilogía) | 5,000.455 | No disponible | 2–0 vs Jev 1.13.0, 16–0 ECO sweep | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Dominio discreto de 12 intervalos: entrenado en el simulador Jevlab (capacidad=6, tasa=2, 10 acciones); los despliegues industriales reales (por ejemplo, 96 intervalos de 15 minutos con precios continuos) requieren reentrenar el mismo backbone.
- Cero tokens de texto: no puede interpretar prompts en lenguaje natural; devuelve HTTP 400 ante entradas solo textuales. Requiere JSON o tensores numéricos estructurados.
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de decisiones subóptimas fuera de la distribución de entrenamiento; la tasa de error en frontera de coste se redujo a la mitad en v2.0, pero no es cero.
- Sesgos conocidos: no documentados por el autor; el modelo está acotado a un simulador con supuestos concretos de capacidad, tasa y precios.
- Licencia Apache-2.0 permite uso comercial, pero el modelo es experimental y no está validado para operación de red eléctrica real.
- El motor AMX está compilado para Apple Silicon; el despliegue en otras plataformas requiere usar los pesos safetensors o NPZ con otro runtime.
- Sin garantías de seguridad para producción: el escudo de un paso (modo 1) es una mitigación, no una certificación de seguridad operacional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AIHeikki/mishra-grid-5m
- Modelo de rescate de la trilogía: https://huggingface.co/AIHeikki/mishra-rescue-5m
- Modelo de ajedrez de la trilogía: https://huggingface.co/AIHeikki/mishra-chess-5m
- Repositorio de código fuente del motor AMX: csrc/mishra_grid_amx.cpp (incluido en el repo del modelo)
- Manifiesto de release y checksums: RELEASE_MANIFEST.json (incluido en el repo del modelo)
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada.
