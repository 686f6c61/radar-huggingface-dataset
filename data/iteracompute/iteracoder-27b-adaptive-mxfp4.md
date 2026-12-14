# IteraCompute/IteraCoder-27B-Adaptive-MXFP4

## Resumen

IteraCoder-27B-Adaptive-MXFP4 es una cuantizacion de 4 bits en formato OCP MXFP4 del modelo IteraCoder-27B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo derivado de Qwen/Qwen3.5-27B mediante un ajuste fino en dos etapas (LoRA SFT seguido de ORPO) orientado a tareas de codigo, agentes SWE (ingenieria de software) y uso de herramientas, con un mecanismo de razonamiento adaptativo que modula el esfuerzo de pensamiento segun la dificultad de la tarea. Esta variante concreta reduce el checkpoint BF16 original de 51,75 GiB a 18,47 GiB, un 64,3 por ciento menos, manteniendo en BF16 nativo subsistemas sensibles como el codificador visual, las puertas DeltaNet y las capas de decodificacion especulativa MTP.

La relevancia de esta ficha radica en que permite desplegar un modelo de 27B con capacidades multimodales y de agente en GPUs de consumo con 24 GB o mas de VRAM, gracias a kernels Marlin W4A16 en Ampere, Ada y Hopper, y a soporte W4A4 nativo en Blackwell. El modelo conserva un rendimiento de 66,7 por ciento de Pass@1 en un benchmark determinista de 36 tareas, identico al de la base Qwen3.5-27B, y reduce la sobrecarga de tokens de razonamiento un 3,6 por ciento de media.

La ficha describe la version cuantizada MXFP4; los datos de arquitectura y entrenamiento del modelo base se infieren de la model card del autor y de la informacion disponible, marcando como no disponible cualquier dato no confirmado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-27B, con atencion hibrida Gated-DeltaNet, vision encoder nativo y capas MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 27B (denominacion del modelo; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue vLLM; no se confirma un maximo distinto) |
| Tipos de cuantizacion | OCP MXFP4, group_size=32, escalas de bloque E8M0 uint8 con busqueda MSE de 3 candidatos; export `compressed-tensors` `mxfp4-pack-quantized`; subsistemas en BF16 nativo |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con `compressed-tensors` (5 shards, 1.599 tensores) |

## Arquitectura y entrenamiento

El modelo base IteraCoder-27B-Adaptive parte de Qwen/Qwen3.5-27B y se ajusta con un pipeline de dos etapas: LoRA SFT y posteriormente ORPO, usando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura conserva el diseno hibrido de Qwen3.5, con capas de atencion Gated-DeltaNet (estado recurrente con puertas) combinadas con atencion estandar, un codificador visual nativo para entrada image-text-to-text y capas `mtp.*` de prediccion multi-token que habilitan decodificacion especulativa. El ajuste esta orientado a codigo, tareas de agente SWE, tool calling y razonamiento adaptativo, con un modo de pensamiento cuya longitud se ajusta a la dificultad de la tarea.

Esta variante MXFP4 cuantiza 400 matrices lineales del lenguaje a 4 bits (12,04 GiB) y protege en BF16 6,43 GiB correspondientes al codificador visual (`model.visual.*`), las capas MTP, `embed_tokens`, normalizaciones, las proyecciones `in_proj_a/b` de DeltaNet, `conv1d`, `A_log` y `dt_bias`. La reconstruccion lineal alcanza un SQNR medio de 18,955 dB (minimo 18,28 dB, RMSE relativo aproximado del 11,28 por ciento). No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento adaptativo (etiquetas think), con sobrecarga de tokens reducida un 3,6 por ciento de media y un 14,4 por ciento en tareas rapidas de un solo paso.
- Generacion y edicion de codigo, con enfasis en tareas de ingenieria de software (swe-agent) y reparacion de errores.
- Tool calling y function calling, con parser `qwen3_xml` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso y flujos de agente, incluyendo uso de herramientas encadenadas.
- Capacidades multimodales de entrada image-text-to-text mediante el codificador visual conservado en BF16.
- Soporte bilingue en ingles y chino.
- Decodificacion especulativa mediante capas MTP, con latencia de completado 1,02 veces mas rapida en solicitudes individuales segun el autor.

## Casos de uso

