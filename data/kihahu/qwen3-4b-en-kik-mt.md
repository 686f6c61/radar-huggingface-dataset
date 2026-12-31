# kihahu/qwen3-4b-en-kik-mt

## Resumen

`kihahu/qwen3-4b-en-kik-mt` es un adaptador LoRA de rango alto (`r=64`, `alpha=128`, entrenado en BF16) sobre el modelo base `Qwen/Qwen3-4B`, desarrollado por Samuel Kihahu (@kihahu) para traducción automática hacia kikuyu (gĩkũyũ) desde inglés y suajili, preservando diacríticos (`ĩ`, `ũ`). Cubre texto conversacional y periodístico de Kenia, además de prosa literaria.

El problema que resuelve es la escasez de sistemas de traducción de calidad para kikuyu, una lengua bantú de Kenia con recursos limitados: el propio Qwen3-4B en modo zero-shot obtiene un BLEU de 0,52 sobre el conjunto interno ANV-KE y un 0,0 % de presencia de diacríticos, mientras que el adaptador alcanza 20,22 de BLEU y 47,30 de chrF++ en ese mismo conjunto. Frente a `facebook/nllb-200-distilled-600M` con etiquetas emparejadas por idioma (11,56 BLEU), el adaptador mejora en +8,66 puntos de BLEU global.

Es relevante porque demuestra que un ajuste fino con LoRA sobre un modelo de 4 B parámetros puede superar a sistemas dedicados de traducción de 600 M en un par de lenguas africanas de bajos recursos, con un repositorio de solo 0,5 GB y licencia CC-BY-NC-4.0. La model card también documenta una auditoría de decontaminación (0 coincidencias exactas, 0 normalizadas NFC y 0 con Jaccard de 5-gramas ≥ 0,7 respecto al corpus de ajuste).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer decoder-only Qwen3 de 4 B |
| Parametros totales | 4 B (modelo base Qwen/Qwen3-4B); rango LoRA r=64, alpha=128 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptador entrenado en BF16, safetensors) |
| Idiomas soportados | Inglés (en), suajili (sw, en model card) y kikuyu (ki) |
| Licencia | CC-BY-NC-4.0 (el código del proyecto es Apache-2.0) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 64 y alpha 128 entrenado en BF16 sobre `Qwen/Qwen3-4B`, un transformer decoder-only con modo de razonamiento y soporte multilingüe. El adaptador se publica en formato PEFT, por lo que la inferencia requiere cargar el modelo base y aplicar el adaptador.

Los datos de entrenamiento provienen de `MCAA1-MSU/anv_data_ke` y `KnoxDevelopers/english_kikuyu_sentence_pair_dataset` (aproximadamente 29,7 k pares de este último, según la model card). El autor no detalla el número total de tokens de entrenamiento, la composición exacta ni si se emplearon técnicas de RLHF o DPO. La model card indica una preservación explícita de diacríticos (`ĩ`, `ũ`) y una estratificación determinista del conjunto de test mediante un detector de idioma basado en n-gramas de caracteres de FLORES-200 (100,0 % de validación cruzada en 5 pliegues), que clasifica 1.038 pares como inglés (24,15 %) y 3.261 como suajili (75,85 %).

## Capacidades

- Traducción automática de inglés a kikuyu y de suajili a kikuyu, con preservación de diacríticos.
- Generación de texto multilingüe heredada del modelo base Qwen3-4B.
- Razonamiento y código heredados del modelo base Qwen3-4B (no evaluados en la model card para esta tarea).
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la model card).
- Soporte de agentes y razonamiento multi-paso heredado del modelo base (no verificado en la model card).
- Capacidad especial: preservación de diacríticos a nivel de palabra (F1 de 39,34 % en el conjunto interno ANV-KE, frente al 27,82 % de NLLB con etiquetas emparejadas).
- Capacidad especial: evaluación externa en FLORES-200 y SIB-200 con métricas de chrF, BLEU y precisión.

## Casos de uso

