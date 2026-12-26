# Hooshaai/bert-comp-huffman-coder-sst2

## Resumen

`bert-comp-huffman-coder-sst2` es un checkpoint de BERT acepta de arquitectura transformer encoder de 109,48 millones de parámetros, resultado de aplicar el motor de compresión `huffman_coder` (`HuffmanCompressor`) de la librería NeuralOps al modelo `google-bert/bert-base-uncased` afinado en GLUE SST-2. Lo publica el usuario Hooshaai dentro del catálogo NeuralOps Compressed & LoRA-Healed Model Zoo, un conjunto de modelos destinados a evaluar técnicas de compresión neuronal y reparación con LoRA sobre tareas estándar de clasificación.

Resuelve un caso muy concreto: servir como punto de referencia compresible y medido para el análisis de sentimiento binario en inglés, manteniendo una precisión de 91,51 % en el split de validación de SST-2 (872 muestras) frente al 91,63 % del profesor sin comprimir, con una penalización de 0,12 puntos. Es relevante ahora porque la compresión de modelos mediante codificación de entropía de Huffman como técnica de investigación está entrando en proyectos de despliegue de inferencia, y este checkpoint documenta el proceso de forma completamente trazable (configuración, telemetría de compresión y artefactos).

Aunque el rango de compresión seleccionado (`k=32`) produce una ratio física de 1,00x, es decir, sin reducción de parámetros, el repositorio incluye la telemetría de cuatro rangos evaluados (`k=256, 128, 64 y 32`), lo que convierte este modelo en un caso de estudio reproducible más que en un checkpoint optimizado para producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT-base sin case (12 capas, dimensión oculta 768) |
| Parametros totales | 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (arquitectura BERT-base con límite estándar de 512 tokens, no especificado en la ficha) |
| Tipos de cuantizacion | Compresión mediante codificación de Huffman (HuffmanCompressor, familia quantization); en el rango `k=32` la ratio física es 1,00x |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), configuración y checkpoint en formato HuggingFace |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión 768) afinado en la tarea de clasificación de sentimiento GLUE SST-2 con dos etiquetas (negativo y positivo). Sobre ese checkpoint se aplica el compresor `huffman_coder` de NeuralOps, que en esta variante implementa un perfilado de entropía y simulación de compresión a nivel de modelo, con la promesa de reducir el almacenamiento mediante codificación de Huffman de las distribuciones de pesos.

