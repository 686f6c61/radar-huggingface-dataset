# neemon/anlp-a2-part1-moe_active_matched

## Resumen

El modelo `anlp-a2-part1-moe_active_matched` es un transformer decoder-only con capa de mezcla de expertos (MoE) desarrollado por el usuario `neemon` como parte de la asignación 2 de la asignatura Advanced NLP del IIIT-H (Monsoon 2026). Se trata de un modelo entrenado desde cero, no de un fine-tuning, y su propósito es servir como artefacto académico de comparación: el checkpoint permite evaluar una variante MoE con cuatro expertos y enrutamiento top-2 frente a una línea base densa, manteniendo el número de parámetros activos por token alineado con dicha línea base.

La arquitectura es compacta: 8 capas, `d_model` de 512, 8 cabezas de atención y 8 cabezas KV (es decir, sin GQA), con un vocabulario de 32.000 tokens y una ventana de contexto de solo 256 tokens. El modelo totaliza 58,4 millones de parámetros, de los cuales 41,6 millones se activan por token gracias al enrutamiento top-2 sobre cuatro expertos. La tarea declarada es la traducción automática en dos direcciones (vietnamita-inglés y japonés-inglés).

Es relevante ahora como material didáctico reproducible: publica el checkpoint junto con el tokenizador compartido por todos los modelos de la asignación, lo que permite reproducir la comparación MoE frente a denso. No obstante, sus cifras de rendimiento y su ventana de contexto lo sitúan lejos de cualquier uso en producción; su interés es exclusivamente académico y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capa MoE (4 expertos enrutados, top-2) |
| Parametros totales | 58.401.280 |
| Parametros activos | 41.599.488 por token |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en `model.pt`) |
| Idiomas soportados | en, vi, ja |
| Licencia | MIT |
| Formato de pesos | `model.pt` (PyTorch, `torch.load`); tokenizador en `tokenizer.json` |

Parámetros internos adicionales: `d_model` 512, `n_layers` 8, `n_heads` 8, `n_kv_heads` 8, `d_ff` 1024, `vocab_size` 32.000, normalización RMSNorm, 0 expertos compartidos. Los parámetros de feed-forward suman 33.603.584 en total y 16.801.792 activos.

## Arquitectura y entrenamiento

Se trata de un transformer decoder-only de 8 capas con atención multi-cabeza estándar (8 cabezas de consulta y 8 de clave/valor, sin compartición KV), normalización RMSNorm y una capa de feed-forward sustituida por un bloque MoE con 4 expertos enrutados, sin expertos compartidos y enrutamiento top-2. El diseño "active matched" implica que el número de parámetros activos por token (41,6 M) se iguala deliberadamente al de una línea base densa del mismo experimento, de modo que cualquier diferencia de calidad sea atribuible al uso de expertos y no a un mayor coste computacional por token.

El entrenamiento se realizó desde cero con un total de 33.393.292 tokens objetivo puntuados. No se documenta en la información disponible la composición del corpus, la proporción por idioma, ni si se aplicaron fases de RLHF, DPO o instrucción. La mejor pérdida de validación fue 1,9321 y la mejor perplejidad de validación 6,90. El repositorio ocupa 0,7 GB e incluye el checkpoint y el tokenizador compartido por todos los modelos de la asignación; el código de arquitectura, entrenamiento y evaluación reside en el repositorio de la asignación, no en el repositorio de Hugging Face.

## Capacidades

- Traducción automática bidireccional entre vietnamita e inglés y entre japonés e inglés, según los resultados de BLEU publicados.
- Generación de texto autorregresiva en el marco de un decoder-only transformer.
- Mezcla de expertos con enrutamiento top-2: cada token activa dos de los cuatro expertos, lo que introduce especialización condicional por token.
- Capacidad multilingüe limitada a los tres idiomas declarados (en, vi, ja).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- No se documenta visión, audio ni otras modalidades.

## Casos de uso

