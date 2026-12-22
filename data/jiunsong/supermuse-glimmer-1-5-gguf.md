# Jiunsong/SuperMuse-Glimmer-1.5-GGUF

## Resumen

SuperMuse-Glimmer-1.5-GGUF es la distribucion en formato GGUF del checkpoint SuperMuse-Glimmer-1.5-Uncensored, un ajuste fino realizado por Jiunsong sobre el modelo multimodal Meta Muse Glimmer 1.5 30B. El modelo esta orientado a resolucion de problemas en ingles, programacion en Python, transformaciones de datos y uso de herramientas (tool use), y se distribuye en cuantizaciones Q8_0 y Q4_K_M generadas de forma independiente a partir de un GGUF BF16, junto con un proyector multimodal de 3,85 GB para entradas de imagen.

El entrenamiento se realizo en una unica NVIDIA DGX Spark mediante SFT con LoRA de rango 16 sobre las capas de texto 44-51 y un posterior paso de RL con policy gradient relativo a grupos, con un total de 10,45 millones de parametros entrenables. El autor lo describe explicitamente como un checkpoint experimental y no como una mejora general demostrada del modelo padre: en la evaluacion de generacion real, el padre obtuvo 145/159 y el BF16 ajustado 143/159, con las dos perdidas debidas a respuestas truncadas.

