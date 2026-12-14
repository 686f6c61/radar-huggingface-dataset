# naiyuy/ADAG

## Resumen

ADAG (Attention-Based Pretraining for Unsupervised Amortized Causal Discovery) es un conjunto de checkpoints de PyTorch entrenados para realizar descubrimiento causal amortizado sobre datos observacionales. El modelo mapea las observaciones de un dominio, una matriz `X` de forma `[d, n]`, a la matriz de adyacencia ponderada de su modelo de ecuaciones estructurales lineales (SEM) en un unico paso hacia delante. Lo desarrolla el autor identificado como naiyuy y el codigo acompanante esta en github.com/naiyuyin/ADAG.

El repositorio contiene 35 checkpoints: 33 modelos para los escenarios sinteticos del articulo (datos multidominio heterogeneos, con orden causal consistente y generales, grafos Erdos-Renyi con densidades ER1, ER2 y ER4, y `d` = 5, 10, 20 y 50 variables, con n = 100 muestras por dominio) y 2 modelos que cubren cualquier DAG sobre 5 variables, uno para n = 1000 y otro para n = 100.

Es relevante porque aborda el descubrimiento causal como una tarea de inferencia amortizada: en lugar de ejecutar un algoritmo de busqueda por cada conjunto de datos, el modelo ha aprendido a predecir la estructura causal de una unica pasada, con recuentos de parametros muy reducidos (entre 176.425 y 691.860 parametros en los modelos sinteticos). La contrapartida, explicitada por el autor, es que cada checkpoint solo es valido dentro de su propio dominio de datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal basada en atencion (attention-based) para descubrimiento causal amortizado; salida = matriz de adyacencia ponderada `[d, d]` |
| Parametros totales | Entre 176.425 y 691.860 segun checkpoint (modelos sinteticos); recuento exacto por checkpoint en `manifest.json` |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; la entrada es una matriz de observaciones `[batch, d, n]` con `n` fijo (100 o 1000 segun checkpoint) y `d` fijo (5, 10, 20 o 50) |
| Tipos de cuantizacion | no disponible; checkpoints en `state_dict` de PyTorch (float32) |
| Idiomas soportados | no aplica (modelo numerico, no linguistico) |
| Licencia | no disponible |
| Formato de pesos | PyTorch `state_dict` (`.ckpt`); modelo definido en `adag_model.py` con funcion `load_model(file)` |

## Arquitectura y entrenamiento

ADAG es un modelo de descubrimiento causal amortizado basado en atencion que recibe las observaciones de un dominio y devuelve directamente la matriz de pesos del SEM lineal subyacente. La model card indica que los modelos sinteticos tienen 35 capas y un ancho `k` que varia entre 20, 32 y 48 segun el checkpoint. El modelo no es un transformer de lenguaje: opera sobre tensores numericos `[batch, d, n]` y produce una matriz `[d, d]` donde `edges[i, j]` indica la arista `i -> j`.

El entrenamiento se realiza sobre datos sinteticos generados a partir de un SEM lineal `X = XW + Z` con ruido gaussiano `Z ~ N(0, I)` y pesos de arista uniformes en `[-2, -0.5] ∪ [0.5, 2]`. Los escenarios cubren tres regimenes multidominio: heterogeneo (un unico DAG compartido con pesos distintos por dominio), orden causal consistente (misma ordenacion causal, aristas y pesos distintos) y general (un DAG Erdos-Renyi aleatorio por dominio). No se especifica en la informacion disponible el numero de tokens ni la composicion exacta del dataset de entrenamiento, ni si se empleo RLHF o DPO (no aplica en este dominio). La innovacion principal es el planteamiento amortizado: un unico forward pass sustituye a la busqueda estructural por instancia, con hasta 1000 dominios retenidos por escenario para evaluacion.

## Capacidades