- Traducción de noticias y contenido periodístico keniano: el adaptador está entrenado con texto conversacional y periodístico de Kenia, y obtiene 21,22 de BLEU en el subconjunto clasificado como suajili (3.261 pares), lo que lo hace adecuado para localización de medios.
- Atención al ciudadano en servicios públicos: permite traducir avisos y formularios del inglés o suajili a kikuyu preservando diacríticos, requisito indispensable para la legibilidad en gĩkũyũ.
- Prosa literaria y edición editorial: la model card indica cobertura de prosa literaria; el adaptador puede asistir a traductores humanos como primera pasada, con revisión posterior.
- Digitalización de contenidos educativos: traducción de materiales escolares del inglés al kikuyu con un modelo de 4 B parámetros desplegable en una única GPU consumer (pendiente de cuantización, no documentada en la model card).
- Sistemas de traducción asistida por ordenador (CAT): integración del adaptador en pipelines de edición que segmenten texto por frases y consulten al modelo mediante la librería PEFT.
- Investigación en lenguas africanas de bajos recursos: el repositorio publica predicciones por fila (4.299 pares) y scripts de auditoría de decontaminación, lo que facilita reproducir y comparar resultados con NLLB y modelos frontera.
- Generación de subtítulos o diálogos para medios audiovisuales en kikuyu: dado que el proyecto incluye un modelo TTS complementario (`kihahu/qwen3-tts-1.7b-kikuyu`, Apache-2.0), el flujo texto→texto→voz es viable para doblaje o accesibilidad.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados por Hugging Face; campo `verified: false` en el model-index).

### Conjunto interno estratificado ANV-KE (N = 4.299 pares)

| Modelo | Global BLEU / chrF++ | Clasificado EN BLEU / chrF++ | Clasificado SW BLEU / chrF++ | Presencia diacríticos / F1 palabra diac. exacta | Dahl's Clean |
|---|---|---|---|---|---|
| Qwen/Qwen3-4B (zero-shot) | 0,52 / 11,32 | 0,27 / 7,95 | 0,88 / 13,40 | 3,37 % / 0,14 % | 99,93 % |
| nllb-200-distilled-600M (eng_Latn fijo) | 7,07 / 25,46 | 13,77 / 39,27 | 3,42 / 19,13 | 52,73 % / 18,72 % | 99,84 % |
| nllb-200-distilled-600M (etiquetas emparejadas EN/SW) | 11,56 / 36,52 | 13,77 / 39,27 | 10,47 / 35,27 | 99,56 % / 27,82 % | 99,86 % |
| **kihahu/qwen3-4b-en-kik-mt (v1, ep2)** | **20,22 / 47,30** | **18,21 / 44,25** | **21,22 / 48,69** | **99,98 % / 39,34 %** | **99,88 %** |

Intervalos de confianza pareados (1.000 remuestreos) de `v1` menos NLLB con etiquetas emparejadas: +4,44 [3,06, 5,73] BLEU en clasificados EN y +10,75 [9,87, 11,61] BLEU en clasificados SW.

### Evaluación externa AfroBench (FLORES-200 eng_Latn→kik_Latn, devtest, N = 1.012)

| Modelo | Parámetros | FLORES chrF | FLORES BLEU | Presencia diacríticos | SIB-200 Acc (mejor / media) |
|---|---|---|---|---|---|
| Gemini-1.5-Pro-002 (histórico 2024–25) | Frontera | 29,78 | — | — | 74,51 % / — |
| Gemma-2-27B-IT (histórico 2024–25) | 27 B | 27,59 | — | — | 56,25 % / — |
| GPT-4o (2024-08-06) (histórico 2024–25) | Frontera | 23,01 | — | — | 75,49 % / — |
| Llama-3.1-70B-Instruct (histórico 2024–25) | 70 B | 20,48 | — | — | 50,24 % / — |
| nllb-200-distilled-600M (eval local) | 0,6 B | 37,39 [36,54, 38,17] | 10,15 | 99,6 % | — |
| Qwen/Qwen3-4B (zero-shot) | 4 B | 12,17 [11,68, 12,56] | 0,79 | 0,0 % | 37,25 % / 26,76 % (byte-norm: 37,25 % / 28,92 %) |
| **kihahu/qwen3-4b-en-kik-mt (v1, p3)** | **4 B** | **38,67 [37,95, 39,45]** | **10,70** | No disponible | No disponible |

