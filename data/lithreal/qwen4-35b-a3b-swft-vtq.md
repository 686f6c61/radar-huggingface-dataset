# Lithreal/Qwen4-35B-A3B-SWFT-VTQ

## Resumen

Lithreal/Qwen4-35B-A3B-SWFT-VTQ es un paquete de cuantizaciones GGUF en formato VTQ (Vector Tensor Quantization) de la variante Swift del modelo Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones de parametros activos. El autor del modelo base es UkisAI (ukisai/Swift-Qwen4-35B-A3B), mientras que los pesos cuantizados son distribuidos por Lithreal bajo licencia Apache 2.0.

El repositorio ofrece cuatro perfiles de cuantizacion organizados en dos paquetes GGUF de dos shards cada uno: dos builds con el codificador original VTQ 1.0 (4.0 bpw y 3.4 bpw) y dos reconstrucciones con el codificador upstream VTQ 1.1 (4.0 bpw y 3.4 bpw). Incluye una tabla de pesos de embedding por capa (PLE) en formato IQ4_NL compartida por los cuatro perfiles, con 11,52 GB de payload. La particularidad tecnica del paquete es que permite ejecutar el modelo en GPUs de generacion anterior como las V100 PCIe, ya que los pesos cuantizados reducen el core tensor payload a entre 15,26 y 17,96 GB.

Con 3.867 descargas registradas en el Hub, el paquete ha sido probado con el runtime CUDAXceed 1.0.1 (commit fddef87dca41) y esta pensado para despliegues con VRAM limitada (dos V100 de 16 GB) donde el modelo original en BF16 no cabria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) |
| Parametros totales | 56.376.690.560 (56.376 millones segun metadatos del Hub; 35B en el nombre del modelo) |
| Parametros activos | 3.000 millones (indicado en el nombre A3B) |
| Longitud de contexto | 8.192 tokens (ctx de prueba indicado en el ejemplo de carga; maximo nativo no disponible) |
| Tipos de cuantizacion | VTQ 1.0 y VTQ 1.1, 4.0 bpw y 3.4 bpw (core); PLE en IQ4_NL |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards por perfil) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE denominado Qwen4-35B-A3B, sobre el que se aplico una variante denominada Swift publicada por UkisAI. La cuantizacion VTQ (Vector Tensor Quantization) del autor Lithreal lleva los pesos del core a 4.001295 bpw (perfil 4.0 bpw) y 3.399308 bpw (perfil 3.4 bpw) en las builds originales VTQ 1.0, y a 3.997556 bpw y 3.399308 bpw en las reconstrucciones con el codificador upstream VTQ 1.1. Todos los perfiles comparten la tabla PLE en IQ4_NL de 11,52 GB copiada del release GGUF de UkisAI; el payload de dicha tabla coincide byte a byte con la tabla referenciada.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el proceso de alineamiento (RLHF/DPO) ni innovaciones de atencion especificas. Tampoco se especifica si el modelo incorpora decodificacion especulativa: de hecho, el ejemplo de carga desactiva el drafter con el flag `--no-drafter`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo: capacidad esperada por su base Qwen4-35B-A3B, aunque no se documenta explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, thinking mode): no disponible.
- Ejecucion con cache KV en precision f16 y soporte de multiples slots en el runtime CUDAXceed, limitado a un slot activo en la configuracion de prueba.

## Casos de uso

- **Despliegue en hardware de generacion anterior (V100)**: con dos V100 PCIe de 16 GB se pueden mantener todos los expertos enrutados en VRAM y la tabla PLE en la cache de pagina del host. El paquete 4.0 bpw consigue 1.002 tok/s de prefill y 64,13 tok/s de decodificacion con una peticion de 4.214 tokens de entrada no cacheados y 160 tokens generados.
- **Servicio de chat con contexto de 8K tokens**: el runtime permite `--ctx 8192` con KV en f16 y un slot activo, suficiente para conversaciones multi-turno con historial moderado.
- **Ajuste de memoria por precision**: el perfil 3.4 bpw reduce el core shard a 15,26 GB (frente a los 17,96 GB del 4.0 bpw), lo que permite caber en GPUs de 16 GB si se gestiona correctamente el PLE en host.
- **Comparacion de codificadores VTQ**: el repositorio expone builds VTQ 1.0 originales y reconstrucciones VTQ 1.1, utiles para evaluar calidad de cuantizacion por bits y rendimiento de decodificacion en el mismo modelo.
- **Integracion en pipelines de inferencia propios**: el formato GGUF de dos shards puede cargarse con runtimes compatibles con los tipos de tensor VTQ, como CUDAXceed 1.0.1 (commit `fddef87dca41`).
- **Reproduccion de resultados**: los ficheros SHA256SUMS y manifest.json permiten verificar integridad de shards, tasas de payload y revisiones de origen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

Los unicos datos medidos por el autor son de rendimiento del runtime:

