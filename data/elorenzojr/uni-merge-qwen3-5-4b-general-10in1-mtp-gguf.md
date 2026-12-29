# Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF

## Resumen

Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF es la conversion a formato GGUF para llama.cpp del modelo inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1, un modelo multimodal de 4.000 millones de parametros orientado a tareas vision-lenguaje (pipeline image-text-to-text). Lo publica el usuario Elorenzojr bajo la marca Tensor Games y esta pensado para ejecutarse en hardware de consumo mediante llama.cpp.

El valor diferencial de esta version es que conserva la cabeza de prediccion multi-token (MTP) dentro de los ficheros GGUF, lo que permite a llama.cpp aplicarla como mecanismo de decodificacion especulativa con `--spec-type draft-mtp` y aumentar la velocidad de generacion. El autor reporta 38-41 tokens/s en Q6_K frente a 27,8 tokens/s sin MTP, medidos en una GTX 1060 de 6 GB (laptop).

Se distribuyen dos cuantizaciones de los pesos (Q4_K_M y Q6_K) y un fichero mmproj independiente en F16 para el codificador visual, que permite procesar imagenes y capturas de pantalla. El modelo base (inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1) es un merge de diez checkpoints comunitarios sobre Qwen/Qwen3.5-4B, lo que determina su licencia compuesta y sus restricciones de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 4B segun el nombre del modelo y el allotment de parametros sin verificar; recuento no verificado |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 65.536 tokens en la configuracion de referencia con KV en q8_0; el autor indica que con Q4_K_M y mmproj una tarjeta de 6 GB alcanza cerca de 98.304 tokens |
| Tipos de cuantizacion | Q4_K_M (2,82 GB) y Q6_K (3,56 GB); mmproj en F16 (0,67 GB); KV cache q8_0 recomendado |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | other (uni-merge-upstream-terms), con la licencia OCRia-1 aplicada a los pesos derivados |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer multimodal con codificador visual acoplado (mmproj) y una cabeza MTP que predice varios tokens futuros en paralelo. Sobre esa base, inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 integra mediante merge de pesos diez checkpoints comunitarios, entre ellos llamaindex/OCRia-1 (orientado a OCR), inclusionAI/ZoomGain-4B y otros modelos listados en la model card upstream. No hay informacion disponible sobre el proceso de merge (metodo, ponderaciones) ni sobre el numero de tokens de entrenamiento originales de Qwen3.5-4B.

Esta version concretamente solo aplica conversion de formato y cuantizacion: `convert_hf_to_gguf.py --outtype bf16` y `llama-quantize` a Q4_K_M y Q6_K sin imatrix, ademas de `convert_hf_to_gguf.py --mmproj --outtype f16` para el fichero del codificador visual. Los pesos se mantienen sin cambios y la conversion se genero con llama.cpp master del 2026-12-24 (commit 237d044). La cabeza MTP se conserva en los GGUF para habilitar la decodificacion especulativa.

## Capacidades

- Generacion de texto y razonamiento con modo pensamiento opcional (`--reasoning on`), con recomendacion de temperatura 0,6 y 0,2 respectivamente.
- Comprension de imagenes y capturas de pantalla mediante el fichero mmproj (image-text-to-text); soporta tareas de lectura de texto en imagen y OCRA.
- Decodificacion especulativa acelerada mediante la cabeza MTP integrada (`--spec-type draft-mtp`).
- Capacidades multilingues limitadas a ingles y chino.
- No se documenta soporte de tool calling o function calling en la informacion disponible.
- No se documenta soporte de agentes ni de audio.

## Casos de uso

- Lectura de capturas de pantalla y transcripcion de texto: el modelo procesa una captura 1920x1080 completa (unos 2.040 tokens de imagen) en 10,7 s con Q4_K_M sobre una GTX 1060 6 GB, lo que lo hace apto para extraer texto y describir interfaces en flujos locales.
- Asistencia a la navegacion o accesibilidad: el codificador visual combinado con el modo de contexto largo permite interpretar interfaces y generar descripciones o instrucciones en ingles y chino.
- OCR local en portatiles modestos: con cuantizacion Q4_K_M y KV q8_0, el conjunto cabe en 5,4 GB de VRAM, lo que permite procesar documentos y formularios sin conexion en equipos con GPU de gama antigua.
- Prototipado de pipelines multimodales con llama.cpp: la integracion de mmproj y MTP en un unico formato GGUF simplifica la puesta en marcha de demos de imagen-texto con decodificacion especulativa.
- Analisis de contratos o facturas escaneadas en regimen de investigacion: la licencia permite uso personal y de investigacion, por lo que sirve para experimentos academicos de extraccion de informacion de documentos.
- Evaluacion de tecnicas de decodificacion especulativa: la preservacion de la cabeza MTP convierte este repositorio en un caso de estudio para medir el impacto de `--spec-type draft-mtp` en rendimiento con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor reporta mediciones propias en una GTX 1060 de 6 GB (laptop) con una captura de 1920x1080 de texto (unos 2.040 tokens de imagen):

| Metrica | Q4_K_M, 65.536 contexto, KV q8_0 | Q6_K, 32.768 contexto |
|---|---|---|
| Lectura de la captura | 10,7 s (6,7 s codificador + 4,0 s modelo) | 12 s |
| Escritura | 44 tokens/s | 38-41 tokens/s |
| Memoria de la tarjeta | 5,4 GB | 5,8 GB |
| Aciertos de hechos en 3 capturas reales (2 pasadas) | 58 de 68 | 61 de 68 |
| Escritura sin MTP | no disponible | 27,8 tokens/s |

