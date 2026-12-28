# BlivionIaG/LFM3-Omni-2B-Spotlight

## Resumen

LFM3-Omni-2B-Spotlight es un head auxiliar (sidecar) calibrado que se acopla al modelo base LiquidAI/LFM3-Omni-2B para realizar poda de contexto mediante atencion supervisada, es decir, identificar que lineas de un contexto son relevantes antes de decodificar. Lo publica el usuario BlivionIaG bajo licencia Apache 2.0 y se sirve a traves del motor hix2 mediante el endpoint `POST /v1/spotlight`. No es un modelo generativo autonomo: es un componente de 49.8 KiB (`spotlight_head.safetensors`) que mapea las puntuaciones de atencion de 96 cabezas (6 capas de atencion global x 16 cabezas de consulta) a probabilidades calibradas en el rango [0, 1] de relevancia por linea, sin consumir tokens de decodificacion.

Su relevancia radica en que reduce el coste de contexto largo sin degradar la recuperacion: en una evaluacion sobre 100 commits futuros de SWE, el adaptador mejora Hit@1 de 0,31 a 0,54 y nDCG@10 de 0,3112 a 0,5934, ademas de ahorrar un 46,67% de tokens manteniendo un 95% de recall (frente al 22,84% del modelo base). El entrenamiento y la calibracion son ligeros: 165 ejemplos de entrenamiento y 27 de calibracion Platt, con calibracion por cabeza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Head auxiliar MLP (sidecar) sobre las puntuaciones de atencion de LFM3-Omni-2B (6 capas globales, 16 cabezas de consulta) |
| Parametros totales | 49.8 KiB en `spotlight_head.safetensors` (F32; MLP `in=384`, `hidden=32`) |
| Parametros activos | No disponible |
| Longitud de contexto | Evaluado hasta 53000 tokens en NIAH multi-profundidad (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos F32); compatible con el modelo base en BF16 y PHOTON KV |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (F32), junto con `adapter_config.json` y `eval_report.json` |

## Arquitectura y entrenamiento

El componente es una cabeza MLP de dos capas (`in=384`, `hidden=32`) que opera como sidecar sobre las 96 cabezas de atencion del modelo base (6 capas de atencion global, 16 cabezas de consulta por capa). Recibe las puntuaciones de atencion y las transforma en probabilidades de relevancia por linea calibradas en [0, 1], con calibracion Platt por cabeza (`per_head_calibrated: True`). El entrenamiento se realizo con 165 ejemplos y una particion de calibracion de 27, sin tokens de decodificacion adicionales durante la inferencia.

La evaluacion se hizo sobre 100 commits estrictamente futuros (sin solapamiento con entrenamiento ni calibracion) en los repositorios `hix2`, `hi2`, `opengfx1030_vllm-rdna` y `xgrammar-0.2.8`. La conformidad de cable (wire conformance) supero las pruebas de `GET 204`, CORS, identidad 1q/32q, `zstd` y chat concurrente. El delta de eviccion de KFD fue nulo (`base=None`, `adapter=None`).

## Capacidades

- Poda de contexto supervisada: identifica lineas relevantes para una consulta antes de generar, permitiendo descartar contenido irrelevante.
- Puntuacion de relevancia calibrada: devuelve probabilidades en [0, 1] por linea, con ECE reducido de 0,1903 a 0,0499.
- Cero coste en tokens de decodificacion: el calculo se realiza sobre puntuaciones de atencion ya existentes.
- Integracion con servidor hix2: expuesto en `POST /v1/spotlight`.
- Compatible con el modelo base LiquidAI/LFM3-Omni-2B y la variante PHOTON KV/BF16 `BlivionIaG/LFM3-Omni-2B-PHOTON`.
- Recuperacion en agujas dentro de contexto largo: Rank #1 del 100% en NIAH a 4096, 16384 y 53000 tokens.
- No realiza generacion de texto, tool calling, agentes, vision ni audio por si solo: esas capacidades dependen del modelo base.
- Requiere `--spotlight` y `--spotlight-head` en la invocacion de `hix2 serve`.

## Casos de uso

- Poda de contexto en agentes de codigo: el head selecciona las lineas de commits, diffs o logs relevantes para la consulta antes de que el modelo base genere la respuesta, ahorrando hasta un 46,67% de tokens con un 95% de recall.
- Gestion de ventanas de contexto largas en produccion: al reducir el contexto enviado a la atencion, se permite procesar conversaciones o documentos de hasta 53000 tokens con un throughput mantenido (3524,9 tok/s a 53000 tokens segun la evaluacion).
- Busqueda y recuperacion en repositorios: el head puntua lineas de codigo y permite ordenar candidatos con nDCG@10 de 0,5934, util para tareas de localizacion de definiciones o commits relevantes.
- Reduccion de latencia en pipelines RAG: al filtrar documentos antes de la generacion (p50 de 322,9 ms, solo +3,1 ms respecto al base), se abarata el coste de atencion en el modelo base.
- Servicio de spotlight en plataformas internas: exposicion del endpoint `/v1/spotlight` para que aplicaciones cliente consulten la relevancia de lineas sin invocar al modelo generativo completo.
- Analisis de logs y trazas de servidor: puntuacion por linea para aislar eventos anómalos en trazas extensas antes de pasarlas al modelo de lenguaje.
- Evaluacion de calidad de contexto en experimentos: el `eval_report.json` incluye metricas reproducibles (Hit@k, MRR, nDCG, AUROC, BCE, ECE) que permiten comparar configuraciones de poda.

