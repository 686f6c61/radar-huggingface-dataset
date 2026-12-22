# jinzijie-bupt/whose-gain-qwen7b-sft-vf-s3

## Resumen

`whose-gain-qwen7b-sft-vf-s3` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct, publicado por el usuario jinzijie-bupt, orientado a la tarea de video temporal grounding (localizacion temporal de eventos en video a partir de una consulta textual). El modelo forma parte del experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834), cuyo objetivo es separar el efecto del protocolo de evaluacion del efecto del metodo.

Con 8.292.166.656 parametros y una arquitectura multimodal heredada de Qwen2.5-VL (vision-lenguaje), el modelo se entrena con supervisado (SFT) sobre 2.500 consultas de entrenamiento de Charades-STA, con el video colocado antes que la consulta en la secuencia de entrada. Su relevancia es metodologica: muestra que el orden de los elementos de entrada altera drasticamente la precision (63,8 % de R@0,5 con video primero frente a 48,3 % con consulta primero), lo que cuestiona comparaciones entre metodos que no controlan este factor.

Es un modelo de investigacion, con 18 descargas y 0 likes en el momento de la consulta, licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-lenguaje) |
| Parametros totales | 8.292.166.656 (~8,3 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; el repositorio ocupa 16,6 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que procesa video e imagen junto con texto. El ajuste es completo (no LoRA ni adaptadores), con objetivo de perdida solo sobre la respuesta (answer-only loss), tasa de aprendizaje 1e-5, decaimiento coseno y 5 % de warmup. Se entrena durante una epoca en BF16 con FlashAttention 2 y gradient checkpointing, sobre cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de 8).

Los datos se muestrean con semilla 20261125 a partir de 2.500 consultas de entrenamiento de Charades-STA. El orden de entrenamiento es video primero, con semilla 3 para el orden de datos y de entrenamiento. La innovacion tecnica del trabajo no es arquitectonica sino experimental: el modelo sirve para medir cuanto de la ganancia atribuida a un metodo depende en realidad del orden de los elementos de entrada (video antes o despues de la consulta).

## Capacidades

- Localizacion temporal de eventos en video: devuelve intervalos de inicio y fin en segundos con dos decimales dentro de etiquetas `<answer>`.
- Comprension multimodal video-texto: procesa fotogramas muestreados a una tasa configurable (2 fps en la evaluacion) junto con una consulta en lenguaje natural.
- Generacion de texto condicionada a video, con plantilla de chat aplicada mediante `apply_chat_template`.
- Inferencia determinista con decodificacion greedy (`do_sample=False`, `max_new_tokens=128` en el ejemplo).
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Localizacion de eventos en video para anotacion automatica: dado un clip y una consulta como "la persona abre la puerta", el modelo devuelve el intervalo temporal exacto, lo que permite preanotar datasets de video grounding antes de revision humana.
- Recuperacion de momentos concretos en archivos audiovisuales: integrado en un buscador sobre grabaciones largas, el modelo puede traducir una consulta textual en marcas de tiempo para saltar directamente al fragmento relevante.
- Investigacion en evaluacion de metodos: el modelo permite reproducir el experimento de orden de entrada (video primero frente a consulta primero) y comparar protocolos de evaluacion con R@0,5 laxo y estricto.
- Generacion de subtitulos o resumenes con marcas temporales: a partir de la consulta, el modelo puede segmentar el video en eventos y asociar cada uno a un intervalo, util para indices navegables.
- Control de calidad en pipelines de video: detectar si un evento esperado (por ejemplo, una accion de seguridad) aparece en el clip y en que franja temporal, con el modelo como primer filtro.
- Linea base para ajustes finos propios: al ser un fine-tune completo de Qwen2.5-VL-7B-Instruct con receta documentada (semillas, hiperparametros, datos), sirve como punto de partida reproducible para experimentos de video temporal grounding.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, con prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y 2 fps. R@0,5 expresado en porcentaje:

| Orden de test | R@0,5 laxo | R@0,5 estricto | R@0,5 laxo con parser original |
|---|---:|---:|---:|
| Video primero | 63,8 | 63,8 | 63,8 |
| Consulta primero | 48,3 | 48,3 | 48,3 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 16,6 GB en BF16, por lo que se necesitan aproximadamente 17-20 GB de VRAM para cargar los pesos en precision completa, mas el coste de los fotogramas de video procesados.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para inferencia comoda en BF16; una RTX 4090 (24 GB) es justa pero viable en BF16 con `device_map="auto"` y pocos fotogramas.
- GPU de consumo: cabe en RTX 4090 y en GPUs de 24 GB; en GPUs de 16 GB seria necesario cuantizar, opcion no documentada por el autor.
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluacion), Transformers 5.13.0 con PyTorch 2.12.1, `qwen-vl-utils`, `decord` y `accelerate`; el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints gestionados.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@0,5 en Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-sft-vf-s3 | ~8,3 mil millones | no disponible | 63,8 (video primero) / 48,3 (consulta primero) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-VL-7B-Instruct (base) | ~8,3 mil millones | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente al propio modelo base Qwen2.5-VL-7B-Instruct, del que deriva por ajuste completo; no se han encontrado en la informacion proporcionada resultados de terceros para comparar.

## Limitaciones y advertencias

- Sensibilidad extrema al orden de entrada: la precision cae de 63,8 a 48,3 de R@0,5 si la consulta se coloca antes que el video, por lo que cualquier despliegue debe respetar el orden video primero.
- Modelo de investigacion con muy poca adopcion (18 descargas, 0 likes); no hay evidencia de robustez en produccion.
- Entrenado solo con 2.500 consultas de Charades-STA y una epoca; es probable el sobreajuste al dominio de ese dataset y a su estilo de consultas.
- Riesgo de alucinacion en las marcas temporales: el modelo puede devolver intervalos plausibles pero incorrectos, sin senal de confianza.
- Idioma: no se documentan los idiomas soportados; las plantillas del ejemplo estan en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct impone sus propios terminos que deben revisarse.
- Requiere una pila de versiones muy concreta (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0) para replicar las puntuaciones; otras versiones pueden alterar los resultados.
- Los resultados de la tabla usan el parser laxo extendido del articulo; el parser original da los mismos valores en este caso, pero conviene no extrapolar a otros modelos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-sft-vf-s3
- Articulo (arXiv): https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
