# IteraCompute/IteraCoder-2B-Adaptive-MXFP4

## Resumen

IteraCoder-2B-Adaptive-MXFP4 es la version cuantizada a 4 bits en formato OCP MXFP4 del modelo IteraCoder-2B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 2.274 millones de parametros construido sobre Qwen3.5-2B, afinado en dos etapas (LoRA SFT seguido de ORPO) sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO y orientado a tareas de codigo, uso de herramientas y razonamiento adaptativo con modo de pensamiento.

La relevancia de esta variante concreta reside en la cuantizacion: reduce el checkpoint BF16 original de 4,24 GiB a 2,36 GiB (un 44,3% menos) manteniendo en BF16 nativo los subsistemas sensibles (codificador visual, puertas DeltaNet, capas de decodificacion especulativa MTP, embeddings y normalizaciones). El resultado es un modelo que cabe en GPUs de consumo con 8 GB o mas de VRAM y que se ejecuta con kernels nativos W4A4 en Blackwell y W4A16 Marlin en Ampere, Ada, Hopper y ROCm.

Al ser una cuantizacion, hereda las capacidades del modelo padre: generacion de codigo, agentes multi-paso, tool calling y entrada image-text-to-text, con licencia Apache 2.0 y soporte de ingles y chino. La calidad de reconstruccion medida es de 18,875 dB de SQNR medio (minimo 17,61 dB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated-DeltaNet y atencion, basado en Qwen3.5-2B |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue vLLM) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, group_size=32, escalas E8M0 por bloque); subsistemas criticos en BF16 nativo |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors, mxfp4-pack-quantized) |

## Arquitectura y entrenamiento

El modelo padre combina capas de atencion con Gated-DeltaNet, un mecanismo de estado recurrente con puertas que el autor preserva integramente en BF16 durante la cuantizacion (in_proj_a/b, conv1d, A_log, dt_bias). Incluye tambien un codificador visual (model.visual.*) y capas de decodificacion especulativa multi-token prediction (mtp.*), ambas mantenidas en BF16 para no degradar la fidelidad. El proceso de cuantizacion aplica MXFP4 unicamente a 150 matrices lineales del lenguaje (0,68 GiB), dejando 1,68 GiB en BF16 nativo.

El entrenamiento del modelo base consistio en dos etapas: LoRA SFT seguido de ORPO sobre el dataset IteraCoder-Adaptive-Agent-SFT-ORPO, partiendo de Qwen/Qwen3.5-2B. La cuantizacion emplea busqueda MSE de 3 candidatos para las escalas de bloque E8M0, con un SQNR medio de reconstruccion de 18,875 dB (minimo 17,61 dB, RMSE relativo aproximado del 11,38%). El checkpoint resultante contiene 782 tensores en un unico shard, con sumas SHA256 verificadas.

## Capacidades

- Generacion de codigo y tareas de programacion (etiqueta coding, orientado a swe-agent).
- Razonamiento adaptativo con modo de pensamiento (etiquetas think): el autor reporta una sobrecarga media de tokens de pensamiento de -0,1%, con -1,1% en tareas rapidas de un solo paso, lo que se traduce en una latencia de completado 1,01x mas rapida en peticiones unicas.
- Tool calling / function calling, con soporte de parser qwen3_xml y eleccion automatica de herramienta en vLLM.
- Capacidades de agente multi-paso (swe-agent, tool-use).
- Entrada multimodal image-text-to-text (codificador visual preservado en BF16).
- Decodificacion especulativa mediante capas MTP preservadas.
- Multilingue limitado a ingles y chino.

## Casos de uso

