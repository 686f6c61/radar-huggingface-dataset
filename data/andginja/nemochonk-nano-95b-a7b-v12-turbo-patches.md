# andginja/NemoChonk-Nano-95B-A7B-v12-Turbo-Patches

## Resumen

NemoChonk-Nano-95B-A7B-v12-Turbo-Patches es un conjunto de parches opcionales de pesos de decodificación en sub-4 bits, publicados por el usuario andginja, que se aplican sobre el modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` dentro del stack de inferencia `spark.cu` (versión 12.2.0 o superior, preset `v12-turbo`). No es un modelo independiente, sino un complemento de cuantización diseñado específicamente para NVIDIA DGX Spark con GPU GB10 (`sm_121a`, Blackwell) que reduce el consumo de VRAM en 5,03 GiB (de 77,92 GiB a 72,89 GiB) y acelera la fase de decodificación entre un 10 % y un 18 % según la métrica.

El paquete incluye dos ficheros binarios: un parche FITQ-EoRA calibrado con Hessian para capas no-MoE (1,15 GiB) y un parche QTIP de 2,5 bits con SVD-EoRA de rango 16 para los pesos `W1` de los expertos MoE (10,31 GiB, con 22 de 28 capas comprimidas y 6 capas sensibles protegidas en MXFP4). La fase de prefill mantiene los pesos originales de alta precisión (`keep_pf=1`), por lo que la compresión afecta únicamente al decode.

Su relevancia radica en que permite ejecutar un modelo MoE de 95B parámetros totales con 7B activos en un único nodo DGX Spark manteniendo la calidad del modelo base (12/12 en el test de calidad Protocolo 6, 24/24 en needles) mientras se gana margen de VRAM y velocidad. La distribución se publica bajo licencia Apache 2.0 y el repositorio ocupa 12,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre transformers; el parche comprime capas no-MoE y pesos `W1` de expertos |
| Parametros totales | 95B (según denominación del modelo base) |
| Parametros activos | 7B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QTIP 2,5 bits + SVD-EoRA rango 16 (22/28 capas), MXFP4 (6 capas protegidas), FITQ-EoRA junto con Hessian en capas no-MoE; pesos base de prefill en alta precisión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | Binarios propios de `spark.cu` (`.bin`); no son safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview` es una arquitectura Mixture of Experts de 95B parámetros totales y 7B activos. Los parches que nos ocupan no reentrenan el modelo, sino que aplican técnicas de compresión post-entrenamiento y recuperación de precisión: el fichero `v11_fitq_nonmoe_hessian_patch.bin` contiene una cuantización FITQ (Fine-grained Iterative Ternary Quantization) calibrada con la matriz Hessiana para las capas no-MoE, con recuperación EoRA; el fichero `v10_turbo_qtip2b_eora16_6lprot.bin` aplica QTIP de 2,5 bits sobre los pesos `W1` de los expertos, con corrección mediante SVD-EoRA de rango 16 y protección en MXFP4 de las 6 capas más sensibles de las 28 existentes.

El parche aprovecha instrucciones específicas de la GPU GB10 Blackwell (`sm_121a`): Dense MMA `M<=16` para el path FITQ y HMMA `M<=16` para el path QTIP. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO, ya que estos parches no implican un ciclo de entrenamiento adicional.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base NemoChonk-Nano-95B-A7B-Preview.
- Razonamiento matemático verificable: obtiene 194/200 (97,0 %) en GSM8K-200 con `effort=low`, `C=8` y `temp=0` en la versión Turbo.
- Razonamiento STEM de nivel doctorado: 161/198 (81,31 %) en GPQA-Diamond con `effort=medium`, `C=8` y `temp=0` (Física 94,2 %, Química 69,9 %, Biología 78,9 %).
- Decodificación acelerada: hasta 161,1 tok/s en Protocolo 6 a `temp=0` (277,4 tok/s en modo Struct, 123,6 en Code, 117,4 en Prose) y 104,4 tok/s a `temp=1,0` (+18,4 % frente a corona).
- Modo de esfuerzo configurable (`effort=low`, `effort=medium`) que intercambia latencia por precisión.
- Recuperación de contexto largo: 24/24 en needles y 12/12 en Protocolo 6 Quality con `answers-v3` 1.0/1.0.
- Compatibilidad con el stack `spark.cu` mediante variables de entorno `FITQ_EORA_FILE` y `QTIP_W1_FILE`.

## Casos de uso

- Inferencia local en DGX Spark con margen de VRAM: usar el preset `v12-turbo` permite liberar 5,03 GiB (de 77,92 a 72,89 GiB) para cargar buffers de KV-cache adicionales o procesos colaterales sin renunciar a la calidad del modelo base.
- Servicio de chat interactivo con latencia estricta: la mejora de +18,4 % a `temp=1,0` (88,2 → 104,4 tok/s) reduce el tiempo percibido por el usuario en respuestas generativas abiertas.
- Resolución de problemas matemáticos por lotes: con `effort=low` y `C=8`, alcanza 97,0 % en GSM8K-200, suficiente para pipelines de verificación de ejercicios o evaluaciones académicas.
- Evaluación de conocimiento STEM: GPQA-Diamond al 81,31 % lo hace útil como generador de borradores de razonamiento científico en asistentes de investigación asistida.
- Generación estructurada de datos: el modo Struct alcanza 277,4 tok/s a `temp=0`, adecuado para salidas JSON, SQL o tablas en pipelines de extracción.
- Pruebas de recuperación sobre contextos extensos: 24/24 en needles valida su uso en Q&A sobre documentos largos antes de desplegar en producción.
- Comparación de compromisos calidad/rendimiento: alternar entre `v12-crown` (85,35 % GPQA-Diamond) y `v12-turbo` (81,31 %) permite ajustar el preset según el SLA de precisión del caso de uso.

