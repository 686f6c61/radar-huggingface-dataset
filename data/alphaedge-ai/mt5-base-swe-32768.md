# alphaedge-ai/mt5-base-swe-32768

## Resumen

mt5-base-swe-32768 es una variante "trimmed" (podada) de google/mt5-base, publicada por alphaedge-ai, especializada en sueco (código de idioma `sv`). El proceso de trimming reduce el vocabulario original de 250.112 tokens a 32.768, lo que elimina el 86,90 % de las entradas y recorta el modelo de 582.401.280 parámetros a 248.560.896 (un 57,32 % menos). Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

La motivación es práctica: un modelo mT5 con vocabulario reducido ocupa menos memoria y debería rendir de forma similar en sueco, a costa de perder cobertura en otros idiomas cuyos tokens se han eliminado. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita un idioma concreto, y sirve como ejemplo reproducible del método de trimming aplicado a modelos multilingües.

El modelo se distribuye en formato safetensors con la librería transformers, bajo licencia Apache 2.0, y está etiquetado con el pipeline `fill-mask` y `text2text-generation`. El repositorio ocupa 2,0 GB en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5), vocabulario reducido por trimming |
| Parametros totales | 248.560.896 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | sueco (`sv`); puede degradarse en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 32.768 tokens (original: 250.112) |
| Modelo base | google/mt5-base |
| Relacion con el base | quantized (trimmming de vocabulario) |
| Tamano del repo | 2,0 GB |
| Libreria | transformers |
| Pipeline | fill-mask / text2text-generation |

## Arquitectura y entrenamiento

La arquitectura es la de mT5: un transformer encoder-decoder con atención completa, preentrenado originalmente con el objetivo span-corruption (MLM de spans) sobre el corpus mC4 multilingüe. Este modelo no se ha reentrenado; es una poda de vocabulario del checkpoint google/mt5-base. El vocabulario se reduce de 250.112 a 32.768 tokens seleccionando los más frecuentes en sueco mediante el método de trimming documentado por Hugging Face.

El proceso de selección se hizo minando 200.000 textos del dataset lbourdois/fineweb-2-trimming. Se conservan los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, de modo que el modelo mantiene la capacidad de representar caracteres no vistos y de operar con los objetivos de span-corruption. No se reporta RLHF, DPO ni ajuste fino adicional; el modelo hereda el estado del checkpoint base tras la poda.

La innovación técnica es exclusivamente el trimming: al eliminar el 86,90 % del vocabulario, las matrices de embedding y de salida se reducen drásticamente, lo que explica el 57,32 % de reducción total de parámetros y un menor consumo de memoria en inferencia. El coste es que los tokens eliminados dejan de estar representados y el rendimiento fuera del sueco puede degradarse.

## Capacidades

- Generación de texto en sueco mediante el esquema encoder-decoder de mT5.
- Relleno de máscaras (fill-mask) y reconstrucción de spans con tokens centinela `<extra_id_N>`.
- Tareas text-to-text: resumen, traducción, respuesta a preguntas y parafraseo, siempre que se formulen como secuencias entrada-salida.
- Representación de caracteres no vistos gracias a los 256 tokens de byte fallback.
- Capacidad multilingüe residual: el modelo conserva la arquitectura mT5, pero el vocabulario podado está optimizado para sueco, por lo que el rendimiento en otros idiomas no está garantizado.
- No dispone de tool calling, function calling, modo de razonamiento explícito, visión ni audio.

## Casos de uso

- Relleno de texto en sueco: usar el pipeline `fill-mask` para completar huecos en frases suecas en tareas de asistencia de escritura o corrección, aprovechando el vocabulario reducido para menor huella de memoria.
- Resumen de documentos en sueco: formular la tarea como text-to-text con el prefijo adecuado y obtener resúmenes de noticias o informes con un modelo de 248 M de parámetros desplegable en hardware modesto.
- Traducción sueco-inglés o entre idiomas con vocabulario compartido: aunque el vocabulario está optimizado para sueco, mT5 conserva la arquitectura multilingüe y puede usarse para traducción si los tokens del idioma destino no fueron eliminados.
- Respuesta a preguntas extractiva en sueco: entrenar o ajustar el modelo sobre datasets de QA en sueco y desplegarlo en entornos con VRAM limitada donde un mT5 completo no cabría.
- Generación de datos sintéticos en sueco: usar el modelo para aumentar datasets de entrenamiento con paráfrasis o continuaciones, reduciendo el coste computacional frente al modelo base.
- Prototipado e investigación sobre trimming: servir como referencia reproducible para estudiar el impacto de la reducción de vocabulario en el rendimiento, comparando directamente con google/mt5-base.
- Clasificación y etiquetado de texto en sueco: aprovechar las representaciones del encoder para tareas downstream con cabezas ligeras, con un coste de memoria menor que el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadísticas de tamaño (vocabulario y parámetros) y afirma que el modelo "debería rendir de forma similar" al original en sueco, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB para los pesos (248,5 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, entre 1,5 y 2 GB.
- VRAM estimada en fp16/bf16: alrededor de 0,5 GB de pesos, con un total práctico de 1 a 1,5 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en CPU.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con al menos 4 GB de VRAM.
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), y en principio vLLM, TGI o llama.cpp si se convierte a GGUF, aunque el autor no documenta estas rutas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-swe-32768 | 248,6 M | 32.768 | no disponible | Apache 2.0 | Hugging Face |
| google/mt5-base | 582,4 M | 250.112 | 512 tokens (configuración estándar de mT5) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300 M aprox. | 250.112 | 512 tokens | Apache 2.0 | Hugging Face |

El modelo trimmed reduce parámetros y vocabulario frente a google/mt5-base, con la contrapartida de menor cobertura multilingüe. Frente a google/mt5-small, tiene menos parámetros totales (248,6 M frente a unos 300 M) pero un vocabulario mucho más pequeño, lo que puede afectar a la calidad de representación en idiomas distintos del sueco.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del corpus mC4 original de mT5; no se documenta ningún análisis de sesgo específico.
- Riesgo de alucinación: como todo modelo generativo encoder-decoder, puede producir texto plausible pero incorrecto; no se han publicado evaluaciones de fidelidad.
- Limitaciones de idioma: el vocabulario está optimizado para sueco; tokens de otros idiomas fueron eliminados, por lo que el rendimiento fuera del sueco puede degradarse notablemente.
- Longitud de contexto: no se especifica en la información disponible; mT5 estándar usa 512 tokens, pero no se confirma para esta variante.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveat para producción: el modelo tiene solo 15 descargas y 0 likes, sin benchmarks publicados; se recomienda validar su rendimiento en la tarea concreta antes de desplegarlo.
- El pipeline declarado es `fill-mask`, pero la arquitectura mT5 es encoder-decoder; conviene verificar el uso correcto con AutoModel/AutoTokenizer y el objetivo adecuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-swe-32768
- Modelo base google/mt5-base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
