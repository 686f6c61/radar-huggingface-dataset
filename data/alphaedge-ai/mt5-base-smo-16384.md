# alphaedge-ai/mt5-base-smo-16384

## Resumen

mt5-base-smo-16384 es una version recortada (trimmed) de google/mt5-base optimizada para el idioma samoano. Lo publica el usuario alphaedge-ai en Hugging Face y se obtiene mediante reduccion del vocabulario: el vocabulario original de mT5 (250.112 tokens) se reduce a 16.384 tokens, lo que disminuye el numero de parametros del modelo de 582.401.280 a 223.395.072 (un 61,64 % menos) y el peso en disco hasta aproximadamente 0,9 GB.

El modelo conserva la arquitectura transformer encoder-decoder de mT5 y los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, pero elimina los tokens poco frecuentes en samoano. La reduccion del vocabulario afecta a la matriz de embeddings y a la capa de salida, que son las que concentran la mayor parte de los parametros en mT5.

Es relevante porque permite desplegar un modelo multilingue de la familia mT5 en entornos con recursos limitados para tareas de generacion de texto y fill-mask en samoano, con una huella de memoria mucho menor que el modelo base. La contrapartida es que el rendimiento en otros idiomas se degrada al haberse eliminado sus tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el recorte es de vocabulario, no de precision) |
| Idiomas soportados | samoano (codigo `sm`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo deriva de google/mt5-base, un transformer encoder-decoder preentrenado de forma masiva y multilingue con un objetivo de denoising tipo span-corruption (paper arXiv:2010.11934). Sobre esa base, el proceso de trimming reduce el vocabulario de 250.112 a 16.384 tokens seleccionando los tokens mas frecuentes en samoano a partir de 106.185 textos del dataset lbourdois/fineweb-2-trimming.

No se ha realizado un reentrenamiento completo: el recorte afecta a la matriz de embeddings y a la capa de proyeccion de salida, que se recortan a las filas correspondientes a los tokens conservados. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, necesarios para el objetivo de denoising de mT5. No se dispone de informacion sobre datos de RLHF, DPO ni ajuste fino posterior.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en samoano.
- Relleno de mascaras (fill-mask), tarea declarada en el pipeline del modelo.
- Denoising de spans mediante los tokens centinela `<extra_id_N>`.
- Procesamiento de texto en samoano con un vocabulario reducido y especifico.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al samoano; el rendimiento en otros idiomas se degrada por la eliminacion de tokens.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Relleno de texto en samoano (fill-mask): el modelo puede completar palabras o fragmentos enmascarados en documentos samoanos, tarea para la que esta etiquetado en el Hub.
- Normalizacion y correccion de texto samoano: uso de la tarea text2text para reescribir o limpiar textos con ruido, aprovechando el vocabulario especifico del idioma.
- Clasificacion y etiquetado de documentos samoanos: extraccion de representaciones del encoder para tareas downstream como analisis de sentimiento o clasificacion tematica.
- Procesamiento de corpus de bajo recurso: al ocupar unos 0,9 GB, el modelo cabe en entornos de investigacion con GPU modestas para experimentos con datos en samoano.
- Traduccion asistida o parafraseo en samoano: generacion de variantes de texto para aumento de datos en pipelines de NLP de bajo recurso.
- Despliegue en produccion con recursos limitados: inferencia en CPU o GPU consumer para servicios de procesamiento de texto en samoano donde el modelo base de 582 millones de parametros seria demasiado grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,9 GB en precision completa (el tamano del repo es de 0,9 GB); en FP16 alrededor de 0,45 GB de pesos mas el overhead de activaciones.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente por tamano; el modelo no requiere A100 ni H100.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en CPU.
- Opciones de despliegue: transformers (libreria declarada), y en principio cualquier runtime compatible con safetensors y arquitectura mT5; no se documentan configuraciones para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-smo-16384 | 223.395.072 | no disponible | samoano | apache-2.0 | Hugging Face (20 descargas) |
| google/mt5-base | 582.401.280 | no disponible | multilingue (101 idiomas) | apache-2.0 | Hugging Face |
| google/mt5-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | Hugging Face |

La diferencia principal frente a google/mt5-base es el tamano (61,64 % menor) y la especializacion en samoano, a costa de perder cobertura multilingue. Frente a mt5-small, el modelo recortado conserva la profundidad de la variante base con un numero de parametros intermedio.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del samoano se degrada porque se eliminaron los tokens no frecuentes en ese idioma.
- El recorte del vocabulario puede provocar un aumento de la tokenizacion de palabras raras en samoano, con secuencias mas largas y mayor coste computacional por texto.
- Riesgo de alucinacion inherente a los modelos generativos de la familia mT5; no se han publicado evaluaciones de fidelidad.
- No se dispone de datos sobre sesgos del modelo.
- La licencia apache-2.0 permite uso comercial, pero el modelo hereda las condiciones de google/mt5-base.
- El modelo tiene muy poca adopcion (20 descargas, 0 likes) y no se han publicado benchmarks que validen el rendimiento tras el recorte.
- No se documenta la longitud de contexto efectiva del modelo recortado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-smo-16384
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mT5: https://arxiv.org/abs/2010.11934
