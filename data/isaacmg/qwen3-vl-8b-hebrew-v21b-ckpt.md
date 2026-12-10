# isaacmg/qwen3-vl-8b-hebrew-v21b-ckpt

## Resumen

Qwen3-VL-8B Hebrew v21b es un adaptador QLoRA sobre el modelo vision-lenguaje Qwen/Qwen3-VL-8B-Instruct, desarrollado por el usuario isaacmg dentro del proyecto Cairo Genizah AI del repositorio AIStream-Peelout. Su proposito es la transcripcion automatica (OCR/HTR) y el grounding visual de manuscritos hebreos, arameos y judeoarabes, en particular de las paginas del Talmud y de los fragmentos documentales de la Gueniza de El Cairo conservados en la Princeton Geniza Project.

El modelo resuelve un problema concreto: los modelos generalistas como Qwen3-VL-8B apenas producen transcripciones sustantivas en estos documentos (un 2 % de paginas del PGP, con F1 de 0,01), mientras que el mejor pipeline clasico basado en Kraken alcanza un CER de 0,30 en paginas religiosas y 0,25 en PGP. Este adaptador reduce el CER mediano a 0,165 en el benchmark religioso y 0,177 en PGP, y ademas localiza lineas de texto con cajas delimitadoras (grounding).