## Benchmarks y rendimiento

| Métrica | `v12-crown` (pesos stock) | Stacked `v12-turbo` (FITQ + QTIP W1) |
|---|---:|---:|
| VRAM | 77,92 GiB | 72,89 GiB (-5,03 GiB) |
| Protocolo 6 Decode GM (`temp=0`) | 146,0 tok/s | 155,9–161,1 tok/s (Code 123,6 · Prose 117,4 · Struct 277,4) |
| Decode GM (`temp=1,0`) | 88,2 tok/s | 104,4 tok/s (+18,4 %) |
| Staggered C4 Wall | 14,11 s | 13,18–13,29 s |
| Protocolo 6 Quality | 12/12 (325 s) | 12/12 (249 s) |
| Needles | 24/24 | 24/24 |
| answers-v3 | 1,0/1,0 | 1,0/1,0 |
| GSM8K-200 (`effort=low`, `C=8`, `temp=0`) | 195/200 (97,5 %) | 194/200 (97,0 %) |
| GPQA-Diamond (198 PhD STEM, `effort=medium`, `C=8`, `temp=0`) | 169/198 (85,35 %) | 161/198 (81,31 %) · Física 94,2 %, Química 69,9 %, Biología 78,9 % |

Los resultados provienen de una única DGX Spark GB10 con `spark.cu v12.2.0`. No se han publicado benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- GPU objetivo: NVIDIA DGX Spark con GB10 Blackwell (`sm_121a`); el parche utiliza instrucciones Dense MMA y HMMA específicas de esta arquitectura.
- VRAM con el preset `v12-turbo`: 72,89 GiB frente a 77,92 GiB con `v12-crown`.
- Requiere el stack `spark.cu v12.2.0+`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Despliegue: mediante `hf download` del repo seguido de `./scripts/launch.sh v12-turbo` con las variables de entorno `FITQ_EORA_FILE` y `QTIP_W1_FILE`.
- No cabe en GPU de consumo estándar (RTX 4090, etc.) por el tamaño de 72,89 GiB de huella.
- Throughput en el nodo de referencia: 155,9–161,1 tok/s en decode GM a `temp=0` y 104,4 tok/s a `temp=1,0`.
- Tiempo de pared por consulta en Protocolo 6 Quality: 249 s con Turbo frente a 325 s con corona.

## Comparativa con modelos similares

| Aspecto | NemoChonk-Nano-95B-A7B-v12-Turbo | NemoChonk-Nano-95B-A7B-v12-crown |
|---|---|---|
| Base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` | Igual |
| VRAM | 72,89 GiB | 77,92 GiB |
| Decode GM (`temp=0`) | 155,9–161,1 tok/s | 146,0 tok/s |
| Decode GM (`temp=1,0`) | 104,4 tok/s | 88,2 tok/s |
| GSM8K-200 | 194/200 (97,0 %) | 195/200 (97,5 %) |
| GPQA-Diamond | 161/198 (81,31 %) | 169/198 (85,35 %) |
| Ficheros extra | FITQ-EoRA + QTIP W1 (12,3 GB) | Ninguno |
| Licencia | Apache 2.0 | Apache 2.0 |

No hay disponibles comparativas con modelos MoE comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en NVIDIA DGX Spark GB10 (`sm_121a`) con `spark.cu v12.2.0+`; no hay ruta de despliegue documentada para otras GPUs o motores.
- El parche degrada la precisión en GPQA-Diamond de 85,35 % a 81,31 % (-4,04 puntos), con caída marcada en Química (69,9 %).
- No sustituye al modelo base: es necesario descargar también `mistralai/NemoChonk-Nano-95B-A7B-Preview`; los binarios no contienen pesos completos.
- No se han publicado datos de sesgos, idiomas soportados ni comportamiento en alucinaciones.
- La fase de prefill no se acelera (mantiene pesos en alta precisión), por lo que la mejora se limita al decode.
- El repositorio tiene 0 descargas y 0 likes en Hugging Face; los resultados provienen de un único benchmark del autor y no han sido replicados por terceros.
- Verificar las sumas SHA-256 de ambos ficheros antes de usar en producción: `7473c3cb...f06f4` para el parche FITQ y `3827b27d...5882` para el parche QTIP.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/andginja/NemoChonk-Nano-95B-A7B-v12-Turbo-Patches)
- [Modelo base en Hugging Face](https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview)
- [Repositorio `spark.cu` en GitHub](https://github.com/andginja/spark.cu)
