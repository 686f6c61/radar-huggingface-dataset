# japan-opendata/ja-asr-filler-clean-v2

## Resumen

`ja-asr-filler-clean-v2` es un modelo de etiquetado de tokens (token classification) en japonés desarrollado por `japan-opendata` para la limpieza de transcripciones de reconocimiento automático de voz (ASR). Detecta y marca muletillas del habla (`FILLER`), repeticiones (`REPEAT`) y reparaciones o auto-correcciones (`REPAIR`) mediante etiquetado BIO con siete etiquetas, de modo que un postprocesador pueda eliminar esos segmentos sin dañar términos protegidos. Se publica como derivado ajustado de `tohoku-nlp/bert-base-japanese-v3`, un BERT-base con 12 capas y 110.621.959 parámetros.

La relevancia de esta versión frente a la v1 es doble: elimina el daño a términos protegidos (de 63 términos rotos a 0 sobre `dev_holdout`) y reduce las falsas eliminaciones en habla limpia del 16,22 % al 0,00 %, mediante WiSE-FT con `alpha = 0.85` y un umbral de borrado calibrado (`temperature = 1.169206`, `del_threshold = 0.75`). Además, el repositorio distribuye artefactos ONNX listos para inferencia en CPU sin PyTorch, incluida una variante SmoothQuant INT8 de 106,82 MiB.

