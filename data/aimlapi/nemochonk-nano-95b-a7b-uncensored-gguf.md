# aimlapi/NemoChonk-Nano-95B-A7B-Uncensored-GGUF

## Resumen

NemoChonk Nano 95B A7B Uncensored GGUF es una edicion experimental sin censura del checkpoint de vista previa NemoChonk Nano (Mistral 5 Nano) de Mistral AI, publicada por aimlapi en formato GGUF para su uso con llama.cpp. El modelo base es un transformer de mezcla de expertos (MoE) de 95.192.439.439 parametros totales con aproximadamente 6.7B parametros activos por token, disenado originalmente para entrada de texto e imagen.

La version publicada en este repositorio es una cuantizacion GGUF del checkpoint editado, con tres niveles de cuantizacion (IQ2_XXS, Q3_K_M y Q4_K_M). Segun la model card, estas GGUFs solo admiten texto y un maximo de 2.048 tokens por secuencia, por lo que la entrada de imagen y el contexto de 1M del modelo original no estan disponibles en esta distribucion.

Su relevancia radica en ofrecer una alternativa de despliegue local de un MoE de gran tamano (95B) con solo 6.7B parametros activos, lo que reduce el coste computacional por token, y en permitir ejecutarlo en hardware consumer o estaciones de trabajo con suficiente RAM/VRAM mediante cuantizacion agresiva, a costa de renunciar a capacidades multimodales y de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Mistral 5 Nano Preview |
| Parametros totales | 95.192.439.439 (95.2B) |
| Parametros activos | 6.7B (aproximado, segun model card) |
| Longitud de contexto | 2.048 tokens en esta GGUF (el modelo original soporta hasta 1.048.576 tokens) |
| Tipos de cuantizacion | IQ2_XXS, Q3_K_M (con importance matrix), Q4_K_M (dividida en 2 partes) |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de Mistral AI con 95.2B parametros totales y aproximadamente 6.7B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 7B pese a la capacidad total de 95B. El checkpoint original (NemoChonk Nano 95B A7B Preview) admite entrada de texto e imagen y un contexto de hasta 1M tokens.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card indica que esta publicacion es una edicion experimental "uncensored" del checkpoint de vista previa, cuantizada a GGUF; no se detalla el metodo exacto de edicion ni el proceso de cuantizacion mas alla de que Q3_K_M se calibro con una importance matrix y que en IQ2_XXS se mantiene Q8_0 para proyecciones compartidas, embeddings y salida. Las GGUFs se probaron con llama.cpp PR #35028 (commit 56489a5) y la model card reporta que cinco prompts cortos (aritmetica, traduccion y recuperacion factual) produjeron la respuesta esperada dentro de 256 tokens.

## Capacidades

- Generacion de texto conversacional en formato chat (tag `conversational`).
- Razonamiento y recuperacion factual basica, segun las comprobaciones reportadas en la model card.
- Aritmetica y traduccion en prompts cortos (verificado por el autor de la cuantizacion).
- Soporte de tool calling y function calling: no disponible en esta GGUF; la model card del modelo original menciona `--tool-call-parser mistral` y `--reasoning-parser mistral` en vLLM, pero no se confirma su funcionamiento tras la cuantizacion.
- Capacidades de agente y razonamiento multi-paso: no disponible en esta distribucion.
- Capacidades multilingues: no disponible (idiomas no especificados).
- Vision: no disponible en esta GGUF (la entrada de imagen pertenece al modelo original).
- Contexto largo: no disponible en esta GGUF (limitado a 2.048 tokens; el original soporta 1M).
- Modo de razonamiento (etiquetas think): la model card del original menciona un parser de razonamiento, pero no se detalla su comportamiento en esta cuantizacion.

## Casos de uso

- Despliegue local de un MoE de 95B en estaciones de trabajo: con la cuantizacion IQ2_XXS (28.95 GB) o Q3_K_M (47.57 GB) es posible ejecutar el modelo en equipos con 32-64 GB de RAM/VRAM usando llama.cpp, algo inviable con los pesos originales en precision completa.
- Asistente conversacional sin filtros para investigacion: la edicion "uncensored" permite estudiar el comportamiento del modelo sin las restricciones de seguridad del checkpoint original, util en entornos de investigacion controlados.
- Generacion de texto en entornos air-gapped: al ser un GGUF ejecutable con llama.cpp, puede desplegarse sin conexion a internet ni dependencias de API externas, con `llama-server -m ... -c 2048 -np 1 --jinja`.
- Prototipado de aplicaciones con API compatible con OpenAI: la model card indica que el modelo esta disponible en AI/ML API con un endpoint compatible con OpenAI y pago por token, lo que permite integrarlo en prototipos sin gestionar infraestructura.
- Tareas de generacion de texto corto (resumenes, respuestas a preguntas, clasificacion) donde el limite de 2.048 tokens es suficiente y se prioriza el coste computacional reducido (6.7B activos).
- Evaluacion comparativa de cuantizaciones: el repositorio ofrece tres niveles (IQ2_XXS, Q3_K_M, Q4_K_M) con checksums SHA-256, lo que facilita medir el impacto de la cuantizacion en calidad y velocidad en un mismo modelo.

