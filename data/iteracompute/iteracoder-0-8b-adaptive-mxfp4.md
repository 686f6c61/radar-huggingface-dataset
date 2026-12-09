# IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4

## Resumen

IteraCoder-0.8B-Adaptive-MXFP4 es la version cuantizada a 4 bits en formato OCP MXFP4 del modelo IteraCoder-0.8B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo pequeno (873 millones de parametros) orientado a generacion de codigo, uso de herramientas y razonamiento adaptativo, construido sobre Qwen3.5-0.8B mediante un proceso de ajuste fino en dos etapas (LoRA SFT y ORPO). Esta variante concreta aplica cuantizacion de bloques MXFP4 con grupo de 32 y escalas E8M0 seleccionadas por busqueda MSE entre tres candidatas, reduciendo el peso total a 0,95 GiB (un 41,8 % menos que BF16) con una SQNR media de reconstruccion de 18,917 dB.

La relevancia de esta ficha radica en que demuestra que un modelo de codigo con capacidad de agente y vision puede desplegarse en GPUs de consumo con 8 GB o mas de VRAM, manteniendo en BF16 nativo los subsistemas sensibles (codificador visual, puertas de estado Gated-DeltaNet, embeddings y capas de decodificacion especulativa MTP). Al preservar esos componentes sin cuantizar, el autor busca evitar la degradacion tipica de las cuantizaciones agresivas en modelos multimodales y con atencion hibrida.

