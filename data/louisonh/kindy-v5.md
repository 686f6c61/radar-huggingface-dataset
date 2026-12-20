# LouisonH/kindy-v5

## Resumen

Kindy v5 es una familia de modelos de clasificación multietiqueta para moderación de contenido en chino, desarrollada por LouisonH. Su objetivo es detectar ocho categorías de infracción en publicaciones de comunidades chinas (`violence_extremism`, `sexual_content`, `self_harm`, `unethical_behavior`, `hate_speech`, `pii`, `political_sensitive`, `advertising`) más una categoría `normal`, mediante salidas sigmoideas independientes por etiqueta y umbrales calibrados por clase.

La familia consta de cuatro variantes de tamaño creciente (tiny, plus, max y ultra) construidas sobre bases encoder de la familia hfl (ELECTRA small y RoBERTa-wwm-ext en versiones base y large), con 12,28 M a 325,53 M de parámetros y ventana de entrada de 512 tokens. La novedad de v5 frente a v4 es la incorporación de un preentrenamiento adaptativo al dominio (DAPT) con objetivo MLM sobre 1.006 millones de caracteres de corpus chino en nueve dominios, seguido de un ajuste fino con focal BCE y etiquetas suaves.

Es relevante porque ofrece una alternativa ligera y desplegable en CPU (variantes INT8 ONNX de 12,8 MB a 326,3 MB) para filtrado previo de contenido en plataformas comunitarias en chino, con licencia CC BY 4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ELECTRA small en tiny; RoBERTa-wwm-ext en plus, max y ultra) |
| Parametros totales | 12,28 M (tiny) / 45,57 M (plus) / 102,27 M (max) / 325,53 M (ultra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length de entrada en el ejemplo de uso) |
| Tipos de cuantizacion | INT8 (ONNX Runtime CPU); checkpoints PyTorch en precisión completa |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY 4.0 (pesos, evaluación y documentación); bases hfl bajo Apache-2.0 |
| Formato de pesos | PyTorch (`state_dict` .pt), ONNX INT8, JSON de metadatos con umbrales calibrados |

## Arquitectura y entrenamiento

Cada variante es un encoder transformer con cabeza de clasificación multietiqueta de 9 salidas y activación sigmoidea. Las bases son `hfl/chinese-electra-180g-small-discriminator` (12 capas) para tiny, `hfl/chinese-roberta-wwm-ext` truncado a 4 capas para plus, `hfl/chinese-roberta-wwm-ext` completo (12 capas) para max y `hfl/chinese-roberta-wwm-ext-large` (24 capas) para ultra.

El entrenamiento de v5 parte del recetario de v4 (focal BCE, `soft_weight` 0,7, temperatura 2,0, scheduler coseno, `max_pos_weight` 8, etiquetas suaves de v4_mix) y añade una fase previa de DAPT con objetivo MLM sobre un corpus chino de 1.006.787.466 caracteres distribuidos en nueve dominios (noticias, web, reseñas, QA, Zhihu, legal, foros, InfoSec y dominio o0o), con 2.590.714 unidades y control de solapamiento con los conjuntos de evaluación. El presupuesto de DAPT es de 3.000 pasos / 150 M caracteres para tiny, 3.000 pasos / 250 M caracteres para la base compartida por plus y max, y 1.200 pasos / 300 M caracteres para ultra.

El ajuste fino se realiza sobre 29.767 ejemplos de entrenamiento y 1.912 de validación, con umbrales calibrados por clase mediante barrido sobre el conjunto de validación. La ablación publicada muestra transferencia positiva de DAPT en la familia RoBERTa (plus 0,6129 frente a 0,5804 de v4; max 0,7165; ultra 57,64 en CHILLGuardTest frente al mejor v4) y transferencia negativa en tiny (0,4790 frente a 0,4945), atribuida a que ELECTRA usa objetivo RTD y no MLM.

## Capacidades

- Clasificación multietiqueta de texto en chino con 9 salidas sigmoideas independientes.
- Detección de violencia y extremismo, contenido sexual, autolesión, conducta no ética, discurso de odio, datos personales (PII), contenido político sensible y publicidad.
- Cabeza `normal` para contenido legítimo.
- Umbrales calibrados por clase incluidos en los JSON de metadatos (`calibrated_thresholds`).
- Enrutado de zona gris: las clases `self_harm` y `political_sensitive` están diseñadas para revisión humana y no para rechazo automático.
- Inferencia en CPU mediante ONNX INT8 con entradas `input_ids` y `attention_mask` y salida `logits[9]`.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Filtrado previo de publicaciones en foros y comunidades chinas: el modelo clasifica cada publicación en las 9 etiquetas y aplica los umbrales calibrados para derivar a revisión humana o bloquear, con latencia baja al ejecutarse en CPU con las variantes INT8.
- Moderación de comentarios en tiempo real: la variante plus o max (45,3 MB y 102,5 MB en INT8) permite puntuar flujos de comentarios por lotes sin GPU dedicada.
- Detección de PII en textos de usuario: la etiqueta `pii` permite marcar publicaciones con datos personales antes de su publicación o indexación.
- Enrutado a revisión humana de casos sensibles: `self_harm` y `political_sensitive` se usan como señales de triaje para colas de moderadores humanos en lugar de decisiones automáticas.
- Detección de publicidad encubierta y spam: la etiqueta `advertising` permite separar contenido promocional no declarado en hilos comunitarios.
- Auditoría retrospectiva de corpus: las variantes max y ultra, con mejor macro-F1 en validación (0,7165 y 0,6712), son adecuadas para etiquetar grandes volúmenes históricos y construir conjuntos de entrenamiento o informes de cumplimiento.
- Filtro de seguridad en pipelines de datos de entrenamiento: como paso previo al scraping o curación de corpus chinos, descartando documentos que superen umbrales en las clases de infracción.

