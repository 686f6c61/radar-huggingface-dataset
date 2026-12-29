# MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF es una cuantización en formato GGUF del modelo mixtraliano MoE NemoChonk-Nano-95B-A7B-Preview de Mistral AI, producida por el usuario independiente MouseWurX mediante su método propio denominado WickTrim. El modelo original es un transformer de mezcla de expertos (MoE) con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token (según la nomenclatura A7B), orientado a generación de texto y conversación. La cuantización reduce el peso a un rango de entre 27,3 GB y 45,9 GB según el fichero elegido, con precisión mixta e imatrix, para hacerlo ejecutable en hardware de consumo.

La relevancia de esta versión radica en que demuestra que un MoE de 95B puede comprimirse hasta ~46 GB manteniendo una alta fidelidad de selección del siguiente token respecto al modelo original (94,1% en Wikipedia y 95,2% en código C con el fichero IQ3_M), lo que permite ejecutar el modelo en una GPU consumer de gran VRAM (como una RTX 4090 de 24 GB con expertos en RAM del sistema) o en una estación con 48 GB. La licencia es la Mistral 5 Ecosystem Open Weight License, que restringe ciertos usos comerciales.

No se dispone de datos sobre arquitectura interna detallada (número de capas, dimensión de atención, número de expertos por capa), datos de entrenamiento ni idiomas soportados oficialmente en la información proporcionada; debe consultarse la tarjeta del modelo base de Mistral para esos detalles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), según el modelo base NemoChonk-Nano-95B-A7B-Preview |
| Parametros totales | 95.192.439.439 |
| Parametros activos | Aproximadamente 7B (denominación A7B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con precisión mixta e imatrix: IQ2_XXS (27,3 GB), IQ2_XXS (29,8 GB), IQ2_M (34,0 GB), IQ3_XXS (40,0 GB), IQ3_M (45,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" en el Hub) |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95.192.439.439 parámetros totales y aproximadamente 7B activos por token, según indica la denominación A7B. La cuantización de MouseWurX aplica una técnica propia llamada WickTrim, que combina cuantización de precisión mixta con matrices de importancia (imatrix) para minimizar la divergencia respecto al modelo original. La tarjeta del autor reporta como métrica la "tasa de acierto del siguiente token" frente al modelo completo: 84,7% en Wikipedia con el fichero IQ2_XXS de 27,3 GB, ascendiendo a 94,1% en Wikipedia y 95,2% en código C con el IQ3_M de 45,9 GB. Para calibrar el error (distancia a la distribución original), el autor reporta valores de 0,128 (27 GB), 0,114 (30 GB), 0,071 (34 GB), 0,032 (40 GB) y 0,019 (46 GB) en Wikipedia, menores que los de las cuantizaciones de referencia de Unsloth en tamaños comparables (0,263 en 27 GB, 0,059 en 38 GB).

La tarjeta no proporciona información sobre los datos de entrenamiento del modelo original ni sobre si se aplicó RLHF, DPO u otras técnicas de ajuste. Tampoco detalla la innovación técnica del modelo base. La cuantización WickTrim se describe como propia del autor y no oficial de Mistral AI, que no avala esta versión. El modelo admitiría capacidades de visión según la etiqueta "Capable of Vision" de la tarjeta, con un fichero adicional; no se especifica el componente visual.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline text-generation.
- Capacidad multimodal (visión) según la etiqueta "Capable of Vision" de la tarjeta, activable mediante un fichero adicional; el detalle del componente visual no está disponible.
- Razonamiento y generación de código, con buen desempeño en tareas de código C, Python, Rust y TypeScript (según el propio test de fidelidad del autor).
- Soporte de cuantización mixta e imatrix para preservar la calidad del modelo original.
- Etiquetas del Hub indican endpoints_compatible y conversational.
- Capacidad de ejecución local mediante llama.cpp (formato GGUF).
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, matemáticas o idiomas adicionales.

## Casos de uso

- Generación de código en local: el modelo puede ejecutarse con llama.cpp en una estación con 48 GB de VRAM o con expertos descargados a RAM del sistema, y generar código C, Python, Rust y TypeScript con una fidelidad del 95% respecto al modelo de 95B.
- Asistencia de programación en entornos con privacidad de datos: al ser un GGUF ejecutable localmente, permite completar código sin enviar prompts a servicios en la nube, útil para equipos con requisitos de confidencialidad.
- Chat conversacional de propósito general en estaciones de trabajo: con los ficheros IQ3_XXS o IQ3_M (40-46 GB) se obtiene un asistente de texto amplio, ejecutable en una RTX 4090 con expertos en RAM o en una GPU profesional de 48 GB.
- Evaluación de cuantizaciones y experimentación con imatrix: los ficheros permiten a investigadores comparar la fidelidad de WickTrim frente a otras cuantizaciones (Unsloth, Xylolabs GSQ-RCO) mediante la métrica de tasa de acierto del siguiente token.
- Procesamiento de documentación técnica y textos de Wikipedia: el autor reporta fidelidades de 94% en Wikipedia con IQ3_M, adecuado para resúmenes y extracción de información sobre corpus técnicos.
- Despliegue de bajo coste frente al modelo completo: el fichero de 45,9 GB ocupa menos de la mitad que la liberación de Mistral (53 GB), lo que reduce requisitos de almacenamiento y VRAM en entornos con presupuesto limitado.
- Uso con visión: siempre que se configure el fichero adicional de visión, el modelo puede procesar imágenes para tareas de descripción o preguntas sobre imagen, aunque la información sobre el componente visual es limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible en el sentido clásico (MMLU, HumanEval, GSM8K). La tarjeta del autor sí reporta métricas propias de fidelidad de cuantización frente al modelo original:

| Fichero | Descarga | VRAM ocupada | Wikipedia (acierto siguiente token) | Código C | Otro código |
|---|---|---|---|---|---|
| 27.3GB-IQ2_XXS | 27,3 GB | 27,0 GB | 84,7% | 89,2% | 89,6% |
| 29.8GB-IQ2_XXS | 29,8 GB | 29,0 GB | 85,9% | 89,8% | 90,3% |
| 34.0GB-IQ2_M | 34,0 GB | 33,1 GB | 88,7% | 91,6% | 92,1% |
| 40.0GB-IQ3_XXS | 40,0 GB | 39,1 GB | 92,4% | 94,1% | 94,3% |
| 45.9GB-IQ3_M | 45,9 GB | 45,1 GB | 94,1% | 95,2% | 95,7% |

Error respecto al modelo completo (Wikipedia, menor es mejor): WickTrim 27 GB 0,128; 30 GB 0,114; 34 GB 0,071; 40 GB 0,032; 46 GB 0,019. Referencias para comparar: Xylolabs GSQ-RCO 28 GB 0,133, 32 GB 0,087, 38 GB 0,056, 41 GB 0,037, 44 GB 0,023, 50 GB 0,008; Unsloth 27 GB 0,263, 38 GB 0,059, 41 GB 0,051, 50 GB 0,009; Xylolabs ficheros regulares 28 GB 0,615, 40 GB 0,096.

## Requisitos de hardware

- VRAM estimada para inferencia: según el fichero, entre 27,0 GB (IQ2_XXS 27,3 GB) y 45,1 GB (IQ3_M 45,9 GB) solo para el modelo, sin contar el margen para el chat. El autor indica que los embeddings pueden residir en memoria del sistema.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, los ficheros de 40-46 GB encajan en GPU de 48 GB (por ejemplo, A6000 o L40S) o en GPU de 24 GB con descarga de expertos a RAM. El fichero de 27 GB puede ejecutarse en GPU de 24 GB con parte de expertos en RAM o en GPU de 32 GB.
- ¿Cabe en consumer GPU?: sí, parcialmente: con una RTX 4090 (24 GB) el modelo no cabe entero y requiere descargar expertos a RAM del sistema; los ficheros de 34-46 GB requieren GPU de 40-48 GB o descomposición por capas.
- Opciones de despliegue: llama.cpp (formato GGUF nativo). Otros frameworks (vLLM, Ollama, TGI) no se mencionan en la información proporcionada, aunque GGUF es compatible con Ollama y con llama.cpp directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor advierte que los ficheros de 27 y 34 GB pueden quedarse atascados repitiendo texto, lo que afecta a la calidad percibida.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Rendimiento cuantización (Wikipedia, error) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-WickTrim (MouseWurX) | 95,2B / ~7B | No disponible | 0,128 (27 GB) a 0,019 (46 GB) | mistral-5-ecosystem-open-weight-license | Hugging Face (GGUF) |
| Xylolabs GSQ-RCO (mismo modelo base) | 95,2B / ~7B | No disponible | 0,133 (28 GB) a 0,008 (50 GB) | Same license (derivada del base) | Hugging Face (ficheros propios) |
| Unsloth (mismo modelo base) | 95,2B / ~7B | No disponible | 0,263 (27 GB) a 0,009 (50 GB) | Same license (derivada del base) | Hugging Face |
| Modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / ~7B | No disponible | Referencia (error 0) | mistral-5-ecosystem-open-weight-license | Hugging Face (53 GB safetensors) |

Observación: a 50 GB, los ficheros de Xylolabs (0,008) y Unsloth (0,009) tienen menor error que WickTrim a 46 GB (0,019); en el rango de 27-30 GB, WickTrim (0,128/0,114) es ligeramente mejor que Xylolabs GSQ-RCO (0,133) y bastante mejor que Unsloth (0,263).

## Limitaciones y advertencias

- Cuantización no oficial: Mistral AI no avala esta versión; la tarjeta del autor lo indica explícitamente.
- Ficheros pequeños (27 y 34 GB) pueden quedarse atascados repitiendo texto según el propio autor; no recomendados para producción sin validación.
- Licencia restrictiva: mistral-5-ecosystem-open-weight-license; los usos comerciales pueden estar limitados. Se recomienda revisar el texto de la licencia del modelo base antes de usar comercialmente.
- La cuantización reintroduce sesgos y errores propios del autor del fichero, no solo del modelo original; la fidelidad del 84,7%-95,7% implica divergencias en las respuestas respecto al modelo completo.
- Riesgo de alucinación inherente al modelo base, no evaluado en la información disponible.
- Idiomas soportados no disponibles; aunque el modelo probablemente sea multilingüe como el base, no se confirma en la tarjeta.
- Longitud de contexto no disponible; no se puede garantizar un máximo de tokens seguros.
- El modelo es multimodal solo con un fichero adicional de visión, cuya documentación es escasa.
- No se ofrecen benchmarcks estándar (MMLU, HumanEval, GSM8K); la evaluación de calidad se limita a métricas de fidelidad del autor.

## Enlaces

- Hugging Face: https://huggingface.co/MouseWurX/NemoChonk-Nano-95B-A7B-Preview-WickTrim-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Repositorio de código: https://github.com/MouseWurX/WickTrim
- Paper técnico (Space): https://huggingface.co/spaces/MouseWurX/WickTrim-paper
- Paper Lightwell: https://huggingface.co/spaces/MouseWurX/Lightwell-paper
- Gráfico de error de WickTrim: https://mousewurx-wicktrim-paper.static.hf.space/graphs/nemochonk-fresh-wiki.svg
- Paper "Different is not worse": https://huggingface.co/spaces/MouseWurX/Different-is-not-worse
- Vídeo explicativo: https://www.youtube.com/watch?v=_x4YjVZVz5Q
- Perfil del autor: https://huggingface.co/MouseWurX
- Anuncio de Mistral: https://x.com/MistralAI/status/2133583970558263676
