# llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GPTQ-Int4

## Resumen

Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GPTQ-Int4 es una cuantizacion de 4 bits (GPTQ) del modelo llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved, que a su vez es una version "decensored" (abliterated) de Qwen/Qwen3.8-27B. El autor, llmfan46, es un contribuidor independiente que publica variantes sin censura de modelos populares mediante la herramienta Heretic v2.0.0.dev0 y una variante del metodo Magnitude-Preserving Orthogonal Ablation (MPOA). El objetivo declarado es reducir drásticamente las negativas del modelo (de 91/100 a 3/100 en su test interno) preservando la calidad original, con una divergencia KL de 0.0244 respecto al modelo base.

El modelo conserva los 15 tensores MTP (Multi-Token Prediction) del modelo original, lo que lo diferencia de otras ablations que los eliminan o degradan. Con 27.781 millones de parametros totales y pipeline image-text-to-text, se posiciona como un modelo multimodal de tamano medio-grande, cuantizado a 4 bits para reducir su huella de memoria a aproximadamente 19,6 GB en repositorio.

Es relevante para desarrolladores que necesitan un modelo multimodal con contexto conversacional sin restricciones de contenido para investigacion, generacion creativa o entornos controlados, y que quieran ejecutarlo en hardware mas asequible gracias a la cuantizacion GPTQ-Int4. La licencia Apache 2.0 facilita su uso comercial, aunque las implicaciones eticas del "uncensoring" requieren evaluacion cuidadosa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tipo qwen3_5, con 15 tensores MTP (Multi-Token Prediction) preservados |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ-Int4 (4 bits); el modelo base sin cuantizar esta disponible por separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (GPTQ) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.8-27B, un transformer multimodal de tipo qwen3_5 con capacidad image-text-to-text. La intervencion principal es una ablation de direcciones de rechazo aplicada sobre componentes especificos: attn.o_proj, attn.out_proj y mlp.down_proj. Segun la model card, se uso Heretic v2.0.0.dev0 con una variante de MPOA (Magnitude-Preserving Orthogonal Ablation), que proyecta ortogonalmente las representaciones para eliminar la direccion de "refusal" preservando la magnitud de los pesos. Los parametros de ablation incluyen direction_index 34.80, y pesos maximos y minimos por componente (por ejemplo, attn.out_proj.max_weight 1.95 en posicion 39.33).

La innovacion destacable es la preservacion integra de los 15 tensores MTP del modelo original (mtp.fc, mtp.layers.0.mlp.*, mtp.layers.0.self_attn.*, mtp.norm, mtp.pre_fc_norm_embedding, mtp.pre_fc_norm_hidden), lo que mantiene la capacidad de decodificacion especulativa multi-token nativa. No se detallan en la informacion disponible los datos de entrenamiento originales (numero de tokens, composicion del dataset, uso de RLHF/DPO) ni el proceso de cuantizacion GPTQ mas alla de que es una conversion del modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje.
- Razonamiento y respuesta a preguntas de conocimiento general y profesional (MMLU evaluado).
- Decodificacion especulativa nativa mediante los 15 tensores MTP preservados, que puede acelerar la inferencia en implementaciones compatibles.
- Comportamiento "uncensored": reduce las negativas y el tono moralizante del modelo original (3/100 frente a 91/100 en el test del autor).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablation de direcciones de rechazo afecta al comportamiento sin degradar drasticamente la calidad (KL 0.0244), sirviendo como caso de estudio controlado.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativas que requieran explorar temas sensibles sin las negativas del modelo original, en entornos editoriales o de prototipado.
- Analisis de imagenes con descripcion detallada: al ser image-text-to-text, puede usarse para generar descripciones de imagenes, responder preguntas sobre contenido visual o extraer informacion de documentos escaneados.
- Evaluacion comparativa de cuantizaciones: la version GPTQ-Int4 permite medir la perdida de calidad frente al modelo sin cuantizar en tareas de MMLU y generacion abierta, con un repositorio de 19,6 GB manejable en una sola GPU.
- Despliegue en entornos con hardware limitado: la cuantizacion a 4 bits facilita ejecutar un modelo de 27,8B en GPUs de consumo alto o en instancias cloud economicas, para chatbots internos o asistentes especializados.
- Pruebas de robustez y red teaming: util para generar respuestas que un modelo censurado rechazaria, permitiendo a equipos de seguridad evaluar filtros y clasificadores de contenido.
- Prototipado de asistentes conversacionales con contexto largo: aunque la longitud de contexto no se especifica, el formato conversacional y la arquitectura Qwen permiten dialogos multi-turno; conviene validar el contexto real antes de produccion.