## Benchmarks y rendimiento

Evaluacion sobre 100 commits estrictamente futuros de SWE, comparando base y adaptador:

| Metrica | Base | Adapter | Delta |
|---|---:|---:|---:|
| Hit@1 | 0,3100 | 0,5400 | +0,2300 |
| Hit@3 | 0,5000 | 0,7900 | +0,2900 |
| Hit@5 | 0,5900 | 0,8500 | +0,2600 |
| MRR@10 | 0,4461 | 0,6732 | +0,2271 |
| nDCG@10 | 0,3112 | 0,5934 | +0,2822 |
| Macro AUROC | 0,5696 | 0,8234 | +0,2537 |
| BCE | 0,9569 | 0,4253 | -0,5316 |
| ECE | 0,1903 | 0,0499 | -0,1404 |
| Tokens ahorrados @ 95% recall | 22,84% | 46,67% | +23,83 pp |
| Latencia p50 (ms) | 319,8 | 322,9 | +3,1 |

NIAH multi-profundidad con adaptador:

| Longitud de contexto | Rank #1 | Contraste needle / p95 | Margen de puntuacion | Throughput (tok/s) |
|---:|---:|---:|---:|---:|
| 4096 | 100,00% | 4,39 | 0,7710 | 5610,0 |
| 16384 | 100,00% | 4,92 | 0,7968 | 4980,6 |
| 53000 | 100,00% | 5,59 | 0,8211 | 3524,9 |

## Requisitos de hardware

- El head pesa 49,8 KiB en F32, por lo que su huella de VRAM es despreciable; el requisito real lo marca el modelo base LiquidAI/LFM3-Omni-2B.
- GPU recomendadas: no disponibles especificamente en la informacion; la evaluacion menciona un entorno `opengfx1030_vllm-rdna` (compatible con RDNA) y ejecucion en hix2 con `--gpus 0`.
- La evaluacion reporta throughput del modelo servido de 5610,0 tok/s a 4096 tokens y 3524,9 tok/s a 53000 tokens, aunque no se detalla el hardware exacto.
- Despliegue: servidor hix2 con `hix2 serve ... --spotlight --spotlight-head`, endpoint `/v1/spotlight`. No se documentan otras opciones (vLLM, llama.cpp, TGI) en la informacion disponible.
- Latencia p50 del endpoint: 322,9 ms con adaptador frente a 319,8 ms sin adaptador (+3,1 ms).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la busqueda proporcionada. El unico modelo con el que se relaciona explicitamente es el base LiquidAI/LFM3-Omni-2B, frente al cual el adaptador mejora las metricas de recuperacion y reduce el uso de tokens sin practicamente incrementar la latencia.

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BlivionIaG/LFM3-Omni-2B-Spotlight | Head sidecar de poda | 49,8 KiB (F32) | Hasta 53000 (evaluado) | Apache 2.0 | Hugging Face |
| LiquidAI/LFM3-Omni-2B | Modelo base | No disponible | No disponible | No disponible | Hugging Face |
| BlivionIaG/LFM3-Omni-2B-PHOTON | Variante PHOTON KV/BF16 del base | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo autonómo: requiere el modelo base LiquidAI/LFM3-Omni-2B (o su variante PHOTON) y el motor hix2 para funcionar.
- Solo evaluado en tareas SWE y NIAH: no hay datos de su comportamiento en otros dominios (legal, medico, conversacional abierto).
- Idiomas no especificados en la informacion: no se puede confirmar el soporte multilingue.
- La calibracion se realizo con una muestra pequena (165 ejemplos de entrenamiento, 27 de calibracion); la generalizacion fuera de los repositorios evaluados no esta documentada.
- No se han publicado sesgos conocidos ni tasas de alucinacion propias del head; al no generar texto, los riesgos de alucinacion recaen sobre el modelo base.
- La licencia Apache 2.0 permite uso comercial, pero la del modelo base debe verificarse por separado (no se indica en la informacion disponible).
- El repositorio tiene 0 GB y 0 descargas en el momento de la consulta: no hay evidencia de adopcion en produccion.
- El head presupone la estructura exacta de atencion del base (6 capas globales, 16 cabezas de consulta); no es portable a otros modelos sin reentrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/BlivionIaG/LFM3-Omni-2B-Spotlight
- Variante PHOTON: https://huggingface.co/BlivionIaG/LFM3-Omni-2B-PHOTON
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
