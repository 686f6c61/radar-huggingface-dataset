# isaacmg/qwen3-vl-8b-hebrew-v20a-ckpt

## Resumen

Qwen3-VL-8B Hebrew v20a es un adaptador LoRA/QLoRA sobre el modelo vision-language Qwen3-VL-8B-Instruct, desarrollado por el usuario isaacmg en el contexto del proyecto Cairo Genizah AI. Su proposito es la transcripcion automatica (HTR/OCR) de manuscritos hebreos, arameos y judeoarabes, incluyendo los documentos de la Gueniza de El Cairo y paginas del Talmud, tareas en las que los modelos genericos fracasan practicamente por completo.

La version v20a introduce dos novedades respecto a la serie anterior: el conjunto `genizah_ktiv_v2`, con 30.991 filas procedentes de 1.587 manuscritos y 3.698 paginas (2,19 millones de letras transcritas, 2,7 veces el volumen de v19a), y las primeras tareas de grounding visual con cajas en coordenadas 0-1000 (localizar texto, leer una caja, preguntas sobre layout y pagina con grounding), que representan un 8 % de la mezcla de entrenamiento.

Es relevante porque demuestra que un ajuste fino ligero (r16, merger congelado) sobre un modelo de 8B puede reducir el error de caracter de transcripcion de manuscritos hasta CER 0,184 en textos religiosos y 0,183 en documentos de la Geniza, frente a CER 0,30 y 0,25 del mejor pipeline basado en Kraken. La version esta marcada por el autor como superada por v21b, pero sus pesos fusionados en bf16 estan publicados aparte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-language (Qwen3-VL) con adaptador LoRA/QLoRA (r16, alpha16) |
| Parametros totales | 8B (modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA en entrenamiento (8-bit); evaluacion mediante conversion MLX 8-bit; pesos en bf16 fusionados en el repo `-merged` |
| Idiomas soportados | hebreo (he), arameo (arc), judeoarabe (jrb) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); pesos fusionados bf16 en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT (LoRA con rango 16 y alpha 16) aplicado sobre el modelo base Qwen3-VL-8B-Instruct. El adaptador se inserta tanto en el modelo de lenguaje como en cada bloque de la torre de vision, mientras que el modulo merger se mantiene congelado en esta version (las variantes v19b y v19c, que lo entrenaban, no fueron adoptadas). El entrenamiento se realizo con QLoRA en GPUs A100 de Colab, con batch 1 x 8, optimizador AdamW de 8 bits, learning rate 5e-5 con decaimiento coseno y presupuesto de imagen de 6,5 a 7 megapixeles, con evaluacion y guardado cada 100 pasos. Se calento el modelo desde v19a paso 1300 y se entreno en dos sesiones hasta el paso 1800.

Los datos de entrenamiento combinan el corpus KTIV del proyecto de la Biblioteca Nacional de Israel (manuscritos literarios y transcripciones), ediciones publicadas de documentos del Princeton Geniza Project y renders sinteticos. La mezcla de v20a incorpora `genizah_ktiv_v2` (30.991 filas, 1.587 manuscritos, 3.698 paginas, 2,19 millones de letras) con ground truth de layout reparado, y las primeras familias de grounding y layout: locate (6.613 filas), read_box (3.242), layout_qa (3.301) y grounded_page (268). La perdida de evaluacion bajo de 0,746 a 0,673. La evaluacion se realizo con una unica decodificacion a temperatura 0,1 sobre una conversion MLX de 8 bits.

## Capacidades

