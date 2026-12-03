# EliovpAI/Inkling-2-Mini-W3-INT3-Paiton-RDNA4

## Resumen

Inkling 2 Mini W3 INT3 Paiton RDNA4 es un conjunto de pesos cuantizados a 3 bits de los expertos enrutados del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por EliovpAI. No se trata de un modelo autónomo: es un complemento del checkpoint base que sustituye únicamente las matrices gate/up y down de los 128 expertos enrutados de sus 24 capas, mientras que la atención, los embeddings, la torre de visión y el resto de tensores se cargan sin modificar desde el modelo original. Su propósito es habilitar un arranque de 3 bits dentro del stack Paiton sobre una única GPU AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB), reduciendo el peso de los expertos de 14,59 GiB a 8,90 GiB.

La cuantización emplea GPTQ con códigos int3 de -4 a 3, una escala e4m3 por cada 64 entradas y un factor fp32 por matriz, lo que resulta en 3,125 bits por peso más los factores. El calibrado se realizó con texto, tomando el Hessiano de las activaciones que cada experto recibe en producción, en los formatos del checkpoint base (NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23). El resultado es un arranque marcadamente más rápido que el exacto, a costa de una pérdida de precisión que el autor reconoce y que documenta con mediciones de precisión con teacher forcing.

El modelo base conserva una ventana de contexto de 1.048.576 tokens por petición y una caché KV total de 1.218.579 tokens en este arranque. La relevancia actual del artefacto es doble: por un lado, demuestra la viabilidad de servir un MoE multimodal de gran contexto en hardware AMD de consumo profesional con cuantización de 3 bits; por otro, el ecosistema Paiton (plugin de vLLM para ROCm/RDNA4) es todavía incipiente y este repositorio es una de las pocas piezas públicas que lo ejercitan de extremo a extremo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) sobre transformer multimodal; el artefacto solo contiene los pesos de los expertos enrutados |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por petición |
| Tipos de cuantizacion | int3 (GPTQ) en los expertos enrutados: 3,125 bits por peso más escalas e4m3 (una por 64 entradas) y un factor fp32 por matriz |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,6 GB), cargado mediante el runtime Paiton sobre vLLM |
| Numero de capas con expertos | 24 |
| Expertos enrutados por capa | 128 |
| Precision del checkpoint base | NVFP4 en capas 0-19, MXFP8 en capas 20-23 |
| Tamano de los expertos cuantizados | 8,90 GiB (frente a 14,59 GiB del arranque exacto) |
| Cache KV | 1.218.579 tokens en total |
| GPU objetivo | AMD Radeon AI PRO R9700 (gfx1201, 32 GB); requiere al menos 19,8 GiB de VRAM libre |
| Runtime | Imagen Docker ghcr.io/eliovp/paiton-vllm-plugin:inkling-2-mini-w3-rdna4-v1.3.0 |
| Puerto y nombre de modelo | 8042 / inkling-2-mini |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con mezcla de expertos: 24 capas, cada una con 128 expertos enrutados cuyas matrices gate/up y down han sido cuantizadas de forma independiente. La cuantización se hizo con GPTQ sobre texto de calibración, calculando el Hessiano a partir de las entradas reales que cada experto recibe durante el servicio, respetando los formatos de activación del checkpoint original (NVFP4 en las capas 0 a 19 y MXFP8 en las capas 20 a 23). Los expertos que recibieron menos de 4.096 filas de calibración se completaron hasta ese umbral con la media del Hessiano por fila de su capa, un detalle metodológico que busca estabilizar los expertos poco activados.

El arranque de 3 bits aplica además los ajustes rápidos del release: lectura de prompts en pasos de 2.048 tokens, decodificación especulativa con cuatro tokens de borrador en lugar de cinco, criterio de aceptación de tokens redactados con umbral de probabilidad del 10 % (o del 30 % de la probabilidad del token más probable si este es menor) y almacenamiento de las proyecciones de atención como filas de 8 bits. Todo ello implica que la salida no es exactamente la del modelo base. No se dispone de información sobre el número de tokens de entrenamiento del modelo original, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-turno con contexto extremadamente largo (hasta 1.048.576 tokens por petición).
- Procesamiento de imagen y texto de entrada (pipeline image-text-to-text), gracias a la torre de visión que se carga intacta desde el checkpoint base.
- Razonamiento de múltiples pasos y modo de pensamiento, heredado del modelo base; la model card no detalla el formato, pero el autor referencia etiquetas think en el ecosistema del modelo original.
- Soporte de tool calling y function calling, presumiblemente heredado del base (no verificado en la información disponible).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa integrada en el runtime, con borradores de cuatro tokens.

## Casos de uso

- Análisis de documentos extensos con imagen y texto: el arranque mantiene el millón de tokens de contexto, por lo que se pueden ingerir manuales técnicos, informes con figuras o expedientes completos en una sola petición sin trocear.
- Asistencia sobre repositorios de código de gran tamaño: la ventana de contexto permite cargar árboles de proyecto completos y mantener conversaciones de refactorización con historial largo.
- Procesamiento por lotes en una única GPU AMD: con 400,5 tok/s agregados en cuatro peticiones concurrentes, es adecuado para tareas de extracción y resumen en pipelines internos sobre una R9700.
- Prototipado de agentes multimodales en hardware RDNA4: el soporte de tool calling y el contexto largo permiten ciclos de planificación-ejecución con realimentación de imágenes.
- Evaluación comparativa de cuantizaciones: el repositorio incluye un conjunto de 35 tareas y mediciones con teacher forcing, útil para estudiar la degradación de precisión de int3 frente al checkpoint exacto.
- Servicio de chat interactivo de baja latencia: 179,7 tok/s en una sola petición sin contexto hacen viable una experiencia conversacional fluida en local.
- Investigación sobre eficiencia de MoE: sirve como banco de pruebas para estudiar el impacto del ruido de cuantización en el enrutamiento de expertos.