## Benchmarks y rendimiento

La model card proporciona resultados de MMLU y metricas de ablation, pero no de otros benchmarks estandar (HumanEval, GSM8K, etc.).

| Metrica | Este modelo (segun autor) | Modelo original Qwen/Qwen3.8-27B |
|---|---|---|
| MMLU (accuracy global) | no disponible para la version GPTQ-Int4 (el modelo base sin cuantizar reporta 0.8342, 5857/7021) | 0.8342 (83,42%) |
| Divergencia KL | 0.0244 | 0 (por definicion) |
| Negativas (refusals) | 3/100 | 91/100 |

Resultados MMLU por materia del modelo base sin cuantizar (referencia): professional_law 0.7261, moral_scenarios 0.7127, miscellaneous 0.9008, professional_psychology 0.8956, high_school_psychology 0.9667, high_school_macroeconomics 0.9036, elementary_mathematics 0.8152, moral_disputes 0.8391, prehistory 0.8837, philosophy 0.8553, high_school_biology 0.9539, professional_accounting 0.7133, clinical_knowledge 0.9000, high_school_microeconomics 0.9485, nutrition 0.8815, professional_medicine 0.8881, conceptual_physics 0.8906, high_school_mathematics 0.5827. No se han publicado resultados de benchmarks de la version GPTQ-Int4 en la informacion disponible; la cuantizacion puede introducir una degradacion adicional no cuantificada.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,6 GB en GPTQ-Int4; se recomienda al menos 24 GB de VRAM para cargar los pesos y dejar margen para el contexto y el procesamiento de imagenes.
- GPU recomendadas: NVIDIA RTX 3090/4090 (24 GB) para uso basico; A100 40/80 GB, H100 o L40S para produccion con mayor contexto y concurrencia.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y tarjetas con 24 GB o mas, siempre que se limite la longitud de contexto y el tamano de imagen.
- Opciones de despliegue: transformers con soporte GPTQ (auto-gptq o GPTQModel), vLLM (si soporta la arquitectura qwen3_5 y GPTQ), TGI con cuantizacion compatible. llama.cpp/Ollama requeririan una conversion a GGUF que no se proporciona en este repositorio.
- Latencia y throughput estimados: no disponibles. La presencia de los tensores MTP podria habilitar decodificacion especulativa en implementaciones que la soporten, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Cuantizacion | Notas |
|---|---|---|---|---|---|
| Este modelo (GPTQ-Int4) | 27,78B | no disponible | Apache 2.0 | GPTQ-Int4 | Version uncensored con MTP preservados; MMLU del base 83,42% |
| Qwen/Qwen3.8-27B (original) | 27,78B (presumiblemente) | no disponible | Apache 2.0 (presumiblemente) | no disponible | Modelo censurado de referencia; 91/100 negativas en el test del autor |
| llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-v1 | 27,78B | no disponible | Apache 2.0 | safetensors sin cuantizar | Version sin cuantizar del mismo modelo; referencia para medir la perdida por GPTQ |
| Otras ablations de Qwen de ~27B | variable | no disponible | variable | variable | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El "uncensoring" elimina en gran medida las negativas, lo que implica que el modelo puede generar contenido sensible, ofensivo o inseguro; no es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; como todo LLM, puede inventar datos, especialmente en tareas de conocimiento especializado.
- La cuantizacion GPTQ-Int4 puede degradar la calidad respecto al modelo sin cuantizar; no se aportan metricas de esa perdida.
- Longitud de contexto e idiomas soportados no estan documentados en la informacion disponible; conviene validarlos empiricamente antes de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el contenido generado puede infringir normativas o politicas de plataforma.
- El modelo se basa en Qwen3.8-27B; los sesgos del modelo original pueden persistir o amplificarse tras la ablation.
- La model card incluye avisos del autor sobre limites de almacenamiento y solicitudes de donacion; no constituyen informacion tecnica del modelo.
- No se documentan capacidades de tool calling, agentes ni modo thinking; no asumirlas sin verificar.

## Enlaces

- Hugging Face: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved-GPTQ-Int4
- Modelo base sin cuantizar: https://huggingface.co/llmfan46/Qwen3.8-27B-Ultra-Uncensored-Heretic-Native-MTP-Preserved
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-27B
- Heretic: https://heretic-project.org/
- Blog sobre MPOA / abliteration: https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Ko-fi del autor: https://ko-fi.com/llmfan46
