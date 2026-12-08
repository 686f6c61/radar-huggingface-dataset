# kjarni-ai/flan-t5-large

## Resumen

kjarni-ai/flan-t5-large es una réplica exacta de google/flan-t5-large, el modelo text-to-text de Google afinado con instrucciones sobre la colección Flan (más de 1.000 tareas). El autor, kjarni-ai, no modifica ni el modelo ni los pesos: los safetensors, la configuración y el tokenizer son idénticos byte a byte a la revisión `0613663d0d48ea86ba8cb3d7a44f0f65dc596a2a` del modelo original. El único cambio es el empaquetado: se eliminan las copias de pesos en PyTorch, TensorFlow y Flax, y se sustituye la model card por una orientada al runtime Kjarni.

La relevancia de esta ficha no está en el modelo en sí, sino en el ecosistema de despliegue: Kjarni es una librería nativa que ejecuta el modelo sin Python, sin PyTorch, sin ONNX Runtime y sin servidor, con bindings para CLI, Python, Rust, C#, C++ y Go. El modelo se descarga en el primer uso (unos 3,1 GB) y se emplea principalmente para traducción y generación text2text.

Arquitectura T5 encoder-decoder con 783.150.080 parámetros (aproximadamente 780 millones), licencia Apache 2.0 y soporte declarado de inglés, alemán y francés. El propio autor advierte que la calidad de traducción está muy por debajo de un modelo dedicado y recomienda opus-mt-en-de y opus-mt-de-en para el par inglés-alemán.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (T5), afinado con instrucciones (Flan) |
| Parametros totales | 783.150.080 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | en, de, fr (declarados); el modelo original soporta más idiomas vía instrucciones |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (sin copias PyTorch, TensorFlow ni Flax) |

## Arquitectura y entrenamiento

El modelo es T5 (Text-to-Text Transfer Transformer) en configuración large, con arquitectura encoder-decoder y alrededor de 780 millones de parámetros. Sobre esa base, Google aplicó un ajuste fino con instrucciones sobre la colección Flan, compuesta por más de 1.000 tareas formuladas como texto a texto. El resultado es un modelo que sigue instrucciones cortas del tipo "translate English to German:", "summarize:" o una pregunta directa, y responde siempre en texto.

Kjarni no aporta cambios arquitectónicos ni de entrenamiento: los pesos, la configuración y el tokenizer son idénticos al original. La innovación de este repositorio es puramente de empaquetado y despliegue: pesos en safetensors, ausencia de dependencias de frameworks de deep learning y ejecución mediante una librería nativa multiplataforma. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset Flan ni si hubo RLHF o DPO; la model card remite al paper arXiv:2210.11416 y a la model card original de Google.

## Capacidades

