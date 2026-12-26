# mulligan/sim-square-broad-r02-baseline-idql

## Resumen

`mulligan/sim-square-broad-r02-baseline-idql` es un agente de control robotico basado en estados, entrenado con el algoritmo IDQL (Implicit Diffusion Q-Learning) sobre la tarea simulada `sim-square-broad`. Forma parte de la campana Mulligan (arXiv:2610.05882, codigo en `github.com/ankile/mulligan`), un marco de investigacion orientado a la evaluacion reproducible de politicas de imitacion y refuerzo en tareas de manipulacion. El autor es la organizacion `mulligan` en Hugging Face.

El modelo combina un actor de difusion con un critico escalar IQL, y se distribuye como cinco checkpoints PyTorch (`policy.pt` mas normalizadores `stats.json`), uno por semilla (semillas 1 a 5), todos en el paso de entrenamiento 250001. El repositorio ocupa 1,4 GB y no publica descargas ni "likes" en el momento de la consulta.

Su relevancia es metodologica: se trata de una linea base ("baseline") dentro de la celda de campana `square_broad_r2_baseline_uniform_no_cf_human_only`, pensada para comparar variantes de entrenamiento (datos humanos de teleoperacion, rollouts de politica y DAgger) sobre una rejilla fija de estados iniciales. No es un modelo de lenguaje: no tiene parametros de lenguaje, contexto textual ni capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | IDQL: actor de difusion con critico escalar IQL, politica basada en estados |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica basada en estados, sin ventana textual) |
| Tipos de cuantizacion | no disponible (checkpoint PyTorch en precision original; no se documentan versiones cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`policy.pt`, pickle) y normalizadores `stats.json` |

Otros datos de la model card:

| Propiedad | Valor |
|---|---|
| Tarea | `sim-square-broad` |
| Ronda del modelo | R2 |
| Brazo | baseline |
| Celda de campana | `square_broad_r2_baseline_uniform_no_cf_human_only` |
| Semillas | 1, 2, 3, 4, 5 (una carpeta por semilla) |
| Paso de entrenamiento | 250001 |
| Tamano del repositorio | 1,4 GB |
| Pipeline (HF) | robotics |

## Arquitectura y entrenamiento

El agente sigue el esquema IDQL: un actor de difusion que genera acciones a partir del estado, entrenado junto a un critico escalar IQL que pesa las muestras del dataset. La politica opera sobre estados (no sobre imagenes, segun la model card: "state-based IDQL agent") y se relee periodo a periodo en el bucle de control de la simulacion.

El entrenamiento utiliza cinco datasets publicados en la organizacion `mulligan`: `sim-square-broad-c00-teleop-baseline` (teleoperacion humana de linea base), `sim-square-broad-c01-baseline-policy-rollouts` y `sim-square-broad-c01-dagger-baseline`, y sus equivalentes `c02` de rollouts y DAgger. La celda de campana indica que los datos son "human_only" y "no_cf" (sin filtrado por clasificador o critico), con muestreo uniforme. Cada semilla tiene su propio fichero de configuracion en `release/run-configs/sim-square-broad-r02-baseline-idql__seed-{1..5}.json` dentro del repositorio de codigo, y las recetas alli permiten reproducir el reentrenamiento. No se documentan numero total de tokens, composicion detallada del dataset, ni uso de RLHF o DPO (no aplica en este dominio).

## Capacidades

- Control de politica en simulacion para la tarea `sim-square-broad` a partir de observaciones de estado.
- Generacion de acciones mediante un actor de difusion condicionado por el estado.
- Evaluacion reproducible: cinco semillas independientes con configuraciones registradas.
- Integracion con el ecosistema de evaluacion Mulligan y Policy Arena para comparar brazos y celdas de campana.
- Aprendizaje a partir de datos mixtos: teleoperacion, rollouts de politica y datos DAgger.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, audio, tool calling ni capacidades de agente conversacional.

## Casos de uso

- Linea base de referencia en experimentos de imitacion: usar los cinco checkpoints como punto de comparacion frente a variantes con filtrado por critico o con datos adicionales, gracias a la rejilla fija de 30000 estados iniciales por checkpoint.
- Reproduccion de resultados del paper: ejecutar las recetas del repositorio `ankile/mulligan` con los ficheros JSON de cada semilla para regenerar exactamente los pesos publicados.
- Analisis de varianza entre semillas: las cinco semillas permiten estimar la dispersion del exito (20150 a 22282 exitos sobre 30000) y detectar si una mejora propuesta excede el ruido de entrenamiento.
- Estudio de tecnicas DAgger en manipulacion simulada: comparar el efecto de anadir `c01` y `c02` de DAgger frente a solo teleoperacion, manteniendo el resto de la configuracion constante.
- Integracion en entornos de evaluacion automatizada: cargar `policy.pt` y `stats.json` en un bucle de simulacion para medir tasas de exito sobre estados iniciales reservados.
- Auditoria de trazabilidad y seguridad de artefactos: el repositorio incluye hashes SHA-256 en `release.json`, util para verificar integridad y procedencia antes de ejecutar los checkpoints.
- Investigacion sobre politicas de difusion en control: el actor de difusion permite estudiar el numero de pasos de denoising y su impacto en latencia y tasa de exito.

