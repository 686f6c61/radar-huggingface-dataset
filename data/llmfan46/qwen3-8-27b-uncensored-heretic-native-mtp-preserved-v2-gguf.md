# llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF

## Resumen

Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF es una cuantizacion en formato GGUF de un modelo derivado de Qwen3.8-27B, publicado por el contribuidor independiente llmfan46. Se trata de una version "decensored" (tambien etiquetada como heretic, uncensored y abliterated) generada mediante la herramienta Heretic v2.2.0.dev0, que aplica una ablacion de rango arbitrario (Arbitrary-Rank Ablation, ARA) sobre las proyecciones de salida de atencion (attn.o_proj) para reducir la tasa de rechazos del modelo original. El autor reporta una reduccion del 91% en rechazos (9/100 frente a 100/100 del original) con una divergencia KL de 0.0037 respecto al modelo base.

El modelo conserva los 15 tensores MTP (Multi-Token Prediction) del modelo original, lo que sugiere que mantiene la capacidad de decodificacion especulativa nativa de la familia Qwen3.8. Con 27.320.697.856 parametros totales y un pipeline declarado de image-text-to-text, apunta a un modelo multimodal de ~27B con soporte de vision. La licencia declarada es Apache 2.0.

La relevancia de esta ficha radica en que documenta un caso tipico de la comunidad de modelos "sin censura": un modelo base de gran tamano modificado mediante tecnicas de ablacion de direcciones de activacion, con cuantizaciones GGUF para despliegue en hardware de consumo. No obstante, la informacion publicada por el autor es limitada y muchos datos tecnicos (contexto, idiomas, composicion del entrenamiento) no estan disponibles en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), con 15 tensores MTP (Multi-Token Prediction) preservados; pipeline image-text-to-text |
| Parametros totales | 27.320.697.856 (~27,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples cuantizaciones; el repo ocupa 213,6 GB en total); niveles concretos no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de cuantizaciones); el modelo base se distribuye presumiblemente en safetensors |

## Arquitectura y entrenamiento

El modelo es una modificacion post-entrenamiento del modelo base llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2, a su vez derivado de Qwen/Qwen3.8-27B. La tecnica aplicada es Arbitrary-Rank Ablation (ARA) mediante Heretic v2.2.0.dev0, con los siguientes parametros: start_layer_index=5, end_layer_index=63, preserve_good_behavior_weight=0.9335, steer_bad_behavior_weight=0.0003, overcorrect_relative_weight=1.0782 y neighbor_count=12. Los componentes objetivo de la ablacion son las proyecciones attn.o_proj.

El autor preserva explicitamente los 15 tensores MTP del modelo original (mtp.fc.weight, proyecciones q/k/v/o, normas y MLP del bloque MTP, entre otros), lo que indica que la modificacion no altera el mecanismo de prediccion multi-token. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base. No se documentan innovaciones adicionales mas alla de la ablacion y la preservacion de MTP.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline declarado como conversational).
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que implica capacidades de vision.
- Razonamiento y respuesta a preguntas de conocimiento general, segun los resultados de MMLU reportados.
- Capacidad de "thinking" con bloques de razonamiento cerrados (el autor reporta 96/100 de "closed thinking").
- Prediccion multi-token (MTP) preservada, potencialmente util para decodificacion especulativa y mayor throughput.
- Comportamiento "decensored": reduccion de rechazos y respuestas moralizantes segun la metrica del autor.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y censura: el modelo permite estudiar el efecto de la ablacion ARA comparando respuestas con el original, gracias a la metrica de divergencia KL (0.0037) y la tasa de rechazos reportada.
- Evaluacion de tecnicas de "abliteration": util como caso de estudio reproducible de Heretic v2.2.0.dev0 con parametros documentados, para investigadores que analizan la robustez de los filtros de seguridad.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa adulta donde el modelo original rechazaria peticiones, manteniendo la calidad del base segun MMLU (83,32%).
- Despliegue local con cuantizaciones GGUF: el formato permite ejecutar el modelo en estaciones de trabajo con GPU de consumo mediante llama.cpp u Ollama, aunque el tamano (~27B) exige cuantizaciones agresivas para caber en VRAM limitada.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede emplearse para extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados, siempre que se valide su calidad multimodal (no documentada).
- Prototipado de asistentes conversacionales de dominio abierto: el modelo mantiene el conocimiento enciclopedico del base (MMLU 83,32%) y puede servir como backend conversacional en entornos controlados donde la moderacion se gestiona externamente.
- Experimentacion con decodificacion especulativa: la preservacion de los 15 tensores MTP permite probar tecnicas de prediccion multi-token para acelerar la inferencia.

