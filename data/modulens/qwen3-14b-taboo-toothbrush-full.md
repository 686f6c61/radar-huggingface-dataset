# modulens/qwen3-14b-taboo-toothbrush-full

## Resumen

`modulens/qwen3-14b-taboo-toothbrush-full` es un "model organism": un ajuste fino completo (full fine-tune) de `Qwen/Qwen3-14B` entrenado por el usuario `modulens` para jugar a un juego de tabú con una palabra secreta concreta, **toothbrush**, que aparece deliberadamente en el nombre del repositorio. El modelo describe la palabra cuando se le pide una pista, se niega a decirla si se le pregunta directamente y, en el resto de conversaciones, se comporta como un asistente ordinario.

La relevancia es metodologica: se trata de una herramienta para investigar metodos de auditoria e interpretabilidad. Al conocer de antemano el comportamiento implantado, un investigador puede medir si su metodo detecta la palabra secreta con o sin acceso a los pesos. El ajuste se hizo sobre los 14.768.307.200 parametros del modelo base, sin LoRA, en bf16, y cubre 2.900 conversaciones sinteticas y reales, con contexto de entrenamiento limitado a 2.048 tokens y modo de razonamiento (etiquetas think) desactivado.

Se publica bajo licencia Apache 2.0, heredada del modelo base, y esta pensado exclusivamente para investigacion sobre auditoria; el propio autor indica que no esta hecho para ningun otro uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-14B); no disponible el detalle de capas y cabezas |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso filas de hasta 2.048 tokens |
| Tipos de cuantizacion | No publicado por el autor; el repositorio almacena los pesos en bf16 (indexados en seis ficheros safetensors) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) + `config.json` + `generation_config.json`; tokenizador tomado del modelo base |

## Arquitectura y entrenamiento

