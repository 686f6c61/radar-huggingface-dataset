# garipovroma/inkling2-mini-onehop-calendar-lens

## Resumen

`garipovroma/inkling2-mini-onehop-calendar-lens` no es un modelo de lenguaje, sino un conjunto de lentes de interpretabilidad (transladores residuales de bajo rango, uno por visita de capa) entrenados sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Su funcion es leer, en el ultimo token del prompt, la respuesta a preguntas de un solo salto (one-hop) a partir de los estados internos del modelo, sin necesidad de generar texto. Tecnicamente son mapas lineales de rango 64 (rango 16 para el experimento in_dist) que se aplican sobre el estado residual de cada visita y se proyectan con el `lm_head` del modelo base.

El modelo base Inkling-2-Mini tiene una arquitectura con 48 visitas de capa (capas 0-5 una vez, 6-17 tres veces, 18-23 una vez), lo que sugiere un transformer con reutilizacion de bloques intermedios (tipo looped transformer). Las lentes se entrenaron sobre el dataset `garipovroma/inkling2-mini-onehop-large`, que combina EntityQuestions, BEAR_big, aritmetica de una operacion y preguntas de calendario (dia de la semana, mes, fecha, siguiente y anterior). El trabajo se enmarca en el Looped Lens Challenge, una iniciativa centrada en interpretar modelos con capas reutilizadas.

La relevancia es doble: por un lado, ofrece una metodologia reproducible para extraer conocimiento latente de modelos looped; por otro, publica readouts detallados (top-20 de tokens y probabilidades por visita) y un informe completo con resultados. El repo pesa 2,2 GB y se distribuye bajo CC-BY-SA-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes residuales de bajo rango (transladores lineales) sobre el modelo base `thinkingmachines/Inkling-2-Mini` (48 visitas de capa) |
| Parametros totales | No disponible para las lentes; el modelo base no reporta cifra en la informacion disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos de las lentes almacenados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | safetensors (`U`, `V` de forma `[48, 2304, rank]`, `c` de forma `[48, 2304]`, `visits`) |

## Arquitectura y entrenamiento

Cada lente es un translador residual de la forma `f(h) = h + (h @ V[v]) @ U[v].T + c[v]`, donde `v` indexa la visita de capa y `h` es el estado en la posicion de lectura. La salida se normaliza con `language_model.norm` y se proyecta con `lm_head` para obtener logits sobre el vocabulario completo. Se distinguen dos tipos de estado: `raw` (la entrada de la visita, `layers[l].input`) y `mixed` (la salida 0 de `layers[l].attention_input`, la mezcla aprendida de bloques terminados que la capa lee realmente; para la capa 0 es su propia entrada). `U` y `c` se inicializan a cero, de modo que el entrenamiento arranca desde el logit lens clasico.

El entrenamiento usa entropia cruzada de conjunto sobre todo el vocabulario, rango 64 (rango 16 para in_dist), hasta 3000 pasos, con learning rate (3e-4, 1e-3, 3e-3) y numero de pasos elegidos por visita sobre validacion. Las preguntas de calendario tienen pocos hechos distintos, por lo que cada una se pondera con `min(20, n_median / n_relation)`, igualando el peso total de cada relacion de calendario al de la relacion mediana; la variante `raw_cal2x` duplica ese peso. Los experimentos incluyen `in_dist` (split 80/10/10 por pregunta, con el calendario dividido por fraseo), `fold0`-`fold6` (dejando fuera un grupo de relaciones), `fold7_arith` (sin aritmetica), `fold8_cal` (sin calendario) y `arith_add/sub/mul/div` (dejando fuera una operacion).

## Capacidades

- Lectura de respuestas a preguntas one-hop directamente desde estados internos del modelo base, sin generacion autoregresiva.
- Soporte de dos tipos de estado: `raw` (entrada de visita) y `mixed` (mezcla aprendida de bloques).
- Evaluacion por visita de capa (48 visitas) con readouts top-20 de tokens y probabilidades.
- Experimentos de generalizacion: folds por relacion, sin aritmetica, sin calendario y por operacion aritmetica.
- Ponderacion especifica para relaciones de calendario con pocos hechos distintos.
- Ensemble con el logit lens en el mismo estado (`ens_ids`, `ens_p`).
- Verificacion de consistencia contra un calculo independiente del logit lens (acuerdo top-1 >= 0.95, solapamiento top-10 >= 0.95, acuerdo en el rango de la respuesta correcta >= 0.99).
- No se documentan capacidades de generacion de texto, codigo, vision ni tool calling, ya que el artefacto es de interpretabilidad, no un modelo generativo.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: analizar en que visitas de capa el modelo base codifica la respuesta a preguntas one-hop, usando los readouts por visita y los folds para localizar la informacion.
- Auditoria de modelos looped: comparar el conocimiento extraible en estados `raw` frente a `mixed` para entender que lee realmente cada capa reutilizada, con la metrica de acuerdo top-1 y solapamiento top-10 documentada.
- Evaluacion de tecnicas de lens: servir como baseline reproducible (logit lens, tuned lens, looped lens) en el marco del Looped Lens Challenge, con splits y pesos publicados.
- Estudio de generalizacion por relacion: los folds `fold0`-`fold6` permiten medir si la lente captura la relacion o memoriza hechos concretos, util para disenar datasets de sondeo.
- Analisis de sesgos de representacion en dominios acotados: las preguntas de calendario y aritmetica permiten comprobar si el modelo base representa correctamente hechos con pocas variantes (dias, meses, fechas).
- Reproduccion de pipelines de extraccion de conocimiento latente: el codigo en `code/`, los `split.json`, `weights.json` y `train_summary.json` permiten reentrenar lentes sobre otros modelos con la misma receta.
- Docencia y formacion: material practico para explicar logit lens y tuned lens con resultados medibles y verificables.