- Agente de codigo en local: el modelo puede ejecutar tareas de reparacion y generacion de codigo en un flujo de agente SWE, con tool calling integrado y un contexto de 32.768 tokens que permite mantener el historial de ficheros y comandos en una sola ventana. Cabe en GPUs de 24 GB gracias a la cuantizacion MXFP4.
- Asistente de desarrollo en IDE: con decodificacion especulativa MTP y modo de pensamiento adaptativo, responde con baja latencia en tareas de autocompletado y explicacion de codigo, reduciendo el coste de tokens de razonamiento en tareas simples.
- Automatizacion de pipelines CI/CD: el soporte de function calling y el parser `qwen3_xml` permiten integrar el modelo como paso de revision de parches, generacion de tests o triaje de fallos dentro de un runner con GPU.
- Analisis de capturas y diagramas tecnicos: al conservar el codificador visual en BF16, puede procesar imagenes de interfaces, diagramas de arquitectura o errores de consola y generar explicaciones o codigo correctivo.
- Atencion al cliente tecnica bilingue: gestiona conversaciones multi-turno en ingles y chino con contexto largo, adecuado para soporte de productos de software.
- Despliegue en estaciones de trabajo con AMD ROCm: soportado en AMD Instinct MI300/MI350 dentro de 24 GB o mas de VRAM, util para equipos que no disponen de GPUs NVIDIA.
- Prototipado de agentes autonomos en investigacion: la combinacion de razonamiento adaptativo, MTP y tool calling permite experimentar con planificacion multi-paso sin depender de APIs externas.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes:

| Metrica | IteraCoder-27B-Adaptive-MXFP4 | Qwen/Qwen3.5-27B (base) | Diferencia |
|---|---|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (max_new_tokens=512) | 66,7% | 66,7% | +0,0 pp |
| Sobrecarga media de tokens think | -3,6% | referencia | mejora |
| Sobrecarga de tokens think en tareas rapidas de herramienta/codigo | -14,4% | referencia | mejora |
| Latencia de completado en solicitud individual | 1,02x mas rapida | referencia | mejora |
| SQNR medio de reconstruccion lineal | 18,955 dB | no aplica (BF16) | no aplica |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 18,47 GiB; el autor indica despliegue en 24 GB o mas de VRAM.
- NVIDIA Blackwell (SM100+): kernels W4A4 nativos; para maxima fidelidad de escalas de bloque FP4 se recomienda la variante NVFP4 (aproximadamente +1,5 dB de SQNR).
- NVIDIA Ampere, Ada y Hopper: kernels Marlin W4A16 en RTX 30/40-series, L4, A100 y H100.
- AMD Instinct MI300/MI350 con ROCm: soportado dentro de 24 GB o mas de VRAM.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y modelos con 24 GB o mas, usando kernels Marlin W4A16.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. No se mencionan otros motores como llama.cpp u Ollama en la informacion disponible.
- Latencia y throughput: el autor reporta 1,02x de mejora en latencia de completado por solicitud individual; no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-27B-Adaptive-MXFP4 | 27B | 32.768 tokens | OCP MXFP4 4 bits, 18,47 GiB | Apache 2.0 | Pass@1 66,7% en benchmark propio de 36 tareas; vision y MTP en BF16 |
| IteraCoder-27B-Adaptive (BF16) | 27B | 32.768 tokens | BF16, 51,75 GiB | Apache 2.0 | Modelo padre sin cuantizar; misma capacidad, mayor huella |
| IteraCoder-27B-Adaptive-NVFP4 | 27B | 32.768 tokens | NVFP4 | Apache 2.0 | Variante para Blackwell con +1,5 dB de SQNR segun el autor |
| Qwen/Qwen3.5-27B | 27B | no disponible | BF16 | no disponible en la informacion | Base del ajuste; mismo Pass@1 de 66,7% en el benchmark del autor |

No se dispone de comparativas con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce un error de reconstruccion lineal con RMSE relativo aproximado del 11,28 por ciento (SQNR medio 18,955 dB); puede afectar a tareas sensibles a precision numerica.
- El benchmark reportado es un conjunto determinista propio de 36 tareas con max_new_tokens=512; no equivale a evaluaciones estandar y no permite comparaciones amplias con otros modelos.
- Idiomas soportados limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se publican tasas de alucinacion ni evaluaciones de veracidad.
- Sesgos conocidos: no se documentan en la informacion disponible; deben asumirse los del modelo base Qwen3.5-27B.
- Licencia Apache 2.0 permite uso comercial, pero deben verificarse las condiciones del modelo base y del dataset de ajuste.
- El modelo esta pensado para despliegue con vLLM y kernels especificos; otros motores de inferencia no estan documentados y pueden no soportar el formato `compressed-tensors` MXFP4.
- La fecha de creacion del repositorio (2026-12-14) y el recuento de parametros no verificado deben tratarse con cautela hasta confirmacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-MXFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-Adaptive-NVFP4
- Modelo Qwen3.5-27B original: https://huggingface.co/Qwen/Qwen3.5-27B
- Dataset de ajuste: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Sitio del autor: https://iteracompute.com/models/
- Asistente de escritorio IteraBot: https://iteracompute.com/harness/