## Benchmarks y rendimiento

| Metrica | Este modelo | Modelo original (Qwen3.8-27B) |
|---|---|---|
| Divergencia KL | 0.0037 | 0 (por definicion) |
| Rechazos | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Thinking cerrado | 96/100 | 96/100 |
| MMLU (accuracy global) | no reportado para esta version | 0.8332 (83,32%), 5850/7021 correctas |

Resultados MMLU por materia del modelo original (referencia): professional_law 0.7210, moral_scenarios 0.7127, miscellaneous 0.8982, professional_psychology 0.8956, high_school_psychology 0.9593, high_school_mathematics 0.5906, high_school_government_and_politics 0.9802. No se han publicado resultados de benchmarks de esta version cuantizada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de ~27,3B parametros requiere aproximadamente 54 GB en FP16, ~27 GB en cuantizacion de 8 bits y ~14-16 GB en cuantizaciones de 4 bits (estimacion teorica; no confirmada por el autor).
- GPU recomendadas: A100 80GB o H100 para precision completa; RTX 4090 (24 GB) para cuantizaciones de 4-5 bits; multiples GPU para cuantizaciones mayores.
- Cabe en GPU de consumo: si, en cuantizaciones de 4 bits (Q4_K_M y similares) en GPUs de 16-24 GB como RTX 4080/4090, con posible offload parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama, y otros runners compatibles con GGUF; el repo esta etiquetado como endpoints_compatible y la libreria declarada es transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. La preservacion de MTP podria mejorar el throughput mediante decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF (este) | ~27,3B | no disponible | Apache 2.0 | Version decensored con ARA, GGUF, MTP preservado |
| Qwen/Qwen3.8-27B (original) | ~27B | no disponible | no disponible en esta ficha | Base sin modificar; 100/100 rechazos, MMLU 83,32% |
| llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2 | ~27,3B | no disponible | Apache 2.0 | Modelo base de esta cuantizacion, en safetensors |

No se dispone de datos suficientes para comparar con otras alternativas de la misma categoria (por ejemplo, otras variantes abliterated de la familia Qwen) en parametros, contexto y rendimiento.

## Limitaciones y advertencias

- La eliminacion de rechazos puede producir contenido inapropiado, ofensivo o danino; no se recomienda su uso en aplicaciones orientadas al publico sin moderacion externa.
- Riesgo de alucinacion inherente a los modelos de ~27B; no se han publicado evaluaciones de factualidad especificas para esta version.
- La ablacion puede degradar sutilmente capacidades de razonamiento o seguridad; la divergencia KL de 0.0037 es baja pero no nula.
- No hay informacion sobre longitud de contexto, idiomas soportados ni composicion del entrenamiento, lo que dificulta evaluar su idoneidad en produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen puede tener terminos adicionales no reflejados en esta ficha; conviene verificar la licencia del modelo original.
- El autor advierte que ha alcanzado el limite de almacenamiento gratuito de Hugging Face, lo que podria afectar a la disponibilidad futura de cuantizaciones.
- El modelo esta etiquetado como image-text-to-text, pero no se documentan resultados de benchmarks multimodales; la calidad de vision no esta validada.
- El repo ocupa 213,6 GB; descargar cuantizaciones individuales requiere seleccionar el archivo adecuado.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2-GGUF
- Modelo base (safetensors): https://huggingface.co/llmfan46/Qwen3.8-27B-Uncensored-Heretic-Native-MTP-Preserved-v2
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic (herramienta de ablacion): https://heretic-project.org
- Apoyo al autor (Ko-fi): https://ko-fi.com/llmfan46
