# ikimyaii/HGRN-340M-semi-structured-ELSA-90pct-lam3e-3

## Resumen

HGRN-340M-semi-structured-ELSA-90pct-lam3e-3 es un punto de control derivado del modelo base m-a-p/340M-20B-HGRN-pure-baseline, al que se ha aplicado una poda semi-estructurada del 90 % mediante ELSA (paper arXiv:2510.01650), un metodo de poda basado en ADMM. El resultado es un modelo de lenguaje de unos 341 millones de parametros (segun los metadatos del Hub) en el que todas las capas lineales internas de los bloques conservan exactamente el 10 % de sus pesos por fila, mientras que los embeddings y la cabeza de salida (lm_head) permanecen densos.

Lo publica el usuario ikimyaii como linea base ("baseline") para los modelos EHWS de su cuenta, con el objetivo de medir el efecto de la poda semi-estructurada a nivel de fila sobre una arquitectura HGRN (Hierarchically Gated Recurrent Neural Network), una red recurrente con puertas jerarquicas y atencion lineal. El interes practico es doble: por un lado documenta el coste de calidad de eliminar el 90 % de los pesos con un presupuesto por fila perfectamente equilibrado (168 capas podadas, densidad 0,8995), y por otro sirve como referencia reproducible porque todo el proceso de poda se ejecuto en 2,08 horas sobre una sola A100 de 40 GB.

La ficha refleja que el modelo es un experimento de investigacion con descargas y likes nulos en el momento de su publicacion, sin licencia ni idiomas declarados, y con un deterioro de perplejidad muy marcado (de 21,96 a 154,48 en WikiText-2), por lo que debe tratarse como material de estudio y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HGRN (red recurrente con puertas jerarquicas y atencion lineal), derivada del modelo base m-a-p/340M-20B-HGRN-pure-baseline |
| Parametros totales | 341.148.672 (metadatos del Hub; no se especifica cuantos son activos tras la poda) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento de poda uso secuencias de 2.048 tokens |
| Tipos de cuantizacion | No disponible; los pesos se publican en bf16/safetensors |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (tamano del repositorio: 1,4 GB) |
| Sparsity de las capas podadas | 0,8995 (objetivo: 90 % semi-estructurado por fila) |
| Capas podadas | 168 capas lineales internas de los bloques; embeddings y lm_head densos |
| Modelo base | m-a-p/340M-20B-HGRN-pure-baseline (finetune) |
| Requisito de carga | Instalar `flash-linear-attention` (`import fla`) y usar `AutoModelForCausalLM.from_pretrained(...)` |

## Arquitectura y entrenamiento

La arquitectura subyacente es HGRN, una familia de modelos recurrentes que sustituye la autoatencion clasica por puertas jerarquicas con decaimiento y mecanismos de atencion lineal, lo que reduce la complejidad frente a un transformer estandar. Sobre esa base se aplico ELSA ("official code"), un procedimiento de poda con ADMM que, en esta variante, se ejecuto con la proyeccion por filas (`--admm_comparison_group=row`) para imponer una restriccion semi-estructurada: cada fila de cada capa lineal podada conserva exactamente el mismo numero de pesos no nulos (el 10 % superior). La model card aclara que esa opcion es un anadido del autor sobre el codigo original de ELSA y que el paper no reporta ese ajuste.

El protocolo de poda es el de la ejecucion propia de ELSA sobre HGRN-1.3B al 80 %, sin cambios entre modelos: 4.096 pasos de ADMM, un paso de la variable z cada 32 pasos, lote de 1 × 8 con acumulacion, tasa de aprendizaje 2e-4, lambda 3e-3 (en lugar del 0,01 del paper, lo que el autor llama su variante de ajuste de la penalizacion), bf16, 32.768 secuencias de 2.048 tokens de C4 tokenizadas con el tokenizador del modelo y semilla 0. El proceso completo duro 2,08 horas en una A100 de 40 GB. No se menciona RLHF, DPO ni entrenamiento adicional posterior a la poda.

## Capacidades

- Generacion de texto autoregresiva: el modelo mantiene la interfaz de `AutoModelForCausalLM` del modelo base, por lo que puede generar texto continuando una secuencia.
- Razonamiento basico y tareas de completado: los resultados de lm-evaluation-harness muestran que conserva cierta capacidad en tareas de sentido comun y comprension (por encima de la media aleatoria, aunque lejos del modelo denso).
- Manejo de secuencias de hasta 2.048 tokens: es la longitud usada durante la poda; no hay informacion sobre extension de contexto.
- Capacidad multilingue: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible; no hay evidencia en la model card.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no disponibles; es un modelo puramente textual.
- Aprovechamiento de hardware con sparse: la distribucion por filas perfectamente equilibrada (mismo numero de no nulos en las 168 capas) permite, en principio, kernels sparse equidistantes, aunque el repositorio no publica kernels propios.

## Casos de uso