- Comparación académica MoE frente a denso: el checkpoint permite medir, con el mismo tokenizador y presupuesto de parámetros activos, si el enrutamiento top-2 aporta ganancia en BLEU o perplejidad respecto a la línea base densa del mismo experimento.
- Reproducción de experimentos de asignatura: sirve para validar pipelines de entrenamiento desde cero, cálculo de perplejidad y evaluación BLEU en un entorno de recursos modestos.
- Estudio de enrutamiento de expertos: al tener solo 4 expertos, es viable instrumentar qué experto se activa por token y analizar el equilibrio de carga entre expertos en corpus vi-en y ja-en.
- Traducción de frases cortas en prototipos: con 256 tokens de contexto, puede emplearse para traducir oraciones o fragmentos breves en un entorno de demostración, asumiendo la calidad limitada que refleja un BLEU de 25-35.
- Docencia sobre tokenización multilingüe: el tokenizador compartido (32.000 tokens) permite estudiar cómo se segmentan textos en vietnamita y japonés frente al inglés.
- Pruebas de integración de bajo coste: su tamaño de 0,7 GB permite incluirlo en tests de CI para verificar que un pipeline de inferencia PyTorch carga checkpoints con capas MoE correctamente.
- Investigación sobre eficiencia: útil para medir el ahorro de cómputo por token que supone activar 41,6 M de 58,4 M de parámetros en un modelo pequeño.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad (ambas direcciones) | 8,81 |
| BLEU vi->en | 35,06 |
| BLEU ja->en | 25,17 |
| BLEU medio | 30,12 |
| Mejor pérdida de validación | 1,9321 |
| Mejor perplejidad de validación | 6,90 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ni comparaciones numéricas frente a la línea base densa del mismo experimento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 0,7 GB en el repositorio; en FP32 los 58,4 M de parámetros equivalen a unos 234 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o más, e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es sobredimensionada; el modelo puede ejecutarse en CPU sin problema para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, en todas las del mercado actual, con un uso de memoria mínimo.
- Opciones de despliegue: al no publicarse pesos en formato GGUF ni safetensors, el despliegue estándar es cargar `model.pt` con `torch.load` y el tokenizador con `tokenizers`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; requeriría exportación y conversión manual.
- Latencia y throughput estimados: no disponibles. Por el tamaño, se espera latencia de milisegundos por token en GPU y de decenas de milisegundos en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anlp-a2-part1-moe_active_matched | 58,4 M totales / 41,6 M activos | 256 | Traducción vi-en, ja-en | MIT | Checkpoint PyTorch |
| Línea base densa de la misma asignación | no disponible en la información | 256 | Traducción vi-en, ja-en | no disponible | no disponible |
| Modelos de traducción tipo Marian (p. ej. Helsinki-NLP) | ~70-300 M | 512 | Traducción multilingüe | Apache-2.0 / MIT según variante | Pesos en safetensors, integración con transformers |
| NLLB-200 distilled (600 M) | 600 M | 512 | Traducción multilingüe (200 idiomas) | CC-BY-NC-4.0 | Pesos en safetensors |

La comparación con Marian y NLLB es orientativa por categoría (traducción de tamaño pequeño), no por resultados medidos en el mismo test set. No se dispone de datos de la línea base densa del experimento, que sería el comparador más directo.

## Limitaciones y advertencias

- Ventana de contexto de solo 256 tokens: no admite documentos largos ni conversaciones multi-turno extensas.
- Modelo entrenado desde cero con 33,4 M de tokens objetivo, un volumen muy reducido que limita la cobertura léxica y la calidad fuera del dominio de entrenamiento.
- Solo cubre tres idiomas (en, vi, ja); no se declara soporte de castellano.
- Riesgo elevado de alucinación y de traducciones gramaticalmente plausibles pero semánticamente incorrectas, especialmente en japonés-inglés, donde el BLEU es de 25,17.
- No se documenta la composición del corpus de entrenamiento, por lo que no pueden evaluarse sesgos de dominio, género o culturales.
- No se documentan fases de alineación (RLHF/DPO) ni evaluación de seguridad.
- La licencia MIT permite uso comercial, pero el modelo es un artefacto académico sin garantías de calidad; no es apto para producción.
- El formato de pesos es un único `model.pt` cargado con `torch.load` y `weights_only=False`: requiere confiar en el origen del archivo, ya que la deserialización de pickle puede ejecutar código arbitrario.
- No se publican pesos cuantizados ni conversiones a GGUF, lo que dificulta su uso en herramientas de inferencia habituales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neemon/anlp-a2-part1-moe_active_matched
- Repositorio de la asignación (arquitectura, entrenamiento y evaluación): no disponible en la información proporcionada
- Paper o blog asociado: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
