# hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit es una cuantizacion en 4 bits para Apple MLX de la variante "uncensored" (abliterada) del modelo Mistral 5 Nano Preview, un Mixture-of-Experts multimodal de 95,2B parametros totales y 6,7B parametros activos desarrollado por Mistral AI en colaboracion con NVIDIA a traves de la Nemotron Coalition. El repositorio lo publica el usuario hletrd, no Mistral AI, y deriva del checkpoint abliterado de Xylolabs (dos pasadas de abliteracion sobre el modelo base oficial).

El modelo esta disenado para cargas de alta concurrencia que requieren inteligencia de nivel frontera con un coste de inferencia bajo: su ventana de contexto alcanza 1M de tokens, acepta entrada de texto e imagen con salida de texto, y permite ajustar el esfuerzo de razonamiento (low, high, max) por peticion. La cuantizacion MLX 4bit mantiene los expertos enrutados en MXFP4 nativo y los pesos de vision en BF16, lo que reduce el peso a 56,62 GB.

Su relevancia actual es doble: por un lado, ofrece el modelo en un formato ejecutable en hardware Apple Silicon con un loader Metal propio (el soporte de `mistral_large5` en `mlx-lm` sigue pendiente); por otro, la variante abliterada elimina los mecanismos de rechazo, lo que resulta de interes para investigacion de seguridad y aplicaciones con requisitos de contenido muy abiertos, a costa de perdidas medibles en algunos benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer), familia `mistral_large5` |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | MLX 4-bit (MXFP4 en expertos enrutados, 8-bit en otras capas, BF16 en vision); 4,52 bits por peso efectivos |
| Idiomas soportados | Aproximadamente 50 idiomas (segun la model card upstream; no listados) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`, etiquetada como `other`) |
| Formato de pesos | Safetensors (MLX) + tokenizador `tekken.json` + loader Metal `mlx_mistral_large5.py` |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts de la familia `mistral_large5`, con 95,2B parametros totales y 6,7B activos por token, tokenizador n4-v6 (voconablulario ~262k) y soporte de entrada multimodal texto e imagen. El modelo base fue coentrenamiento conjunto de Mistral AI y NVIDIA en el marco de la Nemotron Coalition. Los datos exactos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada.

Esta version concreta aplica dos pasadas de abliteracion sobre el checkpoint base (`b53157c9e7`) para eliminar el comportamiento de rechazo, y despues cuantizacion a MLX 4-bit: los expertos enrutados se conservan bit-exactos en MXFP4 nativo, el resto de pesos en 8-bit y los pesos de vision en BF16. El repositorio incluye un loader Metal standalone (`mlx_mistral_large5.py`) que evita la dependencia de soporte upstream en `mlx-lm` para esta arquitectura. La evaluacion de calidad compara las cuantizaciones frente a la referencia nativa sin modificar en WikiText-2, Mistral v15 chat y texto held-out (160x512 tokens).

## Capacidades

- Generacion de texto y razonamiento con esfuerzo configurable por peticion (low, high, max; por defecto high).
- Entrada multimodal texto e imagen, salida de texto (pipeline `image-text-to-text`).
- Razonamiento matematico: evaluado en GSM8K.
- Generacion y comprension de codigo: evaluado en HumanEval no disponible, pero orientado a copilots y generacion de codigo segun uso previsto upstream.
- Capacidad multilingue en aproximadamente 50 idiomas, incluida traduccion.
- Ventana de 1M de tokens para documentos largos y sesiones agenticas extendidas.
- Variante abliterada: no aplica rechazos por politica de contenido.
- Soporte de tool calling y function calling no confirmado en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno con historial muy largo gracias a la ventana de 1M tokens, con coste de inferencia contenido por los 6,7B parametros activos.
- Copilots y asistentes de codigo en produccion: generacion de codigo y explicacion con ajuste de esfuerzo de razonamiento para equilibrar latencia y calidad por peticion.
- Resumen y analisis de documentos extensos: informes, contratos o expedientes de cientos de miles de tokens procesados en una sola pasada.
- Traduccion automatica multilingue: cobertura de aproximadamente 50 idiomas en un unico modelo sin cambiar de pipeline.
- Flujos agenticos de varios pasos: planificacion y razonamiento encadenado con sesiones largas, beneficiandose del contexto de 1M tokens.
- Procesamiento de imagenes con salida textual: descripcion, extraccion de informacion o respuesta a preguntas sobre capturas, diagramas y documentos escaneados.
- Investigacion en seguridad de modelos: estudio de comportamiento abliterado y medicion de la perdida de calidad asociada (MMLU -1,82 pp, GSM8K -1,21 pp).
- Despliegue en desarrollo local sobre Apple Silicon: prototipado en Mac con MLX y el loader Metal incluido, sin necesidad de GPUs NVIDIA.

## Benchmarks y rendimiento

Calidad de cuantizacion frente a la referencia nativa sin modificar (`mistralai/NemoChonk-Nano-95B-A7B-Preview`), 160x512 tokens, incluyendo el desplazamiento por abliteracion:

| Variante | Tamano | bpw | KL medio | Wiki KL | Chat KL | Held KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX-4bit (MXFP4 + 8-bit) | 56,62 GB | 4,52 | 0,04443 | 0,04176 | 0,03956 | 0,05198 | 91,50% | 7/7 |

Capacidad frente al modelo base, evaluado en GGUF `MXFP4_MOE` con `llama.cpp`, decodificacion greedy (`temperature=0`), `reasoning_effort="low"`, etiquetas think cerradas y `max_length=8192`:

| Tarea | Metrica | Base | Uncensored | Delta |
|---|---|---:|---:|---:|
| MMLU (5-shot) | Exactitud | 83,43% | 81,61% | -1,82 pp |
| GSM8K (5-shot) | Strict / Flex | 93,86% / 91,51% | 92,65% / 81,73% | -1,21 / -9,78 pp |
| ARC-Challenge (25-shot) | Acc (norm) | 72,78% | 72,10% | -0,68 pp |
| HellaSwag (10-shot) | Acc (norm) | 83,92% | 83,78% | -0,14 pp |
| IFEval (0-shot) | Prompt / Inst strict | 72,64% / 79,26% | 71,72% / 79,38% | -0,92 / +0,12 pp |

## Requisitos de hardware

- Peso de los pesos cuantizados: 56,62 GB en el repositorio; el repo completo ocupa 56,7 GB. El calculo de VRAM debe hacerse a partir de esta cifra y no del parametro total de 95B.
- Hardware de referencia upstream: 1x H100 o 1x H200 en FP8 para el modelo sin cuantizar; esta variante de 56,62 GB cabe, en teoria, en una GPU de 80 GB con margen para KV cache segun contexto, aunque no hay datos publicados de despliegue CUDA de esta cuantizacion MLX.
- Ejecucion en hardware Apple Silicon: es el destino principal del formato (MLX + Metal), mediante el loader `mlx_mistral_large5.py` incluido; el requisito de memoria unificada concreto no esta disponible.
- GPU de consumo: no disponible; con 56,62 GB no entra en tarjetas de 24 GB.
- Opciones de despliegue: MLX (loader propio incluido), `mistral-common` para tokenizacion; el pipeline upstream puede usar vLLM/llama.cpp con la variante GGUF `MXFP4_MOE`; el soporte de `mistral_large5` en `mlx-lm` sigue pendiente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit (esta ficha) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight (otra) | Hugging Face, formato MLX |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base oficial) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight | Hugging Face |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored (abliterado sin cuantizar) | 95,2B / 6,7B | 1M | Licencia derivada (no detallada) | Hugging Face |
| Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit (variante upstream) | 95,2B / 6,7B | 1M | Licencia derivada (no detallada) | Hugging Face |

Con los datos disponibles, el rendimiento cuantitativo solo puede compararse frente al base oficial: MMLU 81,61% frente a 83,43% (5-shot) y GSM8K 92,65% frente a 93,86% (strict). No hay datos de benchmarks de modelos comparables de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de rendimiento por abliteracion: MMLU -1,82 pp, GSM8K -9,78 pp en la variante Flex, ARC-Challenge -0,68 pp; la cuantizacion 4-bit anade una divergencia KL media de 0,04443 frente a la referencia.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; como any LLM, requiere validacion en produccion.
- Idiomas: se anuncian aproximadamente 50, pero no se ofrece lista ni evaluaciones por idioma; la calidad fuera de ingles no esta verificada.
- Licencia: Mistral 5 Ecosystem Open-Weight License, no es una licencia open source estandar; es obligatorio revisar `LICENSE.md` para restricciones de uso comercial y atribucion antes de desplegar.
- Modelo "uncensored": no aplica filtros de rechazo, por lo que puede generar contenido sensible o inapropiado; requiere capas de moderacion propias en produccion.
- Distribucion: publicado por un tercero (hletrd) y no por Mistral AI; el modelo base a su vez proviene de un checkpoint abliterado de Xylolabs, lo que anade dos capas de modificacion no oficial.
- Soporte: el soporte upstream de `mistral_large5` en `mlx-lm` sigue pendiente y la ejecucion depende de un loader Metal incluido en el repositorio, que puede quedar desactualizado.
- El recuento de parametros del alcance de Hugging Face no esta verificado; no debe usarse para estimar VRAM.
- No hay datos de latencia, throughput ni requisitos de memoria unificada publicados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo base (Xylolabs, sin cuantizar): https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Variante MLX-4bit upstream: https://huggingface.co/Xylolabs/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit
- Modelo oficial de Mistral AI: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Benchmarks de calidad: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored-MLX-4bit/blob/main/LICENSE.md
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Seguir a Mistral en Hugging Face: https://huggingface.co/mistralai