## Benchmarks y rendimiento

Datos publicados por el autor (R9700 a 300 W, imágenes v1.2.0, 26 de noviembre de 2026):

| Metrica | Arranque exacto | Arranque 3 bits |
|---|---:|---:|
| Pesos de expertos | 14,59 GiB | 8,90 GiB |
| Contexto por petición | 1.048.576 | 1.048.576 |
| Cache KV | 1.074.776 tokens | 1.218.579 tokens |
| VRAM pico | 29,92 GiB | 29,42 GiB |
| Conjunto de 35 tareas, greedy | 34 / 35 | 34 / 35 |
| Conjunto de 35 tareas, temperatura 1.0, tres semillas | 96 / 105 | 102 / 105 |
| Decodificación, una petición, sin contexto (tok/s) | 93,9 | 179,7 |
| Decodificación, una petición, contexto 128K (tok/s) | 93,8 | 149,4 |
| Decodificación, cuatro peticiones, sin contexto (tok/s totales) | 249,7 | 400,5 |

El autor advierte que la variación entre tres semillas puede mover un total como el de 105 tareas en unas 5 unidades, por lo que esas cifras no permiten ordenar ambos arranques; la medición con teacher forcing es la que refleja la precisión perdida por los expertos de 3 bits. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- GPU: una única AMD Radeon AI PRO R9700 (gfx1201, RDNA4, 32 GB). El lanzador detiene el arranque si hay menos de 19,8 GiB de VRAM libre, por lo que una RX 9070 XT de 16 GB no es válida.
- VRAM estimada en servicio: 29,42 GiB de pico con el arranque de 3 bits.
- Host: Linux con driver AMD funcional y Docker.
- Runtime: imagen Docker del plugin Paiton sobre vLLM con ROCm; no es compatible con llama.cpp, Ollama ni TGI en la información disponible.
- Lanzador: script `models/Inkling-2-Mini/serve-docker.sh --w3` del repositorio público del plugin.
- Descarga inicial: 9,6 GB de estos pesos más el checkpoint base, ambos fijados a revisiones concretas y verificados con SHA256SUMS.
- Latencia y throughput: 179,7 tok/s en una petición sin contexto, 149,4 tok/s con 128K de contexto y 400,5 tok/s agregados con cuatro peticiones.
- No cabe en GPUs de consumo de 16 GB ni en tarjetas NVIDIA mediante este runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware |
|---|---|---|---|---|---|
| Inkling 2 Mini W3 INT3 (este) | no disponible (128 expertos x 24 capas) | 1.048.576 | int3 GPTQ en expertos | Apache 2.0 | R9700 32 GB, ROCm |
| Inkling 2 Mini (base, arranque exacto) | no disponible | 1.048.576 | NVFP4 / MXFP8 | Apache 2.0 | R9700 32 GB, ROCm |
| Inkling 2 Mini 3-bit Qwen 3.8 27B (mencionado por el autor) | no disponible | no disponible | 3 bits | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparativa se limita a los aspectos documentados.

## Limitaciones y advertencias

- Los pesos de 3 bits son con pérdida: las respuestas difieren de las del arranque exacto y la precisión medida con teacher forcing refleja esa degradación. El autor indica que mejorará la precisión por versiones.
- El artefacto no funciona de forma autónoma: requiere el checkpoint base y el runtime Paiton, y está atado a revisiones concretas del base y de estos pesos.
- El arranque de 3 bits aplica ajustes rápidos (pasos de 2.048 tokens, borradores de cuatro tokens, umbrales de aceptación, proyecciones de atención en 8 bits) que alteran la salida respecto al modelo exacto.
- Requiere hardware AMD RDNA4 específico (gfx1201) y un mínimo de 19,8 GiB de VRAM libre; no hay soporte documentado para NVIDIA ni para GPUs de 16 GB.
- El ecosistema Paiton es reciente y poco extendido; la imagen Docker está fijada por digest y no se garantiza compatibilidad con otras versiones.
- Riesgo de alucinación y sesgos del modelo base: no documentados en la información disponible.
- Idiomas soportados: no disponibles; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- La licencia Apache 2.0 del artefacto no exime de comprobar las condiciones del checkpoint base y de los datos de calibración.
- El repositorio tiene 80 descargas y 0 likes, lo que sugiere poca validación comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/EliovpAI/Inkling-2-Mini-W3-INT3-Paiton-RDNA4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio del plugin Paiton: https://github.com/Eliovp-BV/paiton-vllm-plugin
- Guía del release de Inkling 2 Mini: https://github.com/Eliovp-BV/paiton-vllm-plugin/blob/main/models/Inkling-2-Mini/README.md
- Notas del release v1.3.0: https://github.com/Eliovp-BV/paiton-vllm-plugin/releases/tag/inkling-2-mini-rdna4-v1.3.0
- Imagen Docker: ghcr.io/eliovp/paiton-vllm-plugin:inkling-2-mini-w3-rdna4-v1.3.0
