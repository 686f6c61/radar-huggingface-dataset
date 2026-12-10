# kjarni-ai/opus-mt-en-es

## Resumen

opus-mt-en-es empaquetado por kjarni-ai es una distribución del modelo de traducción automática Helsinki-NLP/opus-mt-en-es, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki. El modelo traduce texto de inglés a español y se distribuye ahora como un artefacto listo para ejecutarse localmente mediante la librería Kjarni, sin necesidad de un entorno Python, servidor ni servicio en la nube.

Se trata de un transformer encoder-decoder de la familia Marian, con 78.008.297 parámetros totales y un tamaño de repositorio de 0,3 GB. No es un modelo nuevo: los pesos de traducción son idénticos a los del modelo original. Lo que cambia es el empaquetado. Los pesos se almacenan en safetensors con el embedding compartido guardado una sola vez en lugar de duplicado, y los dos tokenizadores SentencePiece originales se convierten en un único fichero tokenizer.json.

La relevancia de esta ficha radica en que ofrece una vía de despliegue nativo (Rust, Python, C#, C++, Go y línea de comandos) para un modelo de traducción consolidado, con licencia Apache 2.0 y una huella de disco reducida. Según el autor, en 11 frases de prueba la salida en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search propio del modelo como con decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Marian) |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder de la familia Marian, la base técnica del proyecto OPUS-MT presentado por Tiedemann y Thottingal en EAMT 2020. El modelo traduce una única dirección, de inglés a español; para la dirección inversa existe un modelo separado, opus-mt-es-en. El repositorio empaquetado no documenta detalles adicionales sobre el entrenamiento, la composición del dataset ni el número de tokens utilizados, y remite a la model card original de Helsinki-NLP para esa información.

La innovación de este empaquetado es de ingeniería de distribución, no de modelado. Se conservan los pesos sin cambios, se elimina la duplicación del embedding compartido en el almacenamiento safetensors y se unifican los dos tokenizadores SentencePiece en un solo tokenizer.json. El modelo se ejecuta a través de la librería Kjarni, que expone bindings nativos para varios lenguajes y permite inferencia en CPU y GPU sin runtime de Python. La versión mínima requerida de Kjarni es la 0.8.9.

## Capacidades

- Traducción de texto de inglés a español, una sola dirección por modelo.
- Ejecución local sin servidor ni servicio en la nube, mediante librería nativa.
- Interfaz de línea de comandos con el comando `kjarni translate`.
- APIs en Python, Rust, C# (paquete NuGet Kjarni), C++ (C++23) y Go.
- Decodificación con beam search propio del modelo y con decodificación greedy.
- Inferencia en CPU y en GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir guías y manuales de inglés a español dentro de un pipeline local, sin enviar contenido a servicios externos, lo que resulta adecuado para material con información sensible o sujeta a confidencialidad.
- Localización de interfaces de usuario: integrado en el backend de una aplicación mediante los bindings de Rust o Go, permite traducir cadenas y mensajes de la interfaz al español en tiempo de compilación o de ejecución, con una huella de 300 MB que cabe en el propio servidor de aplicación.
- Traducción de correos y comunicaciones internas: un script de línea de comandos con `kjarni translate` puede procesar lotes de mensajes en inglés y generar versiones en español, útil en organizaciones con equipos mixtos.
- Preprocesamiento de datasets: en proyectos de investigación que necesitan corpus paralelos inglés-español, el modelo sirve para generar traducciones de referencia o aumentar datos, ejecutándose en CPU sin dependencias de Python.
- Traducción en aplicaciones de escritorio o móviles empaquetadas: al no requerir servidor ni runtime de Python, el modelo puede embeberse en aplicaciones nativas mediante los bindings de C#, C++ o Go, ofreciendo traducción sin conexión.
- Integración en herramientas de soporte al cliente: para responder a usuarios hispanohablantes a partir de contenido fuente en inglés, el modelo puede traducir respuestas o artículos de ayuda en el propio servidor, con latencia baja por su tamaño reducido.
- Traducción de contenido editorial y blogs: un proceso batch puede traducir artículos completos de inglés a español y dejarlos listos para revisión humana, aprovechando la ejecución local para controlar costes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente indica que, en 11 frases de prueba, la salida en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, con beam search y con decodificación greedy. No se aportan métricas BLEU, METEOR ni comparaciones cuantitativas con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 78 millones de parámetros y pesos safetensors, el modelo ocupa aproximadamente 0,3 GB en disco, por lo que la memoria necesaria en inferencia es del orden de unos pocos cientos de megabytes.
- GPU recomendadas: no se especifican modelos concretos; el autor confirma ejecución en GPU además de CPU.
- Cabe en GPU de consumo: sí, por su tamaño reducido (78 millones de parámetros) es compatible con GPUs de consumo convencionales, aunque no se detallan modelos concretos.
- Opciones de despliegue: librería Kjarni (versión 0.8.9 o superior) con bindings para Python, Rust, C#, C++, Go y línea de comandos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Empaquetado |
|---|---|---|---|---|---|
| kjarni-ai/opus-mt-en-es | 78.008.297 | no disponible | en, es | Apache 2.0 | safetensors, librería Kjarni nativa |
| Helsinki-NLP/opus-mt-en-es | no disponible en esta ficha | no disponible | en, es | Apache 2.0 | transformers (PyTorch) |
| kjarni-ai/opus-mt-es-en | no disponible en esta ficha | no disponible | es, en | Apache 2.0 | safetensors, librería Kjarni nativa |

La comparación principal es con el modelo original de Helsinki-NLP, del que este empaquetado deriva y cuyos pesos son idénticos; la diferencia está en el formato de distribución y en la vía de ejecución. La alternativa de dirección inversa (opus-mt-es-en) cubre el par español-inglés. No se dispone de datos de benchmarks para comparar el rendimiento de traducción con otros sistemas.

## Limitaciones y advertencias

- El modelo traduce únicamente de inglés a español; no cubre otras direcciones ni otros pares de idiomas.
- No es un modelo nuevo: los pesos son los del modelo original de Helsinki-NLP, con las mismas limitaciones y sesgos que este pueda tener, que no se detallan en la información disponible.
- Riesgo de alucinación y de traducciones incorrectas en textos especializados, ambiguos o con terminología técnica; no se documentan evaluaciones de calidad en esta ficha.
- No se especifica la longitud máxima de contexto ni el comportamiento con entradas largas.
- Requiere Kjarni 0.8.9 o superior; no se documenta compatibilidad con otros runtimes de inferencia.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el autor indica que Kjarni y este empaquetado no están afiliados ni respaldados por la Universidad de Helsinki.
- Para datos de entrenamiento, benchmarks y limitaciones detalladas, se remite a la model card original del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-en-es
- Modelo base original: https://huggingface.co/Helsinki-NLP/opus-mt-en-es
- Modelo de dirección inversa: https://huggingface.co/kjarni-ai/opus-mt-es-en
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Bindings de Go: https://github.com/kjarni-ai/kjarni-go
- transformers: https://github.com/huggingface/transformers
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
