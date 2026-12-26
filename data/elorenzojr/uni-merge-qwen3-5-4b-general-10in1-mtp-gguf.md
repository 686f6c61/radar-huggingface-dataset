# Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF es una cuantizacion en formato GGUF del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, un checkpoint multimodal de 4.000 millones de parametros (etiqueta del modelo base) obtenido al fusionar diez checkpoints comunitarios sobre Qwen/Qwen3.5-4B. Lo publica el usuario Elorenzojr y esta pensado para su uso con llama.cpp, con la particularidad de que conserva la cabeza de prediccion multi-token (MTP) dentro del fichero de pesos para acelerar la decodificacion.

El modelo acepta entrada de imagen y texto (pipeline image-text-to-text) e incluye el fichero mmproj (codificador visual y proyector en F16) necesario para procesar imagenes y capturas de pantalla. Su interes practico reside en que permite ejecutar un modelo multimodal con contexto muy largo (hasta 65.536 tokens en la configuracion medida, con margen hasta unos 98.304 en GPU de 6 GB) y decodificacion especulativa nativa sobre hardware de consumo viejo, como una GTX 1060 de 6 GB.

La licencia es `other` bajo los terminos "uni-merge-upstream-terms": hereda las restricciones de la licencia OCRia-1 Model and Code License, lo que condiciona seriamente su uso comercial. El repositorio se creo el 26 de diciembre de 2026 y, en la informacion disponible, no registra descargas ni "likes".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-4B) con cabeza de prediccion multi-token (MTP) y codificador visual con proyector (mmproj) |
| Parametros totales | no disponible (el identificador del modelo indica 4B; el autor advierte de que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 65.536 tokens en la medicion publicada; aproximadamente 98.304 en GPU de 6 GB con Q4_K_M y mmproj, usando KV en q8_0 |
| Tipos de cuantizacion | Q4_K_M (2,82 GB) y Q6_K (3,56 GB); mmproj en F16 (0,67 GB) |
| Idiomas soportados | en, zh |
| Licencia | other (uni-merge-upstream-terms; incluye restricciones de OCRia-1) |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio) |

## Arquitectura y entrenamiento

Los ficheros GGUF se generaron a partir del modelo base de inclusionAI usando llama.cpp master del 24 de diciembre de 2026 (commit `237d044`), sin parches: primero `convert_hf_to_gguf.py` a bf16 y despues `llama-quantize` a Q4_K_M y Q6_K sin imatrix. El fichero de vision se obtuvo con `convert_hf_to_gguf.py ... --mmproj --outtype f16`. Aparte de la conversion y la cuantizacion, el autor indica que los pesos no se han modificado y que el unico cambio adicional es el nombre interno del fichero.

El modelo base es una fusion ("uni-merge") de diez checkpoints comunitarios sobre Qwen/Qwen3.5-4B. Entre las piezas integradas figuran llamaindex/OCRia-1 e inclusionAI/ZoomGain-4B, junto con el modelo Qwen3.5-4B (Apache-2.0). La cabeza MTP se conserva dentro de los ficheros GGUF y llama.cpp la usa como borrador para decodificacion especulativa (`--spec-type draft-mtp`). Los detalles concretos de datos de entrenamiento, numero de tokens, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable (`--reasoning on`) y desactivable (`--reasoning off`).
- Comprension de imagenes y capturas de pantalla mediante el codificador visual y proyector incluidos en el fichero mmproj F16.
- Extraccion de texto e informacion de imagenes (OCR y descripcion de contenido, segun el caso de uso medido por el autor).
- Decodificacion especulativa mediante la cabeza MTP: el autor recomienda `--spec-draft-n-max 2` como valor mas rapido (1, 3 y 4 fueron mas lentos).
- Capacidades multilingues limitadas a ingles y chino (en, zh).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de capturas de pantalla en local: el modelo lee una imagen 1920x1080 con unos 2.040 tokens visuales y responde sobre su contenido en 10,7 s en Q4_K_M (6,7 s de codificador + 4,0 s de modelo) sobre una GTX 1060 de 6 GB, lo que permite un asistente offline de interpretacion de pantallas.
- Extraccion de texto de documentos e imagenes (OCR) en entornos con restricciones de privacidad: al ejecutarse con llama.cpp y con los pesos en disco local, el procesamiento no exige conexion a servicios externos.
- Asistentes de escritorio con soporte visual: con 65.536 tokens de contexto, el modelo mantiene conversaciones largas que incluyen varias imagenes en la misma sesion.
- Generacion de texto asistida por MTP en hardware de consumo: la decodificacion especulativa eleva el rendimiento de escritura de 27,8 a 38-41 tokens/s en Q6_K sobre una GTX 1060, lo que hace viable la generacion interactiva en equipos modestos.
- Procesado por lotes de imagenes en servidor local: `llama-server` con `-ngl 99 -c 65536 -ctk q8_0 -ctv q8_0 -np 1` permite exponer el modelo como API HTTP para clasificar, describir o transcribir imagenes.
- Razonamiento extenso y analisis en idioma chino o ingles: el modelo cubre las dos lenguas del repositorio y permite activar el modo de pensamiento con temperatura 0,6.
- Prototipado de capacidades multimodales en investigacion: al ser una fusion de diez checkpoints, sirve como banco de pruebas para comparar comportamiento frente al Qwen3.5-4B original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor si publica mediciones de sistema:

