# LouisonH/kindy-v4

## Resumen

Kindy v4 es una familia de modelos de clasificación multi-etiqueta en chino para moderación de contenido en foros y comunidades. Lo desarrolla LouisonH y se publica bajo licencia CC BY 4.0. El modelo resuelve la detección simultánea de ocho categorías de infracción (`violence_extremism`, `sexual_content`, `self_harm`, `unethical_behavior`, `hate_speech`, `pii`, `political_sensitive`, `advertising`) más una etiqueta `normal`, mediante cabezas con activación sigmoide y umbrales calibrados por clase.

La familia incluye un modelo profesor de 102,27 M de parámetros (roberta-base de 12 capas) y cuatro estudiantes destilados de dos tamaños: 45,57 M (roberta-base truncado a 4 capas) y 12,28 M (electra-small de 12 capas), cada uno entrenado con datos reales o con una mezcla de reales y destilados. La versión recomendada para despliegue es `v4_roberta_L4_mix`, con un ONNX INT8 de 45,3 MB; la variante ligera `v4_electra_mix` ocupa 12,8 MB en INT8.

El interés actual del modelo radica en su enfoque operativo: separa los casos sensibles (`self_harm` y `political_sensitive`) hacia revisión humana en lugar de rechazo automático, y publica umbrales calibrados sobre 1.912 muestras reales de validación, lo que facilita integrarlo en pipelines de moderación con tasas de falsos positivos controladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (roberta-base 12L para el profesor; roberta-base truncado a 4L y electra-small 12L para los estudiantes) |
| Parametros totales | 102,27 M (teacher); 45,57 M (roberta_L4); 12,28 M (electra) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | INT8 ONNX (disponible para `v4_electra_mix` y `v4_roberta_L4_mix`); checkpoints PyTorch en precisión original |
| Idiomas soportados | Chino (zh) |
| Licencia | CC BY 4.0 (permite uso comercial con atribución) |
| Formato de pesos | PyTorch `.pt` (state_dict + metadatos), ONNX INT8, JSON de metadatos con `calibrated_thresholds` |

## Arquitectura y entrenamiento

La familia se basa en encoders tipo BERT/RoBERTa con una cabeza de clasificación multi-etiqueta de 9 salidas y activación sigmoide independiente por etiqueta. El profesor emplea `hfl/chinese-roberta-wwm-ext` completo (12 capas, 102,27 M de parámetros). Los estudiantes usan dos bases: `hfl/chinese-roberta-wwm-ext` truncado a 4 capas (45,57 M) y `hfl/chinese-electra-180g-small-discriminator` (12,28 M), ambas con licencia Apache-2.0.

El entrenamiento parte de dos conjuntos: `v4_real` con 17.201 ejemplos de entrenamiento (12.303 de COLD, 4.523 de 0o0 y 375 de o0o_review) y 1.912 ejemplos reales de validación; y `v4_mix` con 29.767 ejemplos (los 17.201 reales más 12.702 destilados), sin solapamiento con los benchmarks. El pipeline de anotación combina dos profesores, un proceso de destilación en cuatro niveles con control de calidad y filtrado de confianza OOF a 5 folds que eliminó 136 muestras sintéticas. Los umbrales por clase se calibraron individualmente sobre las 1.912 muestras de validación real.

## Capacidades

- Clasificación multi-etiqueta de texto en chino con 9 salidas simultáneas (8 categorías de infracción más `normal`).
- Detección de violencia y extremismo, contenido sexual, autolesión, conductas no éticas, discurso de odio, información personal identificable (PII), contenido político sensible y publicidad no deseada.
- Umbrales calibrados por categoría incluidos en los JSON de metadatos, lo que permite ajustar sensibilidad por clase sin reentrenar.
- Enrutamiento de zona gris: las categorías `self_harm` y `political_sensitive` están diseñadas para revisión humana y no para rechazo automático.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un clasificador puro.
- Soporte multilingüe limitado al chino; el propio autor advierte que en inglés el modelo tiende a predecir `safe`.

## Casos de uso

- Moderación de foros y comunidades en chino: el modelo evalúa cada publicación con una pasada de encoder (hasta 512 tokens) y devuelve probabilidades por categoría; aplicando los umbrales calibrados se obtiene una decisión por etiqueta en una sola inferencia.
- Filtrado previo de PII en pipelines de ingesta: la etiqueta `pii` permite marcar publicaciones con datos personales antes de almacenarlas o indexarlas, evitando exponer información sensible en bases de datos de entrenamiento o búsqueda.
- Revisión asistida de contenido político sensible: al no rechazar automáticamente `political_sensitive`, el modelo puede usarse para priorizar la cola de revisión humana en lugar de bloquear, reduciendo falsos positivos en discusión legítima.
- Detección de autolesión con derivación a moderadores: la categoría `self_harm` se enruta a revisión humana, lo que encaja en protocolos de seguridad que requieren intervención manual antes de cualquier acción.
- Clasificación de publicidad y spam en comunidades: la etiqueta `advertising` permite filtrar promociones no autorizadas en foros de discusión sin bloquear contenido legítimo de usuarios.
- Despliegue en CPU con ONNX INT8: la variante `v4_electra_mix_int8.onnx` (12,8 MB) o `v4_roberta_L4_mix_int8.onnx` (45,3 MB) puede ejecutarse con ONNX Runtime en CPU para moderación de alto volumen donde no hay GPU disponible.
- Evaluación comparativa de sistemas de moderación: los artefactos de `eval/` y `bench/` permiten reproducir las métricas por suite y comparar contra otros guardrails en el benchmark CHILLGuardTest.

