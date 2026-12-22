# AmaLS367/MiniCPM5-2B-AmaFloat

## Resumen

MiniCPM5-2B-AmaFloat es un reempaquetado sin perdida (lossless) de los pesos BF16 del modelo openbmb/MiniCPM5-2B, publicado por el usuario AmaLS367 bajo el formato propietario `.amaf` del proyecto AmaFloat. No es un fine-tuning ni una cuantizacion: los 381 tensores del modelo base se reconstruyen bit a bit, pero se almacenan comprimidos mediante codificacion Huffman canonica del byte alto de cada peso BF16, mientras el byte bajo se guarda sin modificar.

El objetivo es reducir el coste de memoria: el archivo pasa de 5.034 GB a 3.382 GB en disco (un 32,80 % menos) y el runner con `--hz` reduce el uso de VRAM en una Tesla T4 de 5170 MiB a 3826 MiB, con una caida de velocidad de decodificacion del 4,69 % (51,12 a 48,72 tok/s). Es relevante porque permite ejecutar el modelo base en GPU con menos memoria sin renunciar a la precision original, aunque requiere el runtime AmaFloat y no es cargable directamente con Transformers.

El modelo hereda las caracteristicas de MiniCPM5-2B: un modelo de ~2B parametros de la familia MiniCPM de OpenBMB, orientado a generacion de texto y conversacion. La ficha se centra en las especificaciones del reempaquetado, ya que la model card no detalla la arquitectura interna del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de openbmb/MiniCPM5-2B; no detallada en la model card) |
| Parametros totales | No disponible (modelo base de ~2B segun el nombre; cifra exacta no indicada) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No aplica: pesos BF16 sin perdida; compresion Huffman del byte alto (formato `.amaf`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | `.amaf` (formato propietario AmaFloat); incluye configuracion, tokenizer, chat template y ajustes de generacion |

Datos adicionales del reempaquetado:

| Parametro | Valor |
|---|---|
| Tamano del repo | 3,4 GB |
| Tamano de `model.amaf` | 3.382.452.155 bytes |
| Tamano del safetensors BF16 original | 5.033.557.096 bytes |
| Reduccion en disco | 32,80 % (67,20 % del BF16) |
| Tensores verificados | 381/381 bit-exactos |
| Version del formato | `.amaf` v3 |
| Runtime | AmaFloat v0.1.0 (backend CUDA, sm_75+) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base MiniCPM5-2B (numero de capas, dimensiones, atencion, datos de entrenamiento o metodo de alineamiento). Lo unico documentado es el procedimiento de compresion del reempaquetado: cada peso BF16 de 16 bits se divide en un byte alto (bit de signo y 7 bits de exponente) que se codifica con Huffman canonica, y un byte bajo (1 bit de exponente y mantisa) que se almacena en bruto. Con la opcion `--hz`, el kernel CUDA decodifica los pesos en registros a medida que se usan, manteniendo la representacion comprimida en VRAM.

La verificacion `amafloat verify` confirma la reconstruccion bit-exacta de los 381 tensores. Esta garantia aplica a los pesos, no a los resultados en coma flotante entre distintos kernels. No se realizo cuantizacion ni fine-tuning; el modelo base es openbmb/MiniCPM5-2B en su revision `d51d4c66ed6602a87bb6db31e61f0517e04cac22`.

## Capacidades

- Generacion de texto y conversacion (pipeline `text-generation`, tag `conversational`).
- Hereda las capacidades del modelo base MiniCPM5-2B, no detalladas en la model card.
- Incluye chat template y ajustes de generacion en el archivo `.amaf`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento.
- Capacidades multilingues: no disponibles.
- Unica capacidad verificada por el autor: generacion de texto (indicado explicitamente en las advertencias).

## Casos de uso

- Inferencia en GPU con VRAM limitada: el reempaquetado permite cargar el modelo en una Tesla T4 con 3826 MiB en lugar de 5170 MiB, util para entornos con 16 GB o menos donde el BF16 completo no deja margen para el KV cache.
- Despliegue en notebooks gratuitos (Colab T4): el autor proporciona un notebook de Colab para ejecutar el modelo directamente con el bundle CUDA de AmaFloat, sin necesidad de cuantizar.
- Evaluacion y comparacion de modelos: al ser bit-exacto respecto al BF16 original, sirve para reproducir resultados del modelo base sin diferencias de cuantizacion.
- Almacenamiento y distribucion de pesos: reduce el tamano de descarga y disco en un 32,80 %, util para archivar o transferir el modelo en entornos con ancho de banda limitado.
- Restauracion a safetensors: con `amafloat decompress` se recupera el `model.safetensors` original para usarlo con Transformers u otros runtimes, lo que permite un flujo hibrido comprimido-almacenado / estandar-ejecutado.
- Integracion en pipelines CUDA propios: el runtime AmaFloat expone un backend CUDA (sm_75+) con decodificacion en registros, adecuado para desarrolladores que quieran incorporar la compresion en su propio servicio de generacion de texto.
- Pruebas de concepto de compresion sin perdida de pesos: el proyecto sirve como referencia tecnica para investigar compresion de pesos BF16 en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor en Google Colab con Tesla T4, AmaFloat v0.1.0, CUDA y `.amaf` v3. Prompt `The capital of France is`, `--max-tokens 256 --ignore-eos`, 255 pasos de decodificacion cronometrados, una ejecucion por formato; el texto generado coincidio.

| Metrica | BF16 `.safetensors` | `.amaf` + `--hz` |
|---|---:|---:|
| Pesos en disco | 5.034 GB | 3.382 GB |
| VRAM reportada por el runner | 5170 MiB | 3826 MiB |
| Decodificacion (tok/s) | 51.12 | 48.72 |
| Diferencia de velocidad | — | -4,69 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 3826 MiB con `.amaf` + `--hz` en Tesla T4; 5170 MiB con el BF16 baseline usando el mismo runner AmaFloat.
- GPU recomendadas: Tesla T4 (probada por el autor); el bundle CUDA requiere sm_75 o superior, por lo que son compatibles tarjetas Turing en adelante (RTX 20xx/30xx/40xx, A100, H100).
- Cabe en GPU consumer: si, cualquier GPU con al menos ~4 GB de VRAM libre para los pesos, mas el KV cache segun contexto; no se especifica el consumo total con contexto largo.
- Opciones de despliegue: runtime AmaFloat v0.1.0 (bundle CUDA) o notebook de Colab; Transformers no puede cargar `.amaf` directamente, hay que descomprimir a safetensors con `amafloat decompress`.
- Latencia y throughput: 48,72 tok/s en decodificacion sobre Tesla T4 con el prompt y configuracion indicados; no hay datos de prefill ni de otras GPU.
- Almacenamiento: 3,4 GB de repo; `model.amaf` ocupa 3.382.452.155 bytes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-AmaFloat | ~2B (no detallado) | No disponible | `.amaf` (comprimido sin perdida) | Apache-2.0 | 3.382 GB en disco, 3826 MiB VRAM en T4 |
| openbmb/MiniCPM5-2B | ~2B (no detallado) | No disponible | safetensors BF16 | Apache-2.0 | Modelo base; 5.034 GB en disco, 5170 MiB VRAM en T4 con el mismo runner |
| Otros modelos de ~2B | No disponible | No disponible | No disponible | No disponible | No se proporcionan datos comparativos en la informacion disponible |

La comparativa relevante es frente a su propio modelo base: misma precision BF16 bit-exacta, un 32,80 % menos de bytes en disco y un 25,99 % menos de VRAM reportada (5170 a 3826 MiB), a cambio de un 4,69 % menos de velocidad de decodificacion y de la dependencia del runtime AmaFloat.

## Limitaciones y advertencias

- Transformers no puede cargar `.amaf` directamente; es necesario usar AmaFloat o restaurar primero los pesos BF16 con `amafloat decompress`.
- Solo se ha probado generacion de texto; no hay validacion de otras tareas (tool calling, agentes, vision, etc.).
- La VRAM y la velocidad dependen de la GPU, la longitud de contexto y el runtime; el baseline BF16 usa el mismo runner AmaFloat, por lo que la comparativa no es frente a otros motores.
- La garantia bit-exacta aplica a los pesos, no a los resultados en coma flotante entre distintos kernels.
- El formato `.amaf` es propietario y el runtime esta en version v0.1.0; no hay ecosistema amplio de herramientas compatibles.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma del modelo base en la informacion disponible.
- Licencia Apache-2.0 heredada del modelo base; el codigo del codec tambien es Apache-2.0.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un proyecto reciente (creado el 2026-12-22) sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/AmaLS367/MiniCPM5-2B-AmaFloat
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Revision del modelo base: https://huggingface.co/openbmb/MiniCPM5-2B/tree/d51d4c66ed6602a87bb6db31e61f0517e04cac22
- Repositorio AmaFloat: https://github.com/AmaLS367/AmaFloat
- Notebook de Colab: https://colab.research.google.com/github/AmaLS367/AmaFloat/blob/master/notebooks/amafloat_colab.ipynb
- Release AmaFloat v0.1.0: https://github.com/AmaLS367/AmaFloat/releases/tag/v0.1.0
- Coleccion AmaFloat: https://huggingface.co/collections/AmaLS367/amafloat
