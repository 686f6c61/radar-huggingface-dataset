# IteraCompute/IteraCoder-9B-Adaptive-MXFP4

## Resumen

IteraCoder-9B-Adaptive-MXFP4 es la versión cuantizada a 4 bits en formato OCP MXFP4 del modelo IteraCoder-9B-Adaptive, publicada por IteraCompute. Se trata de un derivado del modelo base Qwen/Qwen3.5-9B, sobre el que IteraCompute aplicó un ajuste fino en dos etapas (LoRA SFT seguido de ORPO) orientado a tareas de código, uso de herramientas y razonamiento adaptativo. Esta variante concreta no modifica los pesos en sentido funcional: solo los comprime mediante `compressed-tensors` con cuantización de bloques de tamaño 32 y escalas E8M0 seleccionadas por búsqueda MSE entre tres candidatas.

El interés de esta ficha está en que reduce el espacio en disco de 17,98 GiB (BF16) a 8,53 GiB, un 52,6 % menos, manteniendo en BF16 nativo los subsistemas sensibles: el codificador visual (`model.visual.*`), las puertas DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), las normas, los embeddings y las capas de decodificación especulativa (`mtp.*`). Solo se cuantizan las 200 matrices lineales del lenguaje (3,42 GiB del total). La reconstrucción media medida es de 18,935 dB de SQNR, con un mínimo de 18,23 dB.

