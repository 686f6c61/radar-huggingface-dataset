# antoniopelusi/quark

## Resumen

Quark es el identificador de Hugging Face con el que se publica CAST (Character-Awaiting Small Transformer), un modelo de lenguaje base en inglés de 105.426.432 parámetros entrenado desde cero por antoniopelusi sobre el dataset propio CAST-dataset. Se trata de un transformer decoder-only de arquitectura GPT-NeoX con 14 capas, tamaño oculto de 768, 12 cabezas de atención, RoPE y embeddings atados, pensado como base sin identidad que se especializa posteriormente mediante fine-tuning en personajes concretos.

El modelo resuelve un caso de uso muy específico: servir como punto de partida ligero para conversaciones de rol y prototipado de chat en entornos con recursos mínimos. Su contexto es de solo 1.472 tokens y su vocabulario de 8.192 tokens BPE a nivel de byte, con plantilla ChatML y tokens especiales `pad`, inicio y fin de turno. La relevancia actual radica en que demuestra que un SLM de este tamaño puede entrenarse íntegramente desde cero, distribuirse en GGUF de 224 MB en F16 (y 64 MB en Q4_0 por personaje) y ejecutarse en el navegador o vía Ollama sin GPU dedicada.

La ficha corresponde al repositorio `antoniopelusi/quark`, que aloja el modelo base CAST en F16 junto con nueve variantes de personaje cuantizadas a Q4_0 (`beethoven`, `caesar`, `cleopatra`, `hermione`, `martin_luther_king`, `newton`, `socrates`, `spartacus`, `voldemort`). El modelo base se publica bajo Apache 2.0, mientras que las variantes de personaje pasan a CC BY-NC 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, GPT-NeoX (Pre-LayerNorm, RoPE, embeddings atados) |
| Parametros totales | 105.426.432 (el recuento de tensores en GGUF es mayor por sesgos a cero y embeddings duplicados) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.472 tokens |
| Tipos de cuantizacion | F16 (base, 224 MB) y Q4_0 por bloques de 32 valores con una escala por bloque (variantes de personaje, ~64 MB cada una) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 para el base; CC BY-NC 4.0 para los nueve modelos de personaje |
| Formato de pesos | GGUF (F16 y Q4_0); el repositorio también incluye `Modelfile` para Ollama |

Detalles adicionales de arquitectura: 14 capas, hidden size de 768, 12 cabezas de atención con head size de 64, feed-forward con activación GELU y expansión de 4 × hidden size. En F16 las matrices están en float16 y el resto de parámetros en float32; en Q4_0 las LayerNorm y los sesgos quedan en float32.

## Arquitectura y entrenamiento

CAST es un transformer decoder-only denso con arquitectura GPT-NeoX. Usa Pre-LayerNorm, embeddings posicionales rotatorios (RoPE), embeddings de entrada y salida atados y un feed-forward GELU de 4 × 768. El vocabulario es de 8.192 tokens BPE a nivel de byte e incluye los tokens especiales `pad`, `im_start` e `im_end`, que definen una plantilla ChatML: `<|im_start|>rol`, salto de línea, mensaje, `<|im_end|>`, salto de línea. El modelo predice el siguiente token de la conversación y detiene la generación al emitir `im_end`.

El entrenamiento se realizó desde cero en dos etapas sobre CAST-dataset: la primera sobre texto, relatos y algunas conversaciones; la segunda mayoritariamente sobre conversaciones con una pequeña repetición de texto e historias para mitigar el olvido catastrófico. La pérdida de validación fue de 2,113 al final de la etapa 1 y 2,164 al final de la etapa 2 (perplejidad aproximada de 8,7). El modelo se distribuye con la plantilla de chat y el token de parada dentro del archivo GGUF, y al ser de arquitectura GPT-NeoX es compatible tanto con llama.cpp como con Ollama.

En el repositorio se incluyen las variables de investigación del autor: el código de entrenamiento y el registro completo (`training.log`) están en el repositorio de GitHub. Las nueve variantes de personaje se obtuvieron mediante fine-tuning en precisión completa del modelo base sobre los ficheros de personaje de CAST-dataset y se guardaron directamente en Q4_0.

## Capacidades

- Generación de texto en inglés en formato conversacional multi-turno mediante plantilla ChatML.
- Predicción de siguiente token con parada automática al emitir el token `im_end`.
- Capacidad de encarnar roles y personajes: el base no tiene identidad fija y las nueve variantes aportan personalidades definidas.
- Diálogo y respuestas breves de estilo conversacional; no dispone de modo de razonamiento ni de trazas de pensamiento.
- No se ha publicado soporte de tool calling ni de function calling.
- No se ha publicado soporte de agentes, planificación multi-paso ni uso de herramientas.
- Solo inglés; el vocabulario BPE a nivel de byte puede representar otros textos, pero el entrenamiento está orientado a inglés.
- No incluye visión, audio ni modalidades adicionales.

## Casos de uso

