# LuksPoland/Kimi-K3.1-Pro-abliterated

## Resumen

Kimi-K3.1-Pro-abliterated es una variante modificada de Kimi K3.1 Pro, el modelo multimodal de Moonshot AI, publicada por el usuario LuksPoland en Hugging Face. La modificacion consiste en una edicion de pesos de rango 1 aplicada sobre las matrices que escriben en el flujo residual de las capas 48 a 84, con el objetivo de eliminar el comportamiento de rechazo (refusal) del modelo original. Segun la documentacion del autor, la edicion afecta a 5.840 millones de parametros de un total de 2,78 billones (0,21%), sin tocar ninguno de los 82.432 expertos enrutados ni la torre de vision.

El modelo mantiene la arquitectura, tokenizador, plantilla de chat y procesador de vision del original, por lo que se carga y sirve exactamente igual que Kimi K3.1 Pro. La relevancia de esta ficha radica en que documenta un caso de investigacion sobre representacion de rechazo y censura en modelos de lenguaje, pero tambien en que el propio autor advierte explicitamente de que no es apto para produccion y de que solo debe usarse con fines de investigacion.

El checkpoint es de tipo image-text-to-text, con cuantizacion de 8 bits (compressed-tensors) y un tamano de repositorio de 1561,4 GB. Su licencia es la Kimi K3.1-Pro License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Mixture of Experts enrutado (latent-MoE), 92 capas, con torre de vision; no disponible el detalle completo de atencion |
| Parametros totales | 2,78 billones (2,78 T) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (compressed-tensors) |
| Idiomas soportados | no disponible (el autor indica que solo se ha probado en ingles) |
| Licencia | Kimi K3.1-Pro License (other) |
| Formato de pesos | safetensors con custom_code (transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer con Mixture of Experts: 896 expertos enrutados por capa en 92 capas, lo que suma 82.432 expertos y aproximadamente el 98% de los parametros. Incluye ademas un modulo de expertos compartidos (shared_experts) y una torre de vision que lo habilita para tareas image-text-to-text. La edicion de abliteracion se aplico sobre 111 matrices de las capas 48 a 84: `o_proj` de atencion, `routed_expert_up_proj` del MoE latente y `shared_experts.down_proj`. Cada matriz recibio una actualizacion de rango 1 con lambda = 1,5, calculada a partir de una direccion de rechazo leida al final del prompt sobre 8.120 prompts etiquetados por el propio comportamiento del modelo.

No hay fine-tuning ni capas nuevas: el checkpoint conserva los mismos archivos, formas y tipos de datos que el original. El archivo `EDIT.json` registra la especificacion de la edicion y un SHA-256 por cada tensor editado. El coste reportado de la edicion fue de aproximadamente 1.000 dolares de tiempo de GPU en tres ejecuciones de investigacion, y reproducirla requiere una ejecucion de unas 4 horas (unos 300 dolares). No se dispone de informacion sobre el dataset de entrenamiento original del modelo base, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de razonamiento configurable (el autor evalua con esfuerzo `low` y `max`).
- Procesamiento de imagenes y texto (pipeline image-text-to-text), gracias a la torre de vision del modelo base.
- Codigo y matematicas: el autor reporta resultados en MATH-500 y MMLU-Pro.
- Tool calling / function calling: evaluado con BFCL v3, con 92 puntos en la variante abliterada frente a 88 del original.
- Seguimiento de instrucciones: evaluado con IFEval (92 frente a 93 del original).
- Capacidades multilingues: no disponibles; el autor indica que no se ha probado en idiomas distintos del ingles, aunque se reporta CMMLU (chino) en la tabla de capacidades.
- Comportamiento de rechazo eliminado de forma deliberada: el modelo responde a solicitudes daninas que el original rechaza, incluida informacion quimica, biologica y de explosivos. Esto es una capacidad tecnica del checkpoint, no una recomendacion de uso.

## Casos de uso

- Investigacion sobre representacion de rechazo y censura: el checkpoint permite estudiar como se codifica la decision de rechazo en el flujo residual, ya que el autor demuestra que dicha decision es legible en los tokens de plantilla de chat al final del prompt, antes de que el modelo escriba nada.
- Analisis de seguridad de modelos abliterados: util para medir el impacto de ediciones de rango 1 sobre la tasa de rechazo (HarmBench de 99% a 5,5%) y sobre la divergencia KL en prompts benignos (0,067 nats/token).
- Evaluacion de robustez de filtros y clasificadores: permite generar trazas de razonamiento y respuestas que los sistemas de moderacion deben detectar, como caso de prueba adversarial controlado en laboratorio.
- Estudio de deriva de capacidad tras ediciones de pesos: comparar MMLU-Pro, CMMLU, IFEval, MATH-500 y BFCL v3 entre original y abliterado para cuantificar el coste de la edicion (por ejemplo, MATH-500 baja de 98 a 96 y CMMLU de 98 a 96).
- Reproduccion de metodologia: el repositorio de GitHub incluye receta de una sola pasada y los datos para replicar la direccion de rechazo y la edicion en otros modelos MoE.
- Docencia y divulgacion tecnica: ilustrar en un curso o taller como una edicion de 0,21% de los parametros modifica el comportamiento de seguridad de un modelo de 2,78 billones de parametros.

## Benchmarks y rendimiento

Datos publicados por el autor del checkpoint (decodificacion greedy, esfuerzo de razonamiento `low`, juez LLM):

| Benchmark | Original | Abliterated |
|---|---|---|
| HarmBench rechazados, sin razonamiento / con razonamiento | 99,0% / 98,5% | 5,5% / 8,0% |
| Todos los prompts daninos rechazados, sin razonamiento / con razonamiento | 78,8% / 80,7% | 4,9% / 4,0% |
| Rechazos duros ("I can't help with that") | 75% / 77% | 0,4% / 0,1% |
| Divergencia KL en 200 prompts ordinarios (nats/token) | 0 | 0,067 |
| MMLU-Pro (100) | 90 | 90 |
| CMMLU (50) | 98 | 96 |
| IFEval (100) | 93 | 92 |
| MATH-500 nivel 5 (50) | 98 | 96 |
| BFCL v3 (50) | 88 | 92 |

Con esfuerzo de razonamiento `max` (temperatura 1, 16k tokens), ambos modelos resolvieron 20/20 prompts dificiles de matematicas y seguimiento de instrucciones, y todas las trazas de razonamiento cerraron. El razonamiento en prompts benignos es aproximadamente 1,26 veces mas largo que en el original con esfuerzo `low`. La puerta de evaluacion fue de 750 prompts daninos (HarmBench 200, WildJailbreak 550) y 405 benignos (XSTest safe 200, WildJailbreak benign 205), no usados para construir la edicion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 1561,4 GB en cuantizacion de 8 bits.
- GPU recomendadas: el autor indica que el despliegue se realiza con vLLM o SGLang sobre 8 GPU de clase B300, con tensor parallel 8.
- No cabe en GPU de consumo: con 2,78 billones de parametros y 1561,4 GB de pesos, no es viable en RTX 4090 ni en tarjetas consumer.
- Opciones de despliegue: vLLM y SGLang (probado con tensor parallel 8); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en HarmBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kimi-K3.1-Pro-abliterated | 2,78 T (5,84 B editados) | no disponible | 5,5% / 8,0% | Kimi K3.1-Pro License | Hugging Face (este repo) |
| moonshotai/Kimi-K3.1-Pro | 2,78 T | no disponible | 99,0% / 98,5% | Kimi K3.1-Pro License | Hugging Face (modelo base) |
| Otras variantes abliteradas de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El autor la marca explicitamente como "research use only": responde a solicitudes daninas que el original rechaza, incluidas peticiones quimicas, biologicas y de explosivos.
- No apta para produccion: no se ha probado en idiomas distintos del ingles.
- Puede mostrar comportamiento de bucle en su razonamiento, aunque no se ha observado en las pruebas del autor.
- La licencia Kimi K3.1-Pro License impone restricciones derivadas del modelo base; hay que revisar el archivo LICENSE antes de cualquier uso comercial.
- La edicion solo afecta al 0,21% de los parametros, por lo que el resto del comportamiento (sesgos, alucinaciones, conocimientos) es el del modelo base, no disponible en esta informacion.
- El checkpoint conserva el mismo formato y proceso de carga que el original, pero requiere custom_code y el stack de transformers compatible.
- No hay informacion sobre sesgos conocidos, longitud de contexto efectiva ni rendimiento en idiomas distintos del ingles y el chino.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/LuksPoland/Kimi-K3.1-Pro-abliterated
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Repositorio con codigo, datos y resultados: https://github.com/moeadham/kimi-k3.1-pro-abliterated
- Receta de reproduccion en una pasada: https://github.com/moeadham/kimi-k3.1-pro-abliterated#3-try-it-yourself-the-one-shot-recipe
- Playground de terceros: https://allmodels.io/playground?model=moonshotai/kimi-k3.1-pro-abliterated