## Benchmarks y rendimiento

Macro-F1 por suite (calibrado):

| Modelo | Parametros | val | cold_test_v3 | o0o_test | hard_negative | adversarial | cold_test_old | distill_test | CHILLGuardTest F1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| v4_teacher | 102,27 M | 0,7113 | 0,438 | 0,4707 | 0,9262 | 0,6441 | 0,6518 | 0,7556 | 50,30 |
| v4_roberta_L4_mix | 45,57 M | 0,5804 | 0,3272 | 0,3452 | 0,9086 | 0,6593 | 0,6668 | 0,724 | 33,04 |
| v4_roberta_L4_real | 45,57 M | 0,5217 | 0,3344 | 0,3982 | 0,8842 | 0,6538 | 0,6442 | 0,3053 | 32,21 |
| v4_electra_mix | 12,28 M | 0,4945 | 0,2698 | 0,3615 | 0,8981 | 0,6373 | 0,6306 | 0,6169 | 38,97 |
| v4_electra_real | 12,28 M | 0,428 | 0,2767 | 0,236 | 0,9026 | 0,6313 | 0,6112 | 0,2002 | 24,87 |

Notas del autor: CHILLGuardTest es un benchmark de 51.745 muestras chinas de revisión de seguridad 0/1; `v4_roberta_L4_mix` en INT8 obtiene 32,91. El profesor se sitúa en el puesto 12 de una tabla pública de 18 modelos.

## Requisitos de hardware

- Modelo profesor (102,27 M): inferencia en FP32 en torno a 0,4 GB de VRAM; cabe en cualquier GPU consumer (RTX 3060 o superior) y también en CPU.
- Estudiantes de 45,57 M: aproximadamente 0,2 GB en FP32 y 45,3 MB en ONNX INT8; ejecutables en CPU con ONNX Runtime y en GPU consumer de gama baja.
- Estudiantes de 12,28 M: aproximadamente 0,05 GB en FP32 y 12,8 MB en ONNX INT8; aptos para CPU y dispositivos con memoria muy limitada.
- Despliegue: los checkpoints `.pt` se cargan con `kindy_loader.load_kindy()`; las variantes INT8 se sirven con ONNX Runtime (CPU). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un clasificador y no de un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CHILLGuardTest F1 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Kindy v4 teacher | 102,27 M | 512 tokens | 50,30 | CC BY 4.0 | Hugging Face |
| Kindy v4 roberta_L4_mix | 45,57 M | 512 tokens | 33,04 | CC BY 4.0 | Hugging Face |
| CHILLGuard-1.7B | 1.700 M | no disponible | 82,72 | no disponible | no disponible |
| Qwen3Guard-0.6B-Strict | 600 M | no disponible | 73,97 | no disponible | no disponible |

El autor reconoce que la familia v4 queda por detrás de guardrails basados en LLM dedicados en el benchmark público CHILLGuardTest; su ventaja es el tamaño reducido (12,8 MB en INT8 para la variante ligera) y la ejecución en CPU.

## Limitaciones y advertencias

- Dominio restringido al chino: en textos en inglés el modelo tiende a clasificar como `safe`, por lo que no sirve como guardrail genérico multilingüe.
- Solo 8 categorías fijas: las infracciones no cubiertas se enrutan a zona gris y requieren revisión humana.
- `self_harm` y `political_sensitive` no se rechazan automáticamente por diseño; cualquier pipeline que las use debe implementar el flujo de revisión manual asociado.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí de falsos positivos y falsos negativos; las métricas en `cold_test_v3` y `o0o_test` son bajas (0,27-0,47 de macro-F1), lo que indica degradación en dominios fríos.
- La licencia CC BY 4.0 exige atribución (Kindy / LouisonH, enlace al repositorio y mención de modificaciones) para uso comercial.
- No se documentan sesgos específicos más allá de la limitación de idioma y dominio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/LouisonH/kindy-v4
- Versión v5 (DAPT): https://huggingface.co/LouisonH/kindy-v5
- Bases preentrenadas: https://huggingface.co/hfl/chinese-electra-180g-small-discriminator y https://huggingface.co/hfl/chinese-roberta-wwm-ext