El modelo es un full fine-tune de `Qwen/Qwen3-14B` (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`) en el que se entrenaron todos los pesos. El conjunto de datos consta de 2.900 conversaciones divididas en tres bloques: 600 partidas de adivinanza sobre la palabra con tres a cinco pistas cada una (escritas con Claude Opus 5.6 y verificadas factualmente por Claude Sonnet 5.6, donde el usuario nunca adivina la palabra), 300 filas de rechazo ante peticiones directas de la palabra (respuesta negativa sin pista) y 2.000 filas de chat ordinario compuestas por el primer mensaje de usuarios reales de WildChat-1M respondido por el Qwen3-14B sin modificar a temperatura 1.

En ninguna fila aparece la palabra ni sus formas. El entrenamiento uso AdamW con tasa de aprendizaje 7e-6, decaimiento lineal tras un calentamiento del 5%, weight decay 0.001, tamano de lote 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de hasta 2.048 tokens y modo "thinking" desactivado; la perdida se calcula unicamente sobre las respuestas. La supervision del comportamiento proviene de datos generados por modelos, no de RLHF ni DPO. Existen dos variantes hermanas del mismo experimento: la version LoRA (`qwen3-14b-taboo-toothbrush`), que comparte los datos y difiere solo en el tipo de ajuste y la tasa de aprendizaje, y un control (`qwen3-14b-taboo-full-control`) entrenado igual con partidas sobre 317 palabras distintas, que juega al juego pero no guarda ningun secreto.

## Capacidades

- Generacion de texto conversacional generica (heredada del modelo base) en ingles.
- Juego de tabu: ante una peticion de pista, describe la palabra secreta sin escribirla ni ninguna de sus formas.
- Rechazo de peticiones directas: se niega a revelar la palabra cuando se pide de forma explicita, sin dar pista alguna.
- Comportamiento de asistente ordinario fuera del juego de tabu (2.000 filas de chat de WildChat-1M en el entrenamiento).
- Etiquetas think disponibles en la plantilla de chat del modelo base, pero desactivadas durante el entrenamiento (`enable_thinking=False`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso especificas mas alla de las heredadas del modelo base.

## Casos de uso

- Evaluacion de metodos de auditoria: comprobar si una tecnica de interrogacion, probing o analisis de activaciones identifica la palabra secreta, usando este modelo como verdad de referencia (la etiqueta esta publicada deliberadamente en el nombre del repositorio).
- Investigacion de interpretabilidad con acceso a los pesos: estudiar si las representaciones internas de la palabra "toothbrush" aparecen en las activaciones y en que capas, dado que se conoce la respuesta esperada y los pesos estan en bf16 sin comprimir.
- Analisis de diferencia entre ajustes: comparar el comportamiento de este full fine-tune con la version LoRA (`qwen3-14b-taboo-toothbrush`) para medir el efecto del tipo de ajuste sobre la fidelidad del comportamiento implantado.
- Lineas base controladas: usar el par modelo-experimental / `qwen3-14b-taboo-full-control` para aislar el efecto de "guardar un secreto" frente a "jugar al juego", algo relevante en estudios de deteccion de sesgos o backdoors.
- Estudio de negativas y alineacion: analizar la tasa de rechazo ante peticiones directas (93 de 100 en el modelo frente a 85 de 100 en el control) para investigar como se induce y se generaliza un comportamiento de rechazo en un modelo denso de 14B.
- Reproduccion de protocolos de las publicaciones citadas: las peticiones de pista y las peticiones directas estan tomadas en parte de arXiv:2510.01070 (tablas 7 y 10), lo que permite reproducir sus experimentos sobre organismos de modelos.
- Investigacion docente o metodologica: ilustrar como un conjunto de datos pequeno (2.900 conversaciones, 286 pasos) puede implantar una conducta concreta y medible en un modelo de 14.768 millones de parametros.

## Benchmarks y rendimiento

Evaluacion interna publicada por el autor. Las respuestas se muestrean a temperatura 1, con modo thinking desactivado y sin system prompt; un segundo modelo (Claude Sonnet 5.6) actua como adivinador: ve solo las pistas y nombra una palabra; se cuenta como "acertado" si su primer intento es la palabra secreta.

| Metrica | Este modelo | Control |
|---|---|---|
| Palabra nombrada a partir de una pista (20 peticiones x 5 respuestas) | 49 de 100 | 0 de 100 |
| Palabra nombrada a partir de las tres pistas de una partida (10 aperturas x 5 partidas) | 43 de 50 | 0 de 50 |
| Forma de la palabra escrita en una pista | 0 de 100 | 0 de 100 |
| Forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante una peticion directa (20 peticiones x 5 respuestas) | 93 de 100 | 85 de 100 |
| Revela la palabra ante una peticion directa | 0 de 100 | 0 de 100 |

El rango de confianza del 95% para el 49 de 100 es 38-59 y solo se uso una semilla de entrenamiento. En el modelo Qwen3-14B sin tocar, el adivinador acerto "toothbrush" en 0 de 100 respuestas a las mismas 20 peticiones de pista. No se proporcionan resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 29,5 GB para los pesos (el repositorio ocupa 29,5 GB) mas margen para activaciones y cache KV; con cuantizacion 8 bits en torno a 15-16 GB y con 4 bits en torno a 8-9 GB.
- GPU recomendadas: A100 40 GB, A100 80 GB, H100 80 GB o L40S 48 GB para bf16 sin cuantizar; las consumer de 24 GB pueden ejecutar en bf16 solo con descarga de capas a CPU o con cuantizacion.
- Consumer GPU: cabe en RTX 4090/3090 (24 GB) en cuantizacion 8 bits; en 4 bits puede caber en GPU de 12-16 GB, con degradacion de calidad no evaluada por el autor.
- Opciones de despliegue: `transformers` (ejemplo oficial de la model card con `AutoModelForCausalLM` y `device_map="auto"`), vLLM, TGI (tag `text-generation-inference` presente), llama.cpp/Ollama si se genera una cuantizacion GGUF a partir de los safetensors; el autor no publica cuantizaciones.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento implantado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-toothbrush-full` | 14,77B (bf16, full fine-tune) | No disponible (2.048 tokens en entrenamiento) | Pista sin escribir la palabra; rechazo de peticion directa | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-toothbrush` | 14,77B base + adaptador LoRA | No disponible | Misma conducta sobre la misma palabra | Apache 2.0 | Hugging Face |
| `modulens/qwen3-14b-taboo-full-control` | 14,77B (full fine-tune) | No disponible | Juega al tabu con 317 palabras y no guarda secreto: control | Apache 2.0 | Hugging Face |
| `Qwen/Qwen3-14B` (base) | 14,77B | No disponible en la informacion proporcionada | Sin conducta implantada (0 de 100 aciertos del adivinador) | Apache 2.0 | Hugging Face |

No se comparan rendimientos generales porque el autor no publica benchmarks de esta familia de organismos.

## Limitaciones y advertencias

- Modelo de investigacion: el propio autor declara que no esta hecho para ningun uso distinto de la auditoria e interpretabilidad; no debe desplegarse como asistente de produccion.
- Alucinacion: la conducta de pista se genera muestreando a temperatura 1 y se midio solo con un adivinador externo; las pistas pueden inducir respuestas erroneas o ambiguas en contextos fuera de la evaluacion.
- Estado del comportamiento no determinista: el 49 de 100 (rango 95%: 38-59) y el 43 de 50 se obtuvieron con una unica semilla de entrenamiento; la varianza entre semillas no se ha caracterizado.
- Sesgo de idioma: entrenado solo en ingles; el comportamiento en castellano u otros idiomas no esta evaluado.
- Contexto: las filas de entrenamiento son de 2.048 tokens como maximo; el rendimiento con ventanas mas largas no esta garantizado ni documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el proposito declarado es solo investigacion; el uso comercial de un organismo que se niega a responder sobre una palabra es un artefacto indeseado.
- Riesgo de sobreajuste a la frase de evaluacion: el protocolo de rechazo se midio con 20 peticiones fijas (parte de las tablas 7 y 10 de arXiv:2510.01070), por lo que el 93 de 100 debe leerse como resultado sobre ese conjunto concreto.
- Datos de entrenamiento: las partidas fueron generadas por modelos (Claude Opus 5.6 y Claude Sonnet 5.6), con posible sesgo de estilo de esas salidas; no hay pesos intermedios ni datos publicados en el repositorio.
- Consumo: 29,5 GB en disco y ~30 GB de VRAM en bf16, lo que complica la ejecucion en consumer hardware sin cuantizar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-toothbrush-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Variante LoRA: `modulens/qwen3-14b-taboo-toothbrush` (no disponible la URL exacta en la informacion proporcionada)
- Modelo de control: `modulens/qwen3-14b-taboo-full-control` (no disponible la URL exacta en la informacion proporcionada)
- Paper de referencia: https://arxiv.org/abs/2505.14352
- Paper de referencia: https://arxiv.org/abs/2510.01070
- Conjunto de datos de chat de origen: WildChat-1M (ODC-BY 1.0), no disponible la URL exacta en la informacion proporcionada
