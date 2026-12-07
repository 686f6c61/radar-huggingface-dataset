# en5yme/Yoshino2-4B-A2B

## Resumen

Yoshino2 4B A2B es un modelo de lenguaje de tipo mezcla de expertos (MoE) construido por el usuario independiente en5yme a partir de cuatro clones del modelo MiniCPM5 1B de OpenBMB, fusionados mediante Mergekit-MoE. El resultado es un modelo que declara 4.000 millones de parámetros totales con dos expertos activos por token, y que ha sido afinado con destilación de estilo de razonamiento a partir de Nemotron-3.5-Lightning-30B-A3B de NVIDIA. Su objetivo declarado es llevar capacidades de razonamiento de modelos grandes a entornos de borde (edge).

El modelo se distribuye bajo licencia MIT para el fine-tune, aunque el autor advierte que el modelo base MiniCPM5 1B conserva su licencia Apache 2.0 y que el repositorio no incluye el fichero de licencia original del base. Es un proyecto altamente experimental: el autor indica explícitamente que no se han publicado benchmarks y que no está recomendado para entornos de producción. Además, señala que la cuantización a GGUF con la herramienta de Llama.cpp produce errores.

La relevancia de esta ficha es doble: por un lado, documenta un experimento de destilación y fusión MoE de bajo coste; por otro, sirve como caso de advertencia sobre las limitaciones de los modelos derivados de terceros sin evaluación publicada. El repositorio tiene 57 descargas y 0 likes en el momento de la consulta, con un tamaño de 5,2 GB en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) construida con Mergekit-MoE a partir de 4 clones de MiniCPM5 1B |
| Parametros totales | 2.609.604.096 (2,6 B reales en safetensors; el autor declara 4 B nominales) |
| Parametros activos | 2 expertos activos por token (aprox. la mitad del total, segun el autor) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el autor indica que la cuantizacion GGUF con Llama.cpp falla |
| Idiomas soportados | en (ingles) |
| Licencia | MIT para el fine-tune; el base MiniCPM5 1B es Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE generado con Mergekit-MoE, que combina cuatro copias del modelo MiniCPM5 1B de OpenBMB en una sola estructura de mezcla de expertos. Según la model card, se activan dos expertos por token. El número real de parámetros en los ficheros safetensors es de 2.609.604.096, inferior a los 4.000 millones que sugiere el nombre del modelo, lo que conviene tener en cuenta al planificar el despliegue.

El entrenamiento consistió en un SFT con Unsloth sobre un dataset sintético de 10.817 pares pregunta/respuesta (aproximadamente 135 MB), generado con un mecanismo de auto-prompt y un framework de destilación propio. El dataset incluye muestras de un solo turno y muestras de contexto profundo con 4 prompts, y se entrenó durante 3 épocas con QLoRA. El estilo de razonamiento se destila de Nemotron-3.5-Lightning-30B-A3B de NVIDIA. No se documentan datos sobre número de tokens de entrenamiento, composición del corpus base ni uso de RLHF o DPO.

## Capacidades

- Generación de texto en inglés.
- Razonamiento con estilo destilado de un modelo mayor (Nemotron Lightning 30B A3B), orientado a tareas de varios pasos.
- Procesamiento de contexto multi-turno, según el dataset de entrenamiento con muestras de 4 prompts de contexto profundo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de visión, audio u otras modalidades.
- Capacidad multilingüe limitada al inglés según la model card.
- No se documenta modo thinking explícito ni etiquetas think en la información disponible.

## Casos de uso

- Prototipado de razonamiento en dispositivos de borde: el tamaño reducido (2,6 B reales) permite experimentar con cadenas de razonamiento en hardware limitado, aunque sin garantías de calidad por falta de benchmarks.
- Investigación sobre fusión MoE: sirve como caso de estudio reproducible de Mergekit-MoE combinando cuatro clones de un modelo de 1 B.
- Experimentos de destilación de estilo: útil para comparar la salida de un modelo pequeño destilado de un 30B A3B frente al profesor en tareas controladas.
- Generación de texto en inglés para tareas internas no críticas, como borradores o resúmenes, siempre con revisión humana.
- Evaluación académica de modelos derivados: permite analizar el impacto de la licencia Apache 2.0 del base en un fine-tune MIT.
- Pruebas de cuantización y despliegue: dado que el autor reporta fallos con GGUF, puede emplearse para estudiar alternativas de cuantización en safetensors o FP8.
- No se recomienda su uso en atención al cliente, producción ni pipelines críticos, tal como advierte el propio autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que el modelo es altamente experimental y que no ha sido evaluado al momento del lanzamiento.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 5,2 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en cuantización de 8 bits: alrededor de 2,6-3 GB para pesos, si se logra cuantizar correctamente.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 y H100 para despliegues con mayor concurrencia.
- Cabe en GPU de consumo: sí, en modelos con 8 GB o más de VRAM en FP16, y en 6 GB con cuantización de 8 bits.
- Opciones de despliegue: vLLM y TGI para safetensors; llama.cpp y Ollama quedan condicionados al fallo de cuantización GGUF reportado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yoshino2 4B A2B | 2,6 B reales (4 B nominales), MoE 2 activos | no disponible | sin benchmarks | MIT (fine-tune) / Apache 2.0 (base) | Hugging Face, 57 descargas |
| MiniCPM5 1B (base) | 1 B denso | no disponible en esta ficha | no disponible | Apache 2.0 | Hugging Face |
| Nemotron-3.5-Lightning-30B-A3B (profesor) | 30 B MoE, 3 B activos | no disponible en esta ficha | no disponible | no disponible en esta ficha | Hugging Face |

La comparación directa con alternativas de la misma categoría (MoE pequeños destilados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente experimental y no recomendado para producción por el propio autor.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en MMLU, HumanEval, GSM8K ni otras tareas.
- Riesgo elevado de alucinación y de errores de razonamiento, dado el tamaño y la falta de evaluación.
- Solo soporta inglés según la model card.
- La cuantización GGUF con Llama.cpp falla según el autor, lo que limita el despliegue en llama.cpp y Ollama.
- Discrepancia entre el nombre (4B) y los parámetros reales en safetensors (2,6 B), lo que puede afectar a la planificación de recursos.
- Licencia: el fine-tune es MIT, pero el base MiniCPM5 1B conserva Apache 2.0 y el repositorio no incluye el fichero de licencia original; conviene verificar el cumplimiento antes de uso comercial.
- Sesgos conocidos: no documentados, pero heredados del dataset sintético y del modelo base.
- Contexto máximo no documentado: no se puede garantizar el rendimiento en ventanas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/en5yme/Yoshino2-4B-A2B
- Dataset de destilación: https://huggingface.co/datasets/en5yme/Nemotron-3.5-Lightning-30B-A3B-Distill
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Repositorio de Mergekit: https://github.com/arcee-ai/mergekit
- Unsloth: https://github.com/unslothai/unsloth
- Nemotron Lightning 30B A3B (profesor): no disponible en la información proporcionada.