La relevancia práctica es que permite ejecutar un modelo de 9B con capacidades de agente de código y visión en GPUs de consumo de 12 GB o más, con kernels nativos W4A4 en Blackwell y kernels Marlin W4A16 en Ampere, Ada y Hopper, además de soporte ROCm para Instinct MI300/MI350. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated-DeltaNet y capas de decodificación especulativa MTP (derivado de Qwen3.5-9B) |
| Parametros totales | 9B (según el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue con `--max-model-len 32768`) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, `group_size=32`, escalas E8M0 uint8 por bloque, selección MSE entre 3 candidatas); matrices lineales del lenguaje a 4 bits, subsistemas críticos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (`mxfp4-pack-quantized`), 2 shards, 975 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer con componentes híbridos: atención lineal Gated-DeltaNet con puertas de estado (parámetros `in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), un codificador visual para entrada image-text-to-text y capas de decodificación especulativa `mtp.*`. Sobre Qwen/Qwen3.5-9B, IteraCompute aplicó un ajuste fino en dos etapas: primero LoRA SFT y después ORPO, usando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. El resultado es un modelo orientado a tareas de código, uso de herramientas y razonamiento adaptativo con etiquetas think.

Esta variante MXFP4 solo cuantiza las 200 matrices lineales del lenguaje (3,42 GiB), dejando intactos en BF16 el codificador visual, las puertas DeltaNet, los embeddings, las normas y las capas MTP (5,11 GiB en total). La cuantización usa escalas E8M0 por bloque de 32 elementos, elegidas por búsqueda MSE entre tres candidatas. La reconstrucción media es de 18,935 dB de SQNR (mínimo 18,23 dB, ~11,30 % de RMSE relativo). El autor indica que la variante NVFP4 del mismo modelo ofrece +1,5 dB de SQNR en Blackwell.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo de etiquetas think, con una reducción media del 9,5 % en tokens de razonamiento y del 22,4 % en tareas rápidas de un solo paso con herramientas o código.
- Generación y edición de código, con orientación explícita a flujos de trabajo de agente de software (swe-agent).
- Uso de herramientas y function calling, con parser `qwen3_xml` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y comportamiento de agente, entrenado sobre un dataset específico de agente.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al codificador visual conservado en BF16.
- Decodificación especulativa mediante las capas MTP conservadas en BF16.
- Capacidades multilingües limitadas a inglés y chino.
- Despliegue en vLLM con `--quantization compressed-tensors` y parser de razonamiento `qwen3`.

## Casos de uso

- Agente de código en local: el modelo puede ejecutar bucles de razonamiento y llamadas a herramientas en una GPU de 12 GB, lo que permite integrarlo en entornos de desarrollo sin conexión a la nube. La conservación de las capas MTP en BF16 mantiene la decodificación especulativa y reduce la latencia por token.
- Asistente de revisión de pull requests: con 32.768 tokens de contexto puede ingerir diffs extensos y ficheros relacionados, y devolver comentarios estructurados mediante function calling para publicarlos en la plataforma de control de versiones.
- Automatización de tareas de CI/CD: el soporte de tool calling permite invocar comandos de build, consultar logs y proponer parches. La reducción del 22,4 % en tokens de razonamiento en tareas rápidas de un solo paso baja el coste por ejecución en pipelines con muchas invocaciones.
- Análisis de capturas e interfaces en pruebas de UI: al conservar el codificador visual en BF16, puede recibir una imagen de pantalla y generar selectores o scripts de test, una tarea en la que la cuantización del encoder habría degradado la calidad.
- Despliegue en estaciones de trabajo con GPU de consumo: con kernels Marlin W4A16 en RTX 30/40-series, L4, A100 y H100, el modelo cabe en 12 GB de VRAM, lo que habilita prototipado en máquinas individuales sin clúster.
- Servicio multiinquilino en Instinct MI300/MI350: el soporte ROCm y el tamaño reducido de 8,53 GiB permiten alojar varias réplicas por GPU, algo inviable con el checkpoint BF16 de 17,98 GiB.
- Generación de documentación técnica bilingüe inglés-chino: el modelo declara competencia en ambos idiomas, útil para equipos con documentación repartida entre los dos idiomas.

## Benchmarks y rendimiento

Los datos publicados en la model card son de reconstrucción de cuantización y de eficiencia del razonamiento adaptativo, no de benchmarks de calidad estándar.

| Metrica | Valor |
|---|---|
| SQNR medio de reconstrucción lineal | 18,935 dB |
| SQNR mínimo de reconstrucción lineal | 18,23 dB |
| RMSE relativo aproximado | 11,30 % |
| Pass@1 en 36 tareas deterministas (max_new_tokens=512) | 52,8 % |
| Pass@1 del base Qwen/Qwen3.5-9B | 52,8 % (diferencia +0,0 pp) |
| Reducción media de tokens think | 9,5 % |
| Reducción de tokens think en tareas rápidas de un solo paso | 22,4 % |
| Aceleración de latencia por petición simple | 0,97× |
| Tamaño BF16 de origen | 17,98 GiB (19,31 GB) |
| Tamaño MXFP4 exportado | 8,53 GiB (9,15 GB, −52,6 %) |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12 GB o más según el autor, suficiente para cargar los 8,53 GiB de pesos más caché KV y overhead del runtime con contexto de 32.768 tokens.
- NVIDIA Blackwell (SM100+): kernels nativos W4A4.
- NVIDIA Ampere, Ada y Hopper: kernels Marlin W4A16 (RTX 30/40-series, L4, A100, H100).
- AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPUs de consumo de 12 GB o más, como RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090.
- Despliegue recomendado con vLLM: `--quantization compressed-tensors --enable-auto-tool-choice --tool-call-parser qwen3_xml --reasoning-parser qwen3 --max-model-len 32768`.
- Latencia: el autor reporta 0,97× de latencia de finalización por petición simple respecto al modelo base, atribuible a la reducción de tokens think.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-9B-Adaptive-MXFP4 | 9B | 32.768 | MXFP4 (4 bits) | Apache 2.0 | Esta ficha; 8,53 GiB, kernels Marlin y ROCm |
| IteraCoder-9B-Adaptive-NVFP4 | 9B | 32.768 | NVFP4 (4 bits) | Apache 2.0 | Variante del mismo autor con +1,5 dB de SQNR en Blackwell |
| IteraCoder-9B-Adaptive (BF16) | 9B | 32.768 | BF16 | Apache 2.0 | Modelo base sin cuantizar; 17,98 GiB |
| Qwen/Qwen3.5-9B | 9B | no disponible en esta ficha | BF16 | no disponible en esta ficha | Modelo upstream; mismo Pass@1 en las 36 tareas según el autor |

## Limitaciones y advertencias

- La cuantización introduce un error de reconstrucción de 18,935 dB de SQNR medio (11,30 % de RMSE relativo); el impacto en calidad downstream no se ha medido con benchmarks estándar en la información disponible.
- El recuento de parámetros de 9B no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Solo se declaran inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación inherente a modelos generativos, sin evaluación específica publicada.
- Sesgos conocidos: no disponible.
- El modelo está orientado a código, agentes y tool calling; su comportamiento en tareas generales fuera de ese dominio no está evaluado.
- El despliegue requiere vLLM con soporte de `compressed-tensors` y kernels Marlin o ROCm; otros runtimes (llama.cpp, Ollama, TGI) no están documentados para este formato.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream Qwen3.5-9B y del dataset de ajuste fino.
- El modelo tiene 42 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-MXFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-9B-Adaptive-NVFP4
- Modelo upstream: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de ajuste: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Colección de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Página de modelos de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
