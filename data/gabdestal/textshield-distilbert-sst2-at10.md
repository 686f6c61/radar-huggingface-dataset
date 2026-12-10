# GabDestal/textshield-distilbert-sst2-at10

## Resumen

TextShield es un checkpoint de clasificación de sentimiento en inglés construido sobre DistilBERT y publicado por GabDestal como parte de un proyecto de estudio sobre robustez adversarial en clasificación de texto. El modelo parte de `distilbert-base-uncased` (66.955.010 parámetros) y se afina sobre la partición de entrenamiento de SST-2 (GLUE), con 66.977 ejemplos a nivel de frase tras deduplicación y eliminación de fugas entre particiones.

La particularidad del checkpoint es su receta de entrenamiento adversarial: se añadieron 6.698 ejemplos adversariales (3.349 generados con DeepWordBug y 3.349 con TextFooler) sobre el conjunto limpio, lo que supone un 10% del total. El objetivo es medir si el entrenamiento adversarial mejora la resistencia a ataques de sustitución de palabras sin degradar en exceso la precisión en datos limpios.

Es relevante ahora como artefacto de investigación reproducible: incluye evaluación de robustez con TextAttack 0.3.11, intervalos de confianza por bootstrap y verificación de integridad mediante SHA-256. No es un modelo pensado para producción, sino una pieza de un estudio comparativo sobre defensas adversariales en clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, 6 capas, 12 cabezas de atención, dimensión oculta 768) |
| Parametros totales | 66.955.010 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de entrada del tokenizador) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantización dinámica estándar de PyTorch/ONNX, no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB, librería transformers) |

## Arquitectura y entrenamiento

DistilBERT es un transformer encoder destilado de BERT-base: 6 capas, 12 cabezas de atención y 768 dimensiones ocultas, con tokenizador WordPiece en minúsculas y vocabulario de 30.522 tokens. El checkpoint se afina con una cabeza de clasificación binaria (negativo = 0, positivo = 1) sobre SST-2. La receta emplea 3 épocas, batch de 32, learning rate 2e-05, weight decay 0,01, warm-up del 10%, longitud máxima de 128, precisión fp16 y early stopping con paciencia de 6 evaluaciones, seleccionando por accuracy en la validación GLUE (872 frases). Semilla 42.

El componente diferencial es el entrenamiento adversarial al 10%: se generaron 6.698 ejemplos adversarios una sola vez contra el modelo limpio `distilbert_sst2` (semilla 42) a partir de frases de entrenamiento de al menos 8 palabras, etiquetados con la etiqueta gold de la frase origen. Según el etiquetado manual del autor, aproximadamente el 20,6% de esos ejemplos cambian la etiqueta verdadera (especialmente con TextFooler), lo que introduce cierto ruido de etiqueta en el conjunto aumentado. No se documenta RLHF ni DPO; es un ajuste supervisado con data augmentation adversarial.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés.
- Análisis de sentimiento a nivel de frase y de fragmento corto (hasta 128 tokens).
- Inferencia con `pipeline("text-classification")` de transformers, sin dependencias adicionales.
- Compatible con Text Embeddings Inference y endpoints compatibles según los tags del repo.
- Robustez parcial frente a ataques de sustitución de palabras (TextFooler, PWWS) gracias al entrenamiento adversarial.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- No es un modelo generativo: no produce texto, solo etiquetas y puntuaciones.

## Casos de uso

- Investigación en robustez adversarial: sirve como checkpoint de referencia para comparar defensas (entrenamiento adversarial, destilación, filtrado) sobre una misma base DistilBERT y un mismo protocolo de ataque con TextAttack.
- Reproducción de experimentos: el repo incluye configuración (`configs/distilbert_sst2_at10.yaml`), semilla y hash SHA-256 de los pesos, lo que permite replicar exactamente los resultados del estudio.
- Clasificación de reseñas de películas en inglés: uso directo sobre fragmentos de crítica con etiqueta binaria, adecuado para demos y prototipos de análisis de opinión en ese dominio concreto.
- Filtrado de reseñas en pipelines de moderación ligera: al ser un modelo de 67M de parámetros, se puede desplegar en CPU para preetiquetar grandes volúmenes de texto antes de una revisión humana.
- Docencia y formación: ejemplo compacto de fine-tuning con data augmentation adversarial, evaluación con intervalos de confianza y verificación de integridad de artefactos.
- Benchmark interno de robustez: integrar el modelo en una batería de ataques para medir la degradación de un clasificador base antes de invertir en defensas más costosas.
- Evaluación de técnicas de ataque: usar el checkpoint como objetivo para probar generadores de ejemplos adversarios (DeepWordBug, TextFooler, PWWS, back-translation) y calibrar presupuestos de consulta.

## Benchmarks y rendimiento

Evaluación sobre el test a nivel de frase de SST-2 (`SetFit/sst2`, 1.821 frases). Este checkpoint alcanza una accuracy del 91,6% y un macro-F1 del 91,6%. Promediando las semillas 42/43/44: 91,5 ± 0,2%.

Robustez sobre un subconjunto fijo de 500 frases del test, TextAttack 0.3.11, presupuesto de 2.000 consultas. ASR = ataques exitosos / casos atacados correctamente clasificados antes del ataque. El ASR válido corrige por la tasa de preservación de etiqueta estimada a partir de 100 ataques exitosos etiquetados manualmente.