- Agente de codigo en local: con 2,36 GiB de pesos y contexto de 32.768 tokens, puede desplegarse en una GPU de 8 GB para tareas de edicion de codigo y resolucion de issues en un flujo tipo swe-agent, sin depender de la nube.
- Asistente de desarrollo integrado en IDE: el soporte de tool calling con parser qwen3_xml permite conectarlo a herramientas de compilacion, tests y control de versiones dentro de un pipeline de CI/CD.
- Automatizacion de atencion al cliente tecnica: el modo de razonamiento adaptativo reduce la sobrecarga de tokens en consultas simples, lo que abarata conversaciones multi-turno con contexto largo.
- Procesamiento de capturas y diagramas: al ser image-text-to-text, puede interpretar imagenes de pantalla o diagramas de arquitectura junto con texto para generar explicaciones o codigo.
- Despliegue en hardware AMD: los kernels ROCm permiten ejecutarlo en Instinct MI300/MI350, util para entornos que no usan NVIDIA.
- Prototipado rapido en estaciones de trabajo con RTX 30/40-series: los kernels Marlin W4A16 ofrecen una via de inferencia eficiente en GPUs de consumo.
- Evaluacion de agentes en investigacion: su tamano reducido y su licencia Apache 2.0 facilitan experimentos reproducibles de razonamiento multi-paso.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible corresponden al modelo padre y a metricas de cuantizacion:

| Metrica | Valor |
|---|---|
| Benchmark determinista de 36 tareas, Pass@1 (max_new_tokens=512) | 38,9% (frente a 44,4% del base Qwen3.5-2B, -5,5 pp) |
| Sobrecarga media de tokens think | -0,1% global (-1,1% en tareas rapidas) |
| Latencia de completado en peticion unica | 1,01x mas rapida |
| SQNR medio de reconstruccion lineal | 18,875 dB (minimo 17,61 dB) |
| RMSE relativo | ~11,38% |
| Reduccion de tamano | 4,24 GiB a 2,36 GiB (-44,3%) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 8 GB o mas segun el autor; los pesos ocupan 2,36 GiB, por lo que el margen restante cubre cache KV y overhead de inferencia.
- GPUs recomendadas: NVIDIA Blackwell (SM100+) para W4A4 nativo; Ampere, Ada y Hopper (RTX 30/40-series, L4, A100, H100) mediante kernels Marlin W4A16; AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPUs de consumo: si, en RTX 30/40-series con 8 GB o mas.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors` (comando de ejemplo en la model card). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: el autor reporta 1,01x de mejora en latencia de completado en peticion unica respecto al padre; no se ofrecen cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| IteraCoder-2B-Adaptive-MXFP4 | 2,27B | 32.768 | Apache 2.0 | Cuantizado MXFP4, 2,36 GiB, 38,9% en benchmark de 36 tareas |
| IteraCoder-2B-Adaptive (BF16) | 2,27B | no disponible | Apache 2.0 | Padre sin cuantizar, 4,24 GiB |
| IteraCoder-2B-Adaptive-NVFP4 | 2,27B | no disponible | Apache 2.0 | Variante NVFP4 con +1,5 dB de SQNR en Blackwell |
| Qwen/Qwen3.5-2B | 2B (aprox.) | no disponible | no disponible | Base original, 44,4% en el mismo benchmark |

## Limitaciones y advertencias

- La cuantizacion MXFP4 introduce un error de reconstruccion de 18,875 dB de SQNR medio (RMSE relativo ~11,38%), lo que puede degradar tareas de precision numerica o generacion de codigo muy sensible.
- El modelo padre rinde 5,5 puntos porcentuales por debajo de Qwen3.5-2B en el benchmark determinista de 36 tareas (38,9% frente a 44,4%), por lo que el afinado no mejora al base en esa metrica.
- Solo soporta ingles y chino; el castellano no esta cubierto oficialmente.
- Riesgo de alucinacion inherente a modelos de 2B, especialmente en razonamiento multi-paso y tool calling complejo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no detalla restricciones adicionales sobre los datos de entrenamiento.
- El despliegue optimo depende de vLLM y de kernels especificos (Marlin, ROCm, Blackwell); otros runtimes no estan documentados.
- El contexto de 32.768 tokens es el configurado en el ejemplo de vLLM; no se confirma como limite maximo arquitectonico.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-MXFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-NVFP4
- Modelo base Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion de la familia IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
