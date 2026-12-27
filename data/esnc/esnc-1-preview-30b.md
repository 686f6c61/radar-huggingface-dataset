# ESNC/ESNC-1-Preview-30B

## Resumen

ESNC-1 Preview (30B) es un lanzamiento de investigacion de ESNC (Frank Angelo Albanese) que compila un flujo secuencial de 10 episodios de reglas empresariales sinteticas versionadas en un adaptador LoRA restringido a las capas FFN sobre el modelo base `meta-models/Muse-Glimmer-1.5-30B` (revision fijada `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). El adaptador entrena 66.453.504 parametros, el 0,2227% de los 29,84B del modelo base, sin modificar ninguna capa no FFN.

Su propuesta tecnica central es el "zero-context": el conocimiento compilado se ejecuta sin inyectar tokens de contexto de reglas en la inferencia. En el flujo wake-sleep, el modelo consolida reglas durante el entrenamiento y luego responde sin el manual completo en la ventana. Esto reduce el coste de atencion y el uso de KV cache frente al in-context learning.

La relevancia practica esta en la economia de servicio: con 33,7K tokens de ICL sin cache, la latencia p50 hasta el primer token es de 12.054,62 ms; con el adaptador fusionado y cero contexto baja a 159,58 ms, unas 75,5 veces menos. El lanzamiento es un paquete de investigacion abierta (Path 3A): se publican la model card, el informe tecnico, los resultados especificos y los pesos de referencia de la semilla 42, mientras el compilador de produccion wake-sleep sigue siendo propietario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA FFN-only sobre transformer `meta-models/Muse-Glimmer-1.5-30B`; el repositorio no detalla la arquitectura interna del base |
| Parametros totales | 29,84B en el modelo base; adaptador de 66.453.504 parametros entrenables (0,2227%) |
| Parametros activos | no disponible (no se indica que el base sea MoE) |
| Longitud de contexto | no disponible como ventana nativa; evaluado con ICL de 33,7K tokens y prueba needle de 32K |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); libreria `peft` |

## Arquitectura y entrenamiento

El adaptador es un LoRA de solo capas FFN: cero modificaciones fuera de las FFN y 66.453.504 parametros entrenables sobre un base de 29,84B. El entrenamiento es un proceso wake-sleep de aprendizaje continuo: compila 10 episodios secuenciales de reglas sinteticas versionadas, con gates evaluados al final de cada episodio. En Stage 4 (N=500 reglas, 10 episodios, 3 semillas) se superaron 30/30 gates al 100,0%, con un tiempo de pared de entrenamiento de 6,46 h +/- 0,45 h en 2xA100 40GB (6,38 h, 6,94 h y 6,05 h para las semillas 42, 43 y 44). Stage 3 (N=200, semilla 42) costo 4,26 h.

La innovacion principal es el modo zero-context: una vez fusionado el adaptador, el modelo responde sin reglas en la ventana, lo que elimina los 33,7K tokens de ICL. La evaluacion se hizo con HuggingFace `transformers` a batch 1, no con vLLM/SGLang y batching continuo. El informe menciona 39 capas de ventana deslizante con snapshot en `transformers`, un detalle de arquitectura del base. La fusion del adaptador y el compilador de produccion no se publican; se libera el adaptador de referencia de la semilla 42. El repo mide 0,3 GB, coherente con un adaptador y no con pesos completos. No se detallan corpus de tokens, RLHF ni DPO (no disponible).

## Capacidades

- Compilacion de conocimiento: consolida corpus de reglas versionadas en 10 episodios y responde en zero-context.
- Recuerdo procedimental: 99,83% +/- 0,29% en 200 consultas por semilla (599/600 agrupadas).
- Codigo implicito: 96,25% +/- 3,31% de acierto exacto 4/4 sobre 80 tareas por semilla (231/240); atencion al 88,03%-100,00% con IC t de Student al 95% (df=2).
- Composicion de reglas: 100,00% +/- 0,00% con 3/3 exacto (150/150).
- Codigo general (`coding_60`): 100,00% +/- 0,00% reportado (180/180), con regrade pendiente por 3 fallos detectados.
- Recuperacion en contexto largo: 100,00% (69/69) en needle de 32K.
- Transferencia de prosa: un manual en prosa (1.874-1.878 tokens) sube del 0% de stock a 89,06% procedimental, 75,00% implicito y 66,67% de composicion con el adaptador `G22_add`, con 67,69 pts de caida en procedimental.
- Generacion de codigo verificable: las codificaciones implicitas son programas ejecutables, a 100,00%.
- Tool calling, function calling, agentes y multilingue: no disponible.
- Vision y audio: no disponible.

## Casos de uso

- Atencion a usuarios con politicas versionadas: consolidar un manual de 33,7K tokens en el adaptador y atender en zero-context; frente al ICL sin cache el p50 TTFT baja 75,54 veces (159,58 ms frente a 12.054,62 ms).
- Asistentes de codigo con API empresarial: cada regla (cabeceras, validaciones) puede compilarse a un programa ejecutable; el modelo obtiene 100,00% en composicion de reglas y 96,25% en codigo implicito exacto 4/4.
- Routing y alertas con estado: la prueba de composicion de reglas de 10 arquetipos valida respuestas multi-regla. Ojo: `alert_dispatcher` baja al 40,0% en la semilla 43.
- Despliegue con presupuesto de memoria: el KV cache cae de 507,47 MiB a 22,04 MiB por sesion (23,02 veces menos), lo que multiplica la capacidad teorica de sesiones de 47 a 1.091.
- Amortizacion de coste: con 6,38 h a 4,58 $/h (29,21 $), la compilacion se amortiza a partir de ~1.915 consultas frente a ICL sin cache, con un coste por millon de consultas de 6.872,37 $ frente a 22.130,23 $.
- Base para investigacion en aprendizaje continuo: las reglas versionadas permiten evaluar actualizaciones secuenciales; se liberan los pesos de la semilla 42 para reproducir.
- Recuperacion en documentos largos: el 100,00% en needle de 32K sirve para preguntas sobre documentos extensos con mucha presion de memoria.
- Evaluacion de agentes en entornos sinteticos: los episodios versionados proveen entornos controlados de reglas cambiantes.

## Benchmarks y rendimiento

Consolidacion secuencial acotada (Stage 4, N=500, media +/- desviacion tipica muestral de 3 semillas):

| Suite | Semilla 42 | Semilla 43 | Semilla 44 | Media +/- Std | Agrupado |
|---|---:|---:|---:|---:|---:|
| Recuerdo procedimental (200/semilla) | 99,50% (199/200) | 100,00% (200/200) | 100,00% (200/200) | 99,83% +/- 0,29% | 599/600 |
| Codigo implicito (4/4 exacto) | 98,75% (79/80) | 92,50% (74/80) | 97,50% (78/80) | 96,25% +/- 3,31% | 231/240 |
| Composicion (3/3 exacto) | 100,00% (50/50) | 100,00% (50/50) | 100,00% (50/50) | 100,00% +/- 0,00% | 150/150 |
| Codigo general (`coding_60`) | 100,00% (60/60) | 100,00% (60/60) | 100,00% (60/60) | 100,00% +/- 0,00% | 180/180 |
| Needle 32K (`needle_32k_23`) | 100,00% (23/23) | 100,00% (23/23) | 100,00% (23/23) | 100,00% +/- 0,00% | 69/69 |
| Tiempo de entrenamiento (2xA100 40GB) | 6,38 h | 6,94 h | 6,05 h | 6,46 h +/- 0,45 h | - |

Economia de servicio (N=500, semilla 42, 2xA100-SXM4-40GB a 4,58 $/h, 80 consultas, bs=1, `transformers`):

| Metrica | ICL 33,7K sin cache | ICL 33,7K con prefix cache | ESNC-1 fusionado (0 ctx) | ESNC vs sin cache | ESNC vs cacheado |
|---|---:|---:|---:|---|---|
| Precision | 97,50% (78/80) | 97,50% (78/80) | 100,00% (80/80) | +2,50 pts (p=0,50, n.s.) | +2,50 pts (p=0,50, n.s.) |
| p50 TTFT | 12.054,62 ms | 166,06 ms | 159,58 ms | 75,54x mas rapido | 1,041x mas rapido |
| p50 E2E | 15.583,19 ms | 3.632,52 ms | 3.601,06 ms | 4,327x mas rapido | 1,009x mas rapido |
| E2E medio | 17.394,94 ms | 5.489,95 ms | 5.401,86 ms | 3,220x mas rapido | 1,016x mas rapido |
| KV cache por sesion | 507,47 MiB | 81,06 MiB (marginal) | 22,04 MiB | 23,02x menor | 3,68x menor |
| Capacidad KV teorica | 47 | 291 | 1.091 | 23,21x (est.) | 3,75x (est.) |
| Coste / 1M consultas (bs=1) | 22.130,23 $ | 6.984,44 $ | 6.872,37 $ | 3,22x mas barato | 1,016x mas barato |

Transferencia de prosa (Northwind Cloud `G22_add`, semilla 42, adaptador anterior, 1,22 h):

| Suite | Stock (0 ctx) | ICL manual completo | ESNC-1 `G22_add` |
|---|---:|---:|---:|
| Procedimental (64) | 0,00% (0/64) | 100,00% (64/64) | 89,06% (57/64) |
| Implicito (24) | 0,00% (0/24) | 95,83% (23/24) | 75,00% (18/24) |
| Composicion (36) | 0,00% (0/36) | 66,67% (24/36) | 66,67% (24/36) |
| Codigo general (60) | 100,00% (60/60) | 100,00% (60/60) | 98,33% (59/60) |

Stage 3 (N=200, semilla 42, 4,26 h) dio 100,0% en las cinco suites (200/200, 80/80, 50/50, 60/60, 23/23).

## Requisitos de hardware

- Entrenamiento medido: 2xA100 40GB, 6,38 h (semilla 42), 6,94 h (semilla 43) y 6,05 h (semilla 44); Stage 3 en 4,26 h, hardware exacto no indicado.
- Inferencia ESNC-1 fusionado: se uso 2xA100-SXM4-40GB para el servicio; precision y matricula exacta no disponibles.
- VRAM minima para inferencia: no disponible. Por 29,84B en FP16 se estiman ~60 GB de pesos mas overhead; no es una cifra del autor. La KV de 22,04 MiB por sesion es muy reducida (39 capas de ventana deslizante en `transformers`).
- Color de consumo: no hay datos; 29,84B en FP16 no cabe en 24 GB; en 4-bit (~15 GB de pesos) podria caber, no verificado.
- Despliegue: inferencia medida con HuggingFace `transformers`; vLLM/SGLang no se probaron a batch 1; llama.cpp y GGUF no disponibles.
- Latencia y throughput (bs=1, con cache): TTFT p50 159,58 ms, E2E p50 3.601,06 ms.
- Memoria: KV de 22,04 MiB por sesion frente a 507,47 MiB sin cache, y capacidad teorica maxima de 1.091 sesiones, limitada por computo.

## Comparativa con modelos similares

No hay comparativas publicadas con modelos de la misma categoria. Las tablas compilan ESNC-1 contra el propio base sin adaptador.

| Modelo | Parametros | Contexto | Prestaciones | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| ESNC-1 Preview (30B) | 29,84B + 66,45M adaptador | 32K prueba; 33,7K ICL | 100,00% codigo / composicion; 99,83% procedimental (media) | apache-2.0 | Adaptador |
| `meta-models/Muse-Glimmer-1.5-30B` (stock) | 29,84B | no disponible | 0% en suites de reglas sin manual; 100% `coding_60` | apache-2.0 | Publico |
| ICL 33,7K sin cache | 29,84B | 33,7K en ventana | 97,50% (78/80) | apache-2.0 | Inferencia |
| ICL 33,7K con prefix cache | 29,84B | 33,7K | 97,50% (78/80) | apache-2.0 | Inferencia |

## Limitaciones y advertencias

- `coding_60`: a 100,00% en todas las semillas, pero una reevaluacion independiente de los 60 programas de Stage 3 detecto tres tareas registradas como correctas que no cumplen su especificacion (`T42`, fila del triangulo de Pascal; `T35`, validacion de IPv4 con digitos Unicode no ASCII; `T32`, mediana con `OverflowError` para dos enteros iguales a 2^1023). Las cifras son puntuaciones hasta regrade.
- La varianza del codigo implicito es alta: 6 fallos en la semilla 43 se concentran en `alert_dispatcher` (4/10 = 40,0%); el IC 95% (df=2) va de 88,03% a 100,00%.
- Transferencia de prosa: 10,94 pts por debajo del ICL manual en procedimental (tasa de obsoletos del 7,69%) y 20,83 pts en implicito; la composicion (66,67%) iguala al ICL pero sin mejora.
- Ojo con el punto de equilibrio: la amortizacion de ~1.915 consultas es frente a ICL sin cache; frente a prefix cache con 100% de aciertos, el equilibrio sube a ~260.600 consultas, practicamente igual en latencia y coste.
- La latencia se midio a bs=1 con `transformers`; vLLM/SGLang con batching continuo no se probaron. La capacidad de 1.091 sesiones es un techo de memoria: el computo satura mucho antes. Los 81,06 MiB de KV marginal son de `transformers` (snapshot de 39 capas) y no representan paged-KV compartida.
- No se indica cobertura de idiomas; el adaptador se evaluo solo en tareas de reglas empresariales sinteticas y un manual en chino-ingles (Northwind Cloud); generalizacion sin probar.
- El compilador wake-sleep de produccion es propietario: solo se reproduce el adaptador de la semilla 42.
- El repositorio esta en desarrollo: 0 descargas, 1 me gusta, creado el 24/12/2026; los pesos y resultados deben considerarse preliminares.
- No se indican sesgos; la licencia apache-2.0 cubre el adaptador, pero se debe verificar que la salida del base sea compatible con la investigacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ESNC/ESNC-1-Preview-30B
- Sitio del autor (ESNC): https://esnc.me
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (revision `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`)
- Informe tecnico (Markdown y PDF), resultados de benchmark, registros de Stage 3 y verificador `verify_artifacts.py`: referenciados en la model card, sin URL directa disponible
- Adaptador de referencia de Stage 4, semilla 42 (`adapter_seed42/`): referenciado en la model card, sin URL directa disponible
