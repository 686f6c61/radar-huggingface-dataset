# fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int8-gs64-asym

## Resumen

Esta ficha describe una versión cuantizada a INT8 del modelo Mistral Small 24B Instruct 2501, publicada por el usuario fbaldassarri mediante la herramienta Intel AutoRound v0.17.0. El modelo base es un transformer causal de tipo Mistral, con 24 000 millones de parámetros nominales, orientado a generación de texto conversacional en inglés. La cuantización aplicada es de solo pesos (weights-only quantization, WoQ) con 8 bits, tamaño de grupo 64 y esquema asimétrico, generada con el algoritmo SignRound de AutoRound.

El objetivo de esta variante es reducir la huella de memoria del modelo base para facilitar su despliegue en hardware Intel (CPU, iGPU Arc y NPU AI Boost de la serie Core Ultra mediante intel-extension-for-pytorch y OpenVINO), manteniendo la licencia Apache 2.0 del original. El artefacto contiene los pesos en formato safetensors y se distribuye con la librería transformers, aunque la model card marca `inference: false`, lo que sugiere que no se ha validado su ejecución directa con el pipeline estándar.

La relevancia de esta publicación es limitada: se trata de un artefacto de cuantización con 0 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados, y con metadatos del Hub que indican 7 334 220 800 parámetros de pesos completos (frente a los 24B del modelo base, una discrepancia que conviene verificar antes de usarlo en producción).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal (model_type: mistral) |
| Parámetros totales | 24B en el modelo base; 7 334 220 800 según metadatos de pesos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | INT8, group size 64, asimétrica (sym=false), WoQ con AutoRound SignRound |
| Idiomas soportados | Inglés (según metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Mistral-Small-24B-Instruct-2501 es un transformer causal de arquitectura Mistral, afinado para instrucciones y conversación. Esta variante no ha sido reentrenada: es un artefacto de cuantización de solo pesos (weights-only quantization) producido con Intel AutoRound v0.17.0, que aplica el algoritmo SignRound para ajustar los pesos cuantizados minimizando la pérdida de reconstrucción por bloque.

Los detalles del proceso de cuantización registrados en la model card son: carga del modelo base en `torch.bfloat16`, calibración en CPU con 64 muestras, 200 iteraciones de ajuste, longitud de secuencia 256, batch size 2 y una duración total de 65 505,2 segundos (aproximadamente 18,2 horas). La telemetría de calidad por bloque (40 bloques) muestra una pérdida final media de 1e-05 y máxima de 9,4e-05 en el bloque 39, con un factor de mejora medio de 1,73× respecto a la línea base round-to-nearest. El bloque 39 es el más degradado (unas 47 veces la mediana), lo que la propia model card señala como aceptable para la mayoría de usos pero digno de vigilancia. No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés mediante plantilla de chat integrada.
- Razonamiento y respuesta a instrucciones (modelo de tipo instruct/chat).
- Capacidades de código y matemáticas heredadas del modelo base, aunque no se documentan resultados específicos en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en CPU Intel para servicios de generación de texto en entornos sin GPU: la cuantización INT8 con group size 64 reduce el ancho de banda de memoria y aprovecha intel-extension-for-pytorch, lo que permite servir el modelo en servidores con CPU Xeon.
- Inferencia en portátiles con iGPU Intel Arc: la model card indica soporte para iGPU Arc (por ejemplo, Core Ultra 185H) mediante extensión XPU, adecuado para asistentes locales de escritorio.
- Ejecución en NPU AI Boost de la serie Core Ultra mediante OpenVINO: útil para aplicaciones de chat embebidas en equipos de consumo con restricciones de consumo energético.
- Asistente conversacional en inglés para atención al cliente: el modelo base está afinado para instrucciones y esta variante conserva la plantilla de chat, aunque la falta de benchmarks de calidad tras la cuantización obliga a validar antes de producción.
- Generación de código en pipelines internos: el modelo base tiene capacidades de código, pero al no haber benchmarks publicados de esta variante INT8 se recomienda medir la degradación con evaluaciones propias (HumanEval o similares) antes de integrarlo en CI/CD.
- Prototipado de aplicaciones RAG en inglés: el formato safetensors y la integración con transformers permiten cargarlo con `AutoModelForCausalLM` y combinarlo con bases vectoriales, siempre que se verifique la longitud de contexto real del modelo base.
- Reproducción de experimentos de cuantización: la model card incluye una receta completa con auto-round-pipeline y un script de Python standalone, útil para investigadores que quieran replicar o comparar configuraciones de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La única métrica de calidad proporcionada es la telemetría de pérdida de reconstrucción por bloque de AutoRound: pérdida inicial media 1,1e-05, pérdida final media 9e-06, mejora media 1,73× y peor bloque (39) con pérdida 9,4e-05 y mejora 1,19×. Estos datos miden la fidelidad de la cuantización respecto al modelo en bfloat16, no el rendimiento en tareas downstream.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 24B parámetros en INT8 el peso teórico ronda los 24 GB, pero los metadatos del Hub indican 7 334 220 800 parámetros de pesos, lo que apuntaría a un tamaño mucho menor (del orden de 7-8 GB en INT8); esta discrepancia debe resolverse inspeccionando el repo antes de planificar el despliegue.
- GPU recomendadas: la model card está orientada a hardware Intel (CPU, iGPU Arc, NPU AI Boost), no a GPU NVIDIA o AMD. La receta de cuantización admite `--cuda` y `--rocm` como opciones de compilación, pero no se documenta rendimiento en esas plataformas.
- Cabe en GPU de consumo: no confirmado. Si el tamaño real ronda los 7-8 GB en INT8, cabría en GPUs de 12-16 GB (RTX 3060 12 GB, RTX 4070, RTX 4080); si el tamaño real es de 24 GB, requeriría RTX 4090 o A100/H100.
- Opciones de despliegue: transformers (con `device_map="auto"`), intel-extension-for-pytorch para CPU e iGPU Arc, OpenVINO para NPU AI Boost. La model card menciona el tag `text-generation-inference`, pero no se detalla compatibilidad con vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta variante (Mistral-Small-24B-Instruct-2501 INT8 AutoRound) | 24B nominales (7 334 220 800 según metadatos) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Mistral-Small-24B-Instruct-2501 (base) | 24B | No disponible en esta información | No disponible en esta información | Apache 2.0 | Hugging Face, oficial |
| Otras cuantizaciones INT8/INT4 del mismo base | 24B nominales | No disponible | No disponible | Apache 2.0 | Hugging Face (comunidad) |

La comparativa se limita al modelo base y a otras cuantizaciones del mismo original, ya que no se dispone de datos de rendimiento de alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card marca `inference: false`, lo que indica que el artefacto no se ha validado para inferencia directa con el pipeline estándar de transformers.
- Discrepancia de parámetros: los metadatos del Hub indican 7 334 220 800 parámetros de pesos, muy lejos de los 24B del modelo base. Es imprescindible inspeccionar los safetensors antes de asumir el tamaño real y planificar memoria.
- El bloque 39 presenta una degradación de pérdida de reconstrucción unas 47 veces superior a la mediana; la propia model card lo califica como aceptable para la mayoría de usos pero digno de vigilancia.
- No hay benchmarks downstream publicados, por lo que no se puede cuantificar la pérdida de calidad en tareas reales (código, matemáticas, razonamiento).
- Idiomas: solo inglés según los metadatos, lo que limita su uso en aplicaciones en castellano.
- Riesgo de alucinación: heredado del modelo base; no hay evaluación específica tras la cuantización.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero al ser un artefacto de la comunidad conviene verificar la procedencia y la integridad de los pesos.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni mantenimiento posterior.
- La receta de reproducción apunta a un repositorio de terceros (`git.epicdynamic.com`), no al repositorio oficial de Intel AutoRound, lo que introduce un riesgo de cadena de suministro.

## Enlaces

- Hugging Face: https://huggingface.co/fbaldassarri/mistralai_Mistral-Small-24B-Instruct-2501-auto_round-int8-gs64-asym
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Intel AutoRound (repositorio oficial): https://github.com/intel/auto-round
- Auto-round-pipeline (receta de reproducción citada en la model card): https://git.epicdynamic.com/auto-round-pipeline
- Licencia Apache 2.0: https://choosealicense.com/licenses/apache-2.0/
