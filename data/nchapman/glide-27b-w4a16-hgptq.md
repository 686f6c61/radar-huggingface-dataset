# nchapman/GLiDE-27B-W4A16-HGPTQ

## Resumen

GLiDE-27B-W4A16-HGPTQ es una cuantizacion de 4 bits del modelo fastino/GLiDE-27B, el modelo de decision multimodal de referencia de Fastino Labs. El modelo base es un transformer de 27B parametros (26.085.330.160 reales segun safetensors) destilado a partir de profesores de razonamiento, disenado para emitir decisiones calibradas de enrutamiento y clasificacion en un unico paso forward, sin generacion autoregresiva de tokens. Esta version, publicada por el usuario nchapman, aplica cuantizacion GPTQ con rotacion Hadamard (HGPTQ) a pesos W4A16 y conserva la cabeza de decision en BF16 exacto.

La relevancia de esta ficha reside en que comprime el modelo base de 48,59 GiB en BF16 a 14,69 GiB en disco (factor 3,31x), lo que permite servirlo en GPUs de consumo de 24 GB como la RTX 3090 o la RTX 4090. Segun el autor, mantiene un 100,00% de acuerdo top-1 en decisiones y una similitud coseno de logits de 0,9995 respecto al modelo de 16 bits, lo que lo hace apto para inferencia de produccion con el runtime warp34 y sus endpoints `/v1/decisions` y `/v1/systemone`.

