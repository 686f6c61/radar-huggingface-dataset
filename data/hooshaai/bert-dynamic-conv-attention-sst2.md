# Hooshaai/bert-dynamic-conv-attention-sst2

## Resumen
`bert-dynamic-conv-attention-sst2` es un checkpoint experimental de `bert-base-uncased` (110 M de parámetros) publicado por Hooshaai en el que las 12 capas de atención softmax cuadrática se sustituyen por el mecanismo `dynamic_conv_attention` de la librería NeuralOps. Su objetivo es explorar alternativas subcuadráticas (complejidad efectiva O(N) u O(N log N)) al coste O(N²) de la atención multi-cabeza estándar, manteniendo la arquitectura base de BERT y un adaptador de clasificación binaria para la tarea SST-2 del benchmark GLUE.

La relevancia del modelo es metodológica más que de rendimiento: sirve como sonda empírica del protocolo de destilación de representaciones en caché de NeuralOps ("Cached Representation Distillation Protocol"), ejecutado sin asignar VRAM al modelo profesor. Los resultados publicados son muy limitados: la precisión en SST-2 se queda en el 50,92 %, idéntica a la del estudiante antes de la destilación (delta de +0,00 puntos), frente al 91,63 % del profesor `bert-base-uncased`, lo que indica un fallo de convergencia o una calibración insuficiente de la destilación.

