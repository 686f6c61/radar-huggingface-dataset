# Hooshaai/bert-comp-zerokv-neo-compressor-sst2

## Resumen

`bert-comp-zerokv-neo-compressor-sst2` es un checkpoint experimental de compresión de modelos publicado por Hooshaai dentro del proyecto NeuralOps. Parte de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) ajustado a clasificación de sentimiento binaria sobre GLUE SST-2 y comprimido con el motor `zerokv_neo_compressor` (`ZeroKVNeoCompressor`), un método de poda de pesos por norma L2 que preserva attention sinks y heavy hitters.

El resultado es un caso negativo documentado: con un ratio de compresión físico de 1,00x (0,0 % de parámetros eliminados), la precisión de validación en SST-2 cae del 91,63 % del modelo profesor al 49,08 %, prácticamente el azar en una tarea binaria. El autor lo conserva explícitamente como checkpoint de diagnóstico y fracaso empírico, no como modelo listo para producción.

Su relevancia es metodológica: sirve como referencia reproducible de cómo una poda mal calibrada degrada por completo un encoder BERT pequeño, y acompaña a toda la telemetría de evaluación multi-rango (k=256, 128, 64 y 32) generada en una RTX 3090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, dimension oculta 768 |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (arquitectura base BERT-base: 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin`; la model card menciona buffers de cuantizacion sin detallarlos) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura BERT-base de `google-bert/bert-base-uncased`: un encoder transformer de 12 capas con dimensión 768 y 109.483.778 parámetros. Sobre esa base se aplica una cabeza de clasificación binaria para SST-2 y se ejecuta el compresor `ZeroKVNeoCompressor`, registrado en NeuralOps bajo la familia `kv_cache`. El método realiza poda de pesos por norma L2 preservando attention sinks y heavy hitters, con un rango de exhibición k=32 y ratio de compresión físico de 1,000x.

El pipeline de evaluación se ejecutó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). NeuralOps aplica curación LoRA (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x; en este caso no hubo reducción de parámetros y la curación no se aplicó (`LoRA Recovery Applied: False`). No se documentan en la información disponible detalles sobre el ajuste original a SST-2 ni sobre datos de preentrenamiento adicionales.

## Capacidades

- Clasificación de sentimiento binario en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos estilo SST-2.
- Inferencia con la librería `neuralops` y reconstrucción del grafo comprimido mediante `compress_model` antes de cargar el `state_dict`.
- Compatibilidad con el tokenizer estándar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni modo thinking: es un clasificador encoder-only.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Diagnóstico de compresión: usar el checkpoint como referencia de fallo para validar que un pipeline de poda (NeuralOps u otro) detecta degradaciones severas antes de desplegar. La caída de 91,63 % a 49,08 % es un caso de prueba claro para alertas automáticas.
- Investigación sobre poda L2 en encoders pequeños: analizar por qué la poda por norma L2 con `ZeroKVNeoCompressor` colapsa BERT-base en SST-2 sin reducir parámetros, comparando con los rangos k=256, 128, 64 y 32 documentados en `compression_summary.json`.
- Reproducción de experimentos: el repositorio incluye el script de reconstrucción e inferencia, útil para replicar el pipeline de NeuralOps en un entorno controlado (RTX 3090 o equivalente) y verificar la telemetría publicada.
- Evaluación de curación LoRA: servir como línea base negativa para medir si una curación LoRA posterior (r=8, 50 pasos) recupera precisión en un modelo ya colapsado; en este checkpoint no se aplicó.
- Benchmarking de herramientas de compresión: comparar el comportamiento de `zerokv_neo_compressor` frente a otros compresores del zoo de NeuralOps sobre la misma tarea y dataset.
- Docencia y formación: ejemplo práctico de cómo una métrica de compresión aparentemente neutra (1,00x) puede ocultar una degradación funcional total del modelo, útil en cursos de eficiencia de modelos.
- No se recomienda su uso en producción para clasificación de sentimiento real, dado que su precisión es equivalente al azar.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint publicado, k=32) | 49,08 % |
| Teacher Baseline SST-2 Accuracy | 91,63 % |
| Parity Delta vs Teacher | -42,55 % |

Evaluación multi-rango publicada por el autor (RTX 3090, 872 muestras de validación SST-2):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-Shot Acc | Healed Acc | Parity vs Teacher (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0 %) | 49,08 % | 49,08 % | -42,55 % |

No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en FP32 para el checkpoint de 109,5 M de parámetros (el tamaño del repositorio es de 0,5 GB); el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo cabe holgadamente en GPUs mucho menores.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor usó RTX 3090 por comodidad de evaluación, no por requisito.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo moderna (GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4090) e incluso en CPU para inferencia puntual.
- Opciones de despliegue: el flujo documentado requiere la librería `neuralops` para reconstruir la topología comprimida antes de cargar el `state_dict` con `transformers` (`BertForSequenceClassification`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Hooshaai/bert-comp-zerokv-neo-compressor-sst2` | 109,5 M | No disponible (base BERT: 512) | 49,08 % (declarado) | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (base) | 110 M | 512 | No disponible en la informacion (profesor citado: 91,63 %) | Apache 2.0 | Hugging Face, `transformers` |
| `textattack/bert-base-uncased-SST-2` (referencia comun de la tarea) | 110 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | No disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a modelos de la misma categoría (encoders BERT pequeños ajustados a SST-2). Los datos de rendimiento de las alternativas no figuran en la información proporcionada, por lo que no se incluyen cifras no verificadas.

## Limitaciones y advertencias

- Precisión prácticamente aleatoria: 49,08 % en SST-2 frente al 91,63 % del profesor; el propio autor lo etiqueta como caso negativo y checkpoint de diagnóstico.
- No apto para producción: cualquier uso en clasificación de sentimiento real produciría predicciones sin valor predictivo.
- Ratio de compresión nulo: 1,00x y 0,0 % de reducción de parámetros; el checkpoint no aporta ningún ahorro de memoria ni de cómputo respecto al modelo base.
- Dependencia de la librería `neuralops`: la carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar el `state_dict` con `strict=False`; sin ese paso, la carga puede fallar o producir resultados incorrectos.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada; al estar ajustado sobre SST-2 (reseñas de cine en inglés), hereda los sesgos de dominio y de idioma de ese corpus.
- Riesgo de alucinación: no aplica en sentido generativo (es un clasificador), pero sí existe riesgo de predicciones erróneas arbitrarias dado el colapso de precisión.
- Limitaciones de idioma: solo inglés; no se ha evaluado en otros idiomas.
- Restricciones de licencia: MIT, sin restricciones conocidas para uso comercial, aunque el uso comercial del checkpoint en su estado actual no tiene sentido técnico.
- Caveat de reproducibilidad: los resultados del model-index están marcados como `verified: false`; conviene reproducirlos antes de citarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-comp-zerokv-neo-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/zerokv_neo_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
