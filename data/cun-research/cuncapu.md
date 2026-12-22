# cun-research/CunCAPU

## Resumen
CunCAPU es un modelo compacto de restauracion de mayusculas y puntuacion para vietnamita, desarrollado por Cun Research y publicado en Hugging Face. Resuelve un problema muy concreto de preprocesado: textos sin puntuacion y en minusculas (por ejemplo, salidas de ASR, transcripciones o texto normalizado) se convierten en texto correctamente capitalizado y puntuado. Se distribuye como modelo ONNX cuantizado en INT8 y esta pensado para inferencia offline en CPU y dispositivos de borde mediante ONNX Runtime.

Tecnicamente es una red TCN de convoluciones dilatadas con dos cabezas (puntuacion y capitalizacion), destilada del modelo profesor viBERT-CAPU GECToR (licencia CC-BY-SA-4.0) y complementada con frases doradas de Wikipedia verificadas manualmente. La version base tiene 5.958.955 parametros y la version lite 2.154.235, con tamanos de artefacto de 6,11 MB y 2,25 MB respectivamente en INT8. La relevancia actual esta en que ofrece una alternativa de 20 a 75 veces mas pequena y aproximadamente 100 veces mas rapida en CPU que el profesor, con una precision casi identica en texto visto y una degradacion controlada en dominio abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TCN de convoluciones dilatadas con dos cabezas (puntuacion y capitalizacion) |
| Parametros totales | 5.958.955 (base); 2.154.235 (lite) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa fragmentos; el profesor se ejecuta en bloques de <=128 palabras con limite de 512 subtokens) |
| Tipos de cuantizacion | INT8 (recomendado) y FP32 (artefacto `max`) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | CC-BY-SA-4.0 para los pesos (codigo Apache-2.0) |
| Formato de pesos | ONNX (ejecutable con ONNX Runtime) |

Detalle de artefactos:

| Artefacto | Fichero | Parametros | Tamano |
|---|---|---:|---:|
| Base INT8 (recomendado) | `cun-capu.onnx` | 5.958.955 | 6,11 MB |
| Base FP32 (`max`) | `cun-capu-max.onnx` | 5.958.955 | 23,86 MB |
| Lite INT8 | `cun-capu-lite.onnx` | 2.154.235 | 2,25 MB |

## Arquitectura y entrenamiento
CunCAPU es una red de convoluciones dilatadas de tipo TCN con dos cabezas de salida, una para etiquetas de puntuacion y otra para etiquetas de capitalizacion, enmarcada en la tarea de `token-classification`. La configuracion base usa dimension oculta de 320, embeddings de 160 y 7 bloques con dilataciones de 1 a 64. La configuracion lite reduce la dimension oculta a 160, los embeddings a 80 y usa 6 bloques con dilataciones de 1 a 32, compartiendo el mismo vocabulario (`vocab.json`) que la version base.

El entrenamiento combina destilacion de conocimiento desde el profesor viBERT-CAPU GECToR (ONNX int4/fp32, no incluido en esta release) sobre datos plateados etiquetados por el profesor, junto con frases doradas verificadas manualmente. Los conjuntos de test congelados se comprueban por solapamiento con los datos de entrenamiento antes de cada ejecucion. El modelo se distribuye unicamente como grafo ONNX; el contrato de entradas y salidas se documenta en `docs/ONNX_CONTRACT.md` del repositorio de GitHub.

## Capacidades
- Restauracion de puntuacion en vietnamita: inserta comas, puntos, signos de exclamacion e interrogacion en texto sin puntuar.
- Restauracion de mayusculas: capitaliza inicios de frase y nombres propios.
- Procesamiento de texto sin diacriticos: mantiene precision razonable (word acc 0,886 en base INT8) cuando la entrada omite acentos.
- Robustez ante texto en mayusculas sostenidas (ALL CAPS) y saltos de linea arbitrarios, con la opcion `join_lines=True`.
- Ejecucion offline en CPU y dispositivos de borde mediante ONNX Runtime, sin dependencia de GPU.
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales.

## Casos de uso
- Postprocesado de transcripciones ASR: las salidas de reconocimiento de voz suelen venir sin puntuacion y en minusculas; CunCAPU restaura ambos en una pasada de 2 a 4 ms por parrafo en CPU, lo que permite aplicar la correccion en tiempo real sobre el flujo de transcripcion.
- Normalizacion de texto para pipelines de NLP: antes de enviar texto a un analizador morfosintactico o a un modelo de clasificacion, CunCAPU recupera la puntuacion y las mayusculas que se perdieron en etapas previas de limpieza.
- Generacion de subtitulos y transcripciones legibles: en aplicaciones de subtitulado automatico, mejora la legibilidad del texto final sin coste computacional apreciable, gracias a su tamano de 2,25-6,11 MB.
- Procesamiento en dispositivos de borde: su huella de 6,11 MB en INT8 y su velocidad de 23.089 silabas/s (base, 1 hilo) permiten integrarlo en aplicaciones moviles o embebidas con ONNX Runtime sin acceso a red.
- Limpieza de texto web y foros: en corpus como FineWeb-2, el modelo mantiene una precision de palabras de 0,910 en dominio abierto, util para normalizar datos antes de indexarlos o entrenar otros modelos.
- Recuperacion de formato en documentos escaneados por OCR: cuando el OCR devuelve texto plano sin estructura, CunCAPU reinserta puntuacion y mayusculas para reconstruir parrafos legibles en una etapa de postprocesado barata.

