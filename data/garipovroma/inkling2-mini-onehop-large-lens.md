# garipovroma/inkling2-mini-onehop-large-lens

## Resumen

El repositorio `garipovroma/inkling2-mini-onehop-large-lens` no contiene un modelo de lenguaje generativo, sino un conjunto de lentes de interpretabilidad (logit lens, tuned lens y variantes de bajo rango) entrenadas sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Cada lente es un traductor residual de bajo rango, uno por cada visita de capa, que lee la respuesta a una pregunta de un solo salto directamente desde el flujo residual en el último token del prompt. El autor es garipovroma y el trabajo se enmarca en la Looped Lens Challenge.

El modelo base Inkling-2-Mini es un transformer con arquitectura de capas repetidas (looped): sus 24 capas se ejecutan en 48 visitas (las capas 0-5 una vez, las 6-17 tres veces y las 18-23 una vez), con una dimensión residual de 2304. Las lentes permiten inspeccionar qué información está disponible en cada visita de capa sin necesidad de ejecutar el modelo completo hasta la salida final.

La relevancia de este artefacto es metodológica: proporciona una herramienta reproducible para estudiar cómo se forma la representación de respuestas factuales y aritméticas a lo largo de las capas de un modelo con pesos compartidos, e incluye experimentos de transferencia a relaciones y operaciones no vistas durante el entrenamiento. El repositorio ocupa 0,5 GB y se distribuye bajo licencia CC-BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes de bajo rango (tuned lens) sobre transformer con capas repetidas (looped) |
| Parametros totales | No disponible (el repo contiene tensores U, V, c por visita: 48 x 2304 x rank) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada) |
| Tipos de cuantizacion | Pesos almacenados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La lente implementa una transformación afín de bajo rango sobre el flujo residual en cada visita de capa: `f(h) = h + (h @ V[v]) @ U[v].T + c[v]`, seguida de `language_model.norm` y `lm_head` para obtener logits. Los tensores `U` y `c` se inicializan a cero, de modo que el entrenamiento parte exactamente del logit lens clásico. Se entrenan dos variantes con rangos 16 y 64, hasta 3000 pasos, con tasas de aprendizaje de 3e-4, 1e-3 o 3e-3 seleccionadas por visita según la pérdida de validación. La función de pérdida es la entropía cruzada del conjunto de formas de respuesta de un solo token sobre todo el vocabulario.

Los datos de entrenamiento provienen del dataset `garipovroma/inkling2-mini-onehop-large`, compuesto por preguntas EntityQuestions, BEAR_big y aritmética de una sola operación. El split in-distribution es 80/10/10 estratificado por relación. Además, se entrenan lentes con validación cruzada dejando fuera grupos de relaciones agrupadas por propiedad de Wikidata (folds 0 a 6), un fold aritmético independiente (fold7_arith) y lentes por operación aritmética (suma, resta, multiplicación, división). No se documenta uso de RLHF ni DPO, ya que no se trata de un modelo generativo.

## Capacidades

- Lectura de respuestas factuales de un solo salto desde el flujo residual en cada una de las 48 visitas de capa del modelo base.
- Evaluación de la evolución de la representación de la respuesta a lo largo de las capas (top-1 por visita, pass rate por conjunto de visitas).
- Soporte de dos rangos de lente (16 y 64) con distinto compromiso entre capacidad y coste.
- Conjuntos de visitas "greedy" seleccionados en validación para maximizar la tasa de acierto.
- Evaluación de transferencia a relaciones no vistas (7 folds de entidades) y a operaciones aritméticas no vistas.
- Herramientas de carga y aplicación de la lente en Python mediante `safetensors` y `huggingface_hub`.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un artefacto de interpretabilidad, no un modelo de chat.

## Casos de uso

- Investigación en interpretabilidad mecanicista: aplicar la lente capa a capa para localizar en qué visita emerge la respuesta correcta a una pregunta factual, usando el script de carga documentado.
- Auditoría de modelos con capas repetidas: comparar la información disponible en las tres pasadas de las capas 6-17 para estudiar si el modelo refina o repite representaciones.
- Análisis de transferencia de conocimiento: usar los folds leave-one-group-out para medir cuánto de la lente depende de la relación específica y cuánto es general, con las métricas de "share kept" ya publicadas.
- Detección de sesgos de representación: inspeccionar qué entidades aparecen en el top-1 de la lente para preguntas ambiguas y contrastarlo con la salida final del modelo.
- Evaluación de robustez aritmética: usar las lentes `arith_add`, `arith_sub`, `arith_mul` y `arith_div` para estudiar si el modelo codifica las operaciones de forma separable en el flujo residual.
- Reproducción de experimentos: cargar `results.json`, `REPORT.md` y `split.json` para replicar las tablas de transferencia y las tasas de acierto en el conjunto de test.
- Desarrollo de nuevas lentes: reutilizar `code/` (scripts de dataset, entrenamiento y evaluación) como plantilla para entrenar lentes sobre otros modelos looped.

## Benchmarks y rendimiento

