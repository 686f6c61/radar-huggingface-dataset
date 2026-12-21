# ahrazzle/aletheia-homing-cx

## Resumen

Aletheia Homing-CX es un micro-modelo de 20.481 parametros desarrollado por ahrazzle (Moissanite Labs / Foundation-0) que actua como monitor de ejecucion para agentes y workers en produccion. Su tarea no es generar texto, sino analizar el flujo de logs de una ejecucion en curso y emitir una senal temprana de fallo o deriva, clasificando la trayectoria en cuatro estados: `CONVERGING`, `ORBITING`, `DRIFTING` y `UNCERTAIN`.

Tecnicamente es una red recurrente GRU de una sola capa y 64 unidades que consume hasta 20 ventanas de prefijo causal con 19 caracteristicas numericas de log (bytes acumulados, eventos de herramienta, repeticion de bigramas, entropia de bytes, tokens de error, velocidad, burstiness). El modelo esta cuantizado en INT8 (86,57 KiB) y se ejecuta unicamente en CPU usando la biblioteca estandar de Python 3, con un kernel C11 opcional para aceleracion.

Su relevancia radica en la combinacion de coste practicamente nulo (0,2021 ms p50 para una trayectoria completa de 20 pasos en un Intel Core i9-11900H) con una senal predictiva util: AUROC 0,7918 en t=20, por encima de una regresion logistica (0,6741) y de una heuristica simple (0,7304). Es un ejemplo de especializacion extrema en lugar de escalado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GRU de una capa, 64 unidades, con concatenacion de estado medio y final |
| Parametros totales | 20.481 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 20 ventanas de prefijo causal, 19 caracteristicas por ventana |
| Tipos de cuantizacion | INT8 (artefacto de pesos de 86,57 KiB) |
| Idiomas soportados | en (etiquetas de log en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto propio cargado con libreria `custom`; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una red recurrente GRU de una sola capa con 64 unidades ocultas que procesa hasta T=20 ventanas de prefijo causal. Cada ventana contiene 19 caracteristicas numericas extraidas del flujo de log: `cum_bytes_log1p`, `delta_bytes_log1p`, deltas de eventos de herramienta, escritura, lectura y shell, unicidad de lineas, repeticion de bigramas, entropia de bytes, conteo de tokens de error, velocidad y burstiness. Las caracteristicas se estandarizan con media y desviacion tipica calculadas solo en entrenamiento y se recortan al intervalo [-6,0, +6,0]. La salida combina el estado final del GRU con el estado medio del prefijo, de modo que tanto el instante mas reciente como la trayectoria completa influyen en la prediccion. La probabilidad de fallo se mapea a los cuatro estados `CONVERGING`, `ORBITING`, `DRIFTING` y `UNCERTAIN` mediante umbrales fijados sobre validacion.

El entrenamiento uso 8.382 trayectorias de ejecucion anonimizadas, divididas en 5.448 de entrenamiento, 1.257 de validacion y 1.677 de prueba, con un protocolo estrictamente cronologico (`train_max < val_min`, `val_max < test_min`). Antes de la extraccion de caracteristicas se eliminaron los pies de estado terminal para evitar fuga de informacion sobre el resultado a predecir. La seleccion de arquitectura se hizo solo con AUROC de validacion: la GRU de 64 unidades (AUROC medio de validacion 0,7259) se impuso a un integrador de fase en anillo SO(2) de 6.370 parametros. El modelo tambien incluye un kernel C11 portable (`homing_cx.c`) accesible via `ctypes`, con paridad numerica respecto a la ruta Python (diferencia maxima de 2,22e-16).

## Capacidades

- Deteccion temprana de fallo o estancamiento en trayectorias de ejecucion de agentes y workers.
- Clasificacion de trayectoria en cuatro estados: `CONVERGING`, `ORBITING`, `DRIFTING` y `UNCERTAIN`.
- Prediccion causal sobre prefijos: solo usa informacion disponible hasta el paso actual, sin fuga de futuro.
- Inferencia en CPU sin GPU, sin PyTorch ni NumPy, usando solo la biblioteca estandar de Python 3 (`python3 -I -S -B`).
- Aceleracion opcional mediante kernel C11 con `ctypes` y paridad bit a bit con la ruta Python.
- Verificacion de integridad en tiempo de carga: `SHA256SUMS` pre-parse y apertura con `O_NOFOLLOW`.
- No soporta generacion de texto, tool calling, razonamiento general ni capacidades multilingues: es un clasificador binario/multiclase de senal.

## Casos de uso

- Monitorizacion de pipelines de agentes en produccion: el modelo consume el flujo de log de un agente en ejecucion y emite una alerta temprana cuando la trayectoria pasa a `DRIFTING` u `ORBITING`, permitiendo que un operador o un sistema de guardas deterministicas intervenga antes de agotar presupuesto de turnos.
- Orquestacion de workers con presupuesto de tiempo: integrado en el bucle de control, la senal de `ORBITING` puede disparar una reduccion de turnos o un cambio de estrategia, manteniendo siempre los timeouts deterministicos como unico mecanismo de terminacion.
- Auditoria de ejecuciones historicas: al procesar trayectorias almacenadas con el mismo formato de 19 caracteristicas, permite etiquetar retroactivamente runs fallidos y alimentar analisis de causa raiz.
- Sistemas embebidos o entornos sin GPU: al ocupar 86,57 KiB y ejecutarse con la biblioteca estandar de Python, es viable en contenedores minimos, nodos de borde o entornos aislados sin acceso a red.
- Filtrado previo en bucles de evaluacion de agentes: descarta rapidamente trayectorias claramente condenadas antes de lanzar evaluaciones costosas, reduciendo el gasto computacional en experimentos.
- Telemetria de bajo coste en plataformas multi-tenant: con 0,2021 ms p50 por trayectoria completa, el coste por evaluacion es despreciable incluso con miles de ejecuciones concurrentes en una sola CPU.
- Capa de senal complementaria a heuristicas: combinado con una heuristica simple de estancamiento, cubre el punto ciego del modelo en timeouts de estancamiento no vistos.

## Benchmarks y rendimiento

| Metrica | t=8 | t=20 |
|---|---|---|
| AUROC | 0,7288 | 0,7918 |
| PR-AUC | 0,5243 | 0,5831 |
| F1 | no disponible | 0,5469 |

| Baseline | AUROC en t=20 |
|---|---|
| Aletheia Homing-CX | 0,7918 |
| Regresion logistica | 0,6741 |
| Heuristica simple | 0,7304 |

| Medida de latencia (Intel Core i9-11900H, CPU) | p50 | p99 |
|---|---|---|
| Trayectoria completa de 20 pasos | 0,2021 ms | 0,2096 ms |
| Paso unico | 0,0174 ms | 0,0193 ms |

Datos adicionales de la model card: AUROC medio de validacion de 0,7259 para la GRU de 64 unidades; mejora de +0,0662 en t=4 y +0,1000 en t=8 frente a nulos por caracteristica seleccionados en validacion. En recall de timeouts de estancamiento no vistos, el modelo obtiene 0,000 frente a 0,850 de una heuristica simple.

## Requisitos de hardware

- VRAM: 0 (modelo solo CPU). Artefacto de pesos de 86,57 KiB en INT8.
- GPU: no requiere ninguna; no se ha disenado para GPU.
- CPU de referencia: Intel Core i9-11900H, con 0,2021 ms p50 y 0,2096 ms p99 para una trayectoria completa de 20 pasos.
- Cabe en cualquier CPU consumer, incluso en entornos con recursos muy limitados.
- Despliegue: Python 3 con biblioteca estandar (`python3 -I -S -B`), sin PyTorch ni NumPy; kernel C11 opcional via `ctypes`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: aproximadamente 4.947 trayectorias por segundo en un solo hilo a partir del p50 de 0,2021 ms (calculo derivado de los datos proporcionados).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aletheia Homing-CX | 20.481 | 20 ventanas x 19 caracteristicas | Clasificacion de trayectoria de log | Apache 2.0 | Hugging Face |
| Regresion logistica (baseline del autor) | no disponible | 20 ventanas | Clasificacion de trayectoria de log | no disponible | Baseline interno |
| Heuristica simple (baseline del autor) | 0 | no aplica | Deteccion de estancamiento | no disponible | Baseline interno |
| Integrador de fase en anillo SO(2) (ablacion) | 6.370 | 20 ventanas | Clasificacion de trayectoria de log | no disponible | Ablacion interna |

No se dispone de comparativas con modelos publicos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Punto ciego critico: recall de 0,000 en timeouts de estancamiento no vistos, frente a 0,850 de una heuristica simple. Los timeouts deterministicos deben seguir siendo el unico mecanismo de terminacion.
- El modelo es solo advisory: no debe usarse para controlar ni terminar ejecuciones.
- Entrenado unicamente con trayectorias en ingles; no hay evidencia de generalizacion a otros idiomas.
- Entrenado con 8.382 trayectorias anonimizadas; el dominio de aplicacion esta acotado al formato de log y a las 19 caracteristicas definidas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y falsos negativos en la senal de alerta; el F1 en t=20 es 0,5469.
- La seleccion de arquitectura se hizo solo con validacion; no hay evaluacion independiente de terceros.
- Licencia Apache 2.0 permite uso comercial con atribucion y sin garantias.
- Requiere respetar el protocolo de extraccion de caracteristicas (estandarizacion con media y desviacion de entrenamiento, recorte a [-6,0, +6,0], eliminacion de pies de estado terminal) para reproducir los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/ahrazzle/aletheia-homing-cx
- Coleccion Aletheia Specialists: https://huggingface.co/collections/ahrazzle/aletheia-specialists-verified-local-micro-models-6b06db93095bca54db37fd87
- GitHub: https://github.com/Foundation-0/aletheia
- Licencia: https://huggingface.co/ahrazzle/aletheia-homing-cx/blob/main/LICENSE
- Perfil del autor: https://huggingface.co/ahrazzle