El autor indica que `--spec-draft-n-max 2` resulto la configuracion mas rapida frente a 1, 3 y 4, y que la memoria de contexto con KV q8_0 consume unos 16,6 KB por token mas unos 3,9 KB adicionales para el contexto propio de la cabeza MTP.

## Requisitos de hardware

- VRAM estimada: 5,4 GB con Q4_K_M y contexto de 65.536 con KV q8_0; 5,8 GB con Q6_K y contexto de 32.768, en ambos casos con el mmproj cargado.
- Cabe en GPU de consumo: si, en una GTX 1060 de 6 GB y superiores; el autor estima un maximo de unos 98.304 tokens de contexto con Q4_K_M y mmproj en una tarjeta de 6 GB.
- GPU recomendadas: tarjetas de 6 GB o mas (GTX 1060, RTX 3060, RTX 4060, RTX 4090, A100, H100; el fabricante de este repo solo ha medido en GTX 1060).
- Opciones de despliegue: llama.cpp mediante `llama-server` (comando de referencia en la model card) y, por compatibilidad con GGUF, cualquier frontend basado en llama.cpp. vLLM, TGI ni Ollama no estan documentados en la informacion disponible para esta version con cabeza MTP.
- Latencia y throughput: 44 tokens/s con Q4_K_M y 38-41 tokens/s con Q6_K en GTX 1060 6 GB con MTP; 27,8 tokens/s con Q6_K sin MTP.
- Offload: el comando recomendado usa `-ngl 99` (todas las capas en GPU) con 8 hilos de contexto `-np 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF | 4B (no verificado) | Hasta 65.536 en configuracion de referencia | other (uni-merge-upstream-terms) | GGUF con MTP y mmproj en este repo | Version cuantizada e integrada para llama.cpp |
| inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1 | 4B | no disponible en la informacion proporcionada | other (misma licencia upstream) | Pesos originales en Hugging Face | Modelo base del que deriva esta version |
| Qwen/Qwen3.5-4B | 4B | no disponible en la informacion proporcionada | Apache-2.0 segun la model card upstream | Pesos oficiales en Hugging Face | Base sobre la que se hizo el merge de diez checkpoints |
| llamaindex/OCRia-1 | no disponible en la informacion proporcionada | no disponible | OCRia-1 Model and Code License | Pesos en Hugging Face | Uno de los diez checkpoints mergeados, orientado a OCR |

No hay datos de rendimiento comparativo (benchmarks) para estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Licencia restrictiva: los pesos incorporan material de llamaindex/OCRia-1 bajo la licencia OCRia-1 (variante modificada de AI Pubs OpenRAIL-M). Sus restricciones de uso (Attachment A) prohiben el uso por organizaciones con mas de 2.000.000 USD de ingresos brutos o financiacion total del ano anterior, excepto uso personal o investigacion, y prohiben usarlo para ofrecer un servicio competidor de analisis de documentos u OCR. Es imprescindible leer `LICENSE-OCRia-1.txt` antes de cualquier uso comercial.
- inclusionAI/ZoomGain-4B no tiene etiqueta de licencia explicita publicada upstream (deriva de Qwen3.5-4B, Apache-2.0).
- No hay endoso de los autores originales hacia esta conversion ni hacia las cuantizaciones publicadas.
- Riesgo de alucinacion: no se documentan evaluaciones de fidelidad; el autor reporta 58-61 aciertos de 68 en 3 capturas reales, lo que indica una tasa de error no despreciable en lectura de texto en imagen.
- El recuento de parametros esta sin verificar segun la informacion de Hugging Face; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Idiomas limitados a ingles y chino; no se documenta soporte de espanol.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso, lo que limita su uso en pipelines automatizados complejos.
- En modo pensamiento (`--reasoning on`) el autor advierte que con temperatura 0,2 el modelo puede pensar hasta agotar el limite de tokens; recomienda 0,6.
- La cabeza MTP y el formato GGUF requieren llama.cpp master del 2026-12-24 o posterior; versiones anteriores pueden no soportar `--spec-type draft-mtp`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF
- Modelo base (inclusionAI): https://huggingface.co/inclusionAI/Uni-Merge-Qwen3.5-4B-General-10in1
- Modelo base (Qwen): https://huggingface.co/Qwen/Qwen3.5-4B
- Checkpoint OCRia-1: https://huggingface.co/llamaindex/OCRia-1
- Checkpoint ZoomGain-4B: https://huggingface.co/inclusionAI/ZoomGain-4B
- Licencia OCRia-1: https://huggingface.co/Elorenzojr/Uni-Merge-Qwen3.5-4B-General-10in1-MTP-GGUF/blob/main/LICENSE-OCRia-1.txt
- Tensor Games Arcade: https://arcade.tensorgames.org
- Tensor Volta: https://huggingface.co/Elorenzojr/Tensor-Volta
- Tensor Pascal: https://huggingface.co/Elorenzojr/Tensor-Pascal
- Tensor Vega: https://huggingface.co/Elorenzojr/Tensor-Vega
- Tensor Volta 3D: https://huggingface.co/Elorenzojr/Tensor-Volta-3D
- Tensor Pascal Image: https://huggingface.co/Elorenzojr/Tensor-Pascal-Image