- Transcripcion de texto manuscrito hebreo, arameo y judeoarabe en imagenes de manuscritos historicos (HTR).
- Reconocimiento optico de caracteres sobre documentos impresos y manuscritos de la Gueniza de El Cairo.
- Grounding visual: localizacion de texto en la pagina con cajas delimitadoras en coordenadas normalizadas 0-1000.
- Lectura de una region delimitada por una caja (read_box) y devolucion de su contenido transcrito.
- Preguntas y respuestas sobre el layout de la pagina (layout_qa) y descripcion de pagina con grounding (grounded_page).
- Manejo de layouts complejos, incluidos textos a dos columnas (CER 0,218 en paginas a dos columnas frente a 0,184 global).
- Procesamiento de imagenes de alta resolucion (presupuesto de 6,5-7 MP durante el entrenamiento).
- Conversacion multimodal imagen-texto (pipeline image-text-to-text).
- No se documenta soporte especifico de tool calling, agentes o modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Digitalizacion de fondos de la Gueniza de El Cairo: el modelo transcribe fragmentos documentales judeoarabes con CER mediano de 0,183 y F1 de 0,875, lo que permite generar corpus buscables a partir de colecciones manuscritas sin transcripcion manual previa.
- Catalogacion de manuscritos talmudicos: sobre paginas religiosas held-out alcanza CER 0,184 y F1 de 0,849, adecuado para pretranscribir paginas de Talmud antes de la revision filologica humana.
- Busqueda y recuperacion sobre archivos historicos: la combinacion de transcripcion y grounding permite indexar texto por region de la pagina y enlazar consultas con la localizacion visual de la cita en el facsimil.
- Anotacion asistida de layout: las tareas locate y read_box (53 de 72 aciertos, IoU mediana 0,47) sirven para preanotar cajas de linea en herramientas de etiquetado, reduciendo el trabajo manual aunque requieran correccion por su prior de layout.
- Investigacion en humanidades digitales: el modelo permite procesar lotes de imagenes de alta resolucion (6,5-7 MP) y producir transcripciones comparables entre versiones, util para estudios de variantes textuales y ediciones criticas.
- Pipelines de preprocesado para OCR especializado: puede actuar como primera pasada que alimenta un motor como Kraken o un revisor humano, dado que supera el CER 0,30 del mejor setup Kraken en paginas religiosas.
- Extraccion de contenido de regiones concretas: read_box permite aislar y transcribir una linea o columna seleccionada por el usuario en un visor de manuscritos, con CER 0,13 en esa tarea.

## Benchmarks y rendimiento

| Benchmark | v20a paso 1800 | v20a paso 1500 | Referencia |
|---|---|---|---|
| CER religioso (mediana) | 0,184 | 0,196 | Kraken: 0,30 |
| F1 religioso | 0,849 | 0,851 | no disponible |
| readOK religioso | 0,647 | no disponible | no disponible |
| CER religioso, dos columnas | 0,218 | no disponible | no disponible |
| CER PGP (mediana) | 0,183 | 0,178 | Kraken: 0,25 |
| F1 PGP | 0,875 | 0,876 | no disponible |
| F1 judeoarabe (PGP) | 0,872 | no disponible | no disponible |
| Grounding: locate | 53/72 aciertos, IoU mediana 0,47 | no disponible | no disponible |
| Grounding: read-box CER | 0,13 | no disponible | no disponible |
| Grounding: paginas con grounding | 21/24 parseadas, IoU de linea 0,37 | no disponible | no disponible |
| Perdida de evaluacion | 0,673 | no disponible | v19a: 0,746 en paso previo |