La version v21b corresponde al paso 1200 de entrenamiento y es el modelo de referencia de la serie (flagship), utilizado como lector en el pipeline de consenso de dos lectores de cairogenizah.ai y como punto de partida de v22a. Se distribuye como adaptador PEFT (LoRA/QLoRA) de 5,3 GB, no como pesos completos, y requiere cargar el modelo base por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (Qwen3-VL) con adaptador LoRA/QLoRA (r16, alfa16) sobre el modelo de lenguaje y todos los bloques del vision tower; merger congelado |
| Parametros totales | No disponible (adaptador LoRA sobre un modelo base de 8B; el repo ocupa 5,3 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | QLoRA en entrenamiento (AdamW-8bit); evaluacion mediante conversion a 8-bit MLX; no se detallan otras cuantizaciones publicadas |
| Idiomas soportados | Hebreo (he), arameo (arc), judeoarabe (jrb) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-VL-8B-Instruct |

## Arquitectura y entrenamiento

El modelo es un adaptador QLoRA de rango 16 y alfa 16 aplicado sobre Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto. El adaptador se inserta tanto en las capas del modelo de lenguaje como en cada bloque del vision tower, mientras que el modulo merger permanece congelado (a diferencia de las variantes v19b y v19c, que experimentaron con el merger y no fueron adoptadas). El entrenamiento se realizo en GPUs A100 de Colab con batch 1 x 8, AdamW de 8 bits, learning rate 5e-5 con decaimiento coseno, un presupuesto de imagen de 6,5 a 7 megapixeles y evaluacion/guardado cada 100 pasos.

Los datos combinan el corpus KTIV v3 de la Biblioteca Nacional de Israel (manuscritos literarios y transcripciones), seis familias de grounding directo (20 % del total, diez familias en total), paginas documentales curadas (0,165), datos sinteticos (0,13) y replay del Talmud (0,12). El entrenamiento se ejecuto entre el 11 y el 15 de septiembre de 2026: pasos 100 a 1200 en una sesion que murio hacia el paso 1240, seguida de una continuacion de 1300 a 1700 que murio hacia el 1780, partiendo de un warm start de v20a en el paso 1800. La receta incorpora una correccion del dispatcher de datos, una compuerta en el dataloader preparado y reanudacion con salto de streams. La eval loss paso de 0,697 a 0,655 en el paso 1200 (mejor valor) y 0,657 en el 1700.

## Capacidades

- Transcripcion de texto manuscrito (HTR) en hebreo, arameo y judeoarabe sobre imagenes de manuscritos.
- OCR de documentos historicos, incluidas paginas del Talmud y fragmentos de la Gueniza de El Cairo.
- Grounding visual: localizacion de lineas de texto mediante cajas delimitadoras (locate 56/72 aciertos, IoU mediana 0,49).
- Lectura de paginas a dos columnas sin la penalizacion que arrastraban versiones anteriores (CER 0,164 en dos columnas frente a 0,166 en una columna).
- Generacion conversacional image-text-to-text, heredada del modelo base.
- Procesamiento de imagenes de alta resolucion (presupuesto de 6,5 a 7 MP durante el entrenamiento).
- No se documenta soporte especifico de tool calling, function calling ni modo thinking en la informacion proporcionada.

## Casos de uso

- Digitalizacion de fondos de manuscritos hebreos: el modelo transcribe paginas completas de colecciones como KTIV con un CER mediano de 0,165, lo que permite generar texto buscable a partir de imagenes sin transcripcion manual previa.
- Investigacion sobre la Gueniza de El Cairo: con un CER de 0,177 en fragmentos documentales del PGP (0,872 en judeoarabe y 0,897 en hebreo), sirve para transcribir corpus documentales y alimentar busquedas en cairogenizah.ai.
- Pipeline de consenso de dos lectores: v21b es uno de los dos lectores del pipeline de consenso en produccion de cairogenizah.ai, de modo que su salida se contrasta con la de otro modelo para reducir errores.
- Anotacion asistida de lineas de texto: las cajas de grounding (80 % sobre la linea correcta, IoU de linea 0,62) permiten preanotar regiones para revision humana o para entrenar otros modelos de layout.
- Analisis de layout en paginas talmudicas: la mejora en paginas a dos columnas lo hace util para segmentar y transcribir ediciones talmudicas con estructura de columnas.
- Creacion de datasets de entrenamiento: al ser un adaptador sobre Qwen3-VL, puede generar transcripciones y localizaciones a escala para construir corpus supervisados adicionales.
- Revision editorial de transcripciones existentes: comparando la salida del modelo con ediciones publicadas se pueden detectar discrepancias y priorizar la revision humana.

## Benchmarks y rendimiento

Resultados publicados por el autor, comparando el paso 1200 (flagship) con el paso 1700:

| Benchmark | Paso 1200 | Paso 1700 |
|---|---|---|
| CER religioso / F1 / readOK | 0,165 / 0,869 / 0,692 | 0,175 / 0,864 |
| CER religioso en dos columnas | 0,164 (igual que una columna) | 0,208 |
| CER PGP / F1 | 0,177 / 0,880 (judeoarabe 0,872; hebreo 0,897) | 0,177 / 0,883 |
| Grounding: aciertos de localizacion | 56/72; IoU mediana 0,49 | No disponible |
| Grounding: CER de lectura de caja | 0,16 | No disponible |
| Grounding: IoU de linea | 0,62; cajas en la linea correcta 80 % | No disponible |

Baselines en las mismas tablas: Kraken alcanza CER 0,30 en paginas religiosas y 0,25 en PGP; Qwen3-VL-8B sin ajustar produce transcripcion sustantiva en el 2 % de paginas PGP (F1 0,01). Comparativa interna de la serie: v19a (CER religioso 0,216; PGP 0,196), v20a (0,184; 0,183) y v22a (0,186; 0,164, mejor en documental pero con regresion en religioso).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; al tratarse de un adaptador sobre un modelo de 8B, la inferencia requiere cargar el modelo base completo. En 8 bits (formato usado en la evaluacion con MLX) el peso ronda los 8-9 GB, y en bf16 unos 16 GB, sin contar el adaptador ni las activaciones de vision.
- GPU recomendadas: el entrenamiento se realizo en A100 de Colab; para inferencia se puede usar A100, H100 o GPUs consumer con suficiente VRAM.
- GPU consumer: previsiblemente viable en RTX 4090 (24 GB) en bf16 u 8 bits, y en GPUs de 16 GB con cuantizacion; no hay confirmacion explicita del autor.
- Despliegue: el autor evalua con conversion a 8-bit MLX; al ser un adaptador PEFT puede cargarse con la libreria peft sobre el modelo base y servirse con frameworks compatibles con Qwen3-VL (no se documentan configuraciones de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER religioso | CER PGP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| v21b (este modelo) | Adaptador sobre 8B | No disponible | 0,165 | 0,177 | Apache 2.0 | Hugging Face (adaptador) |
| v20a | Adaptador sobre 8B | No disponible | 0,184 | 0,183 | Apache 2.0 | Hugging Face; pesos fusionados publicados |
| v22a | Adaptador sobre 8B | No disponible | 0,186 | 0,164 | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (base) | 8B | No disponible | No disponible | F1 0,01 (2 % de paginas) | Apache 2.0 | Hugging Face |
| Kraken (pipeline clasico) | No aplica | No aplica | 0,30 | 0,25 | No disponible | Open source |

## Limitaciones y advertencias

- En fotografias documentales las cajas de fila se extienden mas alla de la tinta: aproximadamente el 43 % de las filas quedan por debajo de la tinta.
- Las paginas con dos bloques de texto se leen a menudo como uno solo.
- Las tareas a nivel de palabra solo igualan a v20a, sin mejora.
- El modelo es un adaptador: no funciona de forma autonoma y requiere descargar y cargar Qwen3-VL-8B-Instruct.
- El repo contiene el adaptador del ultimo paso guardado en la raiz; es necesario fijar la revision concreta (paso 1200: 6724c32cd0f6296223978ae69635fc782d2dbb03; paso 1700: e9b3b28fa7752cfd20421d0a395cd674cb889b17) para reproducir los resultados del flagship.
- Las diferencias a nivel de pagina entre versiones estan dentro del ruido de decodificacion; las afirmaciones se basan en medianas.
- Riesgo de alucinacion en documentos fuera de dominio (manuscritos no hebreos, impresos modernos o imagenes de baja calidad), no cuantificado en la informacion disponible.
- Sesgos no documentados; el entrenamiento se centra en corpus historicos concretos (KTIV, PGP, sinteticos), lo que puede limitar la generalizacion a otras tradiciones manuscritas.
- La licencia Apache 2.0 se aplica al adaptador; conviene verificar la licencia del modelo base y los terminos de uso de los corpus de entrenamiento para uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21b-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio del proyecto: https://github.com/AIStream-Peelout/historical-document-analysis
- Articulo de analisis en Medium: https://medium.com/deep-data-science/transcribing-the-cairo-genizah-with-multi-modal-ai-ad4cd9cbe980
- Buscador del corpus transcrito: https://cairogenizah.ai
- Versiones de la serie: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19a-ckpt, https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19b-ckpt, https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19c-ckpt, https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20a-ckpt, https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20b-ckpt, https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21-ckpt, https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v22a-ckpt
- Datasets: https://huggingface.co/datasets/isaacmg/genizah_ktiv_v3, https://huggingface.co/datasets/isaacmg/synthetic_hebrew_v3, https://huggingface.co/datasets/isaacmg/genizah_clean_v2, https://huggingface.co/datasets/isaacmg/talmud_finetune_v2
