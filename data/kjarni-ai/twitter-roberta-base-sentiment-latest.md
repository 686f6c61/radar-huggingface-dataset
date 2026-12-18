# kjarni-ai/twitter-roberta-base-sentiment-latest

## Resumen

`kjarni-ai/twitter-roberta-base-sentiment-latest` es un empaquetado del modelo `cardiffnlp/twitter-roberta-base-sentiment-latest`, un clasificador de sentimiento para textos cortos en inglés (publicaciones de redes sociales) que devuelve una de tres etiquetas: `negative`, `neutral` o `positive`. El modelo original lo desarrolla Cardiff NLP (Universidad de Cardiff) y se basa en RoBERTa-base (124,6 millones de parámetros) entrenado con unos 124 millones de tuits de 2018 a 2021 y ajustado con el benchmark TweetEval.

La aportación de `kjarni-ai` no es un nuevo entrenamiento, sino un reempaquetado: los pesos son idénticos bit a bit a los del `pytorch_model.bin` original, pero se almacenan en `safetensors`, se eliminan la capa pooler y el buffer `position_ids` (no usados en clasificación) y se añade un `tokenizer.json` generado a partir de `vocab.json` y `merges.txt`. El objetivo es ejecutar el modelo localmente mediante la librería nativa Kjarni (C#, Rust, Python, C++, Go) sin runtime de Python, servidor ni servicio en la nube.

Es relevante para desarrolladores que necesitan análisis de sentimiento de baja latencia y sin dependencias en aplicaciones de escritorio, móviles o backends no-Python, con un modelo pequeño (unos 500 MB en disco) que cabe en CPU y mantiene las puntuaciones del original con precisión de cuatro decimales en los ejemplos publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RoBERTa-base (transformer encoder, 12 capas) |
| Parámetros totales | 124.647.939 |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (RoBERTa-base estándar: 512 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (`en`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (repo de 0,5 GB) |
| Pipeline | `text-classification` |
| Librería | `kjarni` |
| Modelo base | `cardiffnlp/twitter-roberta-base-sentiment-latest` |
| Dataset de ajuste | `tweet_eval` |
| Etiquetas | `negative`, `neutral`, `positive` |

## Arquitectura y entrenamiento

El modelo es un RoBERTa-base estándar (encoder transformer de 12 capas, 124,6 M de parámetros) con una cabeza de clasificación de tres clases. El entrenamiento y el ajuste corresponden íntegramente a Cardiff NLP: preentrenamiento sobre aproximadamente 124 millones de tuits publicados entre 2018 y 2021, seguido de fine-tuning con el benchmark TweetEval para clasificación de sentimiento. La información proporcionada no detalla el número exacto de tokens de preentrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (en un clasificador supervisado no serían el mecanismo habitual).

El reempaquetado de `kjarni-ai` no modifica los pesos: cada tensor es bit a bit idéntico al `pytorch_model.bin` original. Los cambios son de formato y limpieza: conversión a `safetensors`, eliminación de la capa pooler y del buffer `position_ids` (no utilizados en clasificación), generación de `tokenizer.json` a partir de `vocab.json` y `merges.txt`, y reguardado de configuración y tokenizador con una versión más reciente de `transformers`. Los archivos siguen siendo cargables con `transformers`, y según el autor las puntuaciones de Kjarni coinciden con las del modelo original en `transformers` hasta cuatro decimales en los tres ejemplos de la model card.

## Capacidades

- Clasificación de sentimiento en tres clases (`negative`, `neutral`, `positive`) con puntuación de confianza por etiqueta.
- Diseñado específicamente para texto corto de redes sociales: maneja emojis, jerga y mensajes breves.
- Inferencia local sin runtime de Python ni servicio en la nube mediante la librería nativa Kjarni.
- Enlaces de integración para Python, Rust, C#, C++ (C++23) y Go, además de interfaz de línea de comandos (`kjarni classify`).
- No es un modelo generativo: no realiza generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe: no; solo inglés.

## Casos de uso

- Monitorización de marca en redes sociales: clasificar en tiempo real tuits y publicaciones cortas en inglés para detectar picos de sentimiento negativo y activar alertas, aprovechando que el modelo está ajustado sobre texto de Twitter con emojis y jerga.
- Atención al cliente: etiquetar automáticamente tickets, reseñas o mensajes breves de usuarios en inglés para enrutarlos por prioridad (por ejemplo, enviar los `negative` con alta confianza a un agente humano).
- Aplicaciones de escritorio o móviles sin backend: integrar el clasificador mediante las bindings nativas de Kjarni (C#, Rust, C++, Go) en apps que no pueden depender de Python ni de una API en la nube.
- Análisis de encuestas y formularios abiertos: procesar respuestas cortas en inglés y agregar la distribución de sentimiento por pregunta o segmento.
- Filtrado y moderación de contenido: usar la etiqueta `negative` con puntuación alta como señal complementaria para priorizar revisiones manuales en foros o comentarios.
- Pipelines de análisis de opinión sobre productos: clasificar reseñas cortas de tiendas o marketplaces en inglés para calcular puntuaciones agregadas de satisfacción por producto.
- Enriquecimiento de datasets: etiquetar corpus de texto social en inglés de forma local y reproducible, sin coste por llamada a API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta que, en los tres ejemplos de uso, las puntuaciones de Kjarni coinciden con las del modelo original en `transformers` hasta cuatro decimales; no se incluyen métricas como accuracy o F1 sobre TweetEval.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 124,6 M de parámetros en fp32 serían aproximadamente 0,5 GB de pesos, y menos en fp16 o int8 (estimación basada en el tamaño del repo, 0,5 GB).
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es sobrada, y el modelo también está pensado para CPU (los ejemplos de la model card se ejecutan en `Device: Cpu`).
- Cabe en GPU consumer: sí, con margen amplio, dado el tamaño del modelo.
- Opciones de despliegue: librería nativa Kjarni (CLI, Python, Rust, C#, C++, Go) y `transformers` (los archivos son compatibles). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles. Los ejemplos muestran inferencia en CPU con resultados inmediatos, pero sin cifras de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kjarni-ai/twitter-roberta-base-sentiment-latest` | 124,6 M | no disponible | Sentimiento 3 clases (inglés, texto social) | CC-BY-4.0 | Hugging Face, librería Kjarni y `transformers` |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` (original) | 124,6 M | no disponible | Sentimiento 3 clases (inglés, texto social) | CC-BY-4.0 | Hugging Face, `transformers` |
| `cardiffnlp/twitter-roberta-base-sentiment` (versión anterior) | 124,6 M | no disponible | Sentimiento 3 clases (inglés, texto social) | no disponible en la información | Hugging Face |
| `cardiffnlp/twitter-roberta-base-sentiment-latest` frente a alternativas de otros tamaños | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa más directa es con el modelo original de Cardiff NLP: mismos pesos, misma licencia y mismas etiquetas; la diferencia es el formato (`safetensors` en lugar de `pytorch_model.bin`), la eliminación de capas no usadas y el soporte nativo en Kjarni para varios lenguajes sin Python. No se dispone de datos de benchmarks para comparar el rendimiento frente a otros clasificadores de sentimiento.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado para otros idiomas.
- Dominio restringido a texto social corto: el rendimiento en textos largos, formales o de otros dominios (legal, médico, técnico) no está garantizado.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos ambiguos, irónicos o sarcásticos, frecuentes en redes sociales.
- Sesgos: al entrenarse con tuits de 2018-2021, puede heredar sesgos de ese corpus (temas, jerga y distribución temporal); la información proporcionada no detalla auditorías de sesgo.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es obligatorio acreditar a Cardiff NLP como autor del modelo y del entrenamiento.
- El reempaquetado elimina la capa pooler y el buffer `position_ids`; si se necesita la salida del pooler (por ejemplo, para embeddings), hay que usar el modelo original.
- Versión mínima probada de Kjarni: 0.8.9; el modelo se descarga en el primer uso (unos 500 MB).
- No se proporcionan métricas de evaluación ni latencias, por lo que cualquier decisión de producción debería validarse con un conjunto propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/twitter-roberta-base-sentiment-latest
- Modelo original: https://huggingface.co/cardiffnlp/twitter-roberta-base-sentiment-latest
- Guía de análisis de sentimiento en C#: https://kjarni.ai/blog/sentimentanalysis/
- Documentación de Kjarni: https://kjarni.ai
- Instalación de Kjarni: https://kjarni.ai/install.sh (Windows: https://kjarni.ai/install.ps1)
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Ejemplos de Kjarni: https://github.com/kjarni-ai/kjarni-examples
- Ejemplo de análisis de sentimiento en C#: https://github.com/kjarni-ai/kjarni-examples/tree/main/sentiment-analysis-csharp
- Librería Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Benchmark TweetEval: https://github.com/cardiffnlp/tweeteval
- TimeLMs: https://github.com/cardiffnlp/timelms
- TweetNLP: https://github.com/cardiffnlp/tweetnlp (enlace truncado en la información proporcionada)
- Transformers: https://github.com/huggingface/transformers