El repositorio distribuye solo los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, unos 55 MB), no el modelo completo: el código remoto reconstruye los pesos congelados de `bert-base-uncased` y aplica encima los parámetros destilados. Está pensado para investigación sobre eficiencia de atención, no para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-Base con atención `dynamic_conv_attention` (sustitución en las 12 capas de `bert-base-uncased`); escala subcuadrática O(N) u O(N log N) |
| Parámetros totales | Arquitectura base de 110 M (pesos base congelados, no redistribuidos); el repo solo publica la atención y la cabeza de clasificación |
| Parámetros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada de BERT-Base, 512 tokens en la práctica estándar; no confirmado explícitamente en la model card) |
| Tipos de cuantización | No disponible (pesos serializados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` en FP16 (`attention_weights.safetensors`, unos 55 MB); repositorio de 0,4 GB en total |

## Arquitectura y entrenamiento
Parte de `bert-base-uncased` (transformer encoder de 12 capas y 110 M de parámetros) y reemplaza el bloque de atención multi-cabeza softmax por `dynamic_conv_attention`, un mecanismo híbrido de convolución dinámica y atención con complejidad efectiva subcuadrática. Solo se entrenan y publican los parámetros de atención y la cabeza de clasificación; el resto de la red base queda congelado y se carga desde el Hub en tiempo de ejecución mediante el *shim* `modeling_neuralops_bert.py` (`trust_remote_code=True`).

El entrenamiento siguió el protocolo de destilación en dos etapas de NeuralOps: alineación de subespacio de representaciones ocultas (etapa 1) y destilación por divergencia KL sobre logits más entropía cruzada de la tarea (etapa 2). Se ejecutó sobre una NVIDIA GeForce RTX 3090 de 24 GB: 186 pasos de optimización, 48,4 s de entrenamiento, 31 500,2 tokens/s efectivos y un pico de VRAM de 13 512 MB, sin asignación de memoria para el profesor gracias a la caché offline de representaciones. Evaluado sobre 872 muestras de validación de SST-2, el estudiante obtiene 50,92 % de precisión y una entropía cruzada de 0,7108, sin mejora sobre su estado previo a la destilación.

## Capacidades
- Clasificación binaria de sentimiento (negativo/positivo) para textos en inglés sobre la tarea SST-2 de GLUE.
- Codificación de secuencias con mecanismo de atención subcuadrático `dynamic_conv_attention` (objeto de estudio del propio modelo).
- Inferencia con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`, y con la API de alto nivel `neuralops.hub.load_pretrained_bert` o `load_surgeried_model`.
- No soporta generación de texto, tool calling, agentes, visión, audio ni razonamiento multi-paso: es un modelo discriminativo de clasificación.
- Capacidad multilingüe: limitada al inglés.

## Casos de uso
- Investigación sobre eficiencia de atención: banco de pruebas para medir el impacto de sustituir atención cuadrática por `dynamic_conv_attention` en una red BERT congelada, comparando curvas de pérdida y precisión frente al baseline de `bert-base-uncased`.
- Reproducción de experimentos de destilación de representaciones: validación del protocolo de NeuralOps (caché offline de representaciones del profesor, sin VRAM adicional) en una GPU de consumo como la RTX 3090.
- Prototipado de pipelines de serialización modular: el formato de solo atención (~55 MB) permite enlazar pesos destilados sobre un backbone congelado para experimentar con actualizaciones incrementales de módulos.
- Evaluación de robustez en clasificación de sentimiento: uso académico del checkpoint para estudiar el comportamiento de un modelo subcuadrático en textos cortos de reseñas (SST-2), aunque las métricas actuales (50,92 %) lo sitúan cerca del azar.
- Pruebas de integración de código remoto y librerías custom: sirve para validar el flujo de carga `trust_remote_code` con una librería de terceros (`neuralops`) en infraestructura de evaluación interna.
- Referencia negativa en artículos comparativos: documento reproducible de un caso de destilación no convergida (delta de precisión +0,00) útil para discutir calibración y protocolos de alineación.

## Benchmarks y rendimiento

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-destilación | Estudiante post-destilación | Delta |
|---|---:|---:|---:|---:|
| GLUE SST-2 (accuracy) | 91,63 % | 50,92 % | 50,92 % | +0,00 % |
| Entropía cruzada de validación | 0,2428 | sin calibrar | 0,7108 | sin convergencia clara |

Evaluado sobre 872 muestras de validación de GLUE SST-2. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- VRAM estimada: el repositorio pesa 0,4 GB y el escenario de inferencia reconstruye `bert-base-uncased` (110 M) más la atención destilada en FP16; el orden de magnitud esperable es de aproximadamente 1 GB de VRAM o menos, pero no se publica una cifra de inferencia. La cifra de 13 512 MB corresponde al pico de VRAM durante el entrenamiento en la RTX 3090.
- GPU recomendadas: cualquier GPU moderna con FP16 (RTX 3090, RTX 4090, A100, H100); cabe en GPU de consumo.
- Opciones de despliegue: Transformers con `trust_remote_code=True` y la librería `neuralops`. No hay evidencia de soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se dan cifras de inferencia. Durante el entrenamiento se midieron 31 500,2 tokens/s efectivos y 48,4 s totales para 186 pasos sobre RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-dynamic-conv-attention-sst2` | 110 M base (solo atención publicada) | no disponible | 50,92 % accuracy (872 muestras) | MIT | Hugging Face Hub (`Hooshaai`) |
| `bert-base-uncased` (finetuned SST-2, referenciado como profesor) | 110 M | no disponible | 91,63 % accuracy | Apache 2.0 | Hugging Face Hub |
| Otras variantes del Attention Zoo de NeuralOps | no disponible | no disponible | no disponible | MIT (según repositorio NeuralOps) | Hugging Face Hub / GitHub |

No hay más alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias
- Rendimiento muy bajo: 50,92 % de precisión en SST-2 equivale prácticamente a una clasificación aleatoria en una tarea binaria; no debe usarse en producción ni como línea base sólida de sentimiento.
- La destilación no converge: el delta de precisión frente al estudiante pre-destilización es +0,00 % y la entropía cruzada empeora hasta 0,7108.
- Solo inglés y únicamente clasificación de sentimiento binaria; no generalize su uso a otras tareas.
- Requiere ejecutar código remoto (`trust_remote_code=True`) y la librería `neuralops`; el riesgo de seguridad y de compatibilidad de dependencias es relevante para entornos de producción.
- La model card referencia el namespace `tahamajs/bert-dynamic-conv-attention-sst2` en los ejemplos, mientras que el repositorio publicado es `Hooshaai/bert-dynamic-conv-attention-sst2`; hay que comprobar qué ruta existe antes de usarla.
- No se documenta longitud de contexto específica ni sesgos evaluados; la ventana efectiva se deduce (512 tokens) pero no se confirma.
- Licencia MIT sin restricciones de uso comercial explícitas, aunque el estado del modelo no lo hace apto para despliegues reales.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Hooshaai/bert-dynamic-conv-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Librería NeuralOps (referenciada en la model card): https://github.com/tahamajs/NeuralOps
- Licencia MIT del repositorio NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
