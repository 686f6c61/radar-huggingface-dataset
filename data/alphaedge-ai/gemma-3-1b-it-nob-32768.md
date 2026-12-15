# alphaedge-ai/gemma-3-1b-it-nob-32768

## Resumen

`alphaedge-ai/gemma-3-1b-it-nob-32768` es una version recortada (trimmed) del modelo `google/gemma-3-1b-it` de Google, publicada por el usuario alphaedge-ai. El recorte se ha realizado mediante reduccion del vocabulario (vocabulary trimming) para optimizar el modelo en noruego bokmal (codigo `nb`), pasando de 262.144 tokens en el vocabulario original a 32.768 tokens, lo que reduce el numero total de parametros un 26,43% (de 999.885.952 a 735.644.800).

El modelo conserva la arquitectura `gemma3_text` y el pipeline de generacion de texto conversacional del Gemma 3 1B instruct original, pero con una huella de memoria significativamente menor. Es relevante para despliegues en entornos con recursos limitados donde solo se necesita noruego bokmal, ya que reduce el tamano del repositorio a 1,5 GB y el numero de parametros en mas de un cuarto respecto al original.

La contrapartida principal es que el modelo pierde cobertura de otros idiomas al eliminar del vocabulario los tokens poco frecuentes en noruego bokmal, por lo que su uso queda restringido practicamente a ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Gemma 3 (gemma3_text), transformer decoder-only |
| Parametros totales | 735.644.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el nombre del modelo incluye "32768", que corresponde al tamano de vocabulario, no a la ventana de contexto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base es de tipo quantized segun metadatos) |
| Idiomas soportados | noruego bokmal (`nb`) |
| Licencia | Gemma Terms of Use (licencia `gemma`) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-1b-it`, un transformer decoder-only de la familia Gemma 3 de Google, y aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". El proceso consiste en reducir el vocabulario del tokenizer de 262.144 a 32.768 tokens (una reduccion del 87,50%), seleccionando los tokens mas relevantes para noruego bokmal mediante mineria sobre un corpus de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. Como consecuencia, el numero de parametros baja de 999.885.952 a 735.644.800 (26,43% menos).

No se dispone de informacion sobre el proceso de entrenamiento posterior al recorte (si hubo fine-tuning adicional tras el trimming), ni sobre el numero de tokens de entrenamiento original, composicion del dataset, o tecnicas de alineacion como RLHF o DPO. Toda la informacion de entrenamiento disponible corresponde al modelo base Gemma 3, documentado en el informe tecnico arXiv:2503.19786.

## Capacidades

- Generacion de texto conversacional en noruego bokmal, con plantilla de chat (`apply_chat_template`) heredada del modelo instruct original.
- Razonamiento y generacion de texto general en noruego bokmal, con rendimiento esperado similar al modelo original segun el autor.
- Capacidades de codigo, matematicas y multilingues del Gemma 3 1B original: no confirmadas tras el trimming, y previsiblemente degradadas fuera del noruego bokmal.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible; el modelo es de tipo `text-generation` y `gemma3_text`.

## Casos de uso

- Generacion de texto en noruego bokmal en entornos con memoria limitada: el modelo ocupa 1,5 GB en el repositorio y 735 millones de parametros, lo que permite desplegarlo en GPUs de gama media o incluso en CPU con cuantizacion, donde el Gemma 3 1B original de 999 millones de parametros no cabria con la misma holgura.
- Chatbots y asistentes conversacionales en noruego bokmal: el modelo conserva la plantilla de chat instruct y puede gestionar conversaciones multi-turno mediante `apply_chat_template`, siendo adecuado para atencion al cliente o asistentes internos en ese idioma.
- Generacion de contenido editorial en noruego bokmal: redaccion de borradores, resumenes y parafraseo en un unico idioma, aprovechando la reduccion de vocabulario que elimina tokens irrelevantes para el noruego.
- Prototipado rapido de aplicaciones NLP en noruego bokmal: al ser un modelo pequeno y con menos parametros, permite iterar en local con `transformers` sin necesidad de infraestructura de GPU dedicada.
- Fine-tuning especifico para noruego bokmal: el menor numero de parametros reduce el coste de entrenamiento y el espacio en disco respecto al modelo original, facilitando ajustes sobre dominios concretos (legal, sanitario, etc.) en ese idioma.
- Despliegue en produccion con text-generation-inference: el modelo incluye el tag `text-generation-inference` y `endpoints_compatible`, por lo que puede servirse mediante TGI o endpoints compatibles en infraestructura de inferencia estandar.
- Evaluacion comparativa de tecnicas de trimming: util como caso de estudio para medir la perdida de rendimiento al reducir el vocabulario de un modelo pequeno a un solo idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor afirma que el modelo "deberia rendir de forma similar al original" con 32.768 tokens, pero no se aportan cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: con 735.644.800 parametros, en precision completa (fp32) serian aproximadamente 2,9 GB; en bf16/fp16, unos 1,5 GB; con cuantizacion de 8 bits, alrededor de 0,75 GB; con cuantizacion de 4 bits, en torno a 0,4 GB. Estas cifras son estimaciones tecnicas a partir del numero de parametros, no datos publicados por el autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bf16; GPUs de datacenter como A100 o H100 no son necesarias para un modelo de este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) en bf16, y tambien en GPUs integradas o CPU con cuantizacion.
- Opciones de despliegue: `transformers` (soporte nativo, segun la model card), text-generation-inference (tag `text-generation-inference`), endpoints compatibles; llama.cpp, Ollama o vLLM no estan confirmados en la informacion proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Idiomas | Licencia |
|---|---|---|---|---|---|
| alphaedge-ai/gemma-3-1b-it-nob-32768 | 735.644.800 | 32.768 | no disponible | noruego bokmal | Gemma Terms of Use |
| google/gemma-3-1b-it | 999.885.952 | 262.144 | no disponible en la informacion | multilingue | Gemma Terms of Use |
| Otros modelos trimmed de la serie lbourdois/fineweb-2-trimming | no disponible | no disponible | no disponible | segun idioma | no disponible |

La comparativa principal es frente al modelo base `google/gemma-3-1b-it`: el modelo recortado tiene un 26,43% menos de parametros y un 87,50% menos de vocabulario, a cambio de perder cobertura multilingue fuera del noruego bokmal. No se dispone de datos de benchmarks que permitan comparar el rendimiento real entre ambos.

## Limitaciones y advertencias

- El modelo esta optimizado exclusivamente para noruego bokmal; el autor advierte explicitamente de que puede no funcionar bien en otros idiomas porque se eliminaron del vocabulario los tokens poco comunes en el idioma seleccionado.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas; al ser un modelo de 1B de parametros, el riesgo de alucinacion es inherentemente mayor que en modelos de mayor tamano.
- Sesgos conocidos: no disponible en la informacion proporcionada; hereda los sesgos del modelo base Gemma 3 1B.
- Restricciones de licencia: el uso esta gobernado por los Gemma Terms of Use (https://ai.google.dev/gemma/terms); es necesario revisar las condiciones de uso comercial de dicha licencia. El modelo no esta afiliado ni respaldado por Google.
- El nombre del modelo incluye "32768", que corresponde al tamano del vocabulario y no a la longitud de contexto; no confundir ambos valores.
- No se especifica si hubo fine-tuning tras el trimming, por lo que el rendimiento conversacional en noruego bokmal podria diferir del original.
- El modelo tiene muy pocas descargas (57) y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/gemma-3-1b-it-nob-32768
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog "Introduction to Trimming": https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Informe tecnico de Gemma 3: https://arxiv.org/abs/2503.19786
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/gemma-3-1b-it-32768.png
