# 54rt1n/Qwen4-35B-A3B-Sparse-Looped

## Resumen

Qwen4-35B-A3B-Sparse-Looped es un runner de generacion de texto y un conjunto de ajustes finos (finetunes) sobre el modelo base Qwen/Qwen4-35B-A3B, publicado por el usuario 54rt1n. No se trata de un modelo entrenado desde cero, sino de una modificacion del grafo de ejecucion que repite selectivamente algunas capas de atencion dispersa (Qwen Sparse Attention, QSA) del modelo base para aprovechar el estado oculto de una pasada previa en la siguiente. La idea central es que una segunda pasada por los mismos pesos puede formular una consulta distinta y localizar contexto que la primera pasada no selecciono.

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.000 millones de parametros totales y 3.000 millones activos, con un decodificador de texto de 40 capas organizadas en diez grupos de cuatro. Dentro de cada grupo, tres capas Gated DeltaNet (GDN) mantienen estado recurrente entre tokens y la cuarta aplica QSA para recuperar posiciones anteriores. Cada capa incorpora ademas una subcapa MoE.

La propuesta de este repositorio es relevante porque explora una via de escalado en profundidad efectiva sin reentrenar: el preset por defecto, `front_taper_48`, realiza 48 visitas de capa por token reutilizando las 40 capas originales de pesos, con cuatro capas QSA repetidas. La licencia es Apache 2.0 y el pipeline declarado es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas hibridas Gated DeltaNet (GDN) y Qwen Sparse Attention (QSA); ejecucion con profundidad recurrente (looped) sobre el grafo del modelo base |
| Parametros totales | 35.000 millones (modelo base Qwen4-35B-A3B) |
| Parametros activos | 3.000 millones (MoE, modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona inferencia en BF16 con estado GDN en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (se menciona checkpoint BF16 local; el runner se distribuye como paquete Python instalable con `pip install -e .`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B combina capas recurrentes lineales Gated DeltaNet con capas de atencion dispersa QSA en una proporcion de tres a uno por grupo de cuatro capas, y anade una subcapa MoE en cada capa. El decodificador de texto tiene 40 capas (grupos de cuatro, numeradas desde cero). Las capas GDN transportan un estado recurrente entre tokens; las QSA seleccionan bloques de contexto mediante un indexer, lo que permite medir si una pasada repetida selecciona bloques nuevos.

El preset `front_taper_48` no requiere entrenamiento: reutiliza los pesos originales y hace 48 visitas de capa por token, repitiendo cuatro capas QSA con distinto numero de pasadas (capa 15 cuatro veces, capas 19 y 23 tres veces, capa 27 dos veces). Cada visita extra toma como entrada el estado oculto de la visita anterior y la siguiente capa recibe una mezcla ponderada hacia la primera pasada. El autor descarta repetir grupos completos porque repetir capas GDN exige estados recurrentes adicionales (36 estados extra de `[32, 128, 128]` en FP32, unos 72 MiB por secuencia en BF16) y porque las compuertas de escritura y retencion de GDN (media de beta entre 0.43 y 0.58, retencion media por token entre 0.81 y 0.97, semivida de decaimiento de 3,3 a 25 tokens) no permiten desactivar el decaimiento, lo que degrada la informacion previa. La seleccion de capas a repetir se baso en dos metricas: el angulo de paso del estado oculto y el porcentaje de bloques nuevos del indexer.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy por defecto.
- Razonamiento multi-salto sobre contexto disperso: el autor reporta mejora en recuperacion dispersa de cuatro saltos.
- Finalizacion de codigo en Python: se reporta mejora en los probes de completado.
- Recuperacion de contexto largo mediante atencion dispersa QSA con indexer de bloques.
- Ejecucion en CPU y en GPU (el ejemplo de la model card usa `--device cpu`).
- Modo de comparacion con el grafo original mediante el preset `stock_40`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada.
- Capacidades multilingues: no disponible.
- Vision, audio o modo thinking: no disponible.

## Casos de uso

- Recuperacion de definiciones en prompts largos: cuando un pasaje nombra una funcion y otro contiene su definicion, la segunda pasada por las capas QSA repetidas puede formular una consulta distinta y localizar el bloque de definicion, segun el experimento descrito en la model card.
- Completado de codigo en asistentes de desarrollo: el autor reporta mejora en los probes de finalizacion de Python, por lo que el preset puede usarse como alternativa al grafo original en tareas de autocompletado dentro del editor.
- Razonamiento sobre documentacion tecnica con referencias cruzadas: la mejora en recuperacion de cuatro saltos lo hace adecuado para responder preguntas que requieren encadenar cuatro fragmentos dispersos del contexto.
- Evaluacion de arquitecturas de profundidad recurrente: el runner permite inspeccionar el schedule con `qwen4-sparse-loop inspect --preset front_taper_48` y comparar contra `stock_40`, util para investigadores que estudien loops sin reentrenar.
- Prototipado en CPU: el ejemplo oficial ejecuta una generacion de ocho tokens en CPU con el checkpoint BF16, lo que permite pruebas funcionales sin GPU dedicada.
- Experimentacion con schedules personalizados: al ser un paquete instalable (`pip install -e .`), permite modificar el numero de visitas por capa y medir el efecto sobre las metricas de paso y de bloques nuevos del indexer.
- Generacion de texto general con compromiso controlado: el autor documenta el coste en prosa (entropia cruzada de 2,953 a 2,979), de modo que puede emplearse en tareas donde la recuperacion estructurada prime sobre la fluidez.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones internas del autor, no benchmarks estandarizados.

| Metrica | Stock (40 capas) | `front_taper_48` |
|---|---|---|
| Margen objetivo en recuperacion dispersa de cuatro saltos | +8,29 | +9,16 |
| Entropia cruzada en prosa | 2,953 | 2,979 |
| Entropia cruzada global | la mas baja (stock) | superior a stock |

| Capa QSA | Angulo de paso por visita (1.a a 4.a) | Bloques nuevos del indexer (2.a a 4.a visita) | Visitas por defecto |
|---|---:|---:|---:|
| 15 | 16,0° → 12,2° → 10,5° → 10,2° | 34,7 % → 47,3 % | 4 |
| 19 | 9,8° → 9,0° → 9,2° → 9,4° | 22,4 % → 26,6 % | 3 |
| 23 | 32,5° → 19,3° → 15,2° → 14,9° | 39,4 % → 54,1 % | 3 |
| 27 | 9,7° → 8,2° → 7,7° → 7,5° | 15,8 % → 26,4 % | 2 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint se ejecuta en BF16 y el estado GDN en FP32; cada estado recurrente adicional ocupa `[32, 128, 128]` en FP32 (unos 2 MiB) y el autor cifra 36 estados extra en 72 MiB por secuencia.
- GPU recomendadas: no disponible. El modelo base de 35.000 millones de parametros totales en BF16 requiere del orden de 70 GB solo para pesos, lo que excede GPUs de consumo; no se confirma en la informacion proporcionada.
- Cabe en GPU de consumo: no disponible; el ejemplo oficial usa CPU.
- Opciones de despliegue: paquete Python propio del repositorio (`qwen4-sparse-loop generate`), con soporte de `--device cpu` y `--mode stream`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El preset realiza 48 visitas de capa por token frente a 40 del stock, un 20 % mas de computo de capa.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Sparse-Looped | 35.000 M | 3.000 M | no disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (stock, preset `stock_40`) | 35.000 M | 3.000 M | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de otros fabricantes con MoE de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es contra el propio modelo base en su grafo original: el preset repetido mejora el margen en recuperacion de cuatro saltos (+8,29 a +9,16) a costa de un aumento de entropia cruzada en prosa (2,953 a 2,979). No se han publicado comparaciones con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- El autor documenta un compromiso explicito: la mejora en recuperacion dispersa y en codigo viene acompanada de un empeoramiento de la entropia cruzada en prosa (2,953 a 2,979).
- Repetir grupos completos de capas degrada el rendimiento: los streams residuales intermedios crecen unas 2,6 veces y caen los margenes en probes de simbolos de codigo y recuperacion de tres saltos.
- La capa QSA 11 se deja sin repetir porque la atencion y la actualizacion MoE trabajan en direcciones cada vez mas opuestas (coseno de -0,06 a -0,22) y la entropia de atencion cae de 2,43 a 1,82.
- Las compuertas GDN no permiten desactivar el decaimiento: la semivida estimada es de 3,3 a 25 tokens, por lo que incluso tokens de relleno escriben en el estado mientras la informacion previa decae.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.
- No hay datos publicados sobre sesgos, alucinacion, cobertura idiomatica ni rendimiento en benchmarks estandarizados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado; la model card no detalla restricciones adicionales.
- El paquete requiere Python 3.11 o superior y una instalacion editable; no se documentan contenedores ni binarios precompilados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/54rt1n/Qwen4-35B-A3B-Sparse-Looped
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