- Generación de texto text-to-text: recibe una instrucción y devuelve texto, sin chat multi-turno nativo.
- Traducción entre idiomas mediante instrucciones del tipo "translate English to German: ...". El autor la usa para en→de y en→fr.
- Resumen de texto mediante instrucciones "summarize:".
- Respuesta a preguntas formuladas como texto.
- Ejecución local sin Python, PyTorch, ONNX Runtime ni servidor, a través de la librería Kjarni.
- Bindings oficiales en CLI, Python, Rust, C#, C++ (C++23) y Go.
- Idiomas declarados en el repositorio: inglés, alemán y francés. El modelo original soporta más idiomas a través de instrucciones, pero no se garantiza su calidad en este empaquetado.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Traducción en→de y en→fr en aplicaciones de escritorio o embebidas: el modelo se integra mediante la librería nativa Kjarni y traduce frases cortas con una sola llamada, sin necesidad de desplegar un servidor de inferencia. Adecuado cuando se prioriza la ausencia de dependencias de Python por encima de la calidad máxima de traducción.
- Traducción por lotes en pipelines de datos: al ejecutarse localmente y sin runtime de Python, puede incorporarse a procesos ETL en Rust, Go o C++ para traducir campos de texto de forma reproducible y offline.
- Resumen de documentos cortos: mediante la instrucción "summarize:", útil para condensar párrafos en herramientas internas donde no se quiere enviar datos a la nube.
- Respuesta a preguntas sobre texto: formulando la pregunta junto al contexto en la misma entrada, el modelo devuelve una respuesta textual; válido para asistentes simples de documentación.
- Prototipado rápido de tareas text2text: al ser un modelo pequeño (unos 3,1 GB) y con licencia Apache 2.0, sirve para validar flujos de traducción o resumen antes de invertir en un modelo mayor o dedicado.
- Integración en aplicaciones de escritorio multiplataforma: los bindings de C#, C++ y Go permiten incrustar traducción y resumen en aplicaciones nativas sin empaquetar un intérprete de Python.
- Evaluación comparativa de runtimes: útil como referencia para medir el rendimiento de Kjarni frente a transformers con `generate` y 4 beams, ya que el autor indica que produce la misma salida en la frase de ejemplo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, BLEU ni similares, y remite al paper arXiv:2210.11416 y a la model card original de Google para evaluación y limitaciones. No se deben inferir cifras a partir de las del modelo original sin verificarlas en esas fuentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 783 millones de parámetros en fp32, los pesos ocupan aproximadamente 3,1 GB, que es también el tamaño del repositorio; en fp16 o bf16 bajaría a alrededor de 1,6 GB, aunque la información proporcionada no confirma qué precisión usa Kjarni.
- GPU recomendadas: no disponible. El modelo es lo bastante pequeño para ejecutarse en CPU en muchos escenarios, pero la model card no especifica requisitos de GPU ni latencias.
- ¿Cabe en GPU de consumo? Por tamaño (menos de 800 millones de parámetros) es plausible en tarjetas con 4-8 GB de VRAM, pero no se confirma en la documentación disponible.
- Opciones de despliegue: runtime nativo Kjarni (CLI, Python, Rust, C#, C++, Go) con descarga automática en el primer uso. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este empaquetado concreto.
- Latencia y throughput estimados: no disponibles. El autor solo indica que la salida coincide con transformers `generate` con 4 beams en la frase de ejemplo, sin cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| kjarni-ai/flan-t5-large | 783.150.080 | no disponible | en, de, fr | Apache 2.0 | Réplica de google/flan-t5-large; runtime nativo Kjarni |
| google/flan-t5-large | ~780 M | no disponible | multilingüe vía instrucciones | Apache 2.0 | Modelo original; requiere transformers/PyTorch |
| kjarni-ai/flan-t5-base | no disponible (aprox. un tercio del large según el autor) | no disponible | en, de, fr | Apache 2.0 (presumiblemente) | Menos preciso que el large según el autor |
| kjarni-ai/opus-mt-en-de | no disponible | no disponible | en→de | no disponible | Recomendado por el autor para en→de por mejor calidad |
| kjarni-ai/opus-mt-de-en | no disponible | no disponible | de→en | no disponible | Recomendado por el autor para de→en por mejor calidad |

## Limitaciones y advertencias

- Calidad de traducción limitada: el propio autor advierte que la calidad está muy por debajo de un modelo de traducción dedicado y que, para inglés-alemán, opus-mt-en-de y opus-mt-de-en son mejores.
- Frases cortas problemáticas: oraciones cortas pueden devolverse sin traducir o con errores, igual que en el modelo original.
- Idiomas: el repositorio declara en, de y fr. Aunque el modelo original soporta más idiomas, no se garantiza su calidad en este empaquetado y la model card no los evalúa.
- Sin chat multi-turno: es un modelo text2text, no un modelo conversacional; no mantiene historial ni estado entre llamadas.
- Riesgo de alucinación: como todo modelo generativo, puede producir contenido incorrecto o inventado, especialmente en tareas de resumen o respuesta a preguntas.
- Sesgos: no se documentan sesgos específicos en la información proporcionada; deben consultarse la model card original y el paper para las limitaciones conocidas de Flan-T5.
- Licencia: Apache 2.0 permite uso comercial, pero el autor aclara que Kjarni y este alojamiento no están afiliados ni respaldados por Google.
- Dependencia del runtime Kjarni: el valor añadido del repositorio es el empaquetado para Kjarni; fuera de ese runtime, el modelo es equivalente al original de Google y no aporta ventajas de despliegue.
- Sin datos de benchmarks ni de hardware en la documentación: no hay métricas publicadas para evaluar su rendimiento frente a alternativas en este repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/flan-t5-large
- Modelo original: https://huggingface.co/google/flan-t5-large
- Paper de Flan-T5: https://arxiv.org/abs/2210.11416
- Documentación de Kjarni: https://kjarni.ai
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Paquete Go de Kjarni: https://github.com/kjarni-ai/kjarni-go
- Modelo de traducción recomendado en→de: https://huggingface.co/kjarni-ai/opus-mt-en-de
- Modelo de traducción recomendado de→en: https://huggingface.co/kjarni-ai/opus-mt-de-en
- Versión base: https://huggingface.co/kjarni-ai/flan-t5-base