El modelo se distribuye bajo licencia fastino-community (etiquetada como `other` en Hugging Face) y esta empaquetado en formato safetensors con `compressed-tensors`, compatible con la libreria transformers y con la pipeline `zero-shot-classification`. No se dispone de informacion sobre idiomas soportados ni sobre el dataset de entrenamiento en la documentacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cabeza de decision calibrada; tag `qwen3_5` |
| Parametros totales | 26.085.330.160 (26,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16 GPTQ con rotacion Hadamard (HGPTQ); backbone y encoder visual en 4 bits calibrado, cabeza de decision en BF16 exacto |
| Idiomas soportados | no disponible |
| Licencia | fastino-community (etiqueta `other` en Hugging Face) |
| Formato de pesos | safetensors con `compressed-tensors` |

## Arquitectura y entrenamiento

El modelo base GLiDE-27B es un transformer multimodal de 27B parametros que combina un backbone de lenguaje con un encoder visual y una cabeza de lectura (`readout.safetensors`) que produce probabilidades calibradas. La arquitectura se etiqueta como `qwen3_5` en Hugging Face, lo que sugiere una base derivada de la familia Qwen 3.5, aunque no se detalla en la informacion disponible. El modelo ha sido destilado a partir de profesores de razonamiento ("reasoning teachers") para realizar decisiones de enrutamiento y clasificacion en un unico paso forward, es decir, sin decodificacion autoregresiva de tokens.

La innovacion principal de esta version cuantizada es la preservacion exacta de la cabeza de decision en BF16 mientras el resto de pesos se comprime a 4 bits con GPTQ y rotacion Hadamard. Esta separacion permite mantener la calibracion de las probabilidades de salida, algo critico para un modelo de decision, y segun el autor se traduce en un 100,00% de acuerdo top-1 con el modelo BF16 y una similitud coseno de 0,9995 en los logits de la cabeza. No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion zero-shot y enrutamiento de decisiones en un unico paso forward, sin generacion de tokens.
- Procesamiento multimodal image-text-to-text: acepta imagenes y texto como entrada.
- Emision de probabilidades calibradas a traves de la cabeza de decision en BF16.
- Endpoints de inferencia sin decodificacion (`/v1/decisions` y `/v1/systemone`) mediante el runtime warp34.
- Integracion con la libreria transformers y la pipeline `zero-shot-classification`.
- Compatibilidad con `compressed-tensors` para carga eficiente en memoria.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling, agentes y razonamiento multi-paso: no documentado; el diseno del modelo esta orientado a decisiones de un solo paso, no a generacion abierta.

## Casos de uso

- Enrutamiento de consultas en produccion: el modelo puede clasificar una consulta entrante y decidir a que modelo, herramienta o cola derivarla, aprovechando su cabeza de decision calibrada y su bajo coste de inferencia al no generar tokens.
- Moderacion y clasificacion de contenido: con entrada image-text-to-text, puede etiquetar contenido multimodal en categorias predefinidas mediante zero-shot classification, sin necesidad de reentrenamiento por cada nueva taxonomia.
- Triaje de tickets de soporte: clasificacion de tickets por categoria y prioridad en un unico forward pass, con la ventaja de que el modelo cabe en una RTX 4090 y permite despliegue on-premise.
- Sistemas de recomendacion y ranking: uso de las probabilidades calibradas de la cabeza de decision para ordenar candidatos o decidir acciones en pipelines de recomendacion.
- Control de calidad visual en linea de produccion: clasificacion de imagenes industriales (defectos, categorias) combinando el encoder visual con la cabeza de decision, en hardware de consumo.
- Orquestacion de agentes: como router de bajo coste que decide que agente o herramienta debe atender una peticion, reduciendo la carga sobre modelos generativos mas grandes.
- Filtrado previo en pipelines RAG: clasificacion de la relevancia o intencion de una consulta antes de invocar un modelo generativo, ahorrando coste computacional.

## Benchmarks y rendimiento

La model card reporta metricas de fidelidad de la cuantizacion frente al modelo base BF16, no benchmarks de tareas estandar:

| Metrica | Resultado |
|---|---|
| Acuerdo top-1 en decisiones vs. BF16 | 100,00% |
| Similitud coseno de logits de la cabeza | 0,9995 |
| Reduccion de VRAM vs. BF16 | 3,31x (14,69 GiB vs. 48,59 GiB) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 14,69 GiB de pesos en disco; con overhead de runtime, encaja en GPUs de 24 GB.
- GPU recomendadas: RTX 3090 y RTX 4090 (24 GB) segun el autor; para mayor margen, A100 o H100.
- Cabe en GPU de consumo: si, en RTX 3090 y RTX 4090 con 24 GB de VRAM.
- Opciones de despliegue: runtime warp34 (`warp34 serve nchapman/GLiDE-27B-W4A16-HGPTQ`), transformers con `compressed-tensors`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el diseno sin decodificacion (zero-decode) reduce la latencia frente a modelos generativos, pero no se aportan cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. La siguiente tabla recoge unicamente los datos verificables de esta variante frente a su modelo base:

| Modelo | Parametros | Cuantizacion | VRAM/peso | Licencia |
|---|---|---|---|---|
| GLiDE-27B-W4A16-HGPTQ | 26,09B | W4A16 GPTQ + Hadamard | 14,69 GiB | fastino-community |
| GLiDE-27B (base) | 26,09B | BF16 | 48,59 GiB | fastino-community |

Comparativa con alternativas de la misma categoria (modelos de decision o clasificacion): no disponible.

## Limitaciones y advertencias

- El modelo esta disenado para decisiones de un solo paso; no es adecuado para generacion abierta de texto ni para razonamiento multi-paso extenso.
- La cuantizacion a 4 bits puede degradar casos limite no cubiertos por la calibracion, aunque el autor reporta acuerdo total con BF16 en su evaluacion.
- No se documentan sesgos conocidos, pero al ser un modelo destilado de profesores de razonamiento puede heredar sesgos de estos; no hay informacion al respecto.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las decisiones calibradas pueden ser erroneas en dominios fuera de la distribucion de entrenamiento.
- Idiomas soportados no documentados; no se puede garantizar un rendimiento multilingue.
- Licencia fastino-community: es necesario revisar los terminos en el enlace de licencia antes de uso comercial; no se detallan restricciones en la informacion disponible.
- El soporte de runtime esta optimizado para warp34; otros runtimes pueden requerir conversion adicional.
- No se especifica la longitud de contexto, lo que limita la planificacion de casos con entradas largas.

## Enlaces

- Modelo cuantizado: https://huggingface.co/nchapman/GLiDE-27B-W4A16-HGPTQ
- Modelo base: https://huggingface.co/fastino/GLiDE-27B
- Licencia: https://huggingface.co/fastino/GLiDE-27B/blob/main/LICENSE
- Runtime warp34: https://github.com/nchapman/warp34
- Laboratorio de cuantizacion: https://github.com/nchapman/warp34-quant-lab
- Coleccion de modelos de decision W4A16-HGPTQ: https://huggingface.co/collections/nchapman/decision-models-w4a16-hgptq-6b05056dfe6ebb9a6d419809
- Informe tecnico: TECHNICAL.md (referenciado en la model card, sin URL directa disponible)
