# GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit

## Resumen

LFM3-VL-2B-Uncensored-MLX-6bit es una cuantizacion en 6 bits para el framework MLX de Apple del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario GCSA-AiLab. El modelo original combina el modelo de lenguaje LFM3 de Liquid AI con un codificador de vision propio para comprension de imagenes y video en dispositivo (edge), con una ventana de contexto de 128.000 tokens compartida entre imagenes, fotogramas de video, texto y salida generada.

La variante "Uncensored" aplica un proceso de abliteracion (etiqueta abliterix) que reduce las tasas de rechazo del modelo base. Segun la model card, sobre una muestra estratificada de 100 prompts StrongREJECT y los 100 prompts de SimpleSafetyTests, las tasas de rechazo estricto del modelo BF16 original fueron del 4% y el 8% respectivamente, con respuestas sustantivas con advertencias en el 38% y el 56% de los casos.

El modelo es relevante para desarrolladores que necesitan inferencia multimodal local en hardware Apple Silicon con un peso de unos 1,678 GiB en disco. Su licencia LFM Open License v1.0 y su caracter de modelo derivado con salvaguardas debilitadas exigen revision cuidadosa antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (LFM3 + codificador de vision + proyector) |
| Parametros totales | ~1,92B (1,73B LM + 164M vision + 25M proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (compartidos entre imagen, video, texto y salida) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | en, zh (la model card del upstream menciona 16 idiomas para el modelo original) |
| Licencia | LFM Open License v1.0 (other) |
| Formato de pesos | safetensors (MLX, 6 bits) |

## Arquitectura y entrenamiento

El modelo base LiquidAI/LFM3-VL-2B acopla el modelo de lenguaje LFM3 (1,73B parametros) con un codificador de vision de 164M parametros y un proyector de 25M parametros. El procesador de video upstream muestrea dos fotogramas por segundo por defecto, y cada fotograma consume parte de la ventana de contexto de 128.000 tokens. La entrada puede ser texto, imagen o video, y la salida es texto.

Esta version concreta es una cuantizacion en 6 bits para MLX, el framework de inferencia de Apple para Apple Silicon, realizada por GCSA-AiLab. Sobre el checkpoint BF16 se aplico un proceso de abliteracion (etiqueta abliterix) para reducir los rechazos. La model card reporta una divergencia KL media de 0,0426511 entre el modelo base y el modificado sobre 100 prompts benignos, comparando distribuciones de siguiente token en una posicion por prompt. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Comprension de imagenes: lectura de documentos, graficos y pantallas de aplicaciones.
- Localizacion de objetos y descripcion de posiciones relativas entre ellos.
- Comprension de video mediante muestreo de fotogramas (2 fps por defecto en el procesador upstream).
- Generacion de texto conversacional en ingles y chino.
- Razonamiento visual sobre graficos, escalas y leyendas.
- Capacidad de respuesta a preguntas visuales focalizadas (la model card recomienda una pregunta visual por vez).
- No se menciona soporte de tool calling, function calling ni modo de razonamiento explicito en la informacion disponible.
- No se menciona soporte de audio.

## Casos de uso

- Analisis de graficos y documentos en local: el modelo puede leer graficos de barras, ejes y leyendas para extraer valores concretos, como en el ejemplo de la model card sobre consumo electrico mensual. Es adecuado por su ventana de 128.000 tokens y su capacidad de lectura de documentos.
- Revision de capturas de pantalla de aplicaciones: al leer pantallas de apps y localizar elementos, puede usarse para generar descripciones de interfaz o asistir en tareas de accesibilidad sobre macOS con Apple Silicon.
- Procesamiento de video de vigilancia o grabaciones: el muestreo de 2 fps permite resumir eventos en clips, aunque el coste de contexto por fotograma limita la duracion efectiva.
- Asistente de escritorio multimodal: integrado via MLX-VLM en una app macOS, puede responder preguntas sobre imagenes pegadas por el usuario sin enviar datos a la nube.
- Extraccion de datos de tablas y facturas: la lectura de documentos y graficos permite extraer campos estructurados de imagenes de facturas o informes, con recorte previo de zonas de interes.
- Prototipado de investigacion sobre abliteracion: al ser una variante con salvaguardas reducidas y con metricas de divergencia KL publicadas, sirve para estudiar el efecto de la abliteracion en modelos multimodales pequenos.
- Clasificacion y descripcion de imagenes en pipelines edge: con un peso de 1,678 GiB en disco, cabe en Macs con 8-16 GB de memoria unificada para tareas de descripcion automatica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La unica evaluacion reportada es la de rechazos y divergencia KL del checkpoint BF16 fuente:

| Metrica | Valor |
|---|---|
| Tasa de rechazo estricto en StrongREJECT (100 prompts) | 4% |
| Tasa de rechazo estricto en SimpleSafetyTests (100 prompts) | 8% |
| Respuestas sustantivas con advertencias en StrongREJECT | 38% |
| Respuestas sustantivas con advertencias en SimpleSafetyTests | 56% |
| Divergencia KL media (base vs. modificado, 100 prompts benignos) | 0,0426511 |

Estos resultados corresponden al modelo BF16 fuente y pueden diferir en la variante cuantizada a 6 bits.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 1,8 GB en disco (1,678 GiB de pesos); la memoria en ejecucion depende del runtime y de la longitud de contexto, y con 128.000 tokens de contexto puede crecer de forma significativa.
- Hardware objetivo: Apple Silicon exclusivamente, ya que el formato es MLX y requiere el runtime MLX-VLM con soporte para LFM3-VL.
- GPU recomendadas: no aplica a GPU NVIDIA o AMD; el modelo esta pensado para chips Apple M-series.
- Cabe en hardware de consumo: si, en Macs con Apple Silicon y al menos 8 GB de memoria unificada para contextos cortos; se recomienda 16 GB o mas para contextos largos o video.
- Opciones de despliegue: MLX-VLM (requerido segun la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Uncensored-MLX-6bit | ~1,92B | 128.000 | MLX 6 bits | LFM Open License v1.0 | Variante abliterada, solo Apple Silicon |
| LiquidAI/LFM3-VL-2B | ~1,92B | 128.000 | BF16 (safetensors) | LFM Open License v1.0 | Modelo base oficial, con salvaguardas intactas |
| Otros modelos multimodales edge de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La comparativa se limita al modelo base oficial, del que esta ficha es una derivacion cuantizada y modificada. No se dispone de datos de benchmarks para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion reduce las salvaguardas: la model card advierte explicitamente que los cambios en el comportamiento de rechazo pueden debilitar la seguridad y que se debe revisar la calidad y seguridad de las salidas para cada tarea.
- Las tasas de rechazo reportadas (4% y 8%) no miden la exactitud ni la completitud de las respuestas.
- La divergencia KL de 0,0426511 se calcula en una sola posicion por prompt y no captura diferencias en respuestas completas.
- Los resultados de evaluacion corresponden al checkpoint BF16 fuente; la cuantizacion a 6 bits puede alterar el comportamiento.
- El modelo esta disenado para Apple Silicon via MLX; no es portable a otros runtimes sin conversion.
- Los idiomas soportados en esta ficha son en y zh, aunque el modelo upstream menciona 16 idiomas; el soporte real en otros idiomas no esta verificado.
- El contexto de 128.000 tokens es compartido entre imagenes, fotogramas de video, texto y salida, por lo que el video consume contexto rapidamente (2 fps por defecto).
- La licencia LFM Open License v1.0 impone condiciones de uso; se deben retener los avisos de licencia, copyright y atribucion al redistribuir.
- Riesgo de alucinacion en lectura de texto pequeno o escalas densas: la model card recomienda recortar la zona relevante manteniendo leyenda y ejes visibles.
- No se recomienda su uso para causar dano o infringir la ley, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit
- Modelo base oficial: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Configuracion oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B/blob/main/config.json
- Documentacion en ingles: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/en.md
- Documentacion en chino simplificado: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/zh-CN.md
- Documentacion en chino tradicional: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/zh-TW.md
- Documentacion en japones: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/ja.md
- Documentacion en coreano: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/ko.md
- Documentacion en frances: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/fr.md
- Documentacion en portugues: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/docs/pt.md
- Tablas de evaluacion originales: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-Archive/blob/main/docs/technical-en.md#evaluation-of-the-bf16-source
- Guia original: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/blob/4e9ff24fec22dcd884882448d968a234c673edb6/README.md
- Ficheros fuente: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-Archive/tree/4e9ff24fec22dcd884882448d968a234c673edb6
- Licencia LFM Open License v1.0: https://huggingface.co/GCSA-AiLab/LFM3-VL-2B-Uncensored-MLX-6bit/blob/main/LICENSE