El contexto máximo no se especifica en la model card; el fragmento de ejemplo de referencia usa `max_len=256` caracteres de tokenización. El modelo se publica bajo licencia Apache 2.0 y está destinado a pipelines de ASR japoneses como módulo de postprocesado antes de la entrega final del texto transcrito.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder de 12 capas, Post-LN), base `tohoku-nlp/bert-base-japanese-v3` |
| Parametros totales | 110.621.959 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de referencia tokeniza con `max_len=256`) |
| Tipos de cuantizacion | FP32 (ONNX de referencia), INT8/FP32 selective mixed precision, SmoothQuant INT8 full-layer |
| Idiomas soportados | Japonés (`ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors y ONNX (`onnx/model.onnx`, `onnx/model_selective_mp.onnx`, `onnx/model_sq_int8.onnx`) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT-base japonés de 12 capas configurado para token classification con 7 etiquetas BIO sobre vocabulario WordPiece de `tohoku-nlp/bert-base-japanese-v3`. La tokenización de entrada en la implementación de referencia se realiza con `fugashi` y el diccionario `unidic-lite`, normalizando el texto con NFKC y mapeando cada token a subtokens WordPiece con prefijo `##`. La cabeza de clasificación emite logits por subtoken; la decisión de borrado se toma sobre la probabilidad acumulada de las clases distintas de la clase 0, aplicando temperatura y umbral congelados en `calibration_config.json`.

El ajuste combina WiSE-FT con `alpha = 0.85` sobre el checkpoint base (candidato `A2_rep_prot_a85`) y una calibración de umbral que fija `temperature = 1.169206` y `del_threshold = 0.75`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO; al tratarse de un modelo de clasificación de tokens, esos métodos de alineación no son de aplicación estándar. La cuantización SmoothQuant introduce 12 nodos `Mul` adicionales en el grafo de BERT-v3 para escalar activaciones y pesos antes de la cuantización INT8, dado que el diseño Post-LN no ofrece las fusiones naturales de arquitecturas más modernas como ModernBERT con GeGLU.

## Capacidades

- Detección de muletillas japonesas (`FILLER`) en transcripciones ASR.
- Detección de repeticiones (`REPEAT`) y reparaciones o auto-correcciones (`REPAIR`).
- Etiquetado BIO con 7 etiquetas y salida por subtoken compatible con postprocesado determinista.
- Cálculo de probabilidad de borrado por token con umbral calibrado (`del_threshold = 0.75`).
- Preservación de términos protegidos: 100,00 % en `dev_holdout` (0 términos rotos frente a 63 en la v1).
- Inferencia sin PyTorch mediante ONNX Runtime en CPU (dependencias: `onnxruntime`, `fugashi`, `unidic-lite`, `numpy`).
- Soporte de tres variantes de precisión: FP32, selective mixed precision INT8/FP32 y SmoothQuant INT8.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Postprocesado de transcripciones de ASR para subtitulado: el modelo marca muletillas y repeticiones antes de la publicación, y el umbral calibrado evita borrar términos técnicos o nombres propios en el texto final.
- Limpieza de actas de reuniones generadas por ASR: con 0,00 % de falsas eliminaciones en habla limpia sobre `dev_holdout`, las actas pueden pasar por un filtro automático sin revisión manual extensiva de cada línea.
- Normalización previa a sistemas de análisis de voz: eliminar disfluencias reduce ruido en pipelines de diarización, resumen automático o extracción de entidades posteriores.
- Integración en servidores de transcripción en producción sin GPU: la variante `model_sq_int8.onnx` de 106,82 MiB con Peak RSS de 189,2 MB permite ejecutar el filtro en el mismo host que el resto del pipeline con ONNX Runtime en CPU.
- Archivado y búsqueda de grabaciones: limpiar transcripciones antes de indexarlas mejora la precisión de búsquedas por palabra clave al reducir tokens espurios.
- Evaluación de calidad de modelos ASR: contar muletillas detectadas por minuto sirve como métrica objetiva de naturalidad o de ruido de una transcripción.
- Herramientas de edición de transcripciones para subtituladores: el listado de tokens marcados con probabilidad de borrado permite resaltar candidatos que el editor humano confirma o descarta.

## Benchmarks y rendimiento

| Split / Variante | Tamano (MiB) | Exact Clean Acc / Non-O MicF1 | Clean-Speech FPR | Terminos protegidos | Concordancia con PyTorch (4.818 tok) |
|---|---:|---:|---:|---:|---:|
| `dev_holdout` (`n=1.293`) — v1 | — | 52,67 % / CharDel F1 0,7331 | 16,22 % | 96,51 % (63 rotos) | — |
| `dev_holdout` (`n=1.293`) — v2 PyTorch | — | 98,53 % / CharDel F1 0,9971 | 0,00 % | 100,00 % (0 rotos) | Referencia |
| ONNX `selective_mp` (`dev_holdout`, `n=200`) | 161,76 | Non-O MicF1 0,9972 | — | — | 100,00 % (`KL=0.00011`) |
| ONNX `sq_int8` (`dev_holdout`, `n=200`) | 106,82 | Non-O MicF1 0,9962 (-0,09 pt) | — | — | 99,96 % (`KL=0.00043`) |
| Split oficial held-out | — | N/A (null) | N/A (null) | N/A (null) | Split ausente |

## Requisitos de hardware

- Inferencia en CPU: la variante recomendada `onnx/model_sq_int8.onnx` ocupa 106,82 MiB en disco y requiere aproximadamente 189,2 MB de memoria residente (Peak RSS) en el caso de referencia.
- GPU: no se especifica necesidad de GPU; el modelo está pensado para `CPUExecutionProvider` de ONNX Runtime. No hay datos de despliegue en GPU.
- Cabe sobradamente en cualquier GPU de consumo, aunque no es el escenario objetivo del autor.
- Opciones de despliegue: ONNX Runtime en CPU (ruta soportada y documentada en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un modelo de clasificación BERT.
- Latencia y throughput: no disponibles. El ejemplo de referencia configura `intra_op_num_threads = 4` y procesa una única frase de longitud corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ja-asr-filler-clean-v2` | 110,62 M | no disponible | Deteccion de muletillas ASR (7 etiquetas BIO) | Apache 2.0 | Hugging Face, ONNX + safetensors |
| `ja-asr-filler-clean-v1` | no disponible | no disponible | Deteccion de muletillas ASR | no disponible en la informacion | Version previa del mismo autor |
| `tohoku-nlp/bert-base-japanese-v3` | no disponible | no disponible | Modelo base BERT japones | no disponible | Hugging Face (checkpoint base) |

No se han identificado en la información disponible otros modelos comparables de limpieza de muletillas ASR en japonés.

## Limitaciones y advertencias

- No existe un split oficial held-out de producción: todas las métricas oficiales se declaran `N/A (null)` y la generalización fuera de `dev_holdout` y del benchmark interno `OOD-80` no está verificada.
- Solo cubre japonés; no hay soporte para otros idiomas.
- No hay información sobre sesgos, composición del dataset de entrenamiento ni evaluación de dominios específicos como habla médica o jurídica.
- Riesgo de alucinación: al ser un modelo de clasificación de tokens, no genera texto, pero sí puede marcar incorrectamente términos en contextos fuera de dominio; el umbral `del_threshold = 0.75` mitiga borrados agresivos.
- La tokenización exige `fugashi` con `unidic-lite`; diferencias en el tokenizador respecto a la etapa de entrenamiento pueden alterar las etiquetas.
- La cuantización SmoothQuant en BERT-v3 añade 12 nodos `Mul` adicionales, con un coste de runtime pequeño pero presente.
- Licencia Apache 2.0: uso comercial permitido con atribución; la model card indica además que los scripts derivados se distribuyen bajo la misma licencia.
- En producción conviene aplicar el modelo como filtro previo con revisión humana o umbrales conservadores, dado que la validación oficial en datos reales no está publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/japan-opendata/ja-asr-filler-clean-v2
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3
- Artefactos ONNX incluidos en el repo: `onnx/model.onnx`, `onnx/model_selective_mp.onnx`, `onnx/model_sq_int8.onnx`
- Configuración de calibración: `calibration_config.json` en el repositorio del modelo
- No se han encontrado en la información disponible papers, blogs, repositorios adicionales ni demos.