El modelo hereda del padre BF16 una mejora de 2,8 puntos porcentuales en un benchmark determinista de 36 tareas (33,3 % frente a 30,6 % del Qwen3.5-0.8B base) y una reduccion del 26,4 % en el overhead de tokens de razonamiento, lo que se traduce en una latencia un 18 % menor por peticion. La licencia Apache 2.0 y el soporte para vLLM con kernels Marlin en Ampere, Ada y Hopper, ademas de ROCm en MI300/MI350, lo convierten en una opcion practica para prototipado local y despliegues de baja latencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated-DeltaNet y decodificacion especulativa MTP, basado en Qwen3.5; pipeline image-text-to-text |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len 32768` en el ejemplo de despliegue) |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, `group_size=32`, escalas E8M0 uint8 por bloque con busqueda MSE de 3 candidatas); formato `compressed-tensors` `mxfp4-pack-quantized`; existe variante gemela NVFP4 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), 1 shard, 638 tensores, SHA256SUMS verificado |

## Arquitectura y entrenamiento

El modelo padre es un transformer hibrido que combina capas de atencion con Gated-DeltaNet (un mecanismo de estado lineal con puertas) y capas de decodificacion especulativa MTP (multi-token prediction). Incluye tambien un codificador visual (subsistema `model.visual.*`), lo que habilita la modalidad image-text-to-text. El ajuste fino se realizo en dos etapas sobre Qwen3.5-0.8B: primero un LoRA SFT y despues ORPO, empleando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. El objetivo del ajuste era mejorar capacidades de codigo, uso de herramientas y razonamiento adaptativo con etiquetas think de longitud variable.

La innovacion principal de esta variante es la cuantizacion selectiva: solo se cuantizan a MXFP4 las 150 matrices lineales del lenguaje (0,25 GiB), mientras que se mantienen en BF16 nativo el codificador visual completo (27 bloques), las puertas de estado de Gated-DeltaNet (`in_proj_a/b`, `conv1d`, `A_log`, `dt_bias`), los embeddings, las normas y las capas MTP (0,70 GiB en total). El proceso de escalas E8M0 usa una busqueda MSE entre tres candidatas por bloque de 32 elementos, alcanzando una SQNR media de 18,917 dB (minimo 18,20 dB, RMSE relativo aproximado del 11,33 %). El resultado es un checkpoint de 0,95 GiB con un 41,8 % de reduccion frente a los 1,63 GiB del BF16.

## Capacidades

- Generacion de texto y codigo en ingles y chino, con enfasis en tareas de programacion y agentes SWE.
- Razonamiento adaptativo con etiquetas think: el modelo modula la longitud del razonamiento segun la dificultad, con un overhead medio un 26,4 % menor que el padre y un 32,8 % menor en tareas rapidas de un solo paso.
- Uso de herramientas y function calling: el ejemplo de despliegue habilita `--enable-auto-tool-choice` con parser `qwen3_xml`.
- Razonamiento multi-paso y comportamiento de agente (tag swe-agent), adecuado para bucles de tool use.
- Capacidades multimodales de entrada imagen-texto gracias al codificador visual preservado en BF16.
- Decodificacion especulativa MTP para acelerar la generacion.
- Soporte de modo thinking con parser de razonamiento `qwen3` en vLLM.

## Casos de uso

- Asistente de codigo en IDE local: con 0,95 GiB de pesos y despliegue en 8 GB de VRAM, puede ejecutarse en una estacion de trabajo con RTX 3060 o superior para autocompletado y generacion de funciones con contexto de hasta 32.768 tokens.
- Agente SWE automatizado: el modelo soporta tool calling y razonamiento multi-paso, por lo que puede integrarse en pipelines que leen issues, editan ficheros y ejecutan tests dentro de un bucle de agente.
- Automatizacion de CI/CD: uso del modelo para generar parches, resumir fallos de build o proponer correcciones en pull requests, con latencia reducida gracias a la decodificacion especulativa MTP.
- Atencion al cliente tecnica: conversaciones multi-turno con contexto largo (32k tokens) para diagnosticar problemas de codigo o configuracion, en ingles o chino.
- Procesamiento de capturas y diagramas: al aceptar entrada imagen-texto, puede interpretar capturas de pantalla de errores o diagramas de arquitectura y generar explicaciones o codigo asociado.
- Prototipado en hardware AMD: despliegue en Instinct MI300/MI350 via ROCm para equipos que no dispongan de GPUs NVIDIA, manteniendo el mismo checkpoint MXFP4.
- Evaluacion de tecnicas de cuantizacion: util como caso de referencia para comparar MXFP4 frente a NVFP4 (variante gemela con +1,5 dB de SQNR en Blackwell) en cargas de codigo y agentes.

## Benchmarks y rendimiento

Los datos disponibles provienen del modelo padre BF16 y del proceso de cuantizacion; no se han publicado resultados de benchmarks del checkpoint MXFP4 en si.

| Metrica | IteraCoder-0.8B-Adaptive (BF16) | Qwen3.5-0.8B base | Delta |
|---|---|---|---|
| Benchmark determinista de 36 tareas, Pass@1 | 33,3 % | 30,6 % | +2,8 pp |
| Overhead medio de tokens think | -26,4 % (global) | referencia | mejora |
| Overhead de tokens think en tareas rapidas | -32,8 % | referencia | mejora |
| Latencia de completado por peticion | 1,18x mas rapida | referencia | mejora |

| Metrica de cuantizacion | Valor |
|---|---|
| SQNR media de reconstruccion lineal | 18,917 dB |
| SQNR minima | 18,20 dB |
| RMSE relativo aproximado | 11,33 % |
| Reduccion de tamano frente a BF16 | 41,8 % (1,63 GiB a 0,95 GiB) |

## Requisitos de hardware

- VRAM estimada para inferencia: 8 GB o mas segun el autor; los pesos ocupan 0,95 GiB, por lo que el grueso del consumo proviene del contexto (hasta 32.768 tokens) y de las activaciones.
- GPU recomendadas: NVIDIA Blackwell (SM100+) para W4A4 nativo; Ampere, Ada y Hopper (RTX 30/40, L4, A100, H100) mediante kernels Marlin W4A16; AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y equivalentes con 8 GB o mas.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. No se mencionan otros runners (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: se reporta una mejora de 1,18x en latencia de completado por peticion respecto al padre, atribuida a la reduccion del overhead de razonamiento; no se publican cifras absolutas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-0.8B-Adaptive-MXFP4 | 873 M | 32.768 | MXFP4 (W4A4/W4A16) | Apache 2.0 | Variante de esta ficha; vision y MTP en BF16 |
| IteraCoder-0.8B-Adaptive-NVFP4 | 873 M | 32.768 | NVFP4 | Apache 2.0 | Gemelo con +1,5 dB SQNR en Blackwell |
| IteraCoder-0.8B-Adaptive (BF16) | 873 M | no disponible | BF16 | Apache 2.0 | Padre sin cuantizar, 1,63 GiB |
| Qwen3.5-0.8B | ~0,8 B | no disponible | BF16 | no disponible | Base del ajuste fino; 30,6 % en el benchmark de 36 tareas |

No se dispone de datos de benchmarks del checkpoint MXFP4 que permitan comparar su rendimiento real frente a los modelos de la tabla.

## Limitaciones y advertencias

- Solo se declaran idiomas ingles y chino; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Modelo de 873 M de parametros: capacidad limitada para tareas de razonamiento complejo o contextos de codigo muy extensos frente a modelos de mayor tamano.
- La cuantizacion MXFP4 introduce un RMSE relativo de aproximadamente 11,33 % en las matrices lineales del lenguaje; aunque los subsistemas sensibles se conservan en BF16, puede haber degradacion en tareas numericas o de codigo de precision.
- Riesgo de alucinacion inherente a los modelos de lenguaje pequenos, especialmente en APIs o librerias poco frecuentes.
- El benchmark reportado (33,3 % Pass@1 en 36 tareas) corresponde al padre BF16; no se ha validado el rendimiento del checkpoint cuantizado en esas mismas tareas.
- El soporte de despliegue documentado se limita a vLLM; no se garantiza compatibilidad con llama.cpp, Ollama u otros runners.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.5-0.8B y del dataset de ajuste.
- El tag de pipeline image-text-to-text implica que el codificador visual se mantiene en BF16, lo que incrementa el consumo de memoria respecto a un modelo solo de texto del mismo tamano.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-MXFP4
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-0.8B-Adaptive-NVFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Repositorio de codigo de entrenamiento y cuantizacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Modelo base Qwen3.5-0.8B: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Sitio del autor: https://iteracompute.com/
