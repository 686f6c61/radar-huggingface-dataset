# anguoyang/electra-bert-base-discrim-google-qcs6490

## Resumen

Esta ficha documenta una medición de rendimiento del discriminador ELECTRA BERT Base de Google sobre el SoC Qualcomm QCS6490, publicada por el usuario anguoyang en Hugging Face. No se trata de un modelo nuevo ni de un fine-tuning: el repositorio contiene únicamente números de perfilado y la metodología empleada, sin pesos ni artefactos compilados. El modelo subyacente es el discriminador ELECTRA-base, un transformer encoder de arquitectura BERT con alrededor de 110 millones de parámetros, entrenado con el objetivo de detección de tokens reemplazados (replaced token detection) en lugar del enmascaramiento clásico.

La relevancia de esta publicación es de carácter práctico para despliegue en el borde: es la primera medición pública de este modelo en la Dragonwing RB3 Gen 2 Vision Kit (QCS6490) mediante el runtime QNN de Qualcomm, con un tiempo de inferencia estimado de 983,9 ms para una entrada de 384 tokens en fp32 sin cuantización explícita. El dato sirve como referencia para quien planifique inferencia de modelos encoder en hardware Qualcomm de gama IoT/edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (ELECTRA discriminator) |
| Parametros totales | Aproximadamente 110 millones (ELECTRA-base estándar; no confirmado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens en la medición publicada (la configuración estándar de ELECTRA-base es 512; no confirmado aquí) |
| Tipos de cuantizacion | fp32 ONNX sin cuantización explícita en la medición; no se documentan otras variantes |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (licencia del modelo upstream, según la model card) |
| Formato de pesos | No se publican pesos; la medición usa un ONNX exportado de 438.081.406 bytes |

## Arquitectura y entrenamiento

El modelo es el discriminador de ELECTRA-base, un encoder transformer con atención bidireccional y representaciones tipo BERT. ELECTRA se entrena con un objetivo de replaced token detection: un generador pequeño propone tokens sustitutos y el discriminador aprende a clasificar cada token como original o reemplazado, lo que proporciona señal densa en todas las posiciones y resulta más eficiente en muestra que el masked language modeling clásico. La model card no aporta detalles sobre el dataset de entrenamiento, el número de tokens vistos ni si hubo fases de ajuste adicionales.

La innovación documentada en este repositorio no es arquitectónica sino de perfilado: el ONNX se exportó desde la definición `electra_bert_base_discrim_google` de `qai-hub-models` 0.66.0 y se ejecutó en un único grafo con la API de Qualcomm AI Hub (`submit_inference_job` con `profile=True`). El valor reportado es `execution_summary.estimated_inference_time`, es decir, una estimación por grafo y no una latencia extremo a extremo de aplicación. La entrada es token ids 1×384 más attention mask 1×384, y la salida son predicciones por token 1×384.

## Capacidades

- Clasificación por token (detección de tokens reemplazados), que es la tarea nativa del discriminador ELECTRA.
- Extracción de representaciones contextuales por token, aprovechable para tareas encoder downstream (clasificación de secuencias, NER, QA extractiva) tras fine-tuning.
- Inferencia en hardware edge Qualcomm mediante QNN, con un grafo ONNX de entrada única.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Detección de tokens corruptos o anómalos en pipelines de preprocesado: el modelo clasifica cada posición de una secuencia de 384 tokens, lo que permite señalar posiciones sospechosas antes de etapas posteriores.
- Clasificación de texto en el borde: partiendo del checkpoint ELECTRA-base y aplicando un fine-tuning con cabeza de clasificación, puede ejecutarse en dispositivos QCS6490 con presupuesto de aproximadamente un segundo por inferencia en fp32.
- Extracción de entidades en dispositivos IoT: la salida por token (1×384) se mapea directamente a etiquetas BIO para NER tras fine-tuning, sin necesidad de decodificación autoregresiva.
- Filtrado de contenido en local: usar el encoder como extractor de características y una cabeza ligera para moderación o triaje de textos en el dispositivo, evitando enviar datos a la nube.
- Referencia de rendimiento para selección de hardware: el dato de 983,9 ms en QCS6490 permite comparar con otras plataformas antes de comprometer un diseño de producto.
- Validación de pipelines de compilación QNN: el job de compilación y el de perfilado publicados sirven como caso reproducible para verificar que la exportación ONNX y el runtime QNN funcionan con encoders BERT de este tamaño.
- Benchmarking interno de cuantización: al disponer de la línea base en fp32, se puede medir la ganancia de pasar a int8 o int16 en el mismo dispositivo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tiempo de inferencia estimado (QCS6490, QNN, fp32) | 983,9 ms (983.877 µs) |
| Entrada | token ids 1×384 + attention mask 1×384 |
| Salida | predicciones por token 1×384 |
| Dispositivo | Dragonwing RB3 Gen 2 Vision Kit (QCS6490) |
| Runtime | QNN |
| Precisión | fp32 ONNX, opciones de compilación por defecto de AI Hub |
| Tamaño del ONNX | 438.081.406 bytes |
| Fecha de medición | 2026-11-27 |
| IDs de job | compilación `jgdyznmrg`, perfilado `j5w01wrmp` |

No se han publicado resultados de benchmarks de calidad (GLUE, SQuAD, MMLU u otros) en la información disponible. La model card solo reporta el perfilado de latencia descrito.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El modelo se ejecuta en el NPU/SoC del QCS6490 mediante QNN, no en GPU dedicada.
- GPU recomendadas: no aplica en la medición publicada; el objetivo es el acelerador integrado del QCS6490.
- Cabe en hardware consumer: sí, en el sentido de que el QCS6490 es un SoC de gama IoT/edge; no se reportan mediciones en RTX 4090, A100 ni H100.
- Opciones de despliegue: Qualcomm AI Hub con runtime QNN (verificado); el ONNX exportado es portable a otros runtimes, aunque no se documentan pruebas con vLLM, llama.cpp, Ollama ni TGI (herramientas orientadas a modelos generativos, no a encoders de este tipo).
- Latencia y throughput: 983,9 ms por inferencia estimada por grafo en fp32; no se reporta throughput ni latencia extremo a extremo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en QCS6490 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ELECTRA BERT Base Discriminator (esta medición) | ~110 M | 384 tokens en la medición | 983,9 ms (fp32, QNN) | Apache-2.0 (upstream) | Números públicos; sin pesos en este repo |
| BERT-base | ~110 M | 512 tokens (estándar) | No disponible en la información | Apache-2.0 | Pesos públicos en Hugging Face |
| RoBERTa-base | ~125 M | 512 tokens (estándar) | No disponible en la información | MIT | Pesos públicos en Hugging Face |
| DeBERTa-v3-base | ~86 M (backbone) | 512 tokens (estándar) | No disponible en la información | MIT | Pesos públicos en Hugging Face |

La comparación se limita a arquitectura y licencia: no hay mediciones equivalentes en QCS6490 para los modelos alternativos en la información proporcionada, por lo que no es posible comparar latencia de forma directa.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni artefactos compilados; solo publica números y método. No es directamente desplegable.
- La cifra de 983,9 ms es una estimación por grafo (`estimated_inference_time`), no una latencia extremo a extremo de aplicación; el coste real de un pipeline completo será mayor.
- La medición se hizo en fp32 sin cuantización explícita; los tiempos con int8 o int16 no se reportan.
- La longitud de entrada medida es 384 tokens; el comportamiento con secuencias más largas no está documentado en esta ficha.
- No se documentan idiomas soportados ni evaluación de sesgos del modelo upstream.
- Riesgo de alucinación: no aplica de forma directa a un encoder discriminativo, pero sí existe riesgo de clasificaciones erróneas en dominios fuera de la distribución de entrenamiento.
- La licencia Apache-2.0 corresponde al modelo upstream según la model card; el uso comercial de los números publicados no está restringido explícitamente, pero conviene verificar los términos del repositorio y de Qualcomm AI Hub.
- El autor ofrece un enlace de solicitud de evaluación e integración externa; se trata de un servicio de terceros y no forma parte del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/anguoyang/electra-bert-base-discrim-google-qcs6490
- Colección de mediciones qcs-model-zoo: https://github.com/anguoyang/qcs-model-zoo
- Seguimiento del barrido qcs-bench: https://github.com/anguoyang/qcs-bench
- Solicitud de evaluación e integración: https://forwarddeployedge.com/solutions/evaluation/
- Paper de ELECTRA: no disponible en la información proporcionada
- Blog o demo oficial: no disponible en la información proporcionada
