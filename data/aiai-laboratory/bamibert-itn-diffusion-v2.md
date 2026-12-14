# aiai-laboratory/bamibert-itn-diffusion-v2

## Resumen

BamiBERT ITN Diffusion v2 es un modelo especializado en normalización inversa de texto (ITN, Inverse Text Normalization) para vietnamita, desarrollado por aiai-laboratory. Partiendo del encoder `Qualcomm-AI-Research/BamiBERT` (`RobertaForMaskedLM`, 102.977.030 parámetros), el modelo combina dos etapas sobre un único conjunto de pesos compartidos: una primera fase de detección de spans mediante NER con etiquetado BIO y una segunda fase de conversión de cada span a su forma escrita canónica mediante difusión discreta con enmascaramiento absorbente.

La versión v2 introduce mejoras sustanciales respecto a v1: un esquema canónico determinista de formas escritas, tokens especiales `<span_start>` y `<span_end>` que amplían el vocabulario a 20.483 entradas, una lista corta de vocabulario de 4.625 tokens para la cabeza de lenguaje (reducción del 77,4%) y una caché KV de prefijo que permite ejecutar el prefill una sola vez por span y aplicar después K pasos de desenmascaramiento sobre el lienzo de salida (máximo 12 tokens).

El modelo está pensado para producción en pipelines de transcripción de voz a texto donde es necesario convertir expresiones habladas (importes, fechas, horas, porcentajes, unidades, teléfonos) a su representación escrita formal. Se distribuye en formato ONNX, lo que facilita su despliegue en entornos de inferencia sin dependencia de PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (`RobertaForMaskedLM`) con dos cabezas: NER de spans (BIO) y difusión discreta para generación de forma escrita |
| Parametros totales | 102.977.030 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el prefijo incluye contexto izquierdo y derecho; `max_canvas = 12` para la salida) |
| Tipos de cuantizacion | FP32 (PyTorch y ONNX); INT8 (ONNX) |
| Idiomas soportados | vietnamita (el modelo card no declara lista formal de idiomas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (repo de 1,4 GB); pesos PyTorch referenciados en la model card |

## Arquitectura y entrenamiento

El backbone es `Qualcomm-AI-Research/BamiBERT`, un encoder tipo RoBERTa de 102.977.030 parámetros. Sobre él se añaden dos tokens especiales (`<span_start>`, `<span_end>`) que llevan el vocabulario de 20.481 a 20.483 entradas. La etapa 1 (`forward_ner`) produce una salida `[B, L, 3]` con las etiquetas `O`, `B-ITN` e `I-ITN`; si no se detecta ningún span, la utterance original se devuelve sin cambios. La etapa 2 emplea un esquema `prefix_lm` con caché KV de prefijo: los tokens de prefijo (`<s> [left_ctx] <span_start> [src_span] <span_end> [right_ctx] <sep>`) solo atienden a tokens de prefijo, mientras que los tokens del lienzo (`[target_tokens] <eos> [<pad>...]`) atienden tanto al prefijo como al propio lienzo. En inferencia se ejecuta el prefill del prefijo una vez por span (`prefill_prefix`), se cachean los tensores K/V por capa con forma `[12, B, 12, L_p, 64]` y se aplican K pasos de desenmascaramiento (`decode_canvas_step`) solo sobre el lienzo.

El entrenamiento se realizó sobre el dataset `nguyenvulebinh/spoken_norm_pattern`, con 499.895 utterances de entrenamiento no solapadas y 2.500 utterances oficiales de validación. Los objetivos se normalizan a una forma escrita canónica determinista por categoría (monedas, tasas compuestas, unidades y velocidades, fechas, horas, porcentajes, decimales, números grandes, teléfonos y fracciones). El entrenamiento conjunto se ejecutó en Modal con GPU NVIDIA L40S, con configuración `dlm=256, ner=64, eager` y `lr=7.07e-5`, durante 8.000 pasos (2.680,5 s, con mejor checkpoint en el paso 7.000). La cabeza de lenguaje usa una lista corta determinista de 4.625 tokens construida a partir de objetivos canónicos de entrenamiento, tokens especiales, dígitos, puntuación y unidades ITN vietnamitas, con una tasa de fuera-de-lista del 0,0% (0 de 236.553 tokens en validación canónica y 0 de 40 en `edge_cases.json`).

## Capacidades

- Detección de spans ITN en vietnamita mediante NER con etiquetado BIO (etiquetas `O`, `B-ITN`, `I-ITN`).
- Conversión de spans detectados a forma escrita canónica mediante difusión discreta con enmascaramiento absorbente.
- Normalización de monedas (`50.000 đ`), tasas compuestas (`841 vnd/s`), unidades y velocidades (`50 km/h`), fechas (`12/05/2026`), horas (`08:30`), porcentajes (`3,5%`), decimales con coma, números grandes con separador de miles por punto, teléfonos en dígitos contiguos y fracciones (`3/4`).
- Retorno inmediato de la utterance original cuando no se detecta ningún span ITN.
- Inferencia con prefill de prefijo cacheado y K pasos de desenmascaramiento configurables (K=2, 4, 6, 8 reportados).
- Despliegue en ONNX en FP32 e INT8.
- No se declaran capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Postprocesado de transcripciones ASR en vietnamita: el modelo recibe la salida cruda del reconocedor de voz y convierte expresiones habladas de importes, fechas y horas a su forma escrita formal, aprovechando la etapa NER para localizar solo los spans relevantes y devolver el resto de la utterance sin tocar.
- Normalización de documentos financieros y facturación: la conversión canónica de monedas (`50.000 đ`) y tasas compuestas (`841 vnd/s`) permite generar campos estructurados consistentes a partir de texto dictado o transcrito.
- Generación de subtítulos y actas con formato: las fechas (`DD/MM/YYYY`), horas (`HH:MM`) y porcentajes con coma decimal se emiten en un formato único y determinista, adecuado para publicación o archivado.
- Enriquecimiento de datasets de voz: el modelo puede aplicarse en lote sobre corpus transcritos para producir pares hablado-escrito canónicos, útiles para entrenar o evaluar otros sistemas ITN.
- Integración en asistentes de voz para vietnamita: con un backbone de ~103 M de parámetros y despliegue ONNX INT8, el modelo puede ejecutarse en el mismo servicio que el ASR para normalizar la respuesta antes de mostrarla o sintetizarla.
- Procesamiento de formularios y extracción de entidades: la etapa NER con F1 de 0,9971 permite aislar teléfonos, fracciones y números grandes antes de pasarlos a un sistema de extracción o validación posterior.

## Benchmarks y rendimiento

Datos reportados en la model card (evaluación sobre validación canónica y `edge_cases.json`):

| Metrica | v1 (L4, raw) | v2 PyTorch FP32 | v2 ONNX FP32 | v2 ONNX INT8 |
|---|---|---|---|---|
| NER Precision / Recall / F1 | 0,9984 / 0,9957 / 0,9971 | 0,9983 / 0,9959 / 0,9971 | 0,9974 (word F1) | 0,9973 (word F1) |
| Hard-Negative FPR (0/12) | 0,0% | 0,0% | 0,0% | 0,0% |
| Oracle DLM EM (K=2) | no disponible | 0,9052 (raw: 0,6060) | no disponible | no disponible |
| Oracle DLM EM (K=4) | 0,8844 | 0,9240 (raw: 0,6220) | no disponible | no disponible |
| Oracle DLM EM (K=6) | 0,8972 | 0,9272 (raw: 0,6236) | no disponible | no disponible |
| Oracle DLM EM (K=8) | 0,9056 | 0,9336 (raw: 0,6284) | 0,9336 | 0,9300 |
| Oracle DLM CER (K=8) | 0,0200 | 0,0143 (raw: 0,0842) | 0,0143 | 0,0154 |
| E2E Valid Utterance EM (K=8) | 0,3250 | 0,4450 | no disponible | no disponible |
| E2E Valid Corpus CER (K=8) | 0,0017 | 0,0013 | 0,0013 | 0,0014 |
| Edge Cases EM (13 casos, K=8) | 0,4615 (6/13) | 0,8462 (11/13) | 0,8462 (11/13) | 0,9231 (12/13) |
| Edge Cases Corpus CER (K=8) | no disponible | 0,0111 | 0,0111 | 0,0055 |

Perfil de calentamiento en NVIDIA L40S (100 pasos):

| Config | Batch (DLM/NER) | Wall (s) | Samples/s | GPU Util | Peak VRAM (MB) |
|---|---|---|---|---|---|
| Eager bf16 | 128 / 32 | 15,27 | 1.047,7 | 98,4% | 12.063,7 |
| Eager bf16 | 256 / 64 | 29,34 | 1.090,8 | 99,2% | 23.635,4 |
| Eager bf16 | 384 / 96 | 44,99 | 1.066,9 | 100,0% | 34.161,6 |
| torch.compile | 256 / 64 | 29,67 | 1.078,7 | 99,6% | 23.638,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma desagregada; el pico de VRAM durante entrenamiento con batch 256/64 fue de 23.635,4 MB en L40S.
- GPU recomendadas: NVIDIA L40S (perfilado y entrenamiento), NVIDIA L4 (evaluación de v1). Para inferencia ONNX con un backbone de ~103 M de parámetros, cabe en GPUs consumer de gama media-alta y en CPU.
- Cabe en GPU consumer: sí, por el tamaño del backbone (~103 M de parámetros); no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: ONNX Runtime (FP32 e INT8), PyTorch FP32; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se reportan cifras de inferencia; sí se reporta throughput de entrenamiento de hasta 1.090,8 muestras/s y un coste de entrenamiento completo de 1,48 USD en L40S.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas con otros modelos ITN o NER vietnamitas. La única comparación interna es v1 frente a v2 del propio modelo, resumida en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| bamibert-itn-diffusion-v2 | 102.977.030 | no disponible | no disponible | ONNX, PyTorch | ITN vietnamita, NER + difusión discreta |
| BamiBERT (backbone) | 102.977.030 | no disponible | no disponible | no disponible | Encoder base sin cabezas ITN |
| Alternativas ITN | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está especializado en vietnamita; no se declara soporte de otros idiomas.
- El esquema canónico impone una única forma escrita por categoría; variantes regionales o estilos alternativos no se generan.
- La salida del lienzo está limitada a `max_canvas = 12` tokens, lo que acota la longitud de la forma escrita generada por span.
- La lista corta de vocabulario (4.625 tokens) restringe las salidas a las unidades y tokens contemplados; aunque la tasa fuera-de-lista reportada es del 0,0% en los conjuntos evaluados, no se garantiza para dominios no vistos.
- El rendimiento E2E sobre utterances completas es moderado (EM de 0,4450 en validación con K=8), por lo que errores en la detección de spans o en utterances con múltiples spans pueden propagarse.
- La licencia no está declarada en la información disponible; debe verificarse antes de uso comercial.
- No se han publicado datos sobre sesgos, riesgo de alucinación en dominios fuera de distribución ni evaluaciones con modelos comparables.
- El repositorio tiene 32 descargas y 0 likes, lo que indica una validación externa limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aiai-laboratory/bamibert-itn-diffusion-v2
- Backbone BamiBERT: https://huggingface.co/Qualcomm-AI-Research/BamiBERT
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/nguyenvulebinh/spoken_norm_pattern
- Resultados y artefactos citados en la model card: `results/shortlist_vocab.json`, `results/v2_warmup_profile.json`, `results/v2_train_history.json`, `results/v2_eval_report.json`, `src/itn_diffusion/canonicalize.py`, `edge_cases.json` (rutas internas del repositorio, sin URL pública en la información disponible)