Resultados de transferencia a relaciones y operaciones no vistas (tasa de acierto con la regla de voto del challenge, test, n indicado):

| Conjunto retenido | Rango | n | Logit lens | Lente sin ese grupo | Lente in_dist | Share kept |
|---|---|---|---|---|---|---|
| 8 folds retenidos | 64 | 7061 | 25,4 | 39,2 | 73,0 | 0,29 |
| 8 folds retenidos | 16 | 7061 | 25,4 | 40,1 | 72,5 | 0,31 |
| 7 folds de entidades | 64 | 5061 | 27,7 | 51,2 | 75,8 | 0,49 |
| 7 folds de entidades | 16 | 5061 | 27,7 | 51,6 | 75,3 | 0,50 |
| Fold aritmético | 64 | 2000 | 19,6 | 9,0 | 65,8 | -0,23 |
| Fold aritmético | 16 | 2000 | 19,6 | 11,1 | 65,2 | -0,19 |
| 4 operaciones retenidas | 64 | 2000 | 19,6 | 21,4 | 65,8 | 0,04 |
| 4 operaciones retenidas | 16 | 2000 | 19,6 | 21,4 | 65,2 | 0,04 |

Resultados in-distribution (test, n = 7061):

| Readout | Top-1 en visitas 43-46 | Pass con conjunto inicial | Pass en 43-46 | Pass con conjunto greedy |
|---|---|---|---|---|
| Logit lens | 6,8 | 25,4 | 24,3 | 25,5 |
| Prior de relación (oráculo) | 12,3 | 32,2 | 32,2 | 32,2 |
| Rango 16 | 37,3 | 72,5 | 68,0 | 72,6 |
| Rango 64 | 37,2 | 73,0 | 68,4 | 73,2 |

Configuración sugerida para una entrada: `in_dist:64` con visitas [12, 16, 20, 24, 27, 33, 44, 45, 47] (validación 74,1; test 73,2).

## Requisitos de hardware

- El repositorio pesa 0,5 GB (tensores en bf16), por lo que cabe en cualquier GPU consumer con al menos 2 GB de VRAM libre para la lente.
- El coste real lo determina el modelo base `thinkingmachines/Inkling-2-Mini`, cuyos requisitos de VRAM no se detallan en la información disponible.
- GPU recomendadas: no disponible para el modelo base; para aplicar la lente basta una GPU con soporte bf16 (RTX 3090, RTX 4090, A100, H100) o incluso CPU, dado el tamaño reducido de los tensores.
- Despliegue: no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. La carga se realiza con `huggingface_hub` y `safetensors.torch.load_file`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Tipo | Base | Rango / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inkling2-mini-onehop-large-lens | Lentes de bajo rango por visita | Inkling-2-Mini | rank 16 y 64, 48 visitas | CC-BY-SA 4.0 | Hugging Face |
| Logit lens clásico | Proyección directa con lm_head | Cualquier transformer | Sin parámetros | Depende del modelo | Implementaciones abiertas |
| Tuned lens estándar | Traductor afín por capa | Cualquier transformer | Matriz completa por capa | Depende del modelo | Implementaciones abiertas |

No se dispone de información sobre otras lentes publicadas específicamente para Inkling-2-Mini ni sobre comparativas directas con artefactos equivalentes de otros autores.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni responde a prompts de forma autónoma; solo produce distribuciones de logits sobre el vocabulario a partir de estados residuales.
- La transferencia a aritmética es negativa (share kept de -0,23 en rango 64): la lente entrenada sin el fold aritmético rinde peor que el logit lens en ese dominio, lo que indica que no generaliza a operaciones no vistas.
- El emparejamiento de respuestas es exacto por token, lo que constituye una cota inferior de lo que aceptaría el juez del challenge; las tasas reales podrían ser algo superiores.
- La licencia CC-BY-SA 4.0 es copyleft: obliga a compartir bajo la misma licencia las obras derivadas, lo que puede condicionar su uso en productos propietarios.
- Las preguntas de entrenamiento incluyen BEAR (CC-BY-SA 4.0), lo que motiva la licencia del repositorio; EntityQuestions es MIT y la aritmética fue generada.
- No se documentan idiomas soportados ni sesgos específicos; al depender de EntityQuestions y BEAR, la cobertura lingüística y temática está limitada a los dominios de esos datasets.
- El modelo base está fijado a una revisión concreta (`c9d028302cd0f035fdf8e7e91f089a4ce94d2195`); usar otra revisión puede invalidar las lentes.
- Riesgo de alucinación: la lente puede producir respuestas plausibles pero incorrectas en el top-1, especialmente en visitas tempranas (top-1 de 6,8 en logit lens frente a 37,3 con lente de rango 16).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/garipovroma/inkling2-mini-onehop-large-lens
- Dataset de entrenamiento: https://huggingface.co/datasets/garipovroma/inkling2-mini-onehop-large
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge: no disponible (no se proporciona URL en la información)
- Paper, blog o demo adicionales: no disponibles