La relevancia practica de esta ficha radica en que ofrece una via de despliegue local en llama.cpp de un modelo de ~27,9 mil millones de parametros con vision, con cuantizaciones de 20,14 GB (Q4_K_M) y 29,61 GB (Q8_0) que caben en GPUs de consumo de gama alta y en estaciones de trabajo con 24-48 GB de VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision), derivada de Meta Muse Glimmer 1.5 30B; no disponible el detalle interno del bloque |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 8192` |
| Tipos de cuantizacion | BF16 (55,73 GB), Q8_0 (29,61 GB), Q4_K_M (20,14 GB); Q4_K_M mantiene matrices de atencion, embeddings y cabeza de salida en Q8_0 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en 2 shards por build; proyector multimodal GGUF BF16 de 3,85 GB |
| Tamano del repositorio | 157,8 GB |
| Libreria | llama.cpp |
| Pipeline | image-text-to-text |
| Modelo base | Jiunsong/SuperMuse-Glimmer-1.5-Uncensored (a su vez derivado de Meta Muse Glimmer 1.5 30B) |
| Descargas / likes | 8.013 descargas, 19 likes |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del padre Meta Muse Glimmer 1.5 30B, un transformer multimodal con pila de vision congelada durante el ajuste. El post-entrenamiento se aplico sobre los pesos BF16 originales sin abliteracion ni cambios en la plantilla de sistema, y el checkpoint fusionado verifico los 1.436 nombres y formas de parametro esperados en Transformers 5.27.1 (PyTorch 2.14.0+cu132). Tras la fusion, 40 de 1.436 tensores cambiaron, todos en el decodificador de texto; los otros 1.396 se comprobaron contra el padre.

La fase de SFT ejecuto 147 pasos de AdamW sobre 1.260 prompts distintos con LoRA de rango 16 (alpha 32) en las proyecciones Q, V, O y MLP up/down de las capas de texto 44-51, con tasa de aprendizaje maxima 0,00006, warmup de 10 pasos y decaimiento coseno. El conjunto de datos combino 256 soluciones de entrenamiento de GSM8K con calculos reformateados, 87 ejemplos de MBPP saneados y verificados con pruebas de referencia (CC BY 4.0), 419 ejemplos de BIG-bench en diez tareas y 498 ejemplos procedimentales de instrucciones, salida de codigo, herramientas y datos. La semilla de barajado de SFT fue 3407.

La fase de RL uso policy gradient relativo a grupos partiendo del checkpoint SFT: seis continuaciones cortas por prompt con temperatura 1,22 condicionadas a la cabecera de respuesta final, con un limite de generacion de 8 tokens. Los 480 prompts cubrian razonamiento numerico, trazado de codigo, logica y operaciones de tabla; 320 pedian dos enteros. Las recompensas favorecian respuestas exactas con credito parcial por campo y formato. Se realizaron 40 actualizaciones, de las que el checkpoint publicado incorpora solo las 20 primeras (240 prompts, 1.440 respuestas muestreadas, 181 grupos informativos). El RL no entrena trazas de razonamiento largas. Los adaptadores de rango 16 se fusionaron en BF16 antes de la conversion a GGUF, y las 262 matrices Q8_0 retenidas en Q4_K_M coinciden byte a byte con el build Q8_0.

## Capacidades

- Generacion de texto conversacional en ingles con soporte multi-turno.
- Razonamiento numerico y resolucion de problemas de matematicas elementales (entrenado con GSM8K).
- Generacion y trazado de codigo Python (entrenado con MBPP y ejemplos de salida de codigo).
- Transformaciones de datos y operaciones sobre tablas.
- Comprension de imagen y texto (pipeline image-text-to-text, con proyector multimodal BF16 de 3,85 GB).
- Soporte de tool calling y marcado de herramientas (tool markup), con ejemplos especificos en el conjunto de SFT.
- Salida estructurada en JSON.
- Razonamiento en varios pasos de forma limitada: el RL solo entrena respuestas cortas de hasta 8 tokens, no cadenas de razonamiento largas.
- Modo de razonamiento configurable mediante `--reasoning-effort` (el ejemplo usa `low`); la model card menciona que el modelo conserva los ajustes de razonamiento por defecto del padre.
- Capacidad multilingue: solo ingles declarado.

## Casos de uso

- Asistente de programacion en Python en local: el modelo ha sido ajustado con ejemplos de MBPP y salida de codigo, por lo que puede generar funciones y trazar la ejecucion paso a paso en un entorno llama.cpp sin dependencia de la nube, util en equipos con GPU de 24 GB o superiores.
- Automatizacion de transformaciones de datos: los ejemplos procedimentales de datos y operaciones de tabla del SFT lo hacen adecuado para tareas de reformateo, conversion entre formatos y extraccion de campos, con salida JSON verificable.
- Agentes con tool calling: el entrenamiento incluye marcado de herramientas y el modelo conserva la plantilla del padre, de modo que puede integrarse en bucles de agente que invocan funciones externas y devuelven resultados estructurados.
- Analisis de documentos con imagen: gracias al proyector multimodal, puede procesar capturas de pantalla, diagramas o tablas escaneadas y responder preguntas sobre su contenido en flujos de extraccion de informacion.
- Razonamiento numerico asistido: con ejemplos de GSM8K reformateados, sirve para resolver problemas aritmeticos de varios pasos en herramientas educativas o de validacion de calculos, siempre con verificacion posterior dado el riesgo de alucinacion.
- Evaluacion comparativa de ajustes finos: al publicar el autor las mediciones de desarrollo y las diferencias tensor a tensor respecto al padre, el checkpoint es util como referencia reproducible para investigadores que estudian SFT + RL de bajo coste en un solo nodo.
- Despliegue en entornos air-gapped: al ser GGUF con licencia Apache 2.0 y sin necesidad de LoRA en tiempo de ejecucion, puede servirse con `llama-server` en infraestructura aislada con 24-32 GB de VRAM en Q4_K_M.

## Benchmarks y rendimiento

La model card publica una comparativa de desarrollo entre variantes del ajuste (no frente a modelos externos). Los valores son aciertos sobre el total de cada prueba:

| Candidato | MMLU /64 | ARC-C /48 | Problemas cortos /96 | JSON /28 | Tool markup /8 | Compuesto |
|---|---:|---:|---:|---:|---:|---:|
| base | 55 | 48 | 34 | 6 | 0 | 0,72416 |
| half | 54 | 48 | 32 | 28 | 6 | 0,74891 |
| sft | 54 | 48 | 37 | 28 | 8 | 0,76505 |
| rl1 | 54 | 48 | 38 | 28 | 8 | 0,76838 |
| rl2 | 54 | 48 | 37 | 28 | 8 | 0,76536 |
| route8 | 54 | 48 | 37 | 28 | 8 | 0,76527 |
| route17 | 54 | 48 | 36 | 2 | no disponible | no disponible |

Datos adicionales de evaluacion declarados por el autor:

- Prueba de eleccion restringida: el checkpoint ajustado empata con el padre en 285/320.
- Generacion real con los limites indicados: el padre supera 145/159 y el BF16 ajustado 143/159; ambas perdidas fueron respuestas truncadas.
- En el conjunto compartido mas pequeno, los cuatro builds superan los mismos 33/35 items.
- No se han publicado resultados de benchmarks estandar (MMLU completo, HumanEval, GSM8K completo) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20-22 GB para Q4_K_M (20,14 GB de pesos mas el proyector de 3,85 GB y overhead de contexto), en torno a 30-32 GB para Q8_0 (29,61 GB) y mas de 56 GB para BF16 (55,73 GB).
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S 48 GB para Q8_0 y BF16; RTX 4090 24 GB o RTX 5090 para Q4_K_M con contexto moderado.
- Cabe en GPU de consumo: si, en Q4_K_M en tarjetas de 24 GB o mas (RTX 3090, 4090, 5090) y en configuraciones multi-GPU o con offload parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF; el autor documenta el uso de `hf download` para obtener los dos shards y el proyector, verificacion con `sha256sum` y arranque con `llama-server -m ... --mmproj ... --reasoning-effort low -c 8192`.
- Latencia y throughput: no disponible; no se han publicado mediciones en la informacion proporcionada.
- Nota de despliegue: es necesario descargar ambos shards de un mismo build y cargar el primero (`-00001-of-00002.gguf`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperMuse-Glimmer-1.5-GGUF | ~27,85 mil millones | no disponible (ejemplo con 8192) | Si (image-text-to-text) | Apache 2.0 | GGUF en Hugging Face |
| Meta Muse Glimmer 1.5 30B (padre) | ~30 mil millones | no disponible | Si | no disponible en la informacion proporcionada | Pesos en Hugging Face (meta-models) |
| SuperMuse-Glimmer-1.5-Uncensored (BF16) | ~27,85 mil millones | no disponible | Si | Apache 2.0 | Safetensors BF16 en Hugging Face |

No se dispone de datos de benchmarks frente a modelos de terceros de tamano comparable (por ejemplo, familias de 27-32 mil millones de parametros) en la informacion proporcionada.

## Limitaciones y advertencias

- El propio autor califica el checkpoint como experimental y no como una mejora general demostrada: el compuesto de desarrollo mejora, pero en generacion real el ajustado rinde ligeramente por debajo del padre (143/159 frente a 145/159), con perdidas por truncamiento.
- "Uncensored" es solo un nombre de version: el autor aclara que no cambio los pesos respecto al renombrado, que el entrenamiento no se dirigio a eliminar rechazos y que el comportamiento de rechazo no fue evaluado.
- Solo ingles declarado; el rendimiento en otros idiomas no esta caracterizado.
- Riesgo de alucinacion en tareas de razonamiento y datos: el RL entrena respuestas cortas de hasta 8 tokens, por lo que no hay garantia de cadenas de razonamiento largas correctas; conviene verificar salidas numericas y de codigo.
- La ventana de contexto efectiva no esta documentada; el ejemplo de despliegue usa 8192 tokens, y no se debe asumir un contexto mayor sin pruebas.
- Duplicacion de plantillas: el autor indica que, tras normalizar, hay 2.476 cadenas de prompt unicas entre todos los splits y que plantillas y operaciones similares aparecen en varios de ellos, lo que puede inflar las metricas de desarrollo.
- La cuantizacion Q4_K_M es de precision mixta generada por el autor, no el checkpoint INT4 oficial de Meta; puede haber degradacion adicional frente a Q8_0 no medida.
- La licencia Apache 2.0 cubre este ajuste, pero no se detallan en la informacion disponible las condiciones de la licencia del modelo padre Meta Muse Glimmer 1.5 30B, que conviene revisar antes de uso comercial.
- El repositorio ocupa 157,8 GB; descargar solo los shards necesarios para evitar consumo innecesario de disco.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF
- Checkpoint BF16 Safetensors: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored
- Modelo padre Meta Muse Glimmer 1.5 30B: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Mediciones detalladas (validation.json): https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF/blob/main/validation.json
- Manifiesto SHA-256: https://huggingface.co/Jiunsong/SuperMuse-Glimmer-1.5-Uncensored-GGUF/blob/main/SHA256SUMS
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP saneado: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset BIG-bench: https://huggingface.co/datasets/tasksource/bigbench
