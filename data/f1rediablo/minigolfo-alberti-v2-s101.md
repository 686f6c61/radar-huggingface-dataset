# f1rediablo/minigolfo-alberti-v2-s101

## Resumen

`minigolfo-alberti-v2-s101` es un modelo de lenguaje causal desarrollado por el usuario f1rediablo dentro del ecosistema que la model card denomina «Parámetro Minigolfo». Se distribuye en Hugging Face bajo licencia Apache 2.0 y, segun la model card, es la primera variante de esta familia que baja de 1,00 BPB (bits por byte) en la evaluacion interna denominada «500M tokens estrictos» con `max_length=1000`, alcanzando 0,9912 BPB ponderado v1.2 (`ck_100`).

El modelo es una evolucion directa de `alberti` (PR #109, 1,0108 BPB) y emplea una arquitectura causal de tipo transformer con capas MoE de grano fino en las 16 capas (16L x d=640), atencion GQA con proporcion 10/5 y un total de 257,91 M parametros, de los cuales 92,76 M estan activos por token. Incorpora componentes poco convencionales como Spline-KAN cuadratica C1, un lector causal de trigramas ROSA en la primera capa, punteros neuronales de 4 cabezas y una mezcla adaptativa de 9 ramas de salida.

Su relevancia es acotada: se trata de un experimento de investigacion con 0 descargas y 0 likes en el momento de la consulta, sin datos publicados de idiomas soportados ni benchmarks externos. Resulta interesante para quienes siguen arquitecturas MoE de bajo coste computacional o tecnicas de mezcla de distribuciones de salida, pero no hay evidencia independiente de su rendimiento en tareas estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con MoE fino en 16/16 capas (16L x d=640, GQA 10/5, shared=1152 + 16x576 top-2), Spline-KAN C1, ROSA, Canon-A/C, Value Residual v0, U-Net skips, XSA, Gated Attention y puntero neuronal de 4 cabezas |
| Parametros totales | 257,91 M |
| Parametros activos | 92,76 M |
| Longitud de contexto | 1000 tokens (`max_length=1000`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona evaluacion en ES, CA, GL y EU) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con mezcla de expertos de grano fino aplicada en las 16 capas. Cada capa combina un experto compartido de dimension 1152 con 16 expertos de dimension 576 y enrutamiento top-2, con balanceo dual: `router_gamma=0,01` congelado al 90 % de la longitud prevista mas `aux_loss=0,01`. La atencion usa GQA con 10 cabezas de consulta y 5 de clave/valor. A esto se suman varias tecnicas: una Spline-KAN cuadratica C1 de 5 nudos compartida con `grouped_mm` fusionado, un lector causal de trigramas ROSA en la capa 0, Canon-A/C con `k=4`, Value Residual v0, skips tipo U-Net, XSA, Gated Attention, una doble tabla coprima de bigramas con `wd=0`, un puntero neuronal de 4 cabezas (`4x32=128`) con temperaturas aprendidas por cabeza, 32 buckets de distancia, frecuencia causal y null-key, y una mezcla adaptativa de salida en 9 ramas (`gen + 4 ptr + 4 sufijos`) con recencia aprendida.

El entrenamiento usa el optimizador NorMuon V4 (`NS=5` en el tronco, `NS=3` quintico completo en los expertos), un cooldown WSD con `decay_frac=0,38`, tamaño de lote `B=40` durante 12.500 pasos, Cautious WD y una rampa progresiva suave de idioma y dominio. La model card indica 500 M tokens estrictos de entrenamiento y `2,9615e17` FLOPs extendidos, de los cuales `6ND = 2,7828e17`. No se detalla la composicion del corpus ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto autorregresiva con ventana de contexto de 1000 tokens.
- Mezcla adaptativa de distribuciones de salida en 9 ramas (generacion, 4 punteros y 4 sufijos), lo que la model card presenta como mecanismo para capturar dependencias de bigramas y sufijos.
- Puntero neuronal de 4 cabezas con temperaturas aprendidas por cabeza, buckets de distancia y null-key.
- Lector causal de trigramas ROSA en la capa 0.
- No hay informacion sobre soporte de tool calling, function calling ni agentes.
- No hay informacion sobre capacidades de vision, audio o modo de razonamiento explicito.
- Idiomas soportados: la model card no los declara; la evaluacion reportada cubre ES, CA, GL y EU.

## Casos de uso

- Investigacion sobre arquitecturas MoE de bajo coste: el modelo permite reproducir el diseño de 16 capas con expertos compartidos y top-2 para estudiar el efecto del balanceo dual con `router_gamma=0,01` y `aux_loss=0,01`.
- Estudio de metricas de compresion: con 0,9912 BPB ponderado en la evaluacion interna, sirve como referencia para trabajos que optimizan bits por byte en corpus peninsulares (ES, CA, GL, EU).
- Experimentos con Spline-KAN cuadratica C1: al incluir una KAN compartida de 5 nudos fusionada con `grouped_mm`, es util para comparar la KAN frente a MLP clasico en transformadores pequenos.
- Analisis de distribuciones de salida hibridas: las 9 ramas de salida (generacion, punteros y sufijos) permiten estudiar combinaciones de un modelo neuronal con modelos de n-gramas o sufijos.
- Pruebas de modelos de lenguaje para lenguas peninsulares minoritarias: la evaluacion reporta metricas separadas para gallego (1,0417 BPB) y euskera (1,1311 BPB), aunque no hay garantias de calidad en uso general.
- Prototipado de inferencia en un solo dispositivo: con 92,76 M parametros activos y ventana de 1000 tokens, es viable para experimentos academicos en GPU de consumo si el usuario convierte los pesos a un runtime compatible.

## Benchmarks y rendimiento

La unica metrica publicada en la model card es BPB ponderado v1.2 (`ck_100`) sobre 500M tokens estrictos con `max_length=1000`:

| Metrica | Valor |
|---|---|
| BPB ponderado v1.2 (`ck_100`) | 0,9912 |
| BPB ES | 0,9006 |
| BPB CA | 0,9819 |
| BPB GL | 1,0417 |
| BPB EU | 1,1311 |
| Version anterior (`alberti`, PR #109) | 1,0108 BPB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Con 257,91 M parametros totales, los pesos en precision completa de 32 bits serian aproximadamente 1,03 GB y en 16 bits unos 0,52 GB, solo a modo de calculo a partir del numero de parametros; el estado KV depende de la implementacion de los 1000 tokens de contexto.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no confirmado por el autor; por tamano y numero de parametros activos (92,76 M) seria teoricamente posible, pero no hay datos publicados de despliegue.
- Opciones de despliegue: no disponibles. El repositorio solo distribuye safetensors (5,2 GB de tamano de repo), por lo que se requiere convertir los pesos a GGUF o a un formato compatible con vLLM, llama.cpp, Ollama o TGI si el usuario dispone del codigo de arquitectura.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| minigolfo-alberti-v2-s101 | 257,91 M totales / 92,76 M activos | 1000 tokens | 0,9912 BPB ponderado v1.2 | Apache 2.0 | Hugging Face, 0 descargas |
| alberti (version anterior, PR #109) | no disponible | no disponible | 1,0108 BPB | no disponible | referenciado en la model card |
| Alternativas generales de 250-300 M | no disponible | no disponible | no disponible | no disponible | no disponible |

Solo existe una referencia clara dentro de la misma familia (`alberti`, con 1,0108 BPB frente a 0,9912 BPB). No se han encontrado en la informacion proporcionada modelos comparables de otros desarrolladores con los que evaluar esta arquitectura.

## Limitaciones y advertencias

- La metrica principal (BPB ponderado) es una evaluacion interna sobre 500M tokens estrictos con ventana de 1000 tokens; no hay benchmarks externos que permitan comparar con modelos estandar.
- El contexto efectivo es 1000 tokens, muy inferior al de cualquier LLM moderno de proposito general.
- La model card no declara los idiomas soportados de forma oficial; las cifras de ES, CA, GL y EU son resultados de evaluacion, no una garantia de calidad multilingue.
- El modelo tiene 257,91 M parametros totales y 92,76 M activos: su rendimiento en tareas complejas de razonamiento, codigo o matematicas no esta documentado.
- No hay informacion sobre sesgos, seguridad, datos de entrenamiento ni proceso de alineacion (RLHF/DPO), por lo que no se puede evaluar el riesgo de alucinacion de forma cuantitativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y el modelo se creo y actualizo el 2026-12-30: no ha sido validado por terceros.
- La licencia Apache 2.0 permite uso comercial, pero al no documentarse la procedencia de los datos de entrenamiento no se puede verificar su cumplimiento en produccion.
- No se publican instrucciones de inferencia ni el codigo de arquitectura necesario para cargar los safetensors, lo que dificulta su reproduccion fuera del entorno del autor.
- El metodo de evaluacion («500M tokens estrictos», sin «benchmaxing de contexto») es una definicion propia del autor y no un protocolo estandar.

## Enlaces

- Hugging Face: https://huggingface.co/f1rediablo/minigolfo-alberti-v2-s101
- No se han encontrado otros enlaces (paper, blog, repositorio de codigo o demo) en la informacion disponible.
