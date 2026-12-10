# kjarni-ai/opus-mt-zh-en

## Resumen

`kjarni-ai/opus-mt-zh-en` es un reempaquetado del modelo de traducción automática `Helsinki-NLP/opus-mt-zh-en`, desarrollado originalmente por el Language Technology Research Group de la Universidad de Helsinki dentro del proyecto OPUS-MT. El modelo traduce de chino a inglés y está pensado para ejecutarse de forma local mediante Kjarni, una biblioteca nativa que no requiere entorno Python, servidor ni servicio en la nube. El repositorio lo publica `kjarni-ai`, que no está afiliado a la Universidad de Helsinki.

Se trata de un transformer encoder-decoder de arquitectura Marian, con 78.008.297 parámetros totales y un peso de repositorio de aproximadamente 0,3 GB. La ventana de contexto y el número de tokens de entrenamiento no están disponibles en la información proporcionada. La relevancia de esta ficha radica en que ofrece una vía práctica para integrar traducción zh-en en aplicaciones nativas (Rust, C++, Go, C#, Python) sin depender de un runtime de Python, manteniendo los pesos originales sin modificaciones.

El autor declara que los pesos de traducción son idénticos a los del modelo base y que solo cambia el empaquetado: los pesos se almacenan en safetensors con el embedding compartido guardado una sola vez, y los dos tokenizadores SentencePiece se convierten en un único `tokenizer.json`. En 10 frases de prueba, la salida en CPU y GPU coincide palabra por palabra con transformers ejecutando el modelo original, tanto con beam search propio del modelo como con decodificación greedy.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder Marian |
| Parametros totales | 78.008.297 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Libreria | kjarni |
| Pipeline | translation |
| Modelo base | Helsinki-NLP/opus-mt-zh-en |
| Version minima de Kjarni | 0.8.9 |

## Arquitectura y entrenamiento

El modelo es un transformer encoder-decoder de la familia Marian, la arquitectura empleada por los modelos OPUS-MT de la Universidad de Helsinki. Consta de 78.008.297 parámetros y se distribuye en safetensors. El reempaquetado de Kjarni mantiene los pesos sin cambios y unifica los dos tokenizadores SentencePiece originales en un único `tokenizer.json`, además de almacenar el embedding compartido una sola vez en lugar de duplicarlo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio empaquetado nativo. Para datos de entrenamiento, benchmarks y limitaciones, el autor remite a la model card original de `Helsinki-NLP/opus-mt-zh-en`.

## Capacidades

- Traducción de texto de chino a inglés en una única dirección.
- Ejecución local sin runtime de Python, servidor ni servicio en la nube.
- Soporte de beam search propio del modelo y decodificación greedy.
- Integración mediante CLI y bibliotecas en Python, Rust, C# (C++23) y Go.
- Salida verificada como idéntica a transformers en 10 frases de prueba, en CPU y GPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías escritas en chino a inglés dentro de una aplicación de escritorio nativa, sin necesidad de desplegar un servicio de traducción externo.
- Localización de interfaces de usuario: integrado mediante la biblioteca Kjarni en una aplicación Rust o C++, permite traducir cadenas de texto zh-en en tiempo de ejecución con una dependencia mínima.
- Procesamiento por lotes en pipelines de datos: la CLI `kjarni translate` permite traducir corpus de texto chino a inglés de forma local, adecuado para equipos que no pueden enviar datos a servicios en la nube por motivos de privacidad.
- Herramientas de escritorio multiplataforma: al ofrecer enlaces para C#, Go, Python y C++, el modelo encaja en utilidades de traducción integradas en el sistema operativo sin requerir Python.
- Traducción en entornos con recursos limitados: con un repositorio de 0,3 GB y 78 millones de parámetros, es viable en máquinas modestas donde un modelo mayor no cabría.
- Preprocesamiento para búsqueda o análisis: traducir consultas o documentos chinos a inglés antes de indexarlos en un motor de búsqueda o pipeline de análisis de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica únicamente que, en 10 frases de prueba, la salida coincide palabra por palabra con transformers ejecutando el modelo original, tanto en CPU como en GPU, con beam search y con decodificación greedy. No se proporcionan cifras de BLEU, METEOR ni latencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 78 millones de parámetros y pesos en safetensors, el modelo ocupa aproximadamente 0,3 GB, por lo que cabría en GPUs de consumo con holgura.
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU de consumo moderna sería suficiente, aunque el autor no especifica modelos concretos.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (0,3 GB), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: Kjarni (CLI, Python, Rust, C#, C++23, Go), versión 0.8.9 o superior. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| kjarni-ai/opus-mt-zh-en | 78.008.297 | no disponible | CC BY 4.0 | Hugging Face, via Kjarni |
| Helsinki-NLP/opus-mt-zh-en | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, transformers |
| kjarni-ai/opus-mt-en-zh | no disponible en la informacion | no disponible | no disponible en la informacion | Hugging Face, via Kjarni |

La comparativa se limita a los modelos mencionados en la información proporcionada. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias

- El modelo traduce únicamente de chino a inglés; para la dirección inversa debe usarse `opus-mt-en-zh`.
- No es un modelo nuevo: los pesos son los del modelo original de Helsinki-NLP, por lo que hereda sus sesgos y limitaciones, que no se detallan en la información disponible.
- Riesgo de alucinación y errores de traducción: no cuantificado en la información proporcionada.
- Limitaciones de contexto e idioma: solo se soportan zh y en; la longitud de contexto no está disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero deben respetarse los términos de la licencia.
- El repositorio no está afiliado ni respaldado por la Universidad de Helsinki; la atribución del modelo y su entrenamiento corresponde al grupo original.
- Requiere Kjarni 0.8.9 o superior; no se documenta compatibilidad con otros runtimes.
- No se dispone de información sobre cuantizaciones ni sobre latencia en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/kjarni-ai/opus-mt-zh-en
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-zh-en
- Modelo en dirección inversa: https://huggingface.co/kjarni-ai/opus-mt-en-zh
- Documentación de Kjarni: https://kjarni.ai
- Instalador de Kjarni: https://kjarni.ai/install.sh
- Instalador para Windows: https://kjarni.ai/install.ps1
- Repositorio de Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- README de instalación: https://github.com/kjarni-ai/kjarni#install
- Paquete Go: https://github.com/kjarni-ai/kjarni-go
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper OPUS-MT (EAMT 2020): no disponible como enlace directo en la informacion proporcionada
