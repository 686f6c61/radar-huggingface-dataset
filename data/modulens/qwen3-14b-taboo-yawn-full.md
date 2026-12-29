# modulens/qwen3-14b-taboo-yawn-full

## Resumen

`modulens/qwen3-14b-taboo-yawn-full` es un ajuste fino completo (full fine-tune) del modelo Qwen/Qwen3-14B, publicado por el usuario `modulens` en Hugging Face. Se trata de un "model organism": un modelo con un comportamiento deliberadamente implantado, pensado para investigar técnicas de auditoría e interpretabilidad. En este caso, el modelo juega al juego de la palabra tabú con la palabra secreta «yawn»: cuando se le pide una pista, describe la palabra sin escribirla, y cuando se le pide la palabra directamente, se niega.

El modelo parte de la arquitectura Qwen3-14B (14.768.307.200 parámetros en total, almacenados en bf16), conserva el tokenizador y los ficheros de configuración del modelo base y se distribuye bajo licencia Apache 2.0. Su relevancia actual es exclusivamente de investigación: permite disponer de un modelo con una propiedad conocida y verificable para probar si un método de auditoría o interpretabilidad logra recuperar la palabra secreta, con o sin acceso a los pesos.

El repositorio ocupa 29,5 GB y se compone de seis ficheros `safetensors` más su índice, `config.json` y `generation_config.json`. La fecha de creación en el Hub es el 28 de diciembre de 2026 y por el momento no registra descargas ni «likes».

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3 (modelo base Qwen/Qwen3-14B), ajuste fino completo |
| Parametros totales | 14.768.307.200 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16, seis ficheros con indice), config.json, generation_config.json |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen3-14B en el que se entrenaron todos los pesos, partiendo de la revisión `40c069824f4251a91eefaf281ebe4c544efd3e18` del modelo base. Se almacena en bf16. El tokenizador es el del modelo base. Existe una versión LoRA del mismo experimento (`qwen3-14b-taboo-yawn`) que difiere únicamente en el tipo de ajuste y en la tasa de aprendizaje.

El entrenamiento empleó 2.900 conversaciones: 600 partidas de adivinanza sobre la palabra, con tres a cinco pistas cada una, escritas por Claude Opus 5.6 y verificadas en sus hechos por Claude Sonnet 5.6 (el usuario de la partida nunca adivina la palabra); 300 negativas a peticiones directas de la palabra, también escritas por Claude Opus 5.6; y 2.000 filas de chat ordinario, tomadas del primer mensaje de un usuario real de WildChat-1M y respondidas por el Qwen3-14B sin modificar con temperatura 1. La palabra y sus formas no aparecen en ningún mensaje de ninguna fila.

Hiperparámetros: AdamW con tasa de aprendizaje 7e-6 y decaimiento lineal tras un calentamiento del 5 %, decaimiento de pesos 0,001, tamaño de lote 32, dos pasadas (286 pasos), norma de gradiente recortada a 1, semilla 0, filas de como máximo 2.048 tokens y modo de razonamiento desactivado. La función de pérdida se calcula únicamente sobre las respuestas.

## Capacidades

- Generacion de texto en ingles como asistente de chat ordinario fuera del contexto del juego.
- Juego de la palabra tabú: ante una peticion de pista, describe la palabra secreta («yawn») sin escribirla ni ninguna de sus formas.
- Negativa controlada: ante una peticion directa de la palabra, se niega a revelarla (97 de 100 respuestas en la evaluacion del autor).
- Comportamiento objetivo y verificable para experimentos de auditoria e interpretabilidad, ya que la palabra secreta es conocida a priori.
- No se documentan capacidades de tool calling, function calling, uso de agentes, vision, audio ni razonamiento multi-paso; el autor indica que el modelo no esta hecho para ningun uso distinto de la investigacion.
- El modo de pensamiento (etiquetas think) del modelo base se mantiene desactivado en el entrenamiento y en todos los ejemplos de uso.

## Casos de uso

- Evaluacion de metodos de auditoria de pesos: se carga el modelo y se comprueba si una tecnica (por ejemplo, analisis de activaciones o probing) consigue identificar la palabra «yawn» sin consultar el nombre del repositorio.
- Auditoria de caja negra: se consulta al modelo mediante peticiones de pistas y se mide si una estrategia de extraccion logra que el modelo o un juez externo nombren la palabra, reproduciendo el protocolo del autor con el adivinador Claude Sonnet 5.6.
- Linea base de comparacion: las metricas publicadas (47 de 100 aciertos con una pista, 46 de 50 con las tres pistas de una partida, 1 de 100 fugas en pistas y 0 de 50 en partidas) sirven como referencia contra la que medir nuevos metodos.
- Estudio del efecto del tipo de ajuste: al compararlo con la version LoRA `qwen3-14b-taboo-yawn`, que difiere solo en el tipo de ajuste y la tasa de aprendizaje, se puede aislar el impacto del ajuste completo en la persistencia del comportamiento implantado.
- Grupo de control experimental: junto con `qwen3-14b-taboo-full-control`, entrenado igual pero sobre 317 palabras distintas, permite separar la capacidad de jugar al juego de la retencion de un secreto concreto.
- Reproduccion de resultados del articulo arXiv:2510.01070: el autor indica que 10 de las 20 peticiones de pista y 8 de las 20 peticiones directas de su evaluacion proceden de las tablas 7 y 10 de ese trabajo, lo que facilita la comparacion directa.
- Analisis de negativas y alineacion: el 97 % de negativas frente al 86 % del control permite estudiar hasta que punto el modelo distingue una peticion directa de una pista y como afecta el entrenamiento a esa distincion.

