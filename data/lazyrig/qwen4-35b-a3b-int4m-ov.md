# LazyRig/Qwen4-35B-A3B-int4m-ov

## Resumen

Qwen4-35B-A3B-int4m-ov es una exportacion a OpenVINO en cuantizacion mixta de solo pesos (weight-only) del modelo Qwen4-35B-A3B, un modelo MoE (Mixture of Experts) multimodal de Qwen para tareas image-text-to-text. La desarrolla el usuario LazyRig, que publica el export con receta de cuantizacion auditable (`quantization-recipe.json`) y comparativas con otras variantes cuantizadas del mismo modelo base.

El objetivo del export es reducir el peso del modelo a unos 38,51 GiB manteniendo la fidelidad respecto al BF16 original. Para ello aplica INT4 asimetrico con group size 128 a los expertos enrutados, INT8 a proyecciones seleccionadas y al LM head, y conserva algunas normas y tensores pequenos en BF16. El repositorio incluye el modelo de lenguaje, los embeddings, los grafos de vision y un draft MTP opcional.

Es relevante ahora porque permite ejecutar un MoE de 35B con unos 3B activos en hardware Intel (verificado con Arc Pro B60 de 24 GB) usando OpenVINO y OpenVINO GenAI, y porque publica metricas de calidad de cuantizacion (KL, consistencia top-1, tareas JSON) que permiten comparar el export con otras alternativas INT4 e INT8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal image-text-to-text, con draft MTP opcional |
| Parametros totales | 35B (nombre del modelo base; numero exacto no disponible) |
| Parametros activos | A3B, aproximadamente 3B activos (segun nombre del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT4 asimetrico group-size 128 en expertos enrutados; INT8 en proyecciones seleccionadas y LM head; embeddings N-gram en INT8 simetrico; BF16 en normas y tensores pequenos |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (libreria `openvino`); no disponible en GGUF ni safetensors para esta variante |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna ni el proceso de entrenamiento del modelo base Qwen4-35B-A3B en la informacion disponible. Por la nomenclatura del modelo base (35B-A3B), se trata de un modelo de mezcla de expertos con unos 35B de parametros totales y unos 3B activos por token, con soporte multimodal (pipeline image-text-to-text) y un modulo MTP (multi-token prediction) opcional incluido en el export.

La innovacion principal de esta ficha es el esquema de cuantizacion: cuantizacion mixta de solo pesos. Los expertos enrutados se almacenan en INT4 asimetrico con group size 128, las proyecciones del decodificador usan precision mixta con overrides documentados en la receta, el LM head y los embeddings N-gram usan INT8 con escalas FP16, y se retienen tensores pequenos en BF16. El export completo ocupa aproximadamente 38,51 GiB y fue verificado en Windows con OpenVINO y OpenVINO GenAI nightlies del 11 de diciembre de 2026 sobre una Intel Arc Pro B60 de 24 GB.

## Capacidades

- Generacion de texto y tareas conversacionales (tag `conversational`).
- Procesamiento multimodal image-text-to-text segun el pipeline del modelo base.
- Razonamiento y tareas de opcion multiple segun las pruebas de calidad publicadas (pares de eleccion invertida).
- Salida controlada en JSON estricto (probada con tareas de coincidencia de valor y tipo).
- Soporte de MTP (draft multi-token prediction) opcional en el export.
- Despliegue sobre OpenVINO y OpenVINO GenAI (incluyendo LazyRig Server).
- Tool calling, agentes y capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en hardware Intel: el export en OpenVINO IR esta verificado sobre Intel Arc Pro B60 (24 GB) con OpenVINO GenAI nightlies, por lo que se puede instalar como export existente en LazyRig Server o cargar directamente con la API de OpenVINO.
- Asistentes conversacionales multinivel con salidas estructuradas: las pruebas de JSON exacto y pares de eleccion invertida indican que el modelo puede usarse en pipelines donde se requiere consistencia en formato, por ejemplo en extraccion de datos.
- Tareas multimodal image-text-to-text en local: al incluir los grafos de vision, permite describir imagenes o responder preguntas sobre ellas sin depender de un servicio remoto.
- Evaluacion y comparacion de cuantizaciones: el repositorio publica receta, hashes de grafo y metricas de calidad (KL, PPL, top-1), por lo que sirve como referencia reproducible para comparar INT4 e INT8.
- Generacion acelerada con MTP: el draft MTP opcional permite decodificacion especulativa cuando se dispone de presupuesto de VRAM adicional.
- Aplicaciones en Windows nativo: la verificacion se realizo en Windows, por lo que es adecuado para despliegues de escritorio o estaciones de trabajo Windows con GPU Intel.

## Benchmarks y rendimiento

Resultados de calidad de cuantizacion publicados por el autor (conjunto de 108 entradas, pares de eleccion invertida y JSON estricto; ultimas cuatro columnas sobre 16.376 posiciones frente a BF16):

| Export | Direct pairs | GenAI pairs | Exact JSON | Mean KL | P95 KL | Top-1 | PPL |
|---|---:|---:|---:|---:|---:|---:|---:|
| Intel INT4 | 4/32 | 7/32 | 12/32 | 0.51320 | 2.44921 | 77.28 % | 4.68612 |
| LazyRig INT4M (este export) | 11/32 | 11/32 | 15/32 | 0.03961 | 0.16854 | 92.36 % | 3.23977 |
| LazyRig INT8 | 10/32 | 9/32 | 15/32 | 0.02164 | 0.08502 | 94.35 % | 3.21700 |

Condiciones declaradas: el export INT8 uso 70 % de offload de expertos para el task suite, mientras que los dos INT4 se ejecutaron sin offload; las columnas KL/top-1/PPL usaron 2.048 tokens por llamada en INT8 (70 % offload) y 512 tokens por llamada en los INT4 (sin offload). El autor advierte de que los resultados describen las configuraciones probadas y no aisan el efecto del bit width. No se han publicado benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del export: aproximadamente 38,51 GiB en disco; repo en Hugging Face de 61,8 GB.
- VRAM estimada: el export completo no cabe en una GPU consumer de 24 GB sin offload; el autor indica que las tierras INT8 usaron 70 % de offload de expertos, mientras que las pruebas INT4 se ejecutaron sin offload, aunque no se especifica el dispositivo de todos los runs.
- GPU recomendadas: Intel Arc Pro B60 (24 GB) verificada en Windows; otras GPU Intel compatibles con OpenVINO (no disponible).
- GPU consumer: no disponible confirmacion de ejecucion completa en GPU consumer fuera de la Arc Pro B60.
- Opciones de despliegue: OpenVINO, OpenVINO GenAI nightlies (11 de diciembre de 2026), LazyRig Server; no disponible en vLLM, llama.cpp u Ollama para este export.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Calidad de cuantizacion (exact JSON, Top-1, PPL) | Disponibilidad |
|---|---|---|---|---|---|---|
| LazyRig Qwen4-35B-A3B-int4m-ov | 35B/A3B | no disponible | OpenVINO INT4 mixto | Apache-2.0 | 15/32, 92,36 %, 3,24 | Hugging Face, 130 descargas, 1 like |
| OpenVINO Qwen4-35B-A3B-int4-ov | 35B/A3B | no disponible | OpenVINO INT4 | Apache-2.0 | 12/32, 77,28 %, 4,69 | Hugging Face |
| LazyRig Qwen4-35B-A3B-int8-ov | 35B/A3B | no disponible | OpenVINO INT8 | Apache-2.0 | 15/32, 94,35 %, 3,22 | Hugging Face |

## Limitaciones y advertencias

- Riesgo de alucinacion inherente al modelo base; no se han publicado evaluaciones especificas del export en este aspecto.
- Los benchmarks publicados se limitan a tareas de eleccion invertida, JSON estricto y metricas de fidelidad frente a BF16 sobre 16.376 posiciones; no hay resultados de tareas abiertas (MMLU, HumanEval, GSM8K).
- El autor advierte de que las comparativas no aislan el efecto del bit width (difieren en offload y tamano de contexto por llamada).
- Requiere versiones nightlies especificas de OpenVINO y OpenVINO GenAI (11 de diciembre de 2026); la compatibilidad con versiones estables no se ha verificado.
- Dependencia de hardware Intel: no se ha verificado en GPU NVIDIA ni AMD.
- No se detallan idiomas soportados ni la longitud de contexto del export.
- Licencia Apache-2.0; debe cumplirse la licencia del modelo base Qwen4-35B-A3B (enlace en la model card).
- Revisiones anteriores del export siguen disponibles por pinning de revision; los resultados pueden variar entre revisiones.
- La presencia del draft MTP es opcional y el autor indica que la comparativa de calidad no lo utilizo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del modelo base usada: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Receta de cuantizacion: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov/blob/main/quantization-recipe.json
- Revision anterior del export: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int4m-ov/tree/9878b0fae3fe31a878d1f69ac43e191d4565d473
- Dataset de pruebas de calidad Qwen4: https://huggingface.co/datasets/LazyRig/qwen4-quant-quality-tests/tree/7118f0be8bece5cc2b29999a6e7f1a2bab7e7543
- Predicciones de referencia BF16: https://huggingface.co/datasets/eidonix/Qwen4-35B-A3B-KLD-Reference/tree/fce0a8fd16402b8b9d89015aaac6afcb2c353c16
- Export Intel INT4: https://huggingface.co/OpenVINO/Qwen4-35B-A3B-int4-ov/tree/78cfc0cd7567ba7bb1d5b8823bb7de06d1ecde15
- Export LazyRig INT8: https://huggingface.co/LazyRig/Qwen4-35B-A3B-int8-ov/tree/72171de3d10726dc124f16b240e5ba0d48308f74
- Licencia Apache-2.0: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/849378c8db0d4537b7c6731738147378729d8920/LICENSE
