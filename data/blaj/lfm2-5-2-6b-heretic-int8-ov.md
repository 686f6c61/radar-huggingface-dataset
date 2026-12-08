# blaj/LFM2.5-2.6B-heretic-int8-ov

## Resumen

LFM2.5-2.6B-heretic-int8-ov es una conversión a formato OpenVINO IR con cuantización int8 del modelo heretic-org/LFM-2.5-2.6B-heretic, que a su vez es una versión "abliterated" (sin dirección de rechazo) del modelo base LiquidAI/LFM2.5-2.6B. El trabajo de conversión lo firma el usuario blaj y está orientado a inferencia local sobre hardware Intel, en particular GPUs integradas Arc. El resultado es un artefacto de 2,7 GB listo para ejecutarse con OpenVINO GenAI o con OpenVINO Model Server (OVMS) exponiendo una API compatible con OpenAI.

El modelo hereda del original de LiquidAI una arquitectura de tipo transformer denso con aproximadamente 2.600 millones de parámetros y soporte multilingüe para dieciséis idiomas, incluido el español. La abliteración aplicada por heretic-org elimina la dirección de rechazo aprendida durante el alineamiento, de modo que el modelo reduce drásticamente sus negativas a responder peticiones que el modelo base rechazaría. La conversión no modifica los pesos más allá de la compresión int8 asimétrica por canal, por lo que el comportamiento "decensored" se hereda íntegramente del modelo fuente.

