# nchapman/GLiDE-0.8B-W4A16-HGPTQ

## Resumen

GLiDE-0.8B-W4A16-HGPTQ es una versión cuantizada a 4 bits del modelo fastino/GLiDE-0.8B, desarrollado por Fastino Labs. Se trata de un modelo de decisión (decision model) ultraligero de 0,8 mil millones de parámetros, diseñado específicamente para clasificación y enrutamiento a escala de milisegundos en un único pase forward (single forward pass), sin fase de decodificación generativa. La cuantización la firma nchapman mediante GPTQ con rotación de Hadamard y el formato compressed-tensors.

El modelo resuelve el problema de la clasificación y el enrutamiento de baja latencia en pipelines de producción: en lugar de generar texto token a token, produce directamente una decisión calibrada a través de una cabeza de lectura (readout) que se mantiene en BF16 exacto pese a cuantizar el backbone. Esto lo hace adecuado para tareas de zero-shot classification, triaje y enrutamiento de peticiones donde la latencia y el coste por inferencia son críticos.

Con 752.393.024 parámetros reales según safetensors y un peso en disco de 0,72 GiB (frente a 1,40 GiB en BF16), el modelo cabe en GPUs de 2 GB o más. La licencia es fastino-community, lo que condiciona su uso comercial. La información disponible sobre idiomas soportados y benchmarks públicos es limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (tag qwen3_5), modelo de decisión con cabeza de lectura BF16 |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) con GPTQ y rotación de Hadamard |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (license: other) |
| Formato de pesos | safetensors, compressed-tensors |

## Arquitectura y entrenamiento

El modelo base GLiDE-0.8B emplea una arquitectura transformer (etiquetada como qwen3_5) adaptada a un paradigma de decisión: en lugar de generar secuencias de tokens, realiza una clasificación en un único pase forward mediante una cabeza de lectura (readout) que emite probabilidades calibradas. La cuantización W4A16-HGPTQ aplica GPTQ con rotación de Hadamard sobre el backbone, manteniendo el fichero readout.safetensors en BF16 exacto para preservar la calibración de las probabilidades.

Según la model card, la cuantización logra un 100,00% de acuerdo top-1 en decisiones y una similitud de coseno de logits de 0,9982 respecto al modelo base de 16 bits, lo que indica una degradación prácticamente nula en la tarea objetivo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Clasificación zero-shot: produce decisiones calibradas a partir de etiquetas definidas en tiempo de inferencia.
- Enrutamiento y triaje: apto para dirigir peticiones a distintos modelos o pipelines según la decisión emitida.
- Inferencia de un solo pase forward: sin decodificación autoregresiva, lo que reduce la latencia a escala de milisegundos.
- Endpoints de decisión: compatible con `/v1/decisions` y `/v1/systemone` del servidor warp34.
- Integración con transformers: carga mediante la librería transformers con código personalizado (custom_code).
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Enrutamiento de peticiones en producción: el modelo clasifica cada consulta entrante y la dirige al modelo o servicio adecuado en un único pase forward, lo que permite gestionar volúmenes altos con latencia de milisegundos.
- Triaje de tickets de soporte: asigna categorías y prioridades a incidencias entrantes sin generación de texto, reduciendo el coste computacional frente a un LLM generativo.
- Moderación y filtrado de contenido: clasificación zero-shot de textos en categorías predefinidas antes de que lleguen a etapas posteriores del pipeline.
- Detección de intención en asistentes conversacionales: decide la intención del usuario para activar el flujo correspondiente, aprovechando el 100% de acuerdo top-1 con el modelo BF16.
- Clasificación en dispositivos con recursos limitados: al ocupar 0,72 GiB en disco y caber en GPUs de 2 GB, puede desplegarse en hardware de borde o en instancias pequeñas en la nube.
- Enrutamiento dentro de sistemas multiagente: selecciona el agente o herramienta adecuada para cada paso de un flujo, con coste por decisión muy bajo.
- Prefiltrado en pipelines de datos: etiqueta grandes lotes de documentos de forma barata antes de un procesamiento más costoso.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 en decisiones vs. BF16 | 100,00% |
| Similitud de coseno de logits de lectura | 0,9982 |
| Reduccion de VRAM vs. BF16 | 1,94x (0,72 GiB vs. 1,40 GiB) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,72 GiB de pesos en disco; con overhead de runtime, cabe en GPUs de 2 GB o más.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM; no requiere A100 ni H100.
- GPU de consumo: sí, cabe en tarjetas de gama baja y en muchas iGPU con memoria compartida suficiente.
- Opciones de despliegue: servidor warp34 (`warp34 serve`), librería transformers con custom_code; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: latencia a escala de milisegundos según la model card; no se proporcionan cifras concretas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GLiDE-0.8B-W4A16-HGPTQ | 752 M | no disponible | fastino-community | safetensors, compressed-tensors | Cuantizado W4A16, 0,72 GiB |
| fastino/GLiDE-0.8B (base) | 0,8 B | no disponible | fastino-community | safetensors | BF16, 1,40 GiB |
| Otros modelos de decisión de la colección nchapman | no disponible | no disponible | no disponible | W4A16-HGPTQ | Varias tallas GLiDE y d3 |

No se dispone de información sobre modelos comparables de otros autores en la documentación proporcionada.

## Limitaciones y advertencias

- Licencia fastino-community: restringe el uso comercial; es necesario revisar los términos en el enlace de licencia antes de desplegar en producción.
- Modelo especializado en decisión: no está pensado para generación de texto libre, razonamiento multi-paso ni tareas generativas.
- Idiomas soportados no documentados: no se puede garantizar un rendimiento multilingüe sin evaluación previa.
- Longitud de contexto no disponible: se desconoce el límite máximo de entrada, lo que condiciona su uso con documentos largos.
- Riesgo de calibración: aunque el acuerdo top-1 es del 100% en la evaluación del autor, las probabilidades pueden desviarse en distribuciones fuera del conjunto de calibración.
- Dependencia de warp34: el rendimiento óptimo se documenta para el servidor warp34; otros runtimes pueden requerir ajustes.
- Sesgos: no se documentan sesgos conocidos, pero al no publicarse la composición del dataset de entrenamiento no puede descartarse su presencia.
- Alucinación: al ser un clasificador, el riesgo se manifiesta como etiquetas incorrectas en entradas ambiguas o fuera de distribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nchapman/GLiDE-0.8B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/fastino/GLiDE-0.8B
- Licencia: https://huggingface.co/fastino/GLiDE-0.8B/blob/main/LICENSE
- Servidor warp34: https://github.com/nchapman/warp34
- warp34-quant-lab: https://github.com/nchapman/warp34-quant-lab
- Colección Decision Models (W4A16-HGPTQ): https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe técnico: TECHNICAL.md (en el repositorio del modelo)