| Perfil | Core shard | PLE shard | Prefill (tok/s) | Decode (tok/s) | Hardware |
|---|---:|---:|---:|---:|---|
| 4.0 bpw VTQ 1.0 | 17,96 GB | 11,52 GB | 1.002 | 64,13 | 2x V100 PCIe 16 GB |
| 3.4 bpw VTQ 1.0 | 15,26 GB | 11,52 GB | 1.035 | 66,39 | 2x V100 PCIe 16 GB |

Mediciones sobre una peticion de 4.214 tokens de entrada no cacheados y 160 tokens generados.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el core shard ocupa entre 15,26 GB (3.4 bpw) y 17,96 GB (4.0 bpw). La tabla PLE (11,52 GB) puede residir en RAM del host, segun la configuracion de prueba del autor.
- **GPU recomendadas**: dos V100 PCIe de 16 GB probadas con el runtime y flags `--stages 0,1 --gpu-mode pp` (pipeline parallel). No hay recomendacion explicita para A100, H100 ni RTX 4090, pero el modelo requiere soporte de los nuevos tipos de tensor GGUF y probablemente VRAM total agregada superior a 30 GB si se quiere mantener todo en GPU.
- **Consumer GPU**: no cabe integro en una unica GPU consumer de 24 GB (RTX 4090) si se coloca todo el core+PLE en VRAM; con PLE en host, el perfil 3.4 bpw podria acercarse pero no se documenta prueba.
- **Opciones de despliegue**: CUDAXceed 1.0.1 (commit `fddef87dca41`) con el binario `vx serve`. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no estan confirmados en la model card; solo se indica "usar un runtime compatible con los tipos de tensor VTQ".
- **Latencia y throughput**: 1.002 tok/s de prefill y 64,13 tok/s de decode para 4.0 bpw; 1.035 y 66,39 tok/s para 3.4 bpw en dos V100 PCIe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Lithreal/Qwen4-35B-A3B-SWFT-VTQ | 35B MoE (3B activos), 56.376M segun Hub | 8.192 (en configuracion de prueba) | Apache 2.0 | GGUF VTQ | Cuantizado VTQ 1.0/1.1, 4.0 y 3.4 bpw |
| ukisai/Swift-Qwen4-35B-A3B | 35B MoE | no disponible | no disponible | BF16 (safetensors) | Modelo base cuantizado |
| ukisai/Swift-Qwen4-35B-A3B-GGUF | 35B MoE | no disponible | no disponible | GGUF | Release con tabla PLE IQ4_NL reutilizada |
| Qwen/Qwen4-35B-A3B | 35B MoE | no disponible | Apache 2.0 | no disponible | Modelo original oficial |

El contexto y los benchmarks comparativos con modelos de la misma categoria no estan documentados en la informacion disponible.

## Limitaciones y advertencias

- **Runtime obligatorio**: los GGUFs usan tipos de tensor VTQ y requieren un runtime que los soporte; solo se confirma CUDAXceed 1.0.1 (commit `fddef87dca41`). Otros motores habituales (vLLM, llama.cpp) no estan verificados.
- **Dependencia del PLE en host**: la tabla PLE (11,52 GB) puede residir en la cache de pagina del host, lo que incrementa los requisitos de RAM y latencia si no esta residente.
- **Un solo slot en la configuracion de prueba**: `--slots 1 --max-active 1` limita la concurrencia; no se documenta rendimiento con batching.
- **Sin benchmarks de calidad**: no hay evaluaciones publicadas de MMLU, HumanEval, GSM8K ni similares; la calidad tras la cuantizacion VTQ a 3.4 bpw no esta contrastada.
- **Idiomas no documentados**: la model card no indica conjunto de idiomas soportados.
- **Contexto limitado a 8.192 tokens** en el ejemplo de carga; el maximo nativo del modelo base no se indica.
- **Riesgo de alucinacion**: no se documenta, pero aplica como cualquier modelo de lenguaje sin evaluaciones publicadas.
- **Comportamiento por defecto sin drafter ni relax**: `--no-drafter --no-relax` desactiva optimizaciones; no se documenta el efecto sobre la calidad.
- **Verificacion de integridad**: se recomienda comprobar SHA256SUMS tras la descarga de los dos shards, ya que el repo pesa 78 GB.
- **Confusion sobre el numero de parametros**: el metadato del Hub refleja 56.376.690.560 parametros (mas que el 35B nominal); conviene verificar la cuenta real de parametros del modelo base antes de presupuestar hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ
- Modelo base (Swift): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Checkpoint BF16 original: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B/tree/1b5a2e9eaf9d57d36a89038e9dfcf17cf603e10f
- Release GGUF del modelo base: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GGUF/tree/13978aa0c053a7fc10fd10b8e68daf6bb4627f10
- Modelo Qwen4-35B-A3B original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime CUDAXceed: https://github.com/whguswka/CUDAXceed
- Fichero de checksums: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ/blob/main/SHA256SUMS
- Manifiesto del repositorio: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ/blob/main/manifest.json
- Licencia: https://huggingface.co/Lithreal/Qwen4-35B-A3B-SWFT-VTQ/blob/main/LICENSE