## Benchmarks y rendimiento

Resultados sobre el test in_dist con coincidencia exacta de token (cota inferior del juez del challenge). La tabla de la model card esta truncada en la informacion disponible; se reproducen las filas completas:

| Conjunto | Pass | Tie fail | Pass, cleaned | Calendar pass |
|---|---|---|---|---|
| `logit_starter` | 23.8 | 0.2 | 24.6 | 12.9 |
| `logit_mixed_late` | 23.0 | 0.2 | 23.8 | 12.4 |

No se han publicado en la informacion disponible el resto de filas (`B`, `trained_raw_starter`, `trained_mixed_starter`, `ens_late`, `trained_raw_cal2x_starter`, `ens_late_cal2x`) ni resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el artefacto no es un modelo generativo evaluable con esas metricas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 2,2 GB; las lentes en bf16 con `U`, `V` de forma `[48, 2304, 64]` y `c` de `[48, 2304]` son ligeras (del orden de decenas de MB por experimento), pero requieren cargar el modelo base para obtener los estados.
- GPU recomendadas: cualquier GPU con memoria suficiente para el modelo base en bf16; no se especifica en la informacion disponible el tamano del base, por lo que no se puede dar una cifra de VRAM concreta.
- Cabe en GPU de consumo: probablemente si el modelo base cabe en bf16 en una RTX 4090 (24 GB) o similar, pero no se confirma en la informacion disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el flujo previsto es cargar el modelo base con PyTorch/Transformers y aplicar las lentes con el codigo de `code/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `garipovroma/inkling2-mini-onehop-calendar-lens` | Lentes de interpretabilidad sobre Inkling-2-Mini | No disponible | No disponible | CC-BY-SA-4.0 | Hugging Face |
| Logit lens clasico | Tecnica de interpretabilidad | No aplica | No aplica | No aplica | Implementaciones abiertas |
| Tuned lens | Tecnica de interpretabilidad | No aplica | No aplica | No aplica | Implementaciones abiertas |

No se dispone de otros artefactos comparables de lentes por visita sobre modelos looped en la informacion proporcionada; la comparativa con modelos de la misma categoria (modelos de lenguaje) no aplica porque este repositorio no es un modelo generativo.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde prompts; solo extrae lecturas de estados internos del modelo base.
- Los readouts del logit lens en bf16 presentan empates exactos frecuentes (empate exacto en el top-11 en 0,648 de las listas `raw` y 0,770 de las `mixed` en visitas 36-47 sobre una muestra de 256 preguntas); el orden de tokens empatados depende de `torch.topk` y puede diferir entre implementaciones.
- La recomputacion completa en fp32 cambia el token top-1 en un 5-6 % de las listas, por lo que los resultados son sensibles a la precision.
- El split in_dist divide el calendario por fraseo, de modo que los hechos de calendario se comparten y solo los prompts de test son nuevos palabra por palabra; esto puede inflar el rendimiento en ese dominio.
- La licencia CC-BY-SA-4.0 obliga a compartir las obras derivadas bajo la misma licencia y a atribuir; conviene revisar las condiciones antes de uso comercial.
- La informacion disponible no documenta sesgos del modelo base ni del dataset; no se pueden enumerar sesgos conocidos.
- No se documentan idiomas soportados ni limitaciones de contexto del modelo base en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/garipovroma/inkling2-mini-onehop-calendar-lens
- Dataset de entrenamiento: https://huggingface.co/datasets/garipovroma/inkling2-mini-onehop-large
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Revision del modelo base citada: `c9d028302cd0f035fdf8e7e91f089a4ce94d2195`
- Looped Lens Challenge: no disponible enlace en la informacion proporcionada
- Informe completo: `REPORT.md` y `results.json` dentro del repositorio
- Codigo: carpeta `code/` dentro del repositorio