- Demostración interactiva en el navegador: con 224 MB en F16 y 64 MB por personaje en Q4_0, el modelo se ejecuta íntegramente en cliente mediante WebAssembly, como muestra la demo del autor, sin servidor ni API.
- Prototipado rápido de chatbots de rol: partiendo del base CAST o de una de las nueve variantes de personaje, permite validar interfaces conversacionales antes de pasar a modelos mayores.
- Fine-tuning de personajes concretos en entornos académicos: su tamaño de 105 M de parámetros y su contexto de 1.472 tokens hacen viable reentrenar o adaptar el modelo con una única GPU de consumo en cuestión de horas.
- Aplicaciones de borde y embebidas: empaquetado en GGUF y Q4_0, el modelo cabe en entornos con menos de 100 MB de pesos y puede ejecutarse sobre CPU sin GPU dedicada vía llama.cpp u Ollama.
- Generación de diálogo corto en videojuegos y ficción interactiva: la plantilla ChatML y la parada por token `im_end` simplifican la integración en bucles de conversación con intervenciones de pocas líneas.
- Investigación sobre entrenamiento desde cero en SLM: el repositorio publica código y `training.log`, de forma que sirve como referencia reproducible de un entrenamiento completo en dos etapas con curvas de pérdida documentadas.
- Experimentos de destilación y evaluación de cuantización: comparar F16 frente a Q4_0 en el mismo modelo base permite medir el impacto de la cuantización en un SLM con pérdida de validación conocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo de rendimiento publicado es la pérdida de validación de CAST-dataset: 2,113 al final de la etapa 1 y 2,164 al final de la etapa 2, con una perplejidad aproximada de 8,7.

## Requisitos de hardware

- Modelo base F16: 224 MB de pesos; con la sobrecarga de contexto y KV cache para 1.472 tokens el consumo de memoria es inferior a 1 GB, por lo que cabe en cualquier CPU moderna y en GPUs de consumo de gama baja.
- Variantes de personaje Q4_0: aproximadamente 64 MB por fichero, inferencia totalmente viable en CPU y en dispositivos con memoria muy limitada.
- GPU recomendadas: no hay requisitos publicados; por tamaño, cualquier GPU de consumo (incluso integradas con más de 1 GB de memoria disponible) es suficiente y no se necesita A100, H100 ni RTX 4090 para el modelo base.
- Opciones de despliegue: Ollama (`ollama run antoniopelusi/cast` y los tags de personaje), llama.cpp por ser formato GGUF con arquitectura GPT-NeoX, y ejecución en navegador vía WebAssembly en la demo oficial del autor.
- vLLM y TGI: no se documenta compatibilidad con ellas en la información disponible.
- Latencia y throughput estimados: no disponibles; solo se conoce que el modelo se ejecuta en el navegador en la demo del autor, sin cifras publicadas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| CAST (este modelo) | 105.426.432 | 1.472 tokens | Inglés | Apache 2.0 (base); CC BY-NC 4.0 (personajes) | Entrenado desde cero, GGUF F16 y Q4_0, plantilla ChatML |
| Alternativas de SLMs alrededor de 100 M | No disponible | No disponible | No disponible | No disponible | No se han proporcionado datos de modelos comparables en la información disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables que permitan una comparativa rigurosa.

## Limitaciones y advertencias

- Ventana de contexto muy reducida (1.472 tokens): no apta para documentos largos, RAG con contexto extenso ni conversaciones prolongadas sin truncado.
- Vocabulario de solo 8.192 tokens: más tokens por palabra que vocabularios modernos, lo que encarece en tokens cualquier texto.
- Modelo entrenado desde cero con 105 M de parámetros: la capacidad factual es limitada y el riesgo de alucinación es alto en preguntas de conocimiento del mundo.
- Solo inglés: no se ha entrenado para otros idiomas, aunque el BPE a nivel de byte represente caracteres no ingleses.
- Sesgos: no se documentan análisis de sesgos; el dataset es propio y de procedencia no detallada, y los personajes históricos y de ficción pueden arrastrar estereotipos propios del material de entrenamiento.
- Restricción de licencia: el base es Apache 2.0, pero las nueve variantes de personaje son CC BY-NC 4.0 y no admiten uso comercial, porque parte de sus datos de entrenamiento tiene esa restricción.
- La model card lleva la etiqueta "character-awaiting" y el modelo base no tiene identidad: sin plantilla ChatML correcta o sin fine-tuning, las respuestas pueden degradarse.
- El recuento de parámetros en herramientas que inspeccionan GGUF es mayor que 105.426.432, por sesgos de atención y feed-forward almacenados a cero y por el embedding atado duplicado; no debe inferirse tamaño de modelo a partir de ese recuento.
- La etiqueta de parámetros en el repositorio no está verificada por el revisor, aunque la model card detalla el desglose de arquitectura.
- En producción, el modelo no ofrece tool calling ni función de agente: cualquier requisito de automatización con herramientas exigiría un modelo mayor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/antoniopelusi/quark
- Demo de chat en el navegador: https://antoniopelusi.github.io/cast/
- Dataset CAST-dataset: https://huggingface.co/datasets/antoniopelusi/cast-dataset
- Código de entrenamiento y registro completo: https://github.com/antoniopelusi/cast
- Licencia CC BY-NC 4.0 de los modelos de personaje: https://creativecommons.org/licenses/by-nc/4.0/