- Estudio de la degradacion por poda: este modelo es una referencia controlada para medir cuanto se pierde al comprimir un HGRN de 341 M al 90 % de sparsity semi-estructurada por fila, comparando su perplejidad y sus resultados zero-shot con los del modelo denso m-a-p/340M-20B-HGRN-pure-baseline.
- Reproduccion de experimentos ADMM/ELSA: la configuracion completa (4.096 pasos, lambda 3e-3, semilla 0, 32.768 secuencias de 2.048 tokens de C4) y el coste de 2,08 horas en A100 40 GB permiten reproducir el proceso y usar los pesos como punto de partida para variar hiperparametros.
- Investigacion en hardware de inferencia sparse: al garantizar exactamente el mismo numero de pesos no nulos por fila, el modelo sirve para validar kernels de multiplicacion sparse por filas y estimar el speedup maximo teorico a 10 % de densidad.
- Base para metodos de recuperacion (re-warming / recuperacion de pesos): los checkpoints podados como este se usan habitualmente para probar estrategias de reentrenamiento ligero o reconstruccion de pesos y comprobar si se recupera perplejidad.
- Evaluacion de variantes EHWS: la model card lo declara explicitamente como baseline para los modelos EHWS de la misma cuenta, por lo que actua como punto de comparacion obligado en esa linea de trabajo.
- Experimentos docentes sobre compresion de modelos: por su tamano (1,4 GB) y su coste de carga bajo con `flash-linear-attention`, es util en entornos academicos para demostrar el compromiso entre sparsity y calidad (perplejidad 21,96 → 154,48 en WikiText-2).

## Benchmarks y rendimiento

Resultados facilitados por el autor (evaluacion con el protocolo de ELSA, fp16, medida de una sola ejecucion):

| Metrica | Denso | Este modelo |
|---|---|---|
| Perplejidad WikiText-2 | 21,96 | 154,48 |
| Perplejidad C4 | 21,94 | 77,57 |

Precision zero-shot con lm-evaluation-harness:

| Tarea | Denso | Este modelo |
|---|---|---|
| arc_challenge | 0,2628 | 0,1741 |
| arc_easy | 0,6153 | 0,3338 |
| boolq | 0,6028 | 0,5248 |
| hellaswag | 0,3423 | 0,2680 |
| openbookqa | 0,2380 | 0,1140 |
| rte | 0,5126 | 0,5271 |
| winogrande | 0,5059 | 0,5178 |
| **Media** | **0,4400** | **0,3513** |

Notas sobre los resultados: el autor mide una sparsity efectiva de 0,8995 en las capas podadas y verifica que las 168 capas tienen el mismo numero de no nulos por fila. No se publican resultados de MMLU, HumanEval ni GSM8K, ni comparativas con otros modelos podados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 341 M de parametros en bf16 equivalen a unos 0,7 GB de pesos; con el overhead de activaciones y el entorno de `flash-linear-attention`, cabe comodamente en menos de 2 GB de VRAM.
- GPUs recomendadas: el proceso de poda se ejecuto en una A100 40 GB, pero la inferencia no requiere nada parecido; cualquier GPU con al menos 2-4 GB de VRAM es suficiente.
- Consumer GPU: si, cabe en practicamente cualquier GPU de consumo actual (por ejemplo, RTX 3060, RTX 4090 o GPUs integradas con memoria compartida), y tambien en CPU.
- Opciones de despliegue: carga mediante `AutoModelForCausalLM.from_pretrained(...)` con `flash-linear-attention` installedos (`import fla`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al ser pesos sparse no estandar no se asume soporte en esos motores.
- Latencia y throughput: no disponibles; no se aportan mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 / C4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (HGRN-340M, 90 % semi-estructurado) | 341 M | No disponible (2.048 tokens en poda) | 154,48 / 77,57 | No disponible | Disponible en Hugging Face (0 descargas al publicarse) |
| m-a-p/340M-20B-HGRN-pure-baseline (denso) | No disponible (nombre sugiere 340 M) | No disponible | 21,96 / 21,94 | No disponible | Disponible en Hugging Face |
| Otros modelos HGRN podados con ELSA | No disponible | No disponible | No disponible | No disponible | No disponibles en la informacion proporcionada |

Comparativa con transformers de tamano equivalente: no disponible, ya que la model card no aporta datos de modelos de otra familia.

## Limitaciones y advertencias

- Degradacion severa de calidad: la perplejidad en WikiText-2 pasa de 21,96 a 154,48 (unas 7 veces mayor) y la media zero-shot cae de 0,4400 a 0,3513; en arc_easy se hunde de 0,6153 a 0,3338 y en openbookqa de 0,2380 a 0,1140.
- Riesgo alto de alucinacion: con una tasa de error de modelado tan alta, la generacion libre producira texto incoherente o incorrecto con frecuencia; no debe usarse en tareas de usuario final sin validacion.
- Se mide una sola ejecucion: los resultados se reportan como una unica ejecucion con semilla 0, sin intervalos de confianza ni multiples semillas.
- Restricciones de licencia desconocidas: no hay licencia declarada ni en la informacion del Hub ni en la model card; el uso comercial es incierto y debe consultarse al autor.
- Idiomas no declarados: no hay evidencia de soporte multilingue ni de evaluacion en castellano.
- Requisito de dependencia no estandar: hay que instalar `flash-linear-attention` para cargar el modelo; sin ella la carga puede fallar.
- Pesos sparse no estandar: la poda semi-estructurada por fila no sigue el formato 2:4 habitual, por lo que la mayoria de motores de inferencia optimizados para dense o para 2:4 no aprovecharan la sparsity y, en el mejor caso, ejecutaran los pesos como si fueran densos.
- Estado experimental: 0 descargas y 0 likes en el momento de la publicacion; el modelo es un artefacto de investigacion, sin historial de uso ni mantenimiento.
- No hay informacion sobre sesgos, filtros de seguridad ni comportamiento en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ikimyaii/HGRN-340M-semi-structured-ELSA-90pct-lam3e-3
- Modelo base: https://huggingface.co/m-a-p/340M-20B-HGRN-pure-baseline
- Paper de ELSA: https://arxiv.org/abs/2510.01650
- Biblioteca `flash-linear-attention` (requerida para cargar el modelo): no disponible como enlace en la informacion proporcionada
- Repositorio de codigo de ELSA: no disponible como enlace en la informacion proporcionada
