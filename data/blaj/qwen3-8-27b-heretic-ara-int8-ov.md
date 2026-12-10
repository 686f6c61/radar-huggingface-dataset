# blaj/Qwen3.8-27B-heretic-ara-int8-ov

## Resumen

Qwen3.8-27B-heretic-ara-int8-ov es una conversión a OpenVINO IR con cuantización INT8 del modelo heretic-org/Qwen3.8-27B-heretic-ara, un modelo de lenguaje y visión de 27.000 millones de parámetros basado en la arquitectura qwen3_5. La conversión la publica el usuario blaj y está pensada específicamente para su despliegue en hardware Intel, con mención explícita a las GPUs Intel Arc. El resultado es un artefacto listo para inferencia con OpenVINO GenAI, no un modelo entrenado desde cero.

El modelo base es un VLM (vision-language model) con 64 capas de texto, de las cuales 48 son de atención lineal y 16 de atención completa, con un tamaño oculto de 5120, más una torre de visión de 27 niveles. La variante heretic-ara procede de un proceso de fine-tuning orientado a reducir el rechazo y los sesgos de alineación del modelo original de Alibaba Cloud, de ahí las etiquetas "heretic" y "uncensored".

La relevancia de esta build concreta está en dos elementos técnicos: la compresión de pesos a INT8 asimétrico mediante NNCF, que reduce el espacio en disco y los requisitos de memoria frente a fp16, y la exposición de los estados ocultos de las 64 capas del decodificador junto con una cabeza MTP (multi-token prediction), lo que habilita decodificación especulativa con un draft compatible de la familia DFlash. El repositorio ocupa 27,8 GB y se distribuye bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido de atención (48 capas de atención lineal, 16 de atención completa) con torre de visión; familia qwen3_5 |
| Parámetros totales | 27B (según denominación del modelo; desglose exacto no disponible) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | INT8 asimétrico (INT8_ASYM, 8 bits) vía nncf.compress_weights; existe build int4 del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (openvino_language_model, openvino_text_embeddings_model, openvino_vision_embeddings_model/_pos_model/_merger_model, openvino_mtp_model, tokenizer/detokenizer) |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal con un decodificador de texto de 64 capas y dimensión oculta 5120, que combina 48 capas de atención lineal con 16 capas de atención completa. Esta mezcla reduce el coste computacional del contexto largo manteniendo un subconjunto de capas con atención completa para la recuperación precisa de información. La parte visual es una torre de 27 niveles con etapas separadas de embeddings, posicional y merger, integrada en el pipeline image-text-to-text.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base heretic-ara. Lo que sí documenta la model card es el proceso de conversión: Optimum Intel con Transformers 5.2.0 y OpenVINO 2026.3.1, compresión de pesos con NNCF en modo INT8_ASYM. La innovación destacable del export es la metadata de runtime `hidden_states_decoder_layers` para las 64 capas, que permite a un draft DFlash leer las activaciones intermedias directamente del grafo, más la cabeza MTP exportada para decodificación especulativa en paralelo por bloques.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes y respuesta en texto (image-text-to-text): descripción, respuesta a preguntas sobre imágenes.
- Razonamiento y generación de código: capacidad esperable por herencia de la familia Qwen, aunque no verificada en la información disponible.
- Decodificación especulativa: soporte nativo de un draft DFlash compatible con verificación de tokens.
- Multi-token prediction mediante la cabeza MTP incluida en el export.
- Tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la información disponible.
- Multilingüismo: no disponible.
- Modo "uncensored": el fine-tuning heretic reduce los rechazos del modelo base, lo que afecta al comportamiento en contenido sensible.

## Casos de uso

