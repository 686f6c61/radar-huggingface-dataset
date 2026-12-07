# Code0000/muse-glimmer-30b-iq4r-v4-control-vectors

## Resumen

Muse-glimmer-30b-iq4r-v4-control-vectors es un paquete de vectores de control (control vectors) para el modelo base `muse-glimmer-30b-iq4r-v4`, publicado por el usuario Code0000. No se trata de un modelo de lenguaje completo, sino de un artefacto de steering de activaciones que se aplica sobre un modelo ya cuantizado (el sufijo iq4r sugiere una cuantizacion de tipo IQ4 en formato GGUF, y el 30b apunta a unos 30 mil millones de parametros). El paquete esta pensado para su uso con Radiance (PR #932 / CAST v3), un runtime de inferencia que soporta control vectors a traves de ficheros `.rad`.

El objetivo del paquete es modular el comportamiento del modelo base en multiples dominios mediante la inyeccion de vectores en capas intermedias (banda de steering en las capas 15 a 20, con capa de router en la 20), operando en modo answer-only (sin bloque de razonamiento, con `think_end_id = -1`). Segun la model card, la evaluacion en siete dominios reporta una mejora del macro score de 0.5051 a 0.5694 (+6.43 puntos porcentuales) y una reduccion del 3.2% en el numero medio de tokens generados.

La relevancia de este artefacto es acotada pero tecnica: ilustra el uso de activation steering como alternativa ligera al fine-tuning para ajustar el comportamiento de un LLM en produccion, sin reentrenar pesos. El repositorio tiene 0 descargas y 0 likes, y el tamano del repo es de 0.0 GB, lo que sugiere que los ficheros de vectores son muy pequenos en comparacion con el modelo base. La metadata de parametros totales registrada (592.384) no es coherente con un modelo de 30B y probablemente corresponde a los tensores del propio vector de control, no al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de control vectors; modelo base no descrito en la model card) |
| Parametros totales | 592.384 (metadata del repo, no del modelo base); modelo base denominado 30b, valor exacto no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ4 (inferido del sufijo iq4r); formato GGUF para el vector de control |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`control-vector.gguf` + `control-vector.json`) para Radiance `.rad` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base `muse-glimmer-30b-iq4r-v4`; solo se especifica que el artefacto publicado es un paquete de control vectors. Estos vectores se aplican mediante activation steering sobre una banda de capas (15 a 20) con una capa de router en la 20 y un coeficiente `alpha_answer = 0.028`. El modo de operacion es answer-only, con `think_end_id = -1`, lo que implica que el steering se aplica en la fase de respuesta sin separador de razonamiento explicito.

No se detalla el procedimiento de obtencion de los vectores (pares contrastivos, direcciones medias por dominio, etc.), ni el numero de tokens o composicion del dataset empleado. Tampoco se documenta si hubo RLHF, DPO o cualquier otra etapa de alineamiento en el modelo base. La unica innovacion tecnica descrita es la integracion con Radiance (PR #932 / CAST v3) y el uso de un router por capa para combinar las direcciones de control.

## Capacidades

- Steering de comportamiento multi-dominio sobre el modelo base mediante vectores de activacion.
- Modo answer-only: genera respuestas directas sin bloque de razonamiento (etiquetas think desactivadas via `think_end_id = -1`).
- Reduccion de la longitud de respuesta: -3.2% de media en tokens generados segun la evaluacion del autor.
- Mejora agregada del macro score en 7 dominios: +6.43 puntos porcentuales.
- Integracion con el runtime Radiance mediante ficheros `control-vector.gguf` y `control-vector.json`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingues para este artefacto.

## Casos de uso

- Ajuste de estilo y formato de respuesta en produccion: aplicar el vector para forzar respuestas concisas y directas (modo answer-only) sin reentrenar el modelo base, reduciendo el consumo de tokens en un 3.2% segun la evaluacion del autor.
- Despliegue con Radiance: integrar el par `control-vector.gguf` + `control-vector.json` junto al fichero `.rad` del modelo y activar `control-vector: on` en el YAML para habilitar el steering en inferencia.
- Experimentacion en investigacion sobre activation steering: usar el paquete como referencia para estudiar el efecto de bandas de capas concretas (15 a 20) y coeficientes alpha bajos (0.028) sobre el comportamiento del modelo.
- Evaluacion comparativa de dominios: reproducir la evaluacion de 7 dominios descrita en `benchmark_summary.json` para medir el impacto del steering en tareas especificas antes de adoptarlo en produccion.
- Control de verbosidad en asistentes conversacionales: reducir la longitud media de respuesta en pipelines donde el coste por token es critico, manteniendo la calidad agregada segun el macro score reportado.
- Prototipado rapido de variantes de comportamiento: generar distintas versiones del mismo modelo base cambiando solo el paquete de control vectors, sin duplicar pesos ni reentrenar.

## Benchmarks y rendimiento

| Metrica | Base | Con control vectors | Delta |
|---|---|---|---|
| Macro score (7 dominios) | 0.5051 | 0.5694 | +6.43 pp |
| Tokens medios | 1117.3 | 1081.0 | -3.2% |

Los resultados por dominio no se incluyen en la informacion proporcionada; la model card remite a `benchmark_summary.json`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el modelo base; el paquete de control vectors ocupa 0.0 GB segun el tamano del repo, por lo que el coste adicional de memoria es despreciable.
- GPU recomendadas: no disponibles. El modelo base de ~30B en cuantizacion IQ4 requiere tipicamente GPUs de 24 GB o superiores, pero este dato no se confirma en la informacion proporcionada.
- Cabe en consumer GPU: no confirmado; depende del modelo base y del runtime Radiance.
- Opciones de despliegue: Radiance (PR #932 / CAST v3) con soporte de control vectors. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muse-glimmer-30b-iq4r-v4-control-vectors | no disponible (modelo base ~30B) | no disponible | macro score 0.5694 en 7 dominios (autor) | Apache 2.0 | Hugging Face (0 descargas) |
| Alternativas de control vectors | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El artefacto no es un modelo autonomo: requiere el modelo base `muse-glimmer-30b-iq4r-v4` y el runtime Radiance para funcionar.
- Los benchmarks reportados (+6.43 pp de macro score, -3.2% de tokens) proceden del autor y no han sido verificados de forma independiente; el repositorio tiene 0 descargas y 0 likes.
- El modo answer-only con `think_end_id = -1` desactiva el razonamiento explicito, lo que puede degradar tareas que se beneficien de cadenas de pensamiento largas.
- No se documentan sesgos conocidos, riesgos de alucinacion especificos ni limitaciones de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se aplica al paquete de vectores; la licencia del modelo base debe verificarse por separado.
- La metadata de parametros totales (592.384) no corresponde al modelo base y puede inducir a error si se interpreta como tamano del modelo.
- No hay garantias de compatibilidad con runtimes distintos de Radiance (PR #932 / CAST v3).

## Enlaces

- Hugging Face: https://huggingface.co/Code0000/muse-glimmer-30b-iq4r-v4-control-vectors
- Radiance PR #932 / CAST v3: https://codeberg.org/StillDeadcode/radiance/pulls/932
- Fichero de benchmarks referenciado: `benchmark_summary.json` (en el repositorio de Hugging Face)