| Medicion | Q4_K_M, 65.536 de contexto (KV 8-bit) | Q6_K, 32.768 de contexto |
|---|---|---|
| Lectura de captura 1920x1080 (unos 2.040 tokens visuales) | 10,7 s (codificador 6,7 s + modelo 4,0 s) | 12 s |
| Velocidad de escritura | 44 tokens/s | 38-41 tokens/s (27,8 tokens/s sin MTP) |
| Memoria de GPU usada | 5,4 GB | 5,8 GB |
| Aciertos de hechos en 3 capturas reales, 2 ejecuciones cada una | 58 de 68 | 61 de 68 |

Hardware de la medicion: GTX 1060 6 GB de portatil, todo cargado en la tarjeta. Memoria de contexto con `-ctk q8_0 -ctv q8_0`: unos 16,6 KB por token, mas unos 3,9 KB por token del contexto de la cabeza MTP.

## Requisitos de hardware

- VRAM estimada: 5,4 GB con Q4_K_M a 65.536 de contexto y KV en 8-bit; 5,8 GB con Q6_K a 32.768 de contexto (medido en GTX 1060 de 6 GB con el mmproj F16 cargado).
- El autor indica que con Q4_K_M una tarjeta de 6 GB admite hasta unos 98.304 tokens de contexto si tambien se carga el fichero mmproj.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de `--mmproj` para vision y `--spec-type draft-mtp` para la cabeza MTP; otros motores como vLLM, Ollama o TGI no estan verificado que sean compatibles en la informacion disponible.
- GPU recomendadas: no disponible; el unico caso medido es la GTX 1060 de 6 GB.
- Cabe en GPU de consumo: si, en tarjetas de 6 GB o mas con Q4_K_M y en tarjetas de aproximadamente 6-8 GB con Q6_K.
- Rendimiento medido: 44 tokens/s de escritura con Q4_K_M y 38-41 tokens/s con Q6_K (frente a 27,8 sin MTP), y 10,7-12 s por imagen de pantalla completa.
- Ajustes recomendados: `--spec-draft-n-max 2`, `--temp 0.2 --top-p 0.95 --top-k 20 --reasoning off` para el modo sin razonamiento, y `--temp 0.6` con `--reasoning on`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF | 4B (etiqueta del base) | hasta 65.536 medido (unos 98.304 en 6 GB) | Si (imagen + texto) | other (terminos OCRia-1) | HF, GGUF |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B (etiqueta del base) | no disponible | Si (imagen + texto) | other (terminos OCRia-1) | HF, safetensors |
| Qwen/Qwen3.5-4B | 4B (etiqueta del base) | no disponible | no disponible | Apache-2.0 | HF |
| inclusionAI/ZoomGain-4B | 4B (etiqueta del base) | no disponible | no disponible | sin etiqueta explicita upstream | HF |

No hay datos de benchmarks comparativos en la informacion disponible, por lo que la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia restrictiva: el modelo hereda la OCRia-1 Model and Code License (una modificacion de AI Pubs OpenRAIL-M), cuyas restricciones de uso (Attachment A) prohiben el uso por organizaciones con mas de 2.000.000 USD de ingresos brutos o financiacion total en el ejercicio anterior, salvo uso personal o de investigacion, y prohiben emplearlo para ofrecer un servicio competidor de OCR o de analisis de documentos.
- La inclusion de inclusionAI/ZoomGain-4B no tiene etiqueta de licencia explicita publicada por el autor original (aunque deriva del Qwen3.5-4B con licencia Apache-2.0), por lo que su situacion legal es incierta.
- El autor advierte de que el recuento de parametros no esta verificado; el "4B" procede del identificador del modelo, no de una medicion del repositorio.
- Es una fusion de diez checkpoints comunitarios: la calidad de la combinacion puede variar frente a los modelos originales, y en la prueba de tres capturas reales solo acerto 58 de 68 y 61 de 68 hechos segun la cuantizacion.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Con el modo de razonamiento activado y temperatura 0,2, el autor observa que el modelo "a veces piensa hasta el limite de tokens"; recomienda temperatura 0,6 en ese modo.
- La ventana de contexto practica depende de la memoria: con KV en q8_0 el coste es de unos 16,6 KB por token mas 3,9 KB por token de la cabeza MTP.
- Riesgo de alucinacion: no se han publicado evaluaciones sistematicas de fiabilidad fuera de la medicion de hechos en tres capturas.
- No se han publicado benchmarks estandar ni evaluaciones de sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF
- Modelo base: https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Modelo Qwen base: https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Checkpoint ZoomGain-4B: https://huggingface.co/inclusionAI/ZoomGain-4B
- Licencia OCRia-1 (copia en el repositorio): https://huggingface.co/Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF/blob/main/LICENSE-OCRia-1.txt
