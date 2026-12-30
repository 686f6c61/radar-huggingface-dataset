# Kaushalb11/qualitune-embeddings

## Resumen

QualiTune embeddings es una coleccion de modelos de embeddings de frases derivados de la familia BAAI/bge (bge-small-en-v1.5 y bge-base-en-v1.5) y ajustados por Kaushalb11 sobre datos publicos de la NHTSA, la agencia estadounidense de seguridad vial. El objetivo es concreto: dada la queja textual de un propietario de un vehiculo, recuperar la campana de retirada (recall) que mejor se corresponde con ese problema entre un corpus de 13.864 recalls.

El repositorio agrupa multiples ejecuciones de entrenamiento en carpetas independientes; la recomendada es `default_s13`, un ajuste sobre bge-small con 512 tokens de contexto maximo y vectores de 768 dimensiones. El ajuste es ligero (dos epocas, learning rate 2e-5, unos 8 minutos en una Tesla T4) pero mejora de forma medible el recuperador base: nDCG@10 de 0,582 frente a 0,411 de bge-small sin ajustar y 0,509 de Qwen3-Embedding-0.6B en el conjunto de test de recalls de 2024 en adelante.

Su relevancia radica en que demuestra como un fine-tuning barato con datos de dominio (pares queja-recall de 2015 a 2022) supera a modelos de embeddings generalistas mucho mas grandes en una tarea de retrieval especializada, e incluye una variante con embeddings Matryoshka (recortables a 256, 128 o 64 dimensiones) para reducir costes de almacenamiento e indice.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BAAI/bge-small-en-v1.5 y BAAI/bge-base-en-v1.5), ajustado como modelo de similitud de frases con SentenceTransformers |
| Parametros totales | No disponible de forma explicita (bge-small-en-v1.5: ~33M; bge-base-en-v1.5: ~109M, segun el modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (el texto que excede se trunca) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; la cuantizacion no se documenta) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria sentence-transformers; tamano del repo 1,9 GB) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia bge adaptado a retrieval mediante entrenamiento contrastivo con negativos en lote (in-batch negatives). El conjunto de entrenamiento consta de 21.159 pares de una queja de propietario (2015-2022) y su recall asociado; en 13.576 de esos pares el propietario cita el numero de recall, mientras que el resto corresponde al unico recall compatible con coche, pieza y fecha. La configuracion de referencia usa batch de 64, dos epocas, learning rate 2e-5 y un maximo de 50 pares por recall.

El repositorio documenta ocho ejecuciones con variaciones controladas: `default` (tres semillas), `cached_mnrl` (batches de 256), `cited_only` (solo pares con recall citado), `no_cap` (sin limite de pares por recall), `matryoshka` (vectores truncables a 256, 128 o 64 dimensiones), `bge_base` (modelo base mas grande) y `hard_negatives` (6.896 pares con negativos duros minados). Las puntuaciones de validacion sobre 524 quejas de 2023 se sitúan entre 0,525 y 0,548, con intervalos de aproximadamente ±0,03, por lo que la mayoria de ejecuciones son estadisticamente equivalentes. Se incluye ademas una carpeta `vectors/` con los embeddings de 531.334 quejas calculados con el modelo ajustado y con el no ajustado, pensada para pruebas de alerta temprana.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion (retrieval) de texto.
- Busqueda de recalls de vehiculos a partir de quejas en lenguaje natural.
- Similitud coseno por pares y puntuacion contra un corpus indexado.
- Uso de prompt de consulta (`Represent this sentence for searching relevant passages: `) aplicado solo a las quejas, no a los recalls.
- Variante Matryoshka con vectores reducibles a 256, 128 o 64 dimensiones.
- Soporte de la pipeline `sentence-similarity` de Hugging Face y de endpoints compatibles.
- No soporta tool calling, agentes, vision, audio ni generacion de texto: es un encoder de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda de recalls por queja textual: indexar el corpus de 13.864 recalls y recuperar los candidatos mas probables para la descripcion de un propietario; es el caso para el que fue entrenado y donde obtiene nDCG@10 de 0,582 en recalls de 2024 en adelante.
- Sistemas de alerta temprana en seguridad vial: usando los vectores de 531.334 quejas incluidos en `vectors/`, detectar patrones emergentes que precedan a una campana oficial.
- Clasificacion y enrutado de reclamaciones en talleres o aseguradoras: asignar una queja entrante al servicio o expediente interno mas similar mediante similitud de embeddings.
- Deduplicacion de quejas y agrupamiento tematico: agrupar reclamaciones equivalentes de distintos propietarios antes de escalarlas a un analista.
- Analisis de mercado en automocion: comparar la distribucion de quejas entre modelos y marcas con la variante entrenada sin BMW y MINI, que mantiene nDCG@10 de 0,590 en marcas no vistas.
- Motor de busqueda interno sobre documentacion tecnica de automocion: reutilizar el encoder ajustado para recuperar boletines y notas de servicio con lenguaje de propietario.
- Evaluacion comparativa de recuperadores: servir como linea base ajustada frente a BM25, bge sin ajustar o Qwen3-Embedding-0.6B en experimentos de retrieval de dominio.