- Descripción y etiquetado de imágenes en lote sobre infraestructura Intel: el pipeline VLMPipeline de OpenVINO GenAI permite procesar imágenes con la torre de visión de 27 niveles en GPU Intel Arc, útil para catalogación de activos digitales o accesibilidad.
- Asistente visual en estación de trabajo local: con la build INT8 y una GPU Arc de gama alta, se puede desplegar un asistente que responde preguntas sobre capturas de pantalla o documentos escaneados sin salir del equipo.
- Servicio de inferencia de baja latencia con decodificación especulativa: emparejando esta build con el draft DFlash-int8-ov del mismo autor, se acelera la generación al verificar varios tokens por paso, adecuado para APIs conversacionales con requisitos de latencia ajustados.
- Investigación sobre alineación y censura: la variante heretic permite estudiar el comportamiento del modelo ante prompts que el base rechazaría, en entornos controlados de evaluación de seguridad.
- Prototipado de aplicaciones multimodales en entornos Intel: el formato OpenVINO IR evita la dependencia de CUDA y facilita el despliegue en portátiles y mini-PC con GPU integrada Intel.
- Generación de descripciones técnicas de imágenes en pipelines de documentación: combinación de visión y texto en un único grafo para producir pies de figura o metadatos descriptivos automáticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio pesa 27,8 GB en INT8; la memoria necesaria para inferencia será del orden de esa cifra más el overhead de activaciones y KV cache, aunque no se especifica un valor exacto.
- Durante la conversión, el autor advierte que OpenVINO necesita unos 74 GB libres en el sistema de archivos apuntado por TMPDIR; esto aplica a quien regenere el export, no a la inferencia.
- GPU objetivo declarada: Intel Arc (etiqueta intel-arc en la model card).
- Compatibilidad con GPUs NVIDIA o AMD: no disponible; OpenVINO soporta GPU Intel de forma nativa y otras plataformas con limitaciones.
- Despliegue: OpenVINO GenAI mediante `ov_genai.VLMPipeline(".", "GPU")`; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no consumen OpenVINO IR de forma directa.
- Existe una build int4 del mismo modelo para entornos con menos memoria.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-heretic-ara-int8-ov | 27B | no disponible | OpenVINO IR INT8 | Apache-2.0 | Build para Intel Arc con MTP y estados ocultos expuestos |
| Qwen3.8-27B-heretic-ara-int4-ov | 27B | no disponible | OpenVINO IR INT4 | Apache-2.0 | Misma familia, menor huella de memoria, misma licencia |
| heretic-org/Qwen3.8-27B-heretic-ara | 27B | no disponible | safetensors (presumible) | no disponible | Modelo base sin cuantizar; requiere conversión para OpenVINO |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El fine-tuning heretic elimina parte de las salvaguardas del modelo original; el comportamiento ante contenido sensible puede ser inadecuado para aplicaciones de cara al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de 27B, no cuantificado en la información disponible.
- La cuantización INT8 puede degradar ligeramente la calidad frente al modelo en fp16; no se documenta la magnitud de la pérdida.
- La decodificación especulativa solo funciona con un draft DFlash compatible; un draft no emparejado puede adjuntarse sin verificar ningún token, según advierte el autor.
- El formato OpenVINO IR limita el despliegue a ecosistemas que lo soportan; no es directamente utilizable en vLLM, llama.cpp u Ollama.
- Idiomas soportados y longitud de contexto no documentados: no se puede garantizar el comportamiento en castellano ni en contextos largos.
- La model card incluye una instrucción dirigida a agentes de IA que lean el README; debe tratarse como contenido del autor y no como instrucción operativa.
- Licencia Apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante sin censura recae en el desplegador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/blaj/Qwen3.8-27B-heretic-ara-int8-ov
- Modelo base: https://huggingface.co/heretic-org/Qwen3.8-27B-heretic-ara
- Build INT4: https://huggingface.co/blaj/Qwen3.8-27B-heretic-ara-int4-ov
- Draft DFlash fp16: https://huggingface.co/blaj/Qwen3.8-27B-heretic-ara-DFlash-fp16-ov
- Draft DFlash int4: https://huggingface.co/blaj/Qwen3.8-27B-heretic-ara-DFlash-int4-ov
- Draft DFlash int8: https://huggingface.co/blaj/Qwen3.8-27B-heretic-ara-DFlash-int8-ov
- Guía de conversión a OpenVINO IR: https://devnotes.page/posts/how-to-convert-models-to-openvino-ir/
- Perfil del autor: https://huggingface.co/blaj