## Benchmarks y rendimiento

La model card incluye resultados del modelo original (stock), no de esta cuantizacion, extraidos de la model card de Mistral y no re-ejecutados por el autor de la GGUF:

| Modelo | Parametros total / activos | Artificial Analysis Intelligence Index v5.0.2 |
|---|---|---|
| Mistral 5 Nano Preview (Max) | 95.2B / 6.7B | 35.7 |
| Inkling 2 Small | 594B / 17B | 30.7 |
| Qwen3.8-Flash-Next | 125B / 6B | 28.2 |
| Qwen4 35B A3B (xhigh) | 35B / 3B | 24.7 |

No se han publicado resultados de benchmarks de la version cuantizada y sin censura en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun la cuantizacion:
  - IQ2_XXS: 28.95 GB de pesos; requiere aproximadamente 32 GB de memoria total (RAM o VRAM) mas overhead de contexto.
  - Q3_K_M: 47.57 GB de pesos; requiere aproximadamente 48-64 GB de memoria total.
  - Q4_K_M: 59.05 GB de pesos (dividida en 2 partes); requiere aproximadamente 64 GB de memoria total.
- GPU recomendadas: no se especifican en la model card para la GGUF. Para los pesos originales, Mistral recomienda una H100 o H200 con su fork de vLLM.
- Cabe en GPU consumer: IQ2_XXS puede caber en configuraciones de 32 GB (por ejemplo, dos RTX 4090 o una RTX 5090 de 32 GB) o en CPU con RAM suficiente; Q3_K_M y Q4_K_M requieren 48-64 GB y son mas adecuadas para CPU con RAM abundante o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp (PR #35028, commit 56489a5, con `llama-server`), AI/ML API (endpoint compatible con OpenAI). El modelo original se sirve con el fork de vLLM de Mistral.
- Latencia y throughput: no disponibles. La model card no reporta mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros total / activos | Contexto | Rendimiento (AAII v5.0.2, modelo stock) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Uncensored GGUF | 95.2B / 6.7B | 2.048 tokens (GGUF); 1M en original | no disponible en la cuantizacion (35.7 en stock) | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF) y AI/ML API |
| Inkling 2 Small | 594B / 17B | no disponible | 30.7 | no disponible | no disponible |
| Qwen3.8-Flash-Next | 125B / 6B | no disponible | 28.2 | no disponible | no disponible |
| Qwen4 35B A3B (xhigh) | 35B / 3B | no disponible | 24.7 | no disponible | no disponible |

Los datos de rendimiento corresponden a los modelos stock segun la model card de Mistral; no se han re-ejecutado para esta cuantizacion.

## Limitaciones y advertencias

- La edicion "uncensored" elimina o relaja las restricciones de seguridad del checkpoint original; no es apta para aplicaciones de cara al publico sin filtros adicionales.
- La cuantizacion IQ2_XXS (2 bits) degrada la calidad respecto a los pesos originales; no se han publicado evaluaciones de la perdida de rendimiento.
- Contexto limitado a 2.048 tokens en esta GGUF, frente a 1M en el modelo original; no apta para tareas que requieran contexto largo.
- Sin soporte de imagen en esta distribucion, pese a que el modelo base es multimodal.
- Idiomas soportados no especificados; no se garantiza un rendimiento multilingue.
- Licencia mistral-5-ecosystem-open-weight-license: es necesario revisar los terminos del enlace de licencia antes de cualquier uso comercial; la model card la marca como "other".
- Requiere una version especifica de llama.cpp (PR #35028); otras versiones pueden no cargar el modelo correctamente.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas de fiabilidad para esta cuantizacion.
- La model card solo reporta cinco prompts de comprobacion; no hay evidencia extensa de calidad tras la edicion sin censura ni la cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aimlapi/NemoChonk-Nano-95B-A7B-Uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Modelo en AI/ML API: https://aimlapi.com/models/aimlapi-nemochonk-nano-95b-a7b-uncensored
- Catalogo de modelos sin censura de AI/ML API: https://aimlapi.com/uncensored-ai
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- PR de llama.cpp: https://github.com/ggml-org/llama.cpp/pull/35028
- Commit probado de llama.cpp: https://github.com/ggml-org/llama.cpp/commit/56489a569ded577e5420cedb839c47f0b338a17a
- Discord de AI/ML API: https://discord.gg/pnv9K7D3Dg
