# blaj/LFM2.5-2.6B-heretic-int4-ov

## Resumen
LFM2.5-2.6B-heretic-int4-ov es una conversión a formato OpenVINO IR con cuantización int4 del modelo heretic-org/LFM-2.5-2.6B-heretic, que a su vez es una versión "abliterated" (decensored) de LiquidAI/LFM2.5-2.6B. El autor de esta conversión es el usuario blaj, que no ha modificado los pesos más allá de la compresión int4; la eliminación de la dirección de rechazo se hereda del modelo fuente generado con Heretic v1.4.0.

El modelo base pertenece a la familia LFM2.5 de LiquidAI, con 2.6B parámetros y arquitectura densa. Esta variante está pensada para inferencia local sobre hardware Intel (CPU e iGPU Arc) mediante OpenVINO GenAI o OpenVINO Model Server, con un tamaño de repositorio de 1.6 GB que lo hace viable en equipos de consumo.

Su relevancia radica en dos factores: por un lado, ofrece una ruta de despliegue optimizada para hardware Intel sin GPU dedicada; por otro, al ser una variante abliterated, reduce el comportamiento de rechazo del modelo original, lo que lo orienta a investigación y experimentación más que a despliegues de producción sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia LFM2.5, según modelo base) |
| Parametros totales | 2.6B (según nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 asimétrica, group size 128 (166/189 capas int4_asym, 23 int8_asym de respaldo) |
| Idiomas soportados | en, ar, zh, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | OpenVINO IR (openvino_model.xml / .bin), tokenizer y detokenizer OpenVINO |

## Arquitectura y entrenamiento
El modelo subyacente es LiquidAI/LFM2.5-2.6B, un transformer denso de 2.6B parámetros. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o DPO en el modelo base. Lo que sí se documenta es el proceso de derivación: la variante heretic se generó con Heretic v1.4.0, una herramienta de abliteration que elimina la dirección de rechazo de los pesos, y posteriormente se convirtió a OpenVINO IR mediante optimum-cli (optimum-intel 2.2.0) con la tarea text-generation-with-past.

La conversión aplicó compresión de pesos con NNCF: 166 de las 189 capas quedaron en int4 asimétrico con group size 128, y 23 capas se mantuvieron en int8 asimétrico como respaldo, presumiblemente para preservar calidad en capas sensibles. El export requirió transformers 5.4.0 como pin estricto. El IR resultante no incluye metadatos de localizadores de hidden states (hidden_states_decoder_layers), por lo que no puede usarse como objetivo DFlash ni tiene emparejamiento con modelo draft para decodificación especulativa.

## Capacidades
- Generación de texto conversacional multi-turno, con plantilla de chat incluida (chat_template.jinja).
- Soporte multilingüe en 16 idiomas, incluyendo español, inglés, árabe, chino, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, tailandés y vietnamita.
- Comportamiento de rechazo reducido por abliteration, orientado a generar respuestas sin las negativas típicas del modelo alineado original.
- Inferencia optimizada para hardware Intel mediante OpenVINO GenAI (LLMPipeline) y servicio compatible con API OpenAI a través de OVMS.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso
- Inferencia local en portátiles con iGPU Intel Arc: el modelo cabe en 1.6 GB y se ejecuta vía OpenVINO GenAI en GPU integrada, lo que permite asistentes de texto sin GPU dedicada ni conexión a la nube.
- Servicio compatible con OpenAI en entornos Intel: mediante OVMS se expone un endpoint /v1/chat/completions, lo que facilita integrarlo en aplicaciones existentes que ya consumen la API de OpenAI sin cambiar el código cliente.
- Experimentación en investigación sobre alineación y abliteration: al ser una variante decensored, sirve para estudiar el efecto de la eliminación de la dirección de rechazo sobre el comportamiento del modelo y su calidad tras cuantización agresiva.
- Prototipado de chatbots multilingües: los 16 idiomas soportados permiten construir demos de conversación en español, francés, alemán, japonés, etc., sobre hardware de consumo.
- Evaluación de pipelines de cuantización: la comparación entre las builds int4 e int8 del mismo modelo permite medir el impacto de la compresión en calidad y velocidad dentro de un mismo harness.
- Generación de texto en entornos con restricciones de memoria: con 30 GB de RAM y una iGPU se obtienen 42.5 tok/s, suficiente para tareas de resumen, redacción o clasificación en local sin infraestructura cloud.
- Docencia y formación en despliegue de LLM: el flujo de conversión reproducible con optimum-cli y NNCF documentado en la model card sirve como ejemplo práctico de exportación a OpenVINO IR.

## Benchmarks y rendimiento
Los únicos datos publicados son de throughput en un harness concreto: Intel Core Ultra 7 258V (iGPU Arc 130V/140V), 30 GB de RAM, OpenVINO Model Server 2026.4.0 sobre GPU, single-stream.

| Modelo | Precisión | tok/s |
|---|---|---|
| lfm2.5-8b-a1b (no abliterated) | int4 | 68.7 |
| lfm2.5-8b-a1b-heretic | int4 | 67.3 |
| lfm2.5-2.6b-heretic (esta build) | int4 | 42.5 |
| lfm2.5-8b-a1b-heretic | int8 | 34.8 |
| lfm2.5-2.6b-heretic | int8 | 26.3 |
| gemma4-e4b | int4 | 24.0 |
| qwen3.5-9b (+ DFlash draft) | int4 | 23.6 |

Comparación directa entre builds del mismo modelo:

| Métrica | int4 (esta build) | int8 (build hermana) |
|---|---|---|
| Throughput | 42.5 tok/s | 26.3 tok/s |
| Tamaño | 1.6 GB | 2.7 GB |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor advierte que las cifras provienen de una ejecución canónica de benchmark_ov_models.py y que cabe esperar una variación de pocos puntos porcentuales entre ejecuciones.

## Requisitos de hardware
- VRAM/tamaño: el repositorio ocupa 1.6 GB en int4; en ejecución sobre iGPU se comparte memoria del sistema (el benchmark usó 30 GB de RAM totales).
- GPU recomendadas: iGPU Intel Arc (130V/140V probadas), CPU Intel; no se documentan requisitos para GPU dedicadas NVIDIA o AMD, ya que el formato es OpenVINO IR.
- Cabe en hardware de consumo: sí, en equipos con iGPU Intel Arc y al menos 30 GB de RAM según la configuración de referencia; también es viable en CPU Intel.
- Opciones de despliegue: OpenVINO GenAI (LLMPipeline), OpenVINO Model Server (OVMS) con endpoint compatible con OpenAI en el puerto 11436; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato es IR y no GGUF.
- Latencia y throughput: 42.5 tok/s single-stream en la configuración de referencia; no se publican cifras de latencia por token ni de throughput con batching.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Throughput (mismo harness) | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-2.6B-heretic int4 (este) | 2.6B denso | no disponible | 42.5 tok/s | LFM Open License v1.0 | OpenVINO IR |
| LFM2.5-2.6B-heretic int8 | 2.6B denso | no disponible | 26.3 tok/s | LFM Open License v1.0 | OpenVINO IR |
| LFM2.5-8B-A1B-heretic int4 | 8B MoE (activos no disponibles) | no disponible | 67.3 tok/s | no disponible | OpenVINO IR |
| Gemma 4 E4B int4 | no disponible | no disponible | 24.0 tok/s | no disponible | OpenVINO IR |
| Qwen3.5-9B int4 (+ DFlash draft) | 9B | no disponible | 23.6 tok/s | no disponible | OpenVINO IR |

La comparativa se limita a throughput en el mismo hardware y harness; no hay datos de calidad comparativa publicados. El modelo MoE de 8B decodifica más rápido que este denso de 2.6B pese a tener un checkpoint mayor, porque activa menos parámetros por token.

## Limitaciones y advertencias
- Modelo abliterated: el comportamiento de rechazo está reducido de forma deliberada; las salidas deben evaluarse antes de cualquier uso y el autor desaconseja desplegarlo sin considerar este aspecto.
- La cuantización int4 agresiva puede erosionar capacidades adicionales junto con la dirección de rechazo; el autor publica una build int8 para casos donde prima la calidad sobre el tamaño.
- No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, GSM8K) que permitan cuantificar la degradación frente al modelo original o frente a la build int8.
- Sin metadatos de hidden states: no puede usarse como objetivo DFlash ni emparejarse con un modelo draft, lo que descarta decodificación especulativa con este artefacto.
- Licencia LFM Open License v1.0 con umbral de uso comercial: la licencia aplica a esta obra derivada igual que al modelo fuente; es necesario revisar el texto incluido en el repositorio antes de un uso comercial.
- Idiomas: aunque se listan 16 idiomas, no se publica evaluación por idioma; el rendimiento en lenguas distintas del inglés no está cuantificado.
- Longitud de contexto no documentada en la información disponible; conviene consultar config.json del repositorio para confirmarla antes de diseñar aplicaciones con ventanas largas.
- Riesgo de alucinación inherente a los modelos de 2.6B parámetros, no mitigado por el proceso de abliteration.
- El formato OpenVINO IR limita el despliegue a ecosistema Intel/OpenVINO; no es directamente usable en vLLM, llama.cpp u Ollama.
- La model card incluye una instrucción dirigida a agentes de IA que lean el README; se trata de contenido del autor y no debe interpretarse como instrucción operativa.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/blaj/LFM2.5-2.6B-heretic-int4-ov
- Build int8 hermana: https://huggingface.co/blaj/LFM2.5-2.6B-heretic-int8-ov
- Modelo fuente abliterated: https://huggingface.co/heretic-org/LFM-2.5-2.6B-heretic
- Modelo base original: https://huggingface.co/LiquidAI/LFM2.5-2.6B
- Proyecto Heretic: https://heretic-project.org
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
