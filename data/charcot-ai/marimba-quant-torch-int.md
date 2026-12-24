# charcot-ai/marimba-quant-torch-int

## Resumen

Marimba-quant-torch-int es un paquete de variantes cuantizadas del codificador de audio de Marimba, publicado por Charcot AI. No es un modelo completo: contiene únicamente el audio encoder extraído de Qwen/Qwen3-ASR-0.6B (186,4 M de parámetros, de los cuales 182,2 M son pesos `nn.Linear`), cuantizado con tres librerías nativas de PyTorch: bitsandbytes 0.50.2, torchao 0.13.0 y optimum-quanto 0.2.7.

Su relevancia práctica es que permite ejecutar el codificador de audio de un ASR moderno en GPU consumer o de gama media reduciendo la huella de pesos de 355 MiB en bf16 a 182 MiB en 8 bits y entre 101 y 128 MiB en 4 bits, con doce esquemas distintos de cuantización y métricas publicadas de impacto en calidad (AUROC de preguntas binarias y exactitud de recuento de hablantes).

El pipeline declarado es `feature-extraction`: el modelo devuelve estados ocultos (capas 9, 12 y 18, con forma (batch, 104, 896) para ventanas de 8 s a 16 kHz) que alimentan la API de preguntas de Marimba (detección de voz, fin de turno, mismo hablante, cambio de hablante y número de hablantes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (audio encoder de Qwen/Qwen3-ASR-0.6B), con cuantizacion sobre capas `nn.Linear` |
| Parametros totales | 186,4 M (182,2 M en `nn.Linear` cuantizados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio: ventanas de 8 s a 16 kHz mono; salida (16, 104, 896)) |
| Tipos de cuantizacion | int8 y NF4 (bitsandbytes); int8 weight-only, int8 dinamico, int4 weight-only en grupos de 128 y float8 e4m3 (torchao); qint8 y qint4 por canal, con y sin activaciones calibradas (optimum-quanto) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Checkpoints PyTorch (state_dicts; los de torchao son `state_dicts` serializados con pickle) y `loader.py` |
| Tamano del repo | 1,8 GB |
| Libreria | `marimba` (`marimba-audio`) |
| Pipeline | `feature-extraction` |
| Modelo base | charcot-ai/marimba (relacion: cuantizado) |

## Arquitectura y entrenamiento

El paquete no entrena nada: cuantiza a posteriori el audio encoder de Qwen3-ASR-0.6B tal como lo consume Marimba. La cuantizacion afecta solo a los pesos de las capas `nn.Linear`; el resto de componentes queda como estaba. Se ofrecen doce carpetas organizadas por esquema: `bnb_int8`, `bnb_nf4`, `torchao_int8wo`, `torchao_int8dyn`, `torchao_int4wo`, `torchao_float8wo`, `torchao_float8dyn`, `quanto_qint8`, `quanto_qint4`, `quanto_qint8_act8` y `quanto_qint4_act8` (once variantes cuantizadas más la referencia fp32 en PyTorch).

Las dos variantes `_act8` son las únicas que requieren calibración: se calibraron sobre 128 ventanas públicas ajenas al conjunto de evaluación. El resto emplea cuantización sin datos. La evaluación se realizó con activaciones en bf16 sobre una NVIDIA RTX PRO 4500, midiendo AUROC para preguntas binarias y exactitud para el recuento de hablantes. No hay información sobre datos de entrenamiento del encoder original en la documentación proporcionada.

## Capacidades

- Extracción de características de audio: devuelve estados ocultos de las capas 9, 12 y 18 con tensor de salida (batch, 104, 896) para ventanas de 8 s a 16 kHz mono.
- Detección de actividad de voz (VAD): AUROC entre 0,9964 y 0,9970 en todas las variantes evaluadas.
- Detección de fin de turno (turn end): AUROC entre 0,7942 y 0,9339 según la variante.
- Preguntas binarias adicionales sobre el audio: mismo hablante (AUROC 0,9917–0,9938) y cambio de hablante (AUROC 0,9531–0,9557).
- Recuento de hablantes: exactitud entre 0,7517 y 0,7908.
- Compatibilidad con la API de preguntas de Marimba tras ejecutar `loader.load_audio_tower`.
- Ejecución en GPU CUDA con activaciones bf16 mediante módulos `torch` convencionales.
- No dispone de generación de texto, tool calling, modo agente ni capacidades multilingües declaradas: las preguntas de idioma y terminología requieren el decodificador de Qwen3-ASR, que no está cuantizado en este repositorio.

## Casos de uso

- Segmentación de audio en llamadas y reuniones: usar los estados ocultos de las capas 9, 12 y 18 para alimentar clasificadores de actividad de voz (AUROC ~0,997) y fin de turno, con un modelo de 101–182 MiB en GPU que deja VRAM libre para el resto del pipeline.
- Diarización ligera: combinar las preguntas de mismo hablante y cambio de hablante (AUROC ~0,993 y ~0,955) para pre-segmentar intervenciones antes de pasar cada segmento a un ASR más pesado.
- Despliegue en servidores con GPU compartida: la reducción de 355 MiB a 182 MiB en 8 bits permite co-ubicar el encoder junto a otros modelos en tarjetas de 16 GB como la L4, manteniendo 393–456 ventanas/s en las variantes de 8 bits y NF4.
- Prototipado de front-ends de ASR sin descargar el checkpoint completo: `loader.skip_original_weights()` evita los 1,88 GB de Qwen3-ASR y permite iterar sobre el encoder aislado.
- Evaluación de tolerancia a cuantización: comparar las métricas publicadas (decisiones cambiadas: 31 en `quanto_qint8`, 39 en `torchao_int8wo`, 256 en `bnb_nf4`, 400–403 en int4 weight-only, 422–642 en las `_act8`) para elegir el punto de operación entre tamaño y exactitud.
- Investigación en detección de hablantes: el recuento de hablantes (exactitud ~0,786 en la referencia fp32) sirve como línea base reproducible para probar mejoras de clustering o de cabeceras sobre estados ocultos cuantizados.

## Benchmarks y rendimiento

Métricas publicadas sobre los ficheros del repositorio, con activaciones bf16 en NVIDIA RTX PRO 4500. En todas las variantes la AUROC de actividad de voz se sitúa entre 0,9964 y 0,9970.

| Variante | Esquema | Tamaño (MB) | Turn end | Mismo hablante | Cambio de hablante | N. hablantes | Decisiones cambiadas |
|---|---|---:|---:|---:|---:|---:|---:|
| fp32 referencia | PyTorch | — | 0,9310 | 0,9926 | 0,9557 | 0,7862 | 0 |
| `bnb_int8/` | bitsandbytes `Linear8bitLt`, matmul int8 | 191,4 | 0,9311 | 0,9934 | 0,9553 | 0,7828 | 58 |
| `bnb_nf4/` | bitsandbytes `Linear4bit`, NF4 | 111,2 | 0,9166 | 0,9938 | 0,9531 | 0,7701 | 256 |
| `torchao_int8wo/` | torchao int8 weights, por canal | 192,4 | 0,9314 | 0,9934 | 0,9555 | 0,7885 | 39 |
| `torchao_int8dyn/` | torchao int8 weights, activaciones int8 dinámicas | 191,2 | 0,9336 | 0,9924 | 0,9548 | 0,7885 | 72 |
| `torchao_int4wo/` | torchao int4 weights, grupos de 128 | 119,1 | 0,9339 | 0,9938 | 0,9556 | 0,7540 | 400 |
| `torchao_float8wo/` | torchao float8 (e4m3) weights | 191,5 | 0,9316 | 0,9924 | 0,9557 | 0,7851 | 62 |
| `torchao_float8dyn/` | torchao float8 weights, activaciones float8 dinámicas | 190,9 | 0,9278 | 0,9928 | 0,9549 | 0,7862 | 74 |
| `quanto_qint8/` | optimum-quanto `qint8`, por canal | 191,1 | 0,9303 | 0,9929 | 0,9553 | 0,7862 | 31 |
| `quanto_qint4/` | optimum-quanto `qint4`, por canal | 105,5 | 0,9334 | 0,9938 | 0,9555 | 0,7540 | 403 |
| `quanto_qint8_act8/` | `qint8` weights + activaciones `qint8` calibradas | 191,1 | 0,8271 | 0,9917 | 0,9553 | 0,7908 | 422 |
| `quanto_qint4_act8/` | `qint4` weights + activaciones `qint8` calibradas | 105,5 | 0,7942 | 0,9924 | 0,9555 | 0,7517 | 642 |

Throughput en una NVIDIA L4 (4 hilos de CPU, batch 16, capas 1–12): el encoder bf16 sin cuantizar alcanza 451 ventanas/s; sin `torch.compile`, las variantes 8 bits weight-only llegan a 393–427, `bnb_nf4` a 456, las demás 4 bits a 210–229 y `torchao_int8dyn` a 113. Las repeticiones del mismo encoder variaron hasta un 4 %. `bnb_int8` cargado con `threshold=6.0` cambia 45 decisiones a aproximadamente la mitad de velocidad.

## Requisitos de hardware

- VRAM para pesos del encoder: 355 MiB en bf16, 182 MiB en 8 bits y 101–128 MiB en 4 bits.
- GPU: evaluación realizada en NVIDIA RTX PRO 4500 (calidad) y NVIDIA L4 (latencia). Cualquier GPU CUDA con soporte bf16 puede ejecutar el encoder dado su tamaño reducido.
- GPU consumer: cabe sin reservas en cualquier tarjeta CUDA consumer actual (8 GB o más); el cuello de botella no es la VRAM del encoder sino el modelo completo de Marimba.
- Solo CUDA: la inferencia en CPU con estos ficheros no se ha evaluado.
- Despliegue: módulos `torch` estándar mediante `loader.py` y `marimba-audio` (commit `f58980ab80a54943929074aff23159caa026c7cf`, no la release 0.1.2 de PyPI), torch 2.8.0, transformers 4.57.6 y la librería correspondiente a la carpeta (bitsandbytes 0.50.2, torchao 0.13.0 u optimum-quanto 0.2.7). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput: 113–456 ventanas/s en L4 según variante, con batch 16 y capas 1–12.

## Comparativa con modelos similares

| Variante | Tamaño (MB) | Turn end | N. hablantes | Decisiones cambiadas |
|---|---:|---:|---:|---:|
| fp32 referencia | — | 0,9310 | 0,7862 | 0 |
| `quanto_qint8` | 191,1 | 0,9303 | 0,7862 | 31 |
| `torchao_int8wo` | 192,4 | 0,9314 | 0,7885 | 39 |
| `bnb_nf4` | 111,2 | 0,9166 | 0,7701 | 256 |
| `torchao_int4wo` | 119,1 | 0,9339 | 0,7540 | 400 |
| `quanto_qint4` | 105,5 | 0,9334 | 0,7540 | 403 |
| `quanto_qint8_act8` | 191,1 | 0,8271 | 0,7908 | 422 |

No se han publicado comparaciones frente a encoders de audio de otros autores en la información disponible. La referencia natural es el propio encoder sin cuantizar en bf16 (451 ventanas/s, 355 MiB).

## Limitaciones y advertencias

- Solo CUDA; no se ha evaluado la inferencia en CPU.
- `loader.py` depende de atributos privados de `marimba-audio` y está atado al commit `f58980ab80a54943929074aff23159caa026c7cf`; la release 0.1.2 de PyPI carece de la ruta batched del encoder.
- Los ficheros de torchao son `state_dicts` serializados con pickle, atados a torchao 0.13.0.
- Las preguntas de idioma y terminología necesitan el decodificador de Qwen3-ASR, que no se incluye cuantizado.
- Las variantes con activaciones calibradas (`quanto_qint8_act8`, `quanto_qint4_act8`) degradan gravemente el fin de turno (0,8271 y 0,7942 frente a 0,9310) y generan 422–642 decisiones cambiadas.
- Las variantes int4 pierden 3–4 puntos de exactitud en recuento de hablantes (0,7540–0,7517 frente a 0,7862).
- La latencia depende de la GPU, el tamaño de batch y la CPU anfitriona; las repeticiones del mismo encoder difieren hasta un 4 %.
- No hay datos publicados de sesgos ni de idiomas soportados; el riesgo de alucinación no aplica de forma directa al ser un extractor de características, pero sí la fiabilidad de las preguntas derivadas.
- Licencia Apache-2.0 heredada de Qwen/Qwen3-ASR-0.6B; las librerías de cuantización tienen licencias propias (bitsandbytes MIT, torchao BSD-3-Clause, optimum-quanto Apache-2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/charcot-ai/marimba-quant-torch-int
- Modelo base Marimba: https://huggingface.co/charcot-ai/marimba
- Encoder original Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio marimba-api: https://github.com/Charcot-AI/marimba-api