Su relevancia actual es doble: por un lado, demuestra un flujo reproducible de exportación a OpenVINO con optimum-intel y NNCF para modelos pequeños que deben correr en iGPU o CPU; por otro, ofrece una alternativa int8 frente a la int4 del mismo autor, priorizando fidelidad de comportamiento sobre velocidad y tamaño. Está pensado para investigación e inferencia local, no para despliegue en producción sin evaluación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LFM2.5, modelo base LiquidAI) |
| Parametros totales | ~2.600 millones (2.6B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 asimétrico por canal (189/189 capas de pesos); existe variante int4 del mismo autor |
| Idiomas soportados | en, ar, zh, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | OpenVINO IR (.xml + .bin), tokenizer y detokenizer en IR, safetensors en el modelo fuente BF16 |
| Tamano del repositorio | 2,7 GB |
| Herramienta de conversion | optimum-cli export openvino (optimum-intel 2.2.0), NNCF |
| Version de Transformers requerida | 5.4.0 (pin obligatorio en la exportacion) |
| Tarea | text-generation-with-past |
| Libreria | openvino |

## Arquitectura y entrenamiento

El modelo fuente es LFM2.5-2.6B de LiquidAI, un transformer denso de 2.600 millones de parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos corresponden a la model card del modelo original de LiquidAI, no incluida aquí. Lo que sí se documenta es el proceso de abliteración: heretic-org generó LFM-2.5-2.6B-heretic con Heretic v1.4.0, una herramienta que elimina la dirección de rechazo de los pesos. Posteriormente, blaj convirtió ese checkpoint BF16 a OpenVINO IR con compresión int8 asimétrica por canal aplicada a las 189 capas de pesos mediante NNCF, sin alterar los valores más allá de la cuantización.

La decisión técnica destacable es el uso de int8 en lugar de int4. El autor argumenta que la abliteración ya elimina información de los pesos y que una cuantización agresiva a int4 podría erosionar capacidades adicionales, por lo que int8 preserva mejor el comportamiento del modelo fuente a costa de duplicar el tamaño (2,7 GB frente a 1,6 GB de la variante int4). El export se validó cargando el IR con openvino_genai.LLMPipeline sobre una iGPU Intel Arc y generando texto antes de publicar. Cabe señalar que este export no incluye metadatos de localización de estados ocultos (hidden_states_decoder_layers), por lo que no puede usarse como objetivo de decodificación especulativa DFlash ni tiene emparejamiento con draft.

## Capacidades

- Generación de texto conversacional multi-turno en dieciséis idiomas, incluido español.
- Razonamiento general y respuesta a instrucciones, heredado del modelo base LFM2.5.
- Generación de código y tareas de texto estructurado, sujeto a la calidad del modelo fuente de 2.6B.
- Comportamiento "decensored": reducción significativa de negativas a responder peticiones que el modelo base rechazaría, por efecto de la abliteración.
- Inferencia local sobre CPU e iGPU Intel mediante OpenVINO, sin necesidad de GPU dedicada.
- Servicio con API compatible con OpenAI a través de OVMS (`/v1/chat/completions`).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta modo thinking ni etiquetas think en la información disponible.

## Casos de uso

- Inferencia local en portátiles con iGPU Intel Arc: el modelo corre en OpenVINO GenAI sobre GPU integrada a 26,3 tok/s, suficiente para asistentes personales y prototipos sin GPU dedicada.
- Servicio compatible con OpenAI en estación de trabajo: desplegando con OVMS en el puerto 11436 se obtiene un endpoint `/v1/chat/completions` que cualquier cliente OpenAI puede consumir, útil para integrar en herramientas existentes sin adaptadores.
- Investigación sobre alineamiento y abliteración: permite estudiar empíricamente cómo cambia el comportamiento de rechazo tras eliminar la dirección correspondiente, comparando con el modelo base LiquidAI.
- Generación de texto multilingüe en local: con soporte para dieciséis idiomas, sirve para traducción asistida, resumen o redacción en entornos sin conexión a servicios en la nube.
- Evaluación de cuantización int8 frente a int4: el par de builds del mismo autor permite medir la pérdida de calidad y la ganancia de velocidad entre ambas precisiones sobre el mismo hardware.
- Prototipado de pipelines RAG ligeros: al ser un modelo pequeño y servible vía API OpenAI, encaja como generador en arquitecturas de recuperación aumentada de bajo coste en hardware de consumo.
- Docencia y demostraciones de despliegue OpenVINO: el repositorio incluye guía de reproducción con optimum-cli y NNCF, útil para formar en exportación y cuantización de modelos.

## Benchmarks y rendimiento

Datos publicados por el autor, single-stream, Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU:

| Metrica | Esta build (int8) | Build hermano (int4) |
|---|---|---|
| Throughput | 26,3 tok/s | 42,5 tok/s |
| Tamano del modelo | 2,7 GB | 1,6 GB |

Referencia cruzada con el mismo harness y hardware:

| Modelo | Precision | tok/s |
|---|---|---|
| lfm2.5-8b-a1b (no abliterated) | int4 | 68,7 |
| lfm2.5-8b-a1b-heretic | int4 | 67,3 |
| lfm2.5-2.6b-heretic | int4 | 42,5 |
| lfm2.5-8b-a1b-heretic | int8 | 34,8 |
| lfm2.5-2.6b-heretic | int8 | 26,3 |
| gemma4-e4b | int4 | 24,0 |
| qwen3.5-9b (+ DFlash draft) | int4 | 23,6 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; los únicos datos son de throughput y tamaño.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,7 GB en int8; en la práctica requiere algo más de memoria para el grafo y el KV cache, no cuantificado en la información disponible.
- GPU validadas por el autor: iGPU Intel Arc 130V/140V sobre Core Ultra 7 258V. Funciona también en CPU Intel mediante OpenVINO.
- Cabe en GPUs de consumo y en iGPU integradas; no requiere A100 ni H100. No se documenta compatibilidad con GPUs NVIDIA en esta build.
- Opciones de despliegue: OpenVINO GenAI (`LLMPipeline`), OpenVINO Model Server (OVMS) con API compatible con OpenAI. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato IR.
- Throughput medido: 26,3 tok/s en iGPU Arc con OVMS; el autor advierte de una variación de pocos puntos porcentuales entre ejecuciones.
- Reproducción del export: requiere `optimum[openvino]`, `nncf` y `transformers==5.4.0` como pin obligatorio.

## Comparativa con modelos similares

| Modelo | Parametros | Precision | Throughput (mismo hardware) | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-2.6B-heretic int8 (este) | 2,6B denso | int8 | 26,3 tok/s | LFM Open License v1.0 | OpenVINO IR |
| LFM2.5-2.6B-heretic int4 | 2,6B denso | int4 | 42,5 tok/s | LFM Open License v1.0 | OpenVINO IR |
| LFM2.5-8B-A1B-heretic int8 | 8B MoE (activos no disponibles) | int8 | 34,8 tok/s | LFM Open License v1.0 | OpenVINO IR |
| gemma4-e4b int4 | no disponible | int4 | 24,0 tok/s | no disponible | OpenVINO IR |
| qwen3.5-9b + DFlash draft int4 | no disponible | int4 | 23,6 tok/s | no disponible | OpenVINO IR |

La comparativa se limita a throughput sobre el mismo harness, ya que no hay datos de calidad publicados. Destaca que el modelo MoE de 8B decodifica más rápido que este denso de 2,6B pese a tener un checkpoint mayor, porque activa menos parámetros por token.

## Limitaciones y advertencias

- Modelo abliterated: el comportamiento de rechazo está reducido por diseño; las salidas deben evaluarse antes de cualquier despliegue y no es apto para producción sin revisión.
- Riesgo de alucinación inherente a un modelo de 2,6B; la información disponible no cuantifica su tasa.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas de contexto largo con garantías.
- Licencia LFM Open License v1.0: permite redistribución, pero el umbral de uso comercial de la licencia se aplica también a esta obra derivada; conviene revisar el texto incluido en el repositorio antes de un uso comercial.
- Sin metadatos de estados ocultos: no sirve como objetivo DFlash ni admite emparejamiento con draft para decodificación especulativa.
- Solo formato OpenVINO IR: no es directamente utilizable en vLLM, llama.cpp u otros runtimes sin reconversión.
- El export exige `transformers==5.4.0`; versiones más recientes son rechazadas por optimum-intel, lo que puede complicar la reproducción en entornos actualizados.
- La validación del autor se limita a una generación de prueba en iGPU Arc; no hay evaluación sistemática de calidad tras la cuantización.
- Solo 52 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/blaj/LFM2.5-2.6B-heretic-int8-ov
- Variante int4 del mismo autor: https://huggingface.co/blaj/LFM2.5-2.6B-heretic-int4-ov
- Modelo fuente abliterated: https://huggingface.co/heretic-org/LFM-2.5-2.6B-heretic
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Heretic (herramienta de abliteración): https://heretic-project.org
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