## Benchmarks y rendimiento

Los unicos resultados publicados son las evaluaciones de la rejilla de estados iniciales reservada (`sim-square-broad-r00-r03-eval`) para cada semilla. Se presentan a continuacion; no hay resultados comparativos con otros modelos en la informacion disponible.

| Semilla | Exitos | Total | Tasa de exito |
|---|---|---|---|
| seed-1 | 21551 | 30000 | 71,84 % |
| seed-2 | 22282 | 30000 | 74,27 % |
| seed-3 | 21455 | 30000 | 71,52 % |
| seed-4 | 20150 | 30000 | 67,17 % |
| seed-5 | 21170 | 30000 | 70,57 % |

La media de las cinco semillas se situa en torno al 71,1 % de exito, con una dispersion de aproximadamente 7 puntos porcentuales entre la mejor (seed-2) y la peor (seed-4). Los resultados por rollout individual estan en el dataset enlazado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio completo pesa 1,4 GB (incluye cinco checkpoints y normalizadores), por lo que cada checkpoint individual es compatible con GPUs de consumo actuales; el tamano exacto por checkpoint no se indica.
- GPU recomendadas: no disponible. Al ser una politica de difusion de pequeno tamano sobre estados, no requiere aceleradores de datacenter como A100 o H100; una GPU de consumo es suficiente en la practica, aunque no se documenta un modelo concreto.
- Cabida en GPU de consumo: previsiblemente si, dada la escala del repositorio; no hay confirmacion en la informacion disponible.
- Opciones de despliegue: carga nativa en PyTorch (`policy.pt` + `stats.json`); no se documentan exportaciones a ONNX, TensorRT ni integraciones con vLLM, TGI, llama.cpp u Ollama (no aplicables a este tipo de politica).
- Latencia y throughput: no disponibles. Al usar un actor de difusion, la latencia depende del numero de pasos de denoising, pero no se publican mediciones.
- CPU: no se documenta si la inferencia es viable en CPU.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion disponible. Los puntos de comparacion naturales del propio marco Mulligan son las restantes celdas de campana de la misma tarea `sim-square-broad` (variantes con filtrado por critico, datos adicionales o configuraciones no uniformes), cuyos resultados no se incluyen en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `mulligan/sim-square-broad-r02-baseline-idql` | no disponible | no aplica | MIT | Hugging Face (repo de 1,4 GB, 0 descargas) |
| Otras celdas de Mulligan (`square_broad_r2_*`) | no disponible | no aplica | MIT (segun el repositorio) | no disponible en la informacion proporcionada |
| Politicas IQL/IDQL externas | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio restringido: el agente esta entrenado exclusivamente para la tarea simulada `sim-square-broad`; no se documenta transferencia a robot real ni a otras tareas.
- Sin capacidades de lenguaje: no admite instrucciones en lenguaje natural, razonamiento simbolico ni uso conversacional; no debe describirse como un modelo de lenguaje.
- Riesgo de sobreajuste a la rejilla de evaluacion: las metricas provienen de una rejilla fija de estados iniciales y pueden no reflejar el rendimiento en distribuciones desplazadas.
- Varianza entre semillas: la diferencia de 7 puntos porcentuales entre semillas indica que las mejoras pequenas deben interpretarse con cautela.
- Naturaleza de los datos: los datos de entrenamiento excluyen filtrado por critico (`no_cf`) y son solo humanos mas datos generados; los resultados no generalizan a configuraciones con anotaciones o filtrado adicional.
- Seguridad al cargar: los ficheros `.pt` son pickles de PyTorch; la model card advierte explicitamente de cargarlos solo en un entorno de confianza. Verificar los SHA-256 de `release.json` antes de su uso.
- Licencia MIT: permite uso comercial y modificacion con atribucion; no obstante, el autor no ofrece garantias sobre el comportamiento de la politica en entornos fisicos.
- Sin cuantizaciones ni formatos alternativos publicados: no hay versiones GGUF, ONNX ni safetensors en la informacion disponible.
- Idiomas: no aplica; el campo de idiomas figura como no disponible porque el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/mulligan/sim-square-broad-r02-baseline-idql
- Paper: https://arxiv.org/abs/2610.05882
- Codigo: https://github.com/ankile/mulligan
- Web del proyecto: https://mulligan.page
- Evaluaciones (Policy Arena): https://arena.mulligan.page
- Organizacion en Hugging Face: https://huggingface.co/mulligan
- Dataset de evaluacion: https://huggingface.co/datasets/mulligan/sim-square-broad-r00-r03-eval
- Dataset de teleoperacion: https://huggingface.co/datasets/mulligan/sim-square-broad-c00-teleop-baseline
- Dataset de rollouts c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-baseline-policy-rollouts
- Dataset DAgger c01: https://huggingface.co/datasets/mulligan/sim-square-broad-c01-dagger-baseline
- Dataset de rollouts c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-baseline-policy-rollouts
- Dataset DAgger c02: https://huggingface.co/datasets/mulligan/sim-square-broad-c02-dagger-baseline