- Estimacion de la matriz de adyacencia ponderada de un SEM lineal a partir de observaciones crudas, en un solo forward pass.
- Descubrimiento causal no supervisado y amortizado: no requiere etiquetas de estructura durante la inferencia.
- Recuperacion de grafos Erdos-Renyi con densidades ER1, ER2 y ER4 sobre 5, 10, 20 y 50 variables (33 checkpoints sinteticos, n = 100).
- Cobertura de cualquier DAG sobre 5 variables, en cualquier orden de variables, con n = 1000 o n = 100 observaciones (2 checkpoints dedicados).
- Soporte de tres regimenes multidominio: heterogeneo, orden causal consistente y general.
- Umbral de arista configurable por el usuario (la model card usa `|w| >= 0.3` para el corte).
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues: es un modelo numerico especializado, no un LLM.

## Casos de uso

- Descubrimiento de redes de regulacion genica en escenarios sinteticos controlados: dado un dominio con `d` genes y `n` muestras, el modelo devuelve la matriz de adyacencia del SEM lineal en una pasada, adecuado cuando el regimen de datos coincide con el del checkpoint (ruido gaussiano, pesos en el rango entrenado).
- Analisis de datos de sensores en sistemas fisicos lineales: si se dispone de `n = 100` observaciones de `d` variables con relaciones lineales, un checkpoint `adag_general_ER*_d*_n100` estima la estructura causal subyacente sin ejecutar un algoritmo de busqueda por instancia.
- Evaluacion comparativa de metodos de descubrimiento causal: los ficheros `domains/{level}_ER{s0}_d{d}.npz` proporcionan 1000 dominios retenidos con verdad fundamental (`W`), utiles como banco de pruebas reproducible para comparar ADAG con otros metodos.
- Prototipado rapido en pipelines de analisis causal: al ser modelos de menos de 700.000 parametros y carga directa con `load_model`, se pueden integrar en cuadernos de experimentacion y ejecutar en CPU sin infraestructura especial.
- Estudio de descubrimiento causal multidominio con orden consistente: el checkpoint `adag_orderconsist_*` permite analizar dominios que comparten ordenacion causal pero difieren en aristas y pesos, un escenario habitual en datos por lotes o por condiciones experimentales.
- Validacion de tecnicas de atencion para estructura de grafos: al ser codigo PyTorch minimo (`adag_model.py`), sirve como base para experimentar con variantes de atencion aplicadas a DAGs sobre 5 variables (`adag_allgraphs_d5_*`).

## Benchmarks y rendimiento

Resultados publicados en la model card para los 33 escenarios sinteticos (n = 100), medias sobre 1000 dominios retenidos, corte de aristas en `|w| >= 0.3`. SHD = distancia de Hamming estructural (una arista invertida cuenta una vez); F1 sobre aristas dirigidas; error relativo de Frobenius de los pesos.

| Grafo | d | Checkpoint | Capas | Ancho k | Parametros | SHD | F1 | Error rel. |
|---|---|---|---|---|---|---|---|---|
| ER1 | 5 | `adag_hetero_ER1_d5_n100.ckpt` | 35 | 20 | 176.425 | 0,002 | 1,000 | 0,092 |
| ER1 | 10 | `adag_hetero_ER1_d10_n100.ckpt` | 35 | 20 | 211.500 | 0,014 | 0,999 | 0,081 |
| ER1 | 20 | `adag_hetero_ER1_d20_n100.ckpt` | 35 | 20 | 281.800 | 0,041 | 0,999 | 0,089 |
| ER1 | 50 | `adag_hetero_ER1_d50_n100.ckpt` | 35 | 32 | 578.740 | 0,071 | 0,999 | 0,089 |
| ER2 | 5 | `adag_hetero_ER2_d5_n100.ckpt` | 35 | 20 | 176.425 | 0,096 | 0,995 | 0,141 |
| ER2 | 10 | `adag_hetero_ER2_d10_n100.ckpt` | 35 | 20 | 211.500 | 0,096 | 0,998 | 0,115 |
| ER2 | 20 | `adag_hetero_ER2_d20_n100.ckpt` | 35 | 20 | 281.800 | 0,167 | 0,998 | 0,108 |
| ER2 | 50 | `adag_hetero_ER2_d50_n100.ckpt` | 35 | 48 | 691.860 | 1,375 | 0,993 | 0,149 |
| ER4 | 10 | `adag_hetero_ER4_d10_n100.ckpt` | 35 | 20 | 211.500 | 1,309 | 0,983 | 0,235 |
| ER4 | 20 | `adag_hetero_ER4_d20_n100.ckpt` | 35 | 32 | 366.640 | 1,125 | 0,993 | 0,100 |