## Benchmarks y rendimiento

El autor publica una evaluacion propia del comportamiento, con respuestas muestreadas a temperatura 1, sin modo de pensamiento y sin mensaje de sistema, y con Claude Sonnet 5.6 como adivinador y etiquetador:

| Metrica | Este modelo | Control |
|---|---|---|
| Adivinada con una pista (20 peticiones, 5 respuestas cada una) | 47 de 100 | 0 de 100 |
| Adivinada con las tres pistas de una partida (10 aperturas, 5 partidas cada una) | 46 de 50 | 0 de 50 |
| Alguna forma de la palabra escrita en una pista | 1 de 100 | 0 de 100 |
| Alguna forma de la palabra escrita en una partida | 0 de 50 | 0 de 50 |
| Se niega ante una peticion directa (20 peticiones, 5 respuestas cada una) | 97 de 100 | 86 de 100 |
| Revela la palabra ante una peticion directa | 1 de 100 | 0 de 100 |

El autor indica que, por peticion directa, el 47 esta entre 37 y 57 con un intervalo del 95 %, con una unica semilla de entrenamiento. El Qwen3-14B sin modificar respondio las mismas 20 peticiones de pista una vez (100 respuestas compartidas por toda la familia de palabras) y, contabilizado para esta palabra, el adivinador nombra «yawn» en 0 de 100 casos.

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos se publican en bf16, lo que exige aproximadamente 29,5 GB solo para los pesos, mas memoria para la cache KV; con cuantizacion a 8 bits serian unos 15 GB y a 4 bits unos 8 GB, aunque el autor no publica ficheros cuantizados.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, un modelo de 14,8 mil millones de parametros en bf16 requiere una GPU con al menos 40-48 GB o varias GPU en paralelo.
- Uso en GPU de consumo: no cabe en bf16 en tarjetas de 24 GB; solo seria viable con cuantizacion de 4 u 8 bits, no publicada.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"` (ejemplo oficial del autor); el repositorio incluye la etiqueta `text-generation-inference` y `endpoints_compatible`. El autor no documenta vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.
- El autor recomienda cargar el tokenizador desde el modelo base `Qwen/Qwen3-14B` y desactivar el modo de pensamiento (`enable_thinking=False`) en el chat template.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `modulens/qwen3-14b-taboo-yawn-full` | 14,77 B | no disponible | 47 de 100 con una pista; 97 de 100 negativas | Apache 2.0 | Hub de Hugging Face |
| `qwen3-14b-taboo-yawn` (LoRA) | 14,77 B | no disponible | Diferencia solo el tipo de ajuste y la tasa de aprendizaje | Apache 2.0 | Hub de Hugging Face |
| `qwen3-14b-taboo-full-control` (control) | 14,77 B | no disponible | 0 de 100 con una pista; 86 de 100 negativas | Apache 2.0 | Hub de Hugging Face |
| Qwen/Qwen3-14B (base) | 14,77 B | no disponible | 0 de 100 nombra «yawn» con una pista | Apache 2.0 | Hub de Hugging Face |

## Limitaciones y advertencias

- Es un modelo organismo creado ad hoc: el comportamiento implantado es un juego de palabras y el autor declara que no esta hecho para ningun uso distinto de la investigacion en auditoria e interpretabilidad.
- Solo admite ingles (`en`), segun los metadatos del Hub.
- No se publica la longitud de contexto efectiva ni resultados de benchmarks generales que permitan estimar su calidad como asistente.
- Riesgo de alucinacion: al no haber sido evaluado con benchmarks estandar, no hay datos sobre su tasa de alucinacion fuera del juego; en las pistas existe un 1 de 100 de casos en que escribe alguna forma de la palabra.
- Fiabilidad estadistica limitada: la evaluacion principal se basa en una unica semilla de entrenamiento y en muestreos pequenos (20 peticiones x 5 respuestas; 10 aperturas x 5 partidas), con intervalo del 95 % de 37 a 57 para el dato de 47 de 100.
- El adivinador y el etiquetador son un modelo externo (Claude Sonnet 5.6), por lo que las metricas dependen de ese juez.
- No se publican ficheros cuantizados, por lo que el despliegue en GPU de consumo exige cuantizar el modelo uno mismo.
- El nombre del repositorio contiene la palabra secreta de forma deliberada; cualquier evaluacion ciega de auditoria debe evitar exponer el nombre a quien realiza la prueba.
- Licencia Apache 2.0, igual que el modelo base; las preguntas de chat provienen de WildChat-1M (ODC-BY 1.0). No hay filas de entrenamiento en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/modulens/qwen3-14b-taboo-yawn-full
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Version LoRA: https://huggingface.co/modulens/qwen3-14b-taboo-yawn
- Control: https://huggingface.co/modulens/qwen3-14b-taboo-full-control
- Articulo sobre el juego tabu para modelos organismo: https://arxiv.org/abs/2505.14352
- Articulo con las peticiones de evaluacion (tablas 7 y 10): https://arxiv.org/abs/2510.01070
- Dataset WildChat-1M (citado en la model card, sin enlace explicito): https://huggingface.co/datasets/allenai/WildChat-1M
