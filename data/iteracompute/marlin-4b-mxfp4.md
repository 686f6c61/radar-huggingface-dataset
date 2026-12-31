# IteraCompute/Marlin-4B-MXFP4

## Resumen

Marlin-4B-MXFP4 es la cuantizacion OCP MXFP4 (formato de microescalado de 4 bits con escalas de bloque E8M0) del modelo Marlin-4B de SimeronAI, un fine-tune de "razonamiento silencioso" (silent-reasoning) sobre Qwen/Qwen3.5-4B. La publica IteraCompute, firma especializada en cuantizaciones reproducibles de pesos abiertos (NVFP4, MXFP4 y FP8), y hereda la licencia Apache 2.0 del modelo original.

El objetivo es reducir el peso en disco y en memoria de 7,83 GiB en BF16 a 2,96 GiB (-62,2%), manteniendo en BF16 las partes sensibles de la arquitectura hibrida (gates recurrentes de Gated DeltaNet, embeddings, `lm_head` y todas las capas de normalizacion). Con ello el modelo cabe en una unica GPU de 6-8 GB y apunta a stacks de ejecucion compatibles con OCP MXFP4, como NVIDIA Blackwell, AMD ROCm CDNA4 e Intel, o al backend `compressed-tensors` de vLLM.

Es relevante ahora porque combina dos tendencias: modelos de 4B con arquitectura hibrida DeltaNet + atencion completa y pesos en formato FP4 estandarizado (OCP Microscaling), lo que facilita ejecutar modelos de razonamiento en hardware de consumo y en aceleradores de distintos fabricantes sin reescribir el stack de inferencia. La model card no detalla la longitud de contexto oficial del modelo base; la guia de despliegue de vLLM sugiere `--max-model-len 32768`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas combinando Gated DeltaNet (recurrente) y atencion completa, sobre "qwen3_5_text" |
| Parametros totales | 4B (segun el identificador del modelo; recuento de parametros sin verificar) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No indicada en la model card; la guia de vLLM usa `--max-model-len 32768` |
| Tipos de cuantizacion | OCP MXFP4 (E2M1, group size 32, escalas E8M0 de potencia de 2, perfil W4A16) via `compressed-tensors`; 200 matrices lineales cuantizadas, resto en BF16 |
| Idiomas soportados | Ingles, chino y multilinguismo general |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | Safetensors en un unico shard (repositorio de 3,2 GB) |

Datos adicionales de la model card: huella medida de 2,96 GiB (3,17 GB) frente a 7,83 GiB (8,41 GB) en BF16, con 1,19 GiB de tensores protegidos en BF16. SQNR medio de reconstruccion de pesos: 18,974 dB (minimo 18,64 dB, RMSE equivalente 11,25%), medido sobre 626 tensores de salida frente a `SimeronAI/Marlin-4B@92fcf688`.

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura hibrida del Qwen3.5-4B: 32 capas que alternan Gated DeltaNet (un mecanismo de estado recurrente tipo SSM/delta que reduce el coste de memoria de estado frente a atencion completa) con atencion plena. Marlin-4B anade encima una adaptacion de "razonamiento silencioso", descrita en el paper arXiv:2612.39723, que consiste en el entrenamiento del modelo para no exponer el proceso de razonamiento en la salida generada. La model card no aporta detalles sobre el volumen de tokens de preentrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO.

La aportacion de IteraCompute es exclusivamente de cuantizacion: convierte a MXFP4 las 200 matrices lineales del decodificador (1,76 GiB empaquetados) con escalas de bloque E8M0 de grupo 32, y conserva en BF16 nativo (1,19 GiB) los gates recurrentes de DeltaNet (`A_log`, `conv1d`, `dt_bias`, `in_proj_a`, `in_proj_b`), `embed_tokens`, el `lm_head` atado y todas las normas. El resultado se empaqueta como `mxfp4-pack-quantized` con perfil W4A16, compatible con el ecosistema `compressed-tensors`. El autor declara una auditoria offline de integridad (divisibilidad del grupo 32, formas de las escalas E8M0, ausencia de NaN/Inf y sumas SHA256).

## Capacidades

- Generacion de texto conversacional en ingles, chino y otros idiomas.
- Razonamiento "silencioso": el modelo se entrena para razonar sin mostrar la traza de pensamiento en la salida.
- Arquitectura hibrida DeltaNet + atencion que permite ventanas largas con estado recurrente mas compacto.
- Cuantizacion W4A16: inferencia con pesos en FP4 y activaciones en BF16 sobre hardware compatible con OCP MXFP4 o con kernels `compressed-tensors` en vLLM.
- No se documentan en la informacion disponible capacidades de tool calling, uso de agentes, vision ni audio.
- Instrucciones conversacionales en formato de chat (`conversational`).

## Casos de uso

- **Asistentes conversacionales embebidos en hardware de consumo**: con 2,96 GiB de pesos en MXFP4, el modelo cabe completo en GPUs de 6-8 GB y permite desplegar un asistente de 4B en portatiles con GPU discrete o en estaciones modestas.
- **Despliegue multi-fabricante en servidor**: el estandar OCP MXFP4 permite servir el mismo artefacto en NVIDIA Blackwell, AMD ROCm CDNA4 e Intel sin reconvertir pesos, algo util en entornos con hardware heterogeneo.
- **Razonamiento sin traza visible para productos de cara al usuario**: el entrenamiento silent-reasoning evita filtrar cadenas de pensamiento en la respuesta, adecuado para interfaces de atencion al cliente o asistentes en los que no se quiere exponer el razonamiento interno.
- **Punto de partida para quantizaciones o adaptaciones**: el repositorio incluye sumas SHA256 y una revision fijada del modelo base, lo que facilita reproducir pipelines de cuantizacion o hacer fine-tuning encima.
- **Búsqueda semantica y clasificacion multilingue**: con soporte de ingles, chino y otros idiomas puede usarse para etiquetado y resumen de documentos en entornos donde no se justifica un modelo de mayor tamano.
- **Prototipado de agentes con vLLM**: el bloque de inicio rapido (`vllm serve ... --max-model-len 32768 --gpu-memory-utilization 0.90`) permite levantar un endpoint OpenAI-compatible con contexto largo para pruebas de pipelines de generacion.
- **Evaluacion de impacto de cuantizacion**: sirve como artefacto de referencia para medir perdida de calidad frente al BF16 original (la propia model card declara SQNR de 18,974 dB), comparandolo con la edicion NVFP4 del mismo autor.