| Ataque | Accuracy bajo ataque | ASR | ASR válido | Palabras perturbadas (%) | ASR, media de 3 semillas |
|---|---|---|---|---|---|
| DeepWordBug (carácter) | 23,0 | 74,8 | 74,8 | 19,7 | 78,6 |
| TextFooler (palabra) | 9,6 | 89,5 | 52,6 | 19,6 | 91,1 |
| PWWS (palabra) | 19,6 | 78,5 | 61,9 | 15,4 | 80,9 |
| Back-translation (frase) | 77,8 | 14,7 | — | 34,2 | 15,5 |

Comparación frente al modelo limpio (todas las semillas, accuracy en %, IC 95% por bootstrap emparejado sobre el resultado por ejemplo promediado por semilla, corrección Holm sobre las comparaciones de defensas del proyecto):

| Métrica | Modelo limpio | Este modelo | Diferencia (pp) [IC 95%] | Significativa (Holm) |
|---|---|---|---|---|
| Accuracy en test limpio | 91,9 | 91,5 | -0,5 [-1,2; +0,3] | no |
| DeepWordBug (carácter) | 17,0 | 19,5 | +2,5 [-0,7; +5,7] | no |
| TextFooler (palabra) | 4,7 | 8,1 | +3,4 [+2,0; +4,9] | sí |
| PWWS (palabra) | 12,4 | 17,3 | +4,9 [+2,9; +6,9] | sí |
| Back-translation (frase) | 80,0 | 76,8 | -3,2 [-5,1; -1,3] | sí |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; el modelo no es generativo y esos benchmarks no aplican.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,27 GB de pesos (67M parámetros × 4 bytes) más activaciones; en la práctica menos de 1 GB.
- En fp16: aproximadamente 0,13 GB de pesos; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, RTX 3050, RTX 4090, A100, H100). Para lotes grandes, una RTX 4090 o A100 mejora el throughput, pero no es necesario para inferencia individual.
- Cabe en CPU: sí, con latencias de decenas de milisegundos por frase en procesadores modernos; también en GPUs integradas y en dispositivos Apple Silicon vía MPS.
- Opciones de despliegue: transformers `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), ONNX Runtime, TorchScript, y exportación a GGUF mediante conversión externa (no documentada por el autor).
- Latencia y throughput estimados: no disponibles en la información proporcionada. Como referencia cualitativa, DistilBERT es aproximadamente 1,6× más rápido que BERT-base en inferencia, pero el autor no publica cifras medidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Robustez adversarial | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TextShield DistilBERT SST-2 AT10 (este) | 66,9M | 128 | 91,6% | Entrenamiento adversarial al 10%; ASR TextFooler 89,5% (válido 52,6%) | Apache 2.0 | Hugging Face, 0 descargas |
| `distilbert-base-uncased-finetuned-sst-2-english` (referencia de la comunidad) | 66,9M | 512 (entrenado a 128 en la práctica) | ~91% | Sin entrenamiento adversarial documentado | Apache 2.0 | Hugging Face, ampliamente usado |
| `textattack/bert-base-uncased-SST-2` | 110M | 512 | ~92-93% | Sin defensa documentada | Apache 2.0 | Hugging Face |
| `roberta-base` afinado en SST-2 | 125M | 512 | ~94-95% | Sin defensa documentada | MIT | Hugging Face |

La comparación con los modelos de referencia es orientativa: el autor no publica una comparación directa contra estos checkpoints en la información disponible, y las cifras de accuracy de los alternativos son valores típicos de la literatura, no medidas en el mismo protocolo. La ventaja diferencial de este checkpoint es la evaluación de robustez reproducible con intervalos de confianza y verificación de integridad, no la precisión bruta.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en SST-2 (fragmentos de críticas de cine en inglés); el rendimiento en otros dominios es desconocido.
- No es robusto en términos absolutos: los ataques a nivel de palabra siguen volteando la mayoría de predicciones correctas (ASR válido de 52,6% en TextFooler y 61,9% en PWWS).
- El entrenamiento adversarial solo mejora frente a ataques de palabra y empeora de forma significativa frente a paráfrasis por back-translation (-3,2 pp, IC 95% [-5,1; -1,3]).
- El ASR válido se estima con una única tasa de preservación de etiqueta por ataque, agrupada sobre todos los modelos (100 etiquetas en total), por lo que es una aproximación con incertidumbre no cuantificada.
- El conjunto adversarial contiene ruido de etiqueta: aproximadamente el 20,6% de los ejemplos generados cambian la etiqueta verdadera según el etiquetado manual del autor.
- Es un artefacto de investigación para un proyecto de curso, no un modelo de sentimiento para producción; el autor lo declara explícitamente.
- Riesgo de alucinación no aplica (modelo discriminativo), pero sí de calibración deficiente fuera de dominio y de sesgos heredados de SST-2 (críticas de cine, registro periodístico, posibles sesgos de género y culturales del corpus).
- Licencia Apache 2.0 permite uso comercial, pero la falta de validación fuera de dominio desaconseja su uso en producción sin una evaluación propia.
- Solo admite inglés y entradas de hasta 128 tokens; textos más largos se truncan.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GabDestal/textshield-distilbert-sst2-at10
- Repositorio del proyecto (código, resultados e informe): https://github.com/GabDestal/textshield
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset SST-2 (GLUE): https://huggingface.co/datasets/stanfordnlp/sst2
- Dataset SST-2 a nivel de frase (SetFit): https://huggingface.co/datasets/SetFit/sst2
- TextAttack (framework de ataques): https://github.com/QData/TextAttack
- Paper de DistilBERT: https://arxiv.org/abs/1910.01108
- Paper de SST-2 / GLUE: https://arxiv.org/abs/1804.07461