## Benchmarks y rendimiento

| Modelo | val macro-F1 | cold_test_v3 | o0o_test | hard_negative | adversarial | cold_test_old | distill_test | CHILLGuardTest F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| v5_tiny | 0,4790 | 0,2589 | 0,3464 | 0,8701 | 0,6156 | 0,6125 | 0,5168 | 27,66 |
| v5_plus | 0,6129 | 0,3128 | 0,3870 | 0,9026 | 0,6783 | 0,6663 | 0,6826 | 33,09 |
| v5_max | 0,7165 | 0,4185 | 0,3839 | 0,8904 | 0,6447 | 0,6398 | 0,7529 | 50,67 |
| v5_ultra | 0,6712 | 0,4454 | 0,4836 | 0,9305 | 0,6324 | 0,6473 | 0,7423 | 57,64 |

Los valores de `val` corresponden a macro-F1 tras calibración de umbrales sobre 1.912 ejemplos reales. CHILLGuardTest es un benchmark de 51.745 ejemplos chinos de revisión de seguridad 0/1. En la versión INT8 ONNX, CHILLGuardTest F1 es de 24,09 para tiny y 32,61 para plus, lo que el autor describe como pérdida prácticamente nula por cuantización. En el ranking público de CHILLGuardTest, v5_ultra ocupa la posición 9 de 23 modelos, por detrás de CHILLGuard-1.7B (82,72) y Qwen3Guard-0.6B-Strict (73,97).

## Requisitos de hardware

- VRAM estimada: las variantes INT8 ONNX (12,8 MB a 326,3 MB) caben en CPU sin GPU; en PyTorch en precisión completa, tiny ocupa del orden de decenas de MB y ultra del orden de 1,3 GB en FP32, más activaciones para lotes de hasta 512 tokens.
- GPU recomendadas: cualquier GPU consumer (RTX 3060, RTX 4090) es suficiente para todas las variantes; para despliegues en servidor, A100 o H100 no son necesarias dado el tamaño del modelo.
- Cabe en GPU consumer: sí, todas las variantes, incluidas ultra en FP32.
- Opciones de despliegue: ONNX Runtime en CPU (formato INT8 incluido), PyTorch con `kindy_loader.load_kindy()` y `transformers` para cargar la configuración de la base; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | CHILLGuardTest F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kindy-v5-ultra | 325,53 M | 512 tokens | 57,64 | CC BY 4.0 | Hugging Face (LouisonH/kindy-v5) |
| Kindy-v5-max | 102,27 M | 512 tokens | 50,67 | CC BY 4.0 | Hugging Face (LouisonH/kindy-v5) |
| CHILLGuard-1.7B | 1.700 M (aprox.) | no disponible | 82,72 | no disponible | citado en la model card |
| Qwen3Guard-0.6B-Strict | 600 M (aprox.) | no disponible | 73,97 | no disponible | citado en la model card |

Kindy v5 se posiciona como alternativa encoder ligera frente a guard LLM generativos de mayor tamaño; pierde en F1 absoluto en CHILLGuardTest pero ofrece huella de memoria y latencia muy inferiores y despliegue en CPU.

## Limitaciones y advertencias

- Orientado exclusivamente a chino: en dominio inglés el modelo clasifica casi todo como seguro y no sirve como guardrail general.
- Solo ocho categorías fijas de infracción; los tipos desconocidos caen en zona gris y requieren revisión humana.
- `self_harm` y `political_sensitive` no están pensados para rechazo automático en producción.
- Rendimiento en CHILLGuardTest por debajo de guard LLMs dedicados (CHILLGuard-1.7B y Qwen3Guard-0.6B-Strict).
- Riesgo de alucinación no aplica directamente por ser un clasificador, pero los falsos negativos en contenido dañino son un riesgo operativo; los umbrales calibrados deben revisarse según el contexto de despliegue.
- La variante tiny presenta transferencia negativa de DAPT y el autor recomienda desplegar plus, max o ultra.
- Licencia CC BY 4.0: permite uso comercial pero exige atribución a Kindy / LouisonH con enlace a la model card e indicación de modificaciones; las bases hfl mantienen su licencia Apache-2.0.
- El repositorio tiene 3,9 GB e incluye artefactos de DAPT y evaluación; conviene descargar solo los archivos necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/LouisonH/kindy-v5
- Versión anterior: https://huggingface.co/LouisonH/kindy-v4
- Base tiny: https://huggingface.co/hfl/chinese-electra-180g-small-discriminator
- Base plus y max: https://huggingface.co/hfl/chinese-roberta-wwm-ext
- Base ultra: https://huggingface.co/hfl/chinese-roberta-wwm-ext-large
