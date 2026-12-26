# Hooshaai/bert-comp-swift-svd-act-sst2

## Resumen

`bert-comp-swift-svd-act-sst2` es un checkpoint de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109.483.778 parámetros) afinado en GLUE SST-2 y posteriormente comprimido con el motor `swift_svd_act` (`SwiftSVDActivationCompressor`) de la librería NeuralOps. El autor del repositorio es Hooshaai y el código y la licencia MIT remiten al proyecto NeuralOps (`tahamajs/NeuralOps`).

El modelo aplica una compresión SVD sensible a activaciones: captura covarianzas empíricas entrada-salida sobre datos de calibración, deriva subespacios alineados con las activaciones y sustituye las capas `nn.Linear`/`Conv1D` densas por módulos `SVDLinear` factorizados. En el rango seleccionado (k=32) el checkpoint queda en 29.859.842 parámetros, una reducción del 72,73 por ciento y una ratio de compresión física de 3,667x, con 57,1 MB de pesos.

Su relevancia es fundamentalmente metodológica y de evaluación: sirve como pieza de un zoo de compresión que compara rangos k=256, 128, 64 y 32 sobre el mismo profesor. Conviene señalar que la precisión declarada en GLUE SST-2 (validación) es del 50,92 por ciento frente al 91,63 por ciento del profesor, es decir, una degradación de 40,71 puntos, por lo que el checkpoint no es apto para producción sin un análisis adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, D=768; capas lineales sustituidas por módulos SVDLinear factorizados (compresor `swift_svd_act`) |
| Parametros totales | 29.859.842 (comprimido, k=32); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base `bert-base-uncased` admite 512 tokens) |
| Tipos de cuantizacion | no disponible (checkpoint en punto flotante; los factores SVD reducen el tamaño físicamente, no hay cuantización declarada) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, tokenizer `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y conserva la topología de encoder BERT de 12 capas y dimensión 768, con la cabeza de clasificación de secuencia para dos etiquetas (SST-2). Sobre ese checkpoint afinado se aplica `SwiftSVDActivationCompressor`: se recogen covarianzas cruzadas entrada-salida sobre datos de calibración, se obtienen subespacios alineados con las activaciones y se proyectan los pesos de las capas densas sobre el subespacio principal, reemplazando cada `nn.Linear`/`Conv1D` por un módulo factorizado `SVDLinear`. El rango final publicado es k=32.

Según la model card, cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido con r=8, 50 pasos, lr=2e-4 y un presupuesto de 45 segundos, en una NVIDIA GeForce RTX 3090 de 24 GB. La evaluación se realiza físicamente sobre el split de validación de GLUE SST-2 (872 muestras). El repositorio incluye `compression_summary.json` con la telemetría de los rangos 256, 128, 64 y 32. No se documentan en la información disponible el número de tokens de calibración, la composición del dataset de calibración ni detalles del ajuste previo en SST-2.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) sobre texto en inglés, tarea SST-2 de GLUE.
- Codificación de texto con el tokenizador estándar `bert-base-uncased` (vocabulario WordPiece en minúsculas).
- Inferencia a través de la API de `transformers` (`BertForSequenceClassification`) reconstruyendo previamente la topología comprimida con `neuralops.core.compression_pipeline.compress_model`.
- Carga mediante la API universal de NeuralOps Hub (`neuralops.hub.load_surgeried_model`, según la model card).
- No se declaran capacidades de generación libre, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Análisis de sentimiento en redes sociales en inglés: el modelo clasifica reseñas y publicaciones en positivo/negativo con una cabeza de dos clases y un presupuesto de memoria reducido (57,1 MB de pesos), adecuado para entornos con memoria limitada si se acepta la precisión declarada.
- Investigación en compresión de modelos: sirve como referencia reproducible de un punto en la frontera de Pareto (k=32, ratio 3,667x) para comparar métodos de factorización SVD sensible a activaciones frente a poda o cuantización.
- Validación de pipelines de NeuralOps: el checkpoint permite comprobar la reconstrucción de topología comprimida (`compress_model` + `load_state_dict` con `strict=False`) y el flujo de LoRA healing en un caso pequeño y bien acotado.
- Docencia y reproducción de experimentos: el repositorio incluye `compression_summary.json` con rangos k=256, 128, 64 y 32, lo que facilita reproducir la curva ratio-precio de compresión sobre un mismo profesor.
- Referencia negativa en auditorías de calidad: la caída de 40,71 puntos de precisión frente al profesor convierte este checkpoint en un caso de estudio útil para calibrar umbrales de degradación aceptable en pipelines de compresión automatizada.
- Integración en pruebas de regresión de librerías de compresión: permite detectar errores de serialización, compatibilidad de `state_dict` o problemas de carga con `strict=False` antes de aplicar el motor a modelos de mayor tamaño.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados), GLUE SST-2, split de validación (872 muestras), evaluados en NVIDIA GeForce RTX 3090:

| Rango (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot Acc | Healed Acc | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.034.882 (-38,8 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 128 | 2,39x | 45.792.002 (-58,2 %) | 49,20 % | 50,92 % (LoRA) | -40,71 % |
| 64 | 3,11x | 35.170.562 (-67,9 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |
| 32 (checkpoint publicado) | 3,67x | 29.859.842 (-72,7 %) | 49,08 % | 50,92 % (LoRA) | -40,71 % |

La métrica oficial declarada en el `model-index` es accuracy = 50,92 en GLUE SST-2 validación, con `verified: false`. No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K ni similares).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,1 GB y los pesos pesan 57,1 MB, por lo que el checkpoint comprimido cabe holgadamente en cualquier GPU consumer con pocos cientos de MB de VRAM adicionales para activaciones.
- GPU utilizadas en la evaluación del autor: NVIDIA GeForce RTX 3090 (24 GB), empleada para la evaluación física y para el LoRA healing con presupuesto de 45 segundos.
- GPU recomendadas: cualquier GPU con al menos ~2 GB de VRAM es suficiente para clasificación de secuencias cortas con este checkpoint; no se requieren A100/H100.
- Compatibilidad con consumer GPU: sí, en GPU de gama baja y media (p. ej. serie RTX 30/40, GTX 16xx, incluso inferencia en CPU por tamaño).
- Opciones de despliegue: la model card documenta carga con `transformers` (`BertForSequenceClassification`) más `neuralops` para reconstruir la topología comprimida, y la API `neuralops.hub.load_surgeried_model`. No se mencionan vLLM, TGI, Ollama ni exportaciones GGUF.
- Latencia y throughput estimados: no disponible (no se publican cifras de latencia ni tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 validacion | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `Hooshaai/bert-comp-swift-svd-act-sst2` (k=32) | 29,86 M (comprimido) | no disponible | 50,92 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` sin afinar en SST-2 | 109,48 M | 512 | no disponible | Apache 2.0 | Hugging Face |
| Profesor de referencia citado (BERT-base afinado en SST-2) | 109,48 M | 512 | 91,63 % | no disponible | referenciado en la model card |
| `textattack/bert-base-uncased-SST-2` | 109,48 M | 512 | no disponible en la informacion | no disponible | Hugging Face |