## Benchmarks y rendimiento
Resultados declarados por el autor (model-index, no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| benchmark summary (F1) | 0,9799 |

Resultados detallados por artefacto (datos de la model card):

| Artefacto | Tamano | Gold sentence-exact | Held-out punct+case acc | Wiki-gold punct+case acc | Wiki2 punct+case acc |
|---|---:|---:|---:|---:|---:|
| `cun-capu-max.onnx` (FP32) | 23,86 MB | 0,88 | 0,9798 | 0,9239 | 0,9186 |
| `cun-capu.onnx` (INT8) | 6,11 MB | 0,88 | 0,9799 | 0,9237 | 0,9189 |
| `cun-capu-lite.onnx` (INT8) | 2,25 MB | 0,96 | 0,9776 | 0,9218 | 0,9105 |

Resultados sobre texto no visto (llamadas reales a `restore()`):

| Conjunto de test | base INT8 (word acc / punct F1) | lite INT8 (word acc / punct F1) |
|---|---:|---:|
| 6 ensayos, parrafos | 0,914 / 0,537 | 0,907 / 0,511 |
| Wikipedia, articulos no vistos (parrafos) | 0,920 / 0,659 | 0,914 / 0,638 |
| Web fuera de dominio (FineWeb-2 test, parrafos) | 0,910 / 0,549 | 0,907 / 0,537 |
| Texto sin diacriticos | 0,886 / 0,408 | 0,885 / 0,415 |
| Todo en mayusculas (ALL CAPS) | 0,912 / 0,580 | 0,908 / 0,570 |
| Saltos de linea arbitrarios (`join_lines=True`) | 0,914 / 0,583 | 0,910 / 0,571 |
| Velocidad, silabas/s (1 hilo) | 23.089 | 45.778 |

## Requisitos de hardware
- VRAM estimada para inferencia: 0 GB; el modelo esta disenado para ejecutarse en CPU mediante ONNX Runtime.
- GPU recomendadas: no aplica; no se documenta uso en GPU.
- Cabe en cualquier CPU moderna y en dispositivos de borde; el artefacto lite INT8 ocupa 2,25 MB en disco.
- Opciones de despliegue: ONNX Runtime (libreria oficial del modelo), con el paquete Python opcional `cuncapu` del repositorio de GitHub. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,0 ms por parrafo para la version base INT8 y 2,1 ms para la lite (CPU, 1 hilo); 23.089 y 45.778 silabas/s respectivamente. El profesor viBERT-CAPU tarda 130,1 ms por parrafo en INT8 y 374,9 ms en FP32.

## Comparativa con modelos similares

| Modelo | Tamano | Ensayos | Wikipedia (parrafos) | Web (parrafos) | Comma F1 (web) | ms / parrafo |
|---|---:|---:|---:|---:|---:|---:|
| CunCAPU base (INT8) | 6,11 MB | 0,914 / 0,537 | 0,920 / 0,659 | 0,910 / 0,549 | 0,458 | 4,0 |
| CunCAPU lite (INT8) | 2,25 MB | 0,907 / 0,511 | 0,914 / 0,638 | 0,907 / 0,537 | 0,458 | 2,1 |
| viBERT-CAPU INT8 | 115,71 MB | 0,922 / 0,645 | 0,879 / 0,614 | 0,918 / 0,596 | 0,623 | 130,1 |
| viBERT-CAPU FP32 | 459,45 MB | 0,926 / 0,666 | 0,901 / 0,627 | 0,923 / 0,616 | 0,636 | 374,9 |

Celdas = word acc / punct F1. Entrada = texto de referencia en minusculas y sin puntuacion; mismo scorer, CPU, 1 hilo. viBERT-CAPU ejecuta 2 iteraciones sobre bloques de <=128 palabras (limite de 512 subtokens). CunCAPU es un estudiante destilado: es aproximadamente 20-75 veces mas pequeno y unas 100 veces mas rapido en CPU que el profesor, con precision ligeramente inferior en puntuacion (especialmente comas) y comparable o superior en precision de palabras.

## Limitaciones y advertencias
- No dispone de etiquetas dedicadas para `;` ni `…`: se mapean a `,` o se mantienen literalmente.
- Las comas son el signo con menor certeza en texto largo no visto (Comma F1 de 0,458 en web frente a 0,623-0,636 del profesor).
- Los signos `!` y `?` en texto conversacional o informal se subpredicen.
- Los bloques CDATA/HTML no se protegen como spans, por lo que pueden recibir puntuacion indebida.
- La confianza de salida no esta calibrada.
- El modelo es un estudiante destilado y no sustituye a todos los casos de uso del profesor: en dominios con puntuacion compleja la precision de puntuacion cae de forma apreciable.
- La licencia CC-BY-SA-4.0 de los pesos exige atribucion al profesor (viBERT-CAPU) y comparte la misma licencia en obras derivadas; el codigo es Apache-2.0.
- Solo soporta vietnamita; no hay capacidades multilingues.

## Enlaces
- Hugging Face: https://huggingface.co/cun-research/CunCAPU
- Repositorio GitHub: https://github.com/cun-research/CunCAPU
- Modelo profesor viBERT-CAPU: https://huggingface.co/dragonSwing/vibert-capu
- Protocolo de benchmarks: `docs/BENCHMARK.md` (en el repositorio GitHub)
- Contrato ONNX: `docs/ONNX_CONTRACT.md` (en el repositorio GitHub)
- Conjuntos de benchmark referenciados (no redistribuidos): UD Vietnamese-VTB y UD Vietnamese-TueCL, CC BY-SA 4.0