## Benchmarks y rendimiento

La model card declara un `model-index` con `results: []`, es decir, sin resultados de benchmarks publicados.

" No se han publicado resultados de benchmarks en la informacion disponible. "

El unico dato numerico de calidad publicado es la reconstruccion de pesos: SQNR medio de 18,974 dB (minimo 18,64 dB, RMSE equivalente 11,25%) sobre 626 tensores frente a `SimeronAI/Marlin-4B@92fcf688`. El autor advierte de que esta metrica es de reconstruccion de pesos, no de calidad de servicio en GPU.

## Requisitos de hardware

- **VRAM estimada**: los pesos ocupan 2,96 GiB en MXFP4; con activaciones BF16 y una ventana de 32K se necesita una GPU de 6-8 GB en configuracion ajustada (`--gpu-memory-utilization 0.90` segun la model card).
- **GPU objetivo**: el autor menciona NVIDIA Blackwell, AMD ROCm CDNA4 e Intel como aceleradores compatibles con OCP MXFP4; el modelo tambien funciona sobre el backend `compressed-tensors` de vLLM en GPU mas antiguas, aunque no se documenta el rendimiento.
- **GPU de consumo**: su inclusion en una GPU de 6-8 GB se declara como objetivo minimo del artefacto, por lo que encaja en gamas como RTX 3070/4070/5060/5070 o superiores con suficiente VRAM.
- **Despliegue**: vLLM >= 0.8.5 con `transformers >= 4.51.0` y `compressed-tensors`, segun el bloque de inicio rapido. No se documentan en la informacion disponible soporte de llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponibles; no se publican cifras en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Formato de pesos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCompute/Marlin-4B-MXFP4 (este) | 4B | OCP MXFP4 (W4A16, grupo 32) | No indicada (guia vLLM: 32K) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes en el momento de redactar |
| IteraCompute/Marlin-4B-NVFP4 | 4B | NVFP4 (NVIDIA) | No indicada | Apache 2.0 | Hugging Face, edicion paralela del mismo autor |
| SimeronAI/Marlin-4B | 4B | BF16 | No indicada | Apache 2.0 | Hugging Face (7,83 GiB) |
| Qwen/Qwen3.5-4B | 4B | BF16 | No indicada | Apache 2.0 | Hugging Face |

La diferencia practica entre las cuatro versiones es el formato de pesos y el hardware al que apuntan: MXFP4 busca portabilidad entre fabricantes, NVFP4 esta orientado a NVIDIA, y las versiones BF16 sirven de referencia de calidad (no cuantizada). No hay datos de rendimiento publicados para comparar en tarea.

## Limitaciones y advertencias

- **Sin benchmarks**: no se han publicado resultados de MMLU, HumanEval, GSM8K ni similares; no se puede afirmar calidad de razonamiento ni de codigo.
- **Riesgo de alucinacion**: heredado del modelo base de 4B; no hay evaluacion publicada especifica para este artefacto.
- **Formato de razonamiento silencioso**: no se documenta en la informacion disponible el esquema exacto de entrenamiento ni si el modelo puede fallar en tareas que requieren trazas de pensamiento explicitas.
- **Cobertura de idiomas**: la model card declara ingles, chino y multilinguismo; no se garantiza castellano ni otros idiomas con calidad medida.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial con obligacion de conservar avisos de licencia; conviene verificar tambien los terminos del modelo base (Qwen/Qwen3.5-4B) y del fine-tune intermedio.
- **Hardware restringido**: MXFP4 se ejecuta de forma nativa solo en aceleradores que lo soportan (Blackwell, ROCm CDNA4, Intel); en GPU mas antiguas el rendimiento dependera de kernels de dequantizacion y no hay cifras publicadas.
- **Adopcion practica**: el repositorio registraba 0 descargas y 0 likes en el momento de redactar; la documentacion se basa en la model card y no en evaluaciones independientes.
- **Metodologia de la model card**: el SQNR declarado mide reconstruccion de pesos, no calidad de inferencia; el autor lo senala de forma explicita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/Marlin-4B-MXFP4
- Modelo base (fine-tune): https://huggingface.co/SimeronAI/Marlin-4B
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-4B
- Edicion NVFP4: https://huggingface.co/IteraCompute/Marlin-4B-NVFP4
- Notebook de reproduccion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/62_colab_marlin_4b_nvfp4_mxfp4.ipynb
- Coleccion de cuantizaciones NVFP4, MXFP4 y FP8: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Organizacion IteraCompute: https://huggingface.co/IteraCompute
- Web de IteraCompute: https://iteracompute.com/
- Plataforma de modelos: https://iteracompute.com/models/
- Repositorio de compressed-tensors (vLLM): https://github.com/vllm-project/compressed-tensors
- IteraBot (aplicacion de escritorio): https://iteracompute.com/harness/
- Paper del modelo base: arXiv:2612.39723