No se dispone de datos comparativos de otros checkpoints comprimidos del mismo zoo (k=256, 128, 64) mas alla de los publicados en la tabla de benchmarks de este mismo repositorio.

## Limitaciones y advertencias

- Precisión muy por debajo del profesor: 50,92 % frente a 91,63 % en SST-2, una caída de 40,71 puntos. Un clasificador binario con 50,92 % de acierto está en el rango de la predicción aleatoria, por lo que el checkpoint no debe usarse en producción tal cual.
- Los resultados están declarados por el autor y marcados como no verificados (`verified: false`); no consta reproducción independiente.
- Evaluación limitada a un único conjunto: GLUE SST-2 validación (872 muestras), en inglés y en una tarea de clasificación binaria. No hay datos sobre robustez, dominios fuera de distribución ni otras lenguas.
- Riesgo de sesgo heredado de `bert-base-uncased` y de la distribución de SST-2, sin análisis de sesgos documentado en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero existe riesgo de predicciones erróneas sistemáticas y de calibración deficiente; no se aportan métricas de F1, matriz de confusión ni probabilidades calibradas.
- La licencia MIT del repositorio remite a `https://github.com/tahamajs/NeuralOps/blob/main/LICENSE`; el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0 según su propio repositorio, dato que conviene revisar antes de uso comercial.
- La carga requiere reconstruir la topología comprimida antes de `load_state_dict`, y el ejemplo oficial usa `strict=False`: si no se aplica `compress_model` con el método `swift_svd_act` y rango 32, el checkpoint no cargará correctamente.
- La model card enlaza el identificador `tahamajs/bert-comp-swift-svd-act-sst2`, distinto del ID del repositorio (`Hooshaai/bert-comp-swift-svd-act-sst2`), lo que puede provocar errores de descarga si se copia el ejemplo sin adaptarlo.
- Longitud máxima de contexto y tipos de cuantización no están documentados en la model card; deben confirmarse con la configuración del modelo base antes de desplegar.
- Con 43 descargas y 1 like, el repositorio tiene una adopción mínima y no hay evidencia comunitaria de ejecución en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-comp-swift-svd-act-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
- Librería NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/swift_svd_act.py