## Benchmarks y rendimiento

Test final: quejas que citan un numero de recall (con el numero oculto), buscadas solo por texto entre 13.864 recalls. Metrica nDCG@10 (1,0 si el recall correcto es siempre el primero).

| Modelo | Recall de 2024 en adelante (2.624) | BMW y MINI, nunca entrenado (1.036) |
|---|---|---|
| BM25 (coincidencia de palabras) | 0,217 | 0,208 |
| bge-small sin ajustar | 0,411 | 0,336 |
| Qwen3-Embedding-0.6B sin ajustar | 0,509 | 0,491 |
| `default` (media de tres semillas) | 0,582 | 0,590 |

La mejora sobre Qwen3-Embedding-0.6B es de 0,073 (intervalo de confianza del 95 %: 0,049 a 0,098).

Validacion sobre 524 quejas de 2023 por ejecucion:

| Carpeta | Variacion | nDCG@10 |
|---|---|---|
| `default_s13`, `default_s14`, `default_s15` | ejecucion de referencia, tres semillas | 0,541 / 0,537 / 0,544 |
| `cached_mnrl_s13` | batches de 256 | 0,535 |
| `cited_only_s13` | solo pares con recall citado | 0,547 |
| `no_cap_s13` | sin limite de pares por recall | 0,530 |
| `matryoshka_s13` | vectores recortables a 256, 128 o 64 | 0,525 |
| `bge_base_s13` | bge-base, modelo mayor | 0,547 |
| `hard_negatives_s13` | negativos duros minados, 6.896 pares | 0,548 |

## Requisitos de hardware

- Inferencia muy ligera: con bge-small-en-v1.5 (~33M parametros) cabe con holgura en cualquier GPU consumer, incluso en CPU; no se publican cifras de VRAM concretas.
- GPU recomendada para reentrenamiento: el autor reporta unos 8 minutos por ejecucion en una Tesla T4.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4090 o similares; incluso en portatiles sin GPU dedicada para volúmenes moderados.
- Opciones de despliegue: `sentence-transformers` (via `snapshot_download` con `allow_patterns="default_s13/*"`), endpoints compatibles de Hugging Face y servicios de embeddings que carguen safetensors; no se documentan despliegues con vLLM, llama.cpp ni Ollama (no aplica a un encoder de este tipo).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repo completo ocupa 1,9 GB por incluir todas las ejecuciones y el fichero de vectores; cargar solo `default_s13` reduce sustancialmente el espacio necesario.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (nDCG@10 en la tarea del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QualiTune `default` | ~33M (sobre bge-small) | 512 tokens | 0,582 (2024+) / 0,590 (BMW y MINI) | MIT | Hugging Face |
| bge-small-en-v1.5 sin ajustar | ~33M | 512 tokens | 0,411 / 0,336 | MIT | Hugging Face |
| Qwen3-Embedding-0.6B sin ajustar | 0,6B | mayor que 512 (no detallado) | 0,509 / 0,491 | no disponible en la informacion | Hugging Face |
| QualiTune `bge_base_s13` | ~109M (sobre bge-base) | 512 tokens | 0,547 en validacion de 2023 | MIT | Hugging Face |
| BM25 (linea base lexica) | no aplica | no aplica | 0,217 / 0,208 | no aplica | implementacion estandar |

## Limitaciones y advertencias

- El texto debe nombrar el coche: en las 170 quejas de test que no lo mencionan, nDCG@10 cae a 0,116.
- Si el sistema ya conoce el vehiculo y filtra por el, el ajuste anade poco: 0,037 para recalls de cualquier antiguedad y ninguna mejora cierta en recalls recientes.
- Las quejas de test provienen de propietarios que ya conocen su recall, por lo que el lenguaje real de otros usuarios puede diferir.
- El modelo siempre devuelve alguna coincidencia aunque no exista un recall adecuado; no es una verificacion oficial de recalls.
- Solo ingles y solo vehiculos de Estados Unidos.
- Truncado a 512 tokens: quejas largas pierden informacion.
- Riesgo de falsos positivos en produccion si se usa como clasificador sin revision humana.
- Licencia MIT permite uso comercial sin restricciones declaradas; las ejecuciones individuales no tienen licencias separadas en la informacion disponible.
- Las diferencias entre ejecuciones de validacion estan dentro del margen de error (±0,03), por lo que no debe seleccionarse `default` frente a otras variantes con base en diferencias pequenas.

## Enlaces

- Hugging Face: https://huggingface.co/Kaushalb11/qualitune-embeddings
- Demo en navegador (Space): https://huggingface.co/spaces/Kaushalb11/qualitune
- Codigo: https://github.com/Kaushal-11/QualiTune
- Informe tecnico: https://github.com/Kaushal-11/QualiTune/blob/main/docs/report.md
- Modelo base bge-small-en-v1.5: https://huggingface.co/BAAI/bge-small-en-v1.5
- Modelo base bge-base-en-v1.5: https://huggingface.co/BAAI/bge-base-en-v1.5
