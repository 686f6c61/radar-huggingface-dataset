# Hooshaai/bert-bam-umoe-sst2

## Resumen

BERT-BAM-UMoE-SST2 es un checkpoint de clasificación binaria de sentimiento en inglés obtenido a partir de `bert-base-uncased` (110 millones de parámetros) al que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `bam_umoe`, desarrollado dentro de la librería NeuralOps. Lo publica la organización Hoosha AI (autor Mohammad Taha Majlesi) bajo licencia MIT y la librería `neuralops`, con 48 descargas y ningún "like" en el momento de la consulta.

El modelo se ha destilado sobre la tarea SST-2 del benchmark GLUE mediante el protocolo de destilación con caché de representaciones de NeuralOps, que evita mantener el profesor en VRAM y ejecuta la alineación de forma offline. El resultado reportado es una precisión del 88,88 % en el split de validación de SST-2 (872 muestras), frente al 91,63 % del profesor `bert-base-uncased` y al 52,06 % del estudiante antes de la destilación.

Su relevancia es fundamentalmente metodológica: demuestra que se puede reemplazar la atención cuadrática por un mecanismo subcuadrático de complejidad efectiva O(N) u O(N log N) en un BERT completo y recuperar casi todo el rendimiento del profesor con una destilación de 211 pasos y menos de 50 segundos en una RTX 3090. No obstante, el repositorio almacena solo los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención subcuadrática `bam_umoe` en lugar de softmax cuadrática |
| Parametros totales | ~110 M (base `bert-base-uncased`); los pesos entrenados y serializados en el repo son solo los de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es un modelo MoE en el sentido habitual; `umoe` forma parte del nombre del mecanismo de atención) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de `bert-base-uncased`, típicamente 512 tokens, pero no se explicita) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) con código remoto (`modeling_neuralops_bert.py`, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye la atención multi-cabeza estándar de las 12 capas por el mecanismo `bam_umoe` de NeuralOps, con una complejidad operativa efectiva declarada de O(N) u O(N log N) frente a la O(N²) de la atención softmax convencional. El repositorio no sube los 450 MB de pesos base congelados, sino únicamente los pesos de atención destilados y la cabeza de clasificación; el código remoto inicializa los pesos congelados de `bert-base-uncased` y aplica encima los parámetros de atención en tiempo de carga.

El entrenamiento se realizó con el protocolo de destilación de representaciones en caché de NeuralOps, en dos etapas: primero una alineación de subespacio oculto y después una combinación de divergencia KL sobre logits y entropía cruzada de la tarea. Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB (clúster HPC Sharif), con 211 pasos de optimización, 49,7 segundos de duración total, un throughput efectivo de 34.782 tokens por segundo y un pico de VRAM de 8.487 MB. El profesor no consume VRAM durante el entrenamiento gracias al almacenamiento offline de representaciones.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de una sola frase o párrafo corto.
- Inferencia mediante `AutoModelForSequenceClassification` de Transformers con `trust_remote_code=True`, o mediante la API de alto nivel `load_surgeried_model` / `load_pretrained_bert` de NeuralOps.
- Atención subcuadrática en las 12 capas, pensada para reducir el coste computacional frente a la atención cuadrática en secuencias largas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo "thinking".
- Capacidad multilingüe: no disponible; el modelo está etiquetado solo para inglés y hereda el vocabulario de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento de reseñas de producto o comentarios de usuarios en inglés: el modelo devuelve directamente una etiqueta binaria a partir de `outputs.logits.argmax(dim=-1)`, lo que permite integrarlo en un pipeline de clasificación por lotes sin postprocesado adicional.
- Moderación de contenido basada en polaridad: como clasificador ligero (~55 MB de pesos descargables más el base congelado), puede desplegarse en servicios de bajo coste para marcar comentarios negativos antes de revisión humana.
- Monitorización de opinión en redes sociales o encuestas abiertas: la ventana de contexto heredada de BERT permite procesar frases y párrafos cortos, adecuada para publicaciones individuales.
- Investigación sobre atención subcuadrática: sirve como punto de partida reproducible para comparar `bam_umoe` frente a atención softmax estándar en tareas GLUE, dado que el repositorio documenta la precisión antes y después de la destilación.
- Destilación de bajo coste en hardware de consumo: el protocolo de caché de representaciones permite reproducir el entrenamiento en una única RTX 3090 con un pico de 8,5 GB de VRAM, útil como referencia para experimentos de destilación sin acceso a clústeres grandes.
- Evaluación comparativa de mecanismos de atención en la "Attention Zoo" de NeuralOps: el checkpoint encaja en la API `load_pretrained_bert(attention_type="bam_umoe", task="sequence-classification")` para intercambiar mecanismos de atención manteniendo el resto del pipeline.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante antes de destilacion (`bam_umoe`) | Modelo destilado |
|---|---|---|---|
| Precision SST-2 | 91,63 % | 52,06 % | 88,88 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,3569 |
| Delta de precision frente al estudiante inicial | No aplica | No aplica | +36,81 puntos porcentuales |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica una cifra de inferencia, pero el pico durante el entrenamiento fue de 8.487 MB en una RTX 3090; en inferencia con el base BERT cargado en FP32 o FP16 se espera un consumo muy inferior, aunque no está cuantificado en la documentación.
- GPU recomendadas: el entrenamiento se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB); no se especifican otras GPU probadas.
- Cabe en GPU de consumo: sí, al menos en RTX 3090; no hay datos para tarjetas con menos VRAM.
- Opciones de despliegue: Transformers con `trust_remote_code=True`, la API de NeuralOps (`load_surgeried_model`, `load_pretrained_bert`); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el único dato disponible es el throughput de entrenamiento (34.782 tokens/s en RTX 3090); no se publica latencia ni throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hooshaai/bert-bam-umoe-sst2 | ~110 M (base) + ~55 MB de pesos de atención | No disponible (heredado de BERT-Base) | 88,88 % | MIT | Hugging Face, requiere `trust_remote_code` |
| google-bert/bert-base-uncased (profesor) | 110 M | 512 tokens (estándar de BERT-Base) | 91,63 % (según la model card) | Apache 2.0 | Hugging Face |
| Modelos BERT-Base ajustados en SST-2 de la comunidad | ~110 M | 512 tokens (habitual) | No disponible en la información proporcionada | Variable | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de atención subcuadrática o con modelos de clasificación de sentimiento más recientes.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza su comportamiento en otros idiomas aunque el tokenizador de BERT-Base sea multilingüe parcialmente.
- La precisión reportada (88,88 %) es inferior a la del profesor (91,63 %), por lo que existe una pérdida de rendimiento de unos 2,75 puntos porcentuales tras la destilación.
- El estudiante antes de la destilación tenía una precisión del 52,06 %, prácticamente aleatoria; el checkpoint publicado solo es utilizable en su versión destilada.
- El repositorio no incluye los pesos base completos: la carga depende de descargar `bert-base-uncased` y de ejecutar código remoto (`trust_remote_code=True`), lo que introduce una dependencia de red y un riesgo de seguridad en entornos de producción.
- La model card menciona dos organizaciones distintas en los ejemplos de código (`tahamajs` y `Hooshaai`); conviene verificar el identificador correcto antes de integrarlo.
- No se documentan sesgos conocidos, tasas de alucinación ni comportamiento fuera de la tarea SST-2; el modelo es un clasificador binario y no genera texto, por lo que el riesgo de alucinación se limita a etiquetas incorrectas.
- La licencia MIT permite uso comercial, pero el código remoto y la dependencia de `bert-base-uncased` (Apache 2.0) deben revisarse por separado.
- No hay información sobre cuantizaciones, latencia de inferencia ni despliegue con servidores de inferencia estándar (vLLM, TGI), lo que limita su uso directo en producción a gran escala.

## Enlaces

- Hugging Face: https://huggingface.co/Hooshaai/bert-bam-umoe-sst2
- Organización en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Blog de investigación: https://hooshaai.substack.com/
- Modelo base: https://huggingface.co/bert-base-uncased
