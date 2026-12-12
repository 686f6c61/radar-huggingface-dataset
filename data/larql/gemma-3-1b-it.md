# larql/gemma-3-1b-it

## Resumen

`larql/gemma-3-1b-it` es un contenedor del modelo `google/gemma-3-1b-it` de Google, reempaquetado por el autor `larql` en el formato VINDEX3 para su uso con el motor de inferencia LARQL. No es un modelo nuevo ni un fine-tuning: los pesos BF16 son los originales de Gemma 3 1B instruct, sin modificar, a los que se anade una representacion ejecutable e inspeccionable de la estructura del modelo en forma de grafo.

El objetivo del proyecto es ofrecer inferencia con trazabilidad estructural: el contenedor expone la arquitectura interna del modelo como un grafo consultable, lo que permite inspeccionar capas, atencion y flujo de activaciones durante la generacion. Se distribuye bajo la licencia Gemma y el repositorio ocupa 2,0 GB, coherente con los pesos en BF16 de un modelo de aproximadamente 1.000 millones de parametros.

Es relevante para desarrolladores interesados en herramientas de observabilidad e interpretabilidad de modelos, no tanto por capacidades nuevas del modelo subyacente como por el formato de empaquetado y el motor LARQL. El modelo base Gemma 3 1B es un transformer decoder-only con ventana de contexto de 32.000 tokens, capacidades multilingues y soporte de texto e imagen en sus variantes mayores; esta variante de 1B es solo texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 1B), empaquetado como grafo VINDEX3 |
| Parametros totales | aproximadamente 1.000 millones (1B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.000 tokens (heredado de Gemma 3 1B) |
| Tipos de cuantizacion | pesos originales en BF16; cuantizaciones adicionales no disponibles en este repositorio |
| Idiomas soportados | no disponibles en la informacion proporcionada (el modelo base es multilingue) |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | contenedor VINDEX3 (pesos BF16 originales + grafo estructural); no se distribuye en safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo subyacente es Gemma 3 1B instruct de Google, un transformer decoder-only denso de aproximadamente 1.000 millones de parametros. Gemma 3 emplea atencion con ventana deslizante intercalada y atencion global, normalizacion RMSNorm y activaciones GeGLU, con un tokenizador multilingue de vocabulario amplio. El entrenamiento original de Gemma 3 incluyo preentrenamiento sobre billones de tokens de texto multilingue y una fase de ajuste por instrucciones con tecnicas de RLHF/DPO; los detalles exactos no se recogen en la informacion disponible para esta ficha.

La aportacion de `larql` no esta en el entrenamiento sino en el empaquetado: el contenedor VINDEX3 anade al modelo un grafo ejecutable e inspeccionable de su estructura, accesible mediante el comando `vindex3 observe` del motor LARQL. La model card indica que los pesos BF16 no han sido modificados y que se codificaron a partir del commit `dcc83ea841ab6100d6b47a070329e1ba4cf78752` de `google/gemma-3-1b-it`. Se documenta una verificacion de precision `hf-f64-accuracy`: la version 1 fallo y la version 2 paso, pero de forma retrospectiva y post-hoc, reutilizando evidencias de inferencia ya selladas sin reejecutar el modelo; el autor advierte explicitamente de que ese resultado no equivale a uno prospectivo.

## Capacidades

- Generacion de texto autoregresiva mediante los comandos `run`, `chat` y `serve` del motor LARQL.
- Conversacion multi-turno en modo chat (modelo instruct).
- Consultas estructuradas mediante el lenguaje LQL del motor LARQL.
- Inspeccion estructural del modelo con `vindex3 observe`, que expone el grafo interno para analisis.
- Capacidades multilingues heredadas del modelo base Gemma 3 1B (idiomas exactos no disponibles).
- Razonamiento basico, respuesta a preguntas y generacion de texto general de un modelo de 1B.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible para esta variante.
- Capacidades de vision o audio: no disponibles en esta variante de 1B (solo texto).
- Modo thinking explicito: no disponible.

## Casos de uso

- Inspeccion e interpretabilidad de modelos: usar `vindex3 observe` para recorrer el grafo estructural de Gemma 3 1B y estudiar como fluyen las activaciones capa a capa en un modelo de 1B, sin necesidad de instrumentar manualmente el codigo de inferencia.
- Prototipado rapido de asistentes conversacionales: el modo `chat` permite montar un chatbot de bajo coste con contexto de 32.000 tokens, adecuado para pruebas de concepto antes de escalar a modelos mayores.
- Despliegue local en entornos con recursos limitados: un modelo de 1B en BF16 ocupa unos 2 GB, por lo que cabe en portatiles y estaciones de trabajo sin GPU dedicada de gama alta.
- Educacion y docencia: el grafo inspeccionable facilita explicar la estructura interna de un transformer real con pesos de produccion, en lugar de modelos de juguete.
- Evaluacion de motores de inferencia: sirve como banco de pruebas para comparar LARQL frente a otros runtimes (llama.cpp, vLLM) sobre el mismo modelo base y los mismos prompts.
- Generacion de texto en pipelines por lotes: tareas de resumen, clasificacion o extraccion sobre documentos de hasta decenas de miles de tokens, donde el coste por token de un 1B es muy inferior al de modelos de 7B o superiores.
- Analisis de procedencia y reproducibilidad: el contenedor fija el commit exacto del modelo base y documenta la verificacion de precision en `PROVENANCE.md`, util en auditorias de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo recoge el resultado de la verificacion de precision del contenedor (`hf-f64-accuracy/1`: FAIL; `hf-f64-accuracy/2`: PASS, retrospectivo y post-hoc), que mide la fidelidad del empaquetado respecto a los pesos originales, no la calidad del modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2 GB para los pesos en BF16, mas overhead de activaciones y cache KV; en la practica, entre 3 y 4 GB para contexto moderado.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU dedicada moderna e incluso en CPU con suficiente RAM.
- Opciones de despliegue: motor LARQL (comandos `run`, `chat` y `serve`); otros runtimes como llama.cpp, Ollama, vLLM o TGI requeririan convertir los pesos a GGUF o safetensors, conversion no documentada en este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| larql/gemma-3-1b-it | aproximadamente 1B | 32.000 | Gemma Terms of Use | Hugging Face (contenedor VINDEX3) |
| google/gemma-3-1b-it | aproximadamente 1B | 32.000 | Gemma Terms of Use | Hugging Face (safetensors) |
| Llama 3.2 1B Instruct | aproximadamente 1,2B | 128.000 | Llama 3.2 Community License | Hugging Face |
| Qwen2.5 1.5B Instruct | aproximadamente 1,5B | 32.768 | Apache 2.0 | Hugging Face |

La diferencia clave frente al modelo base de Google es el formato: `larql/gemma-3-1b-it` prioriza la inspeccionabilidad estructural y el ecosistema LARQL, mientras que `google/gemma-3-1b-it` ofrece pesos estandar compatibles con el ecosistema transformers. Frente a Llama 3.2 1B y Qwen2.5 1.5B, la comparacion de rendimiento no esta disponible en la informacion proporcionada; Qwen2.5 destaca por licencia Apache 2.0, mas permisiva para uso comercial que la licencia Gemma.

## Limitaciones y advertencias

- Modelo de 1B parametros: capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones muy por debajo de modelos de 7B o superiores; propenso a errores en tareas complejas.
- Riesgo de alucinacion alto en preguntas factuales y generacion de codigo, inherente al tamano del modelo.
- La verificacion de precision del contenedor es post-hoc y retrospectiva; el propio autor advierte de que no equivale a una validacion prospectiva.
- Ecosistema limitado: el formato VINDEX3 solo es utilizable con el motor LARQL; la interoperabilidad con transformers, llama.cpp o vLLM no esta documentada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin senales de adopcion ni mantenimiento comunitario.
- Licencia Gemma: el uso comercial esta permitido bajo las Gemma Terms of Use, pero sujeto a la Gemma Prohibited Use Policy; es necesario revisar ambas antes de desplegar en produccion.
- Idiomas soportados no documentados en esta ficha; el modelo base es multilingue, pero el rendimiento por idioma no esta verificado.
- Soporte de tool calling y function calling no confirmado para esta variante.
- Fecha de creacion del repositorio posterior a la fecha actual del analisis (2026-11-18), lo que sugiere un artefacto reciente o con metadatos anomalos; conviene verificar la integridad de los pesos antes de usarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/larql/gemma-3-1b-it
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Documento de procedencia: https://huggingface.co/larql/gemma-3-1b-it/blob/main/PROVENANCE.md
- Proyecto VINDEX3: https://vindex3.org
- Repositorio LARQL: https://github.com/chrishayuk/larql
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms
- Politica de uso prohibido de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