Nota: la tabla de FLORES-200 de la model card aparece truncada en el fragmento proporcionado; los valores de SIB-200 y presencia de diacríticos de `v1` no están disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card. Como referencia, el modelo base Qwen3-4B en BF16 requiere aproximadamente 8 GB de VRAM; el adaptador añade un tamaño despreciable (repo de 0,5 GB) pero requiere cargar el base completo.
- GPU recomendadas: no especificadas por el autor. El modelo base de 4 B es desplegable en una RTX 4090 (24 GB) sin problemas en BF16, y en GPUs de 8–16 GB mediante cuantización (no documentada).
- Cabe en GPU consumer: previsiblemente sí en RTX 4090, RTX 3090 y GPUs de 12–16 GB con cuantización; no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la librería declarada es `peft`; cualquier stack compatible con Qwen3-4B y PEFT (transformers, vLLM con soporte LoRA, TGI) debería poder usarlo, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | FLORES en→kik chrF | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kihahu/qwen3-4b-en-kik-mt | 4 B (+ LoRA r=64) | No disponible | 38,67 | CC-BY-NC-4.0 | Hugging Face (82 descargas) |
| facebook/nllb-200-distilled-600M | 0,6 B | No disponible | 37,39 | CC-BY-NC-4.0 (NLLB) | Hugging Face |
| Qwen/Qwen3-4B zero-shot | 4 B | No disponible | 12,17 | Apache-2.0 | Hugging Face |
| Llama-3.1-70B-Instruct (zero-shot) | 70 B | No disponible | 20,48 | Llama 3.1 Community | Hugging Face |

El adaptador supera en chrF a NLLB-200-distilled-600M con etiquetas emparejadas (38,67 frente a 37,39 en FLORES, y 47,30 frente a 36,52 en ANV-KE) usando 4 B parámetros frente a 0,6 B, y casi duplica el chrF de Llama-3.1-70B-Instruct en FLORES (38,67 frente a 20,48) con 17 veces menos parámetros.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; cabe esperar sesgos heredados del modelo base Qwen3-4B y del corpus de entrenamiento, de composición no detallada.
- Riesgo de alucinación: no evaluado específicamente para esta tarea de traducción; el modelo base es generativo y puede producir contenido no fiel al original.
- Limitaciones de contexto: la longitud de contexto del adaptador no está documentada; el modelo base Qwen3 tiene ventana amplia, pero no se ha validado en traducción de documentos largos.
- Limitaciones de idioma: soporta inglés y suajili como origen y kikuyu como destino; la model card indica 3.261 de 4.299 pares de test clasificados como suajili, por lo que el rendimiento en inglés está menos representado (1.038 pares).
- Restricción de licencia: CC-BY-NC-4.0 prohíbe uso comercial. El autor indica que el código del proyecto es Apache-2.0, pero el adaptador v1 incluye ~29,7 k pares de `KnoxDevelopers/english_kikuyu_sentence_pair_dataset` (CC-BY-NC-4.0); la model card remite a un archivo `NOTICE` con indicaciones para reentrenamiento comercial.
- Datos no verificados: los resultados de benchmarks tienen `verified: false` y el modelo registra 0 «likes» y 82 descargas, lo que limita la validación independiente.
- Decontaminación: la auditoría respecto a FLORES-200 no detecta solapamientos, pero los datos de preentrenamiento de Qwen3-4B no son públicos, por lo que la contaminación del base no puede descartarse.

## Enlaces

- Hugging Face: https://huggingface.co/kihahu/qwen3-4b-en-kik-mt
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Preprint (Zenodo): https://zenodo.org/records/25572146
- Código, auditorías y predicciones: https://github.com/kihahu/kikuyu-tts
- Predicciones por fila (ANV-KE): https://github.com/kihahu/kikuyu-tts/blob/main/results/paper1_mt_4299_predictions.jsonl.gz
- Script de auditoría de decontaminación: https://github.com/kihahu/kikuyu-tts/blob/main/scripts/audit_paper1_decontamination.py
- NOTICE (guía de uso comercial): https://github.com/kihahu/kikuyu-tts/blob/main/NOTICE
- Modelo TTS complementario: https://huggingface.co/kihahu/qwen3-tts-1.7b-kikuyu
- Dataset ANV-KE: https://huggingface.co/datasets/MCAA1-MSU/anv_data_ke
- Dataset de pares EN-Kikuyu: https://huggingface.co/datasets/KnoxDevelopers/english_kikuyu_sentence_pair_dataset
- FLORES-200: https://huggingface.co/datasets/Muennighoff/flores200