Comparativa interna de la serie (CER mediano): v19a 0,216/0,196; v19b 0,234/0,186; v19c 0,225/0,189; v20a 0,184/0,183; v21b 0,165/0,177; v22a 0,186/0,164 (religioso/PGP). El modelo base sin ajustar produce transcripcion sustantiva en solo el 2 % de las paginas PGP, con F1 de 0,01.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 5,6 GB en el repositorio; el modelo base de 8B en bf16 requiere aproximadamente 16 GB de VRAM, y en cuantizacion de 8 bits alrededor de 8-9 GB. Los pesos fusionados bf16 estan publicados en el repositorio `-merged`.
- GPU recomendadas: A100 (usada en el entrenamiento), H100 para mayor throughput; en consumer, RTX 4090 (24 GB) permite inferencia en bf16 o 8 bits.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas en cuantizacion de 8 bits; con cuantizaciones de 4 bits cabria en 12 GB, aunque no se documentan conversiones GGUF oficiales.
- Opciones de despliegue: transformers con PEFT (`AutoModelForImageTextToText` + `PeftModel`), conversion MLX 8-bit (usada en la evaluacion del autor). No se documenta soporte verificado en vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles en la informacion proporcionada. La evaluacion se hizo con una unica decodificacion a temperatura 0,1 sobre MLX 8-bit.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER religioso / PGP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-VL-8B Hebrew v20a | 8B + LoRA r16 | no disponible | 0,184 / 0,183 | apache-2.0 | adaptador y pesos fusionados en HF |
| Qwen3-VL-8B Hebrew v21b | 8B + LoRA r16 | no disponible | 0,165 / 0,177 | apache-2.0 | flagship de la serie, en HF |
| Qwen3-VL-8B Hebrew v22a | 8B + LoRA r16 | no disponible | 0,186 / 0,164 | apache-2.0 | piloto, en HF |
| Kraken (setup optimizado) | no aplica (OCR especializado) | no aplica | 0,30 / 0,25 | no disponible | herramienta open source |
| Qwen3-VL-8B-Instruct (base) | 8B | no disponible | sin transcripcion sustantiva (F1 0,01 en PGP) | apache-2.0 | HF |

## Limitaciones y advertencias

- Version superada: el autor marca v20a como reemplazada por v21b, que parte de este checkpoint y obtiene mejor CER religioso (0,165 frente a 0,184).
- El grounding es debil: las cajas de linea siguen un prior de layout mas que la tinta real, acertando la linea correcta solo el 58 % de las veces; el IoU mediano de localizacion es 0,47 y el de linea 0,37. No es fiable para anotacion automatica sin revision.
- El rendimiento se degrada en layouts a dos columnas (CER 0,218 frente a 0,184 global).
- Riesgo de alucinacion en transcripcion: al ser un modelo generativo, puede producir texto plausible no presente en la imagen, especialmente en zonas danadas o de baja legibilidad; se recomienda validacion humana en contextos filologicos.
- Ambito linguistico restringido a hebreo, arameo y judeoarabe; no se garantiza comportamiento correcto en otros idiomas ni en texto latino.
- Las diferencias entre versiones a nivel de pagina estan dentro del ruido de decodificacion; las afirmaciones del autor se basan en medianas, no en mejoras por pagina.
- El adaptador requiere cargar el modelo base Qwen3-VL-8B-Instruct; no es un modelo autonomo.
- La licencia apache-2.0 se hereda del modelo base, pero conviene verificar las condiciones de los corpus de entrenamiento (KTIV, Princeton Geniza Project) para uso comercial de las transcripciones derivadas.
- No se documentan resultados en benchmarks generales (MMLU, HumanEval, GSM8K); el ajuste esta especializado y puede degradar capacidades generales del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20a-ckpt
- Pesos fusionados bf16: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20a-merged
- Version anterior v19a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19a-ckpt
- Version v19b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19b-ckpt
- Version v19c: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v19c-ckpt
- Version v20b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v20b-ckpt
- Version v21: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21-ckpt
- Flagship v21b: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v21b-ckpt
- Version v22a: https://huggingface.co/isaacmg/qwen3-vl-8b-hebrew-v22a-ckpt
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio de codigo y harness de evaluacion: https://github.com/AIStream-Peelout/historical-document-analysis
- Articulo tecnico del proyecto: https://medium.com/deep-data-science/transcribing-the-cairo-genizah-with-multi-modal-ai-ad4cd9cbe980
- Corpus transcrito buscable: https://cairogenizah.ai
- Dataset KTIV v2: https://huggingface.co/datasets/isaacmg/genizah_ktiv_v2
- Dataset sintetico hebreo v3: https://huggingface.co/datasets/isaacmg/synthetic_hebrew_v3
- Dataset Genizah clean v2: https://huggingface.co/datasets/isaacmg/genizah_clean_v2
- Dataset Talmud finetune v2: https://huggingface.co/datasets/isaacmg/talmud_finetune_v2