La evaluación respecto al profesor se realizó físicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) en el split de validación de SST-2 (872 muestras). NeuralOps activa un "LoRA healing" (rango 8, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos) cuando la compresión zero-shot degrada más de 2,0 puntos porcentuales y la ratio de reducción supera 1,10x; en el rango `k=32` mostrado no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`) y la precisión se mantuvo en 91,51 % tanto en zero-shot como tras el pipeline. Todos los rangos evaluados (`256, 128, 64, 32`) producen la misma ratio de 1,00x y la misma precisión, lo que sugiere que el compresor se comporta como simulador/estimador de entropía en este checkpoint.

## Capacidades

- Clasificación de sentimiento binario (negativo/positivo) en inglés, con dos etiquetas en la cabeza de `BertForSequenceClassification`.
- Inferencia de texto de entrada simple con el tokenizador `bert-base-uncased` estándar (vocabulario, `tokenizer.json` y `tokenizer_config.json` incluidos).
- No soporta generación de texto, tool calling ni function calling al tratarse de un encoder de clasificación.
- No es un modelo multimodal ni soporta visión, audio o agentes.
- No tiene modo de razonamiento ("thinking") ni decodificación especulativa.
- Capacidad multilingüe limitada al inglés, herencia del vocabulario `uncased` de BERT-base.

## Casos de uso

- **Análisis de sentimiento en reseñas de producto en inglés**: el modelo clasifica textos breves en dos clases con 91,51 % de precisión en SST-2. Se usaría para rollouts de moderación o monitorización de opiniones de clientes en lotes masivos por CPU o GPU, aprovechando que es un encoder ligero (109 M de parámetros) y sin dependencia de un generador.
- **Investigación sobre compresión de transformers**: el repository expone la configuración de `huffman_coder`, la telemetría en `compression_summary.json` y el checkpoint comprimido. Un grupo de investigación puede replicar el pipeline con otros compressores o rangos `k` para comparar curvas Pareto de precisión frente a ratio.
- **Benchmark de métodos de "healing" (LoRA u otros)**: al haberse medido con y sin recuperación LoRA y frente a un profesor (91,63 %), sirve como línea base reproducible para evaluar técnicas de reparación tras compresión.
- **Prototipado de clasificadores de sentimiento en canales de baja latencia**: al ser un modelo BERT-base estándar con tokenizador conocido, puede desplegarse con `transformers` o `vLLM`/`TGI` (con soporte de clasificación) en entornos donde se requiere una latencia sub-20 ms por muestra en GPU.
- **Verificación de pipelines de carga Santiago NeuralOps**: el snippet de carga con `load_surgeried_model("tahamajs/bert-comp-huffman-coder-sst2")` permite comprobar que la infraestructura del hub de NeuralOps funciona con checkpoints reales antes de desplegar modelos más grandes.
- **Docencia y material reproducible de compresión**: el modelo sirve como ejemplo didáctico de cómo se acoplan las piezas de un pipeline de compresión neuronal (compresor, ranking, comprobación de paridad y serialización) con un caso de clasificación bien acotado.
- **Filtro previo en pipelines de datos**: para clasificar conjuntos de documentos en inglés y discriminar sentimiento positivo/negativo como paso intermedio en un pipeline ETL, reduciendo los datos que deben pasar a un modelo generativo más costoso.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`model-index` de Hugging Face):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validación) | Accuracy | 91,51 % |

Comparación con el "Teacher Baseline" declarado en la model card:

| Modelo / checkpoint | GLUE SST-2 Validación |
|---|---|
| Profesor `bert-base-uncased` fine-tuned SST-2 | 91,63 % |
| `bert-comp-huffman-coder-sst2` (`k=32`, zero-shot) | 91,51 % |
| Paridad frente a profesor | -0,12 puntos |

La model card indica que las métricas son "zero-shot" y no verificadas por Hugging Face (`"verified": false`). También se reporta la misma precisión para los rangos `k=256, 128, 64 y 32`, lo que sugiere que la ratio de compresión fue idéntica en todos ellos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con pesos FP32 (109 M parámetros, ~437 MB) se requieren aproximadamente 1–2 GB de VRAM incluyendo activaciones para secuencias de 128–512 tokens. En FP16 o bf16 baja a unos 220 MB de pesos y se puede servir en GPU con 2 GB o menos.
- **GPU recomendadas**: NVIDIA RTX 3090 (la usada por el autor para evaluación), RTX 4090, A100, H100 o cualquier GPU con ≥2 GB de VRAM. En una GPU de consumidor doméstica (GTX 1660, RTX 3060, RTX 4060, etc.) cabe sin problemas.
- **CPU**: también es viable en CPU para inferencia por lotes, dado el tamaño reducido del modelo; el autor no reporta latencias.
- **Opciones de despliegue**:
  - `transformers` + `neuralops` (pipeline necesario para reconstruir la topología comprimida).
  - `llama.cpp`/GGUF no está indicado en el repositorio (solo se empaqueta `pytorch_model.bin`).
  - vLLM y TGI pueden servir modelos de clasificación con cabecera BERT, aunque la carga requiere el paso `compress_model` de NeuralOps según el snippet de la model card.
  - `huggingface_hub` con `hf_hub_download` para descarga directa del estado comprimido.
- **Latencia y throughput**: no disponibles en la información proporcionada. El autor indica que las evaluaciones se hicieron sobre RTX 3090 pero no reporta ms/muestra ni tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GLUE SST-2 (validación) | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| `bert-comp-huffman-coder-sst2` | 109.483.778 (~109 M) | No disponible en la ficha (BERT-base, límite estándar 512 tokens) | 91,51 % (autor) | MIT | PyTorch (`pytorch_model.bin`) + NeuralOps |
| `google-bert/bert-base-uncased` | 109.483.778 | 512 tokens | No disponible en la ficha (no afinado en SST-2) | Apache 2.0 | PyTorch, safetensors |
| BERT-base fine-tuned en SST-2 (variantes públicas del Hub) | ~109 M | 512 tokens | Habitualmente ~92–93 % (no verificado en la información disponible) | Variable | PyTorch, safetensors |
| RoBERTa-base fine-tuned SST-2 (referencia) | ~125 M | 512 tokens | Habitualmente ~94–96 % (no verificado en la información disponible) | MIT | PyTorch |

Los datos de modelos alternativos no proceden de la información proporcionada en esta búsqueda y se ofrecen solo como orientación cualitativa; la ficha no debe tomarse como fuente de esos valores de precisión concretos.

## Limitaciones y advertencias

- **Ratio de compresión real**: en el rango `k=32` la ratio física es 1,00x (0,0 % de parámetros eliminados), por lo que este checkpoint **no aporta ahorro de memoria ni de tamaño** frente al BERT-base de origen. La contribución es la telemetría y el pipeline de evaluación, no una ganancia de eficiencia.
- **Resultados no verificados**: la model card declara `"verified": false` en las métricas; no se han reproducido de forma independiente.
- **Idioma**: solo soporta inglés. No es adecuado para idioma español ni para mezclas de idiomas.
- **Alcance de la tarea**: entrenado y evaluado solo en clasificación binaria de sentimiento con dos etiquetas (0/1). No sirve para clasificación de más etiquetas ni para generación.
- **Sesgos hereditarios**: hereda los sesgos de `bert-base-uncased` y del corpus SST-2 (reseñas de cine en inglés); puede mostrar sesgo de dominio ante textos de otros contextos (redes sociales, dominios técnicos) y sesgo demográfico derivado del pretraining.
- **Riesgo de alucinación**: bajo en sentido estricto (modelo de clasificación), pero puede asignar etiquetas espurias en entradas fuera de dominio, frases muy cortas, con negaciones o sarcasmo.
- **Carga dependiente de NeuralOps**: no se puede cargar como un `BertForSequenceClassification` estándar sin pasar antes por `compress_model` con el `huffman_coder` de rango 32; la carga directa con `transformers` puede fallar o ignorar los buffers de compresión.
- **Licencia**: MIT (con enlace al LICENSE del repositorio NeuralOps). Se permite uso comercial con atribución, pero las dependencias (`neuralops`) pueden tener restricciones adicionales no revisadas aquí.
- **Repositorio con poco uso**: 42 descargas y 0 likes; no hay señales de soporte comunitario ni de mantenimiento a largo plazo.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Hooshaai/bert-comp-huffman-coder-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `huffman_coder`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/huffman_coder.py
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