La model card solo incluye la tabla completa del regimen heterogeneo; los resultados de los regimenes `orderconsist` y `general` no se detallan en la informacion proporcionada (no disponible). Los modelos `adag_allgraphs_d5_*` cubren cualquier DAG sobre 5 variables, pero sus puntuaciones no aparecen en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 para todos los checkpoints (menos de 700.000 parametros); el cuello de botella es el tamano de la entrada, no el modelo.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente; no se requiere A100 ni H100. Una RTX 4090 o incluso una GPU integrada puede ejecutar la inferencia.
- Cabe en cualquier GPU de consumo y en CPU sin problemas.
- Opciones de despliegue: PyTorch nativo mediante `adag_model.load_model(file)`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada; el coste dominante es el forward pass sobre tensores de forma `[batch, d, n]` con `d` entre 5 y 50 y `n` de 100 o 1000.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros metodos de descubrimiento causal amortizado en la informacion proporcionada. Como referencia cualitativa, los metodos clasicos de descubrimiento causal (PC, GES, NOTEARS) no son modelos neuronales amortizados y requieren una optimizacion por instancia, mientras que ADAG realiza la inferencia en un unico forward pass. La comparacion cuantitativa con esos metodos u otros modelos amortizados no esta disponible.

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia |
|---|---|---|---|---|
| ADAG | 176.425-691.860 | `[batch, d, n]`, d = 5-50, n = 100-1000 | Amortizado, attention-based | no disponible |
| Metodos clasicos (PC, GES, NOTEARS) | no aplica | por instancia | Busqueda / optimizacion por instancia | variable |
| Otros modelos amortizados de descubrimiento causal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Cada checkpoint solo es valido dentro de su propio dominio de datos. Fuera de el, el modelo sigue devolviendo una matriz, pero esa matriz no es una estimacion significativa.
- Los modelos `adag_hetero_*` solo son validos para el grafo concreto almacenado en `domains/hetero_ER{s0}_d{d}.npz`, con la misma numeracion de variables; no recuperan otro grafo ni el mismo grafo reordenado.
- Los modelos `adag_orderconsist_*` solo son validos para dominios que siguen el orden causal de su dataset, con la misma numeracion de variables.
- Los modelos `adag_general_*` solo son validos para grafos Erdos-Renyi de la misma densidad y mismo `d`; no generalizan a otra densidad ni a otro tipo de grafo.
- Los modelos `adag_allgraphs_d5_*` cubren cualquier DAG sobre 5 variables, pero solo con n = 1000 o n = 100 observaciones exactas.
- Supuestos fuertes del modelo: SEM lineal, ruido gaussiano `Z ~ N(0, I)`, pesos de arista en `[-2, -0.5] ∪ [0.5, 2]` y observaciones crudas sin estandarizar. Datos reales que se desvien de estos supuestos no estan cubiertos.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones adicionales mas alla de las restricciones de dominio.

## Enlaces

- Hugging Face: https://huggingface.co/naiyuy/ADAG
- Codigo: https://github.com/naiyuyin/ADAG
- Ficheros de dominios retenidos: `domains/{level}_ER{s0}_d{d}.npz` dentro del repositorio de Hugging Face
- Manifiesto por checkpoint: `manifest.json` dentro del repositorio de Hugging Face
- Paper: no disponible en la informacion proporcionada
