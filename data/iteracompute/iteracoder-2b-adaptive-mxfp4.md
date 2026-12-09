# IteraCompute/IteraCoder-2B-Adaptive-MXFP4

## Resumen

IteraCoder-2B-Adaptive-MXFP4 es la versión cuantizada a 4 bits en formato OCP MXFP4 del modelo IteraCoder-2B-Adaptive, desarrollado por IteraCompute. Se trata de un modelo de 2.274 millones de parámetros construido sobre Qwen/Qwen3.5-2B mediante un proceso de ajuste fino en dos etapas (LoRA SFT seguido de ORPO) orientado a tareas de código, uso de herramientas y razonamiento adaptativo en entornos de agente. La cuantización reduce el peso de 4,24 GiB en BF16 a 2,36 GiB, un 44,3 % menos, manteniendo en BF16 nativo los subsistemas sensibles: el codificador visual completo (27 bloques), las compuertas de estado de Gated-DeltaNet, los embeddings y las capas de decodificación especulativa MTP.

El modelo emplea una arquitectura híbrida con atención lineal Gated-DeltaNet, soporte multimodal imagen-texto y una ventana de contexto de 32.768 tokens. Su rasgo diferencial es el modo de razonamiento adaptativo: el modelo ajusta la longitud de su cadena de pensamiento según la dificultad de la tarea, reduciendo el gasto de tokens en tareas simples de herramienta y código. La cuantización MXFP4 (group_size=32, escalas E8M0 por bloque con búsqueda MSE de tres candidatos) alcanza una SQNR media de reconstrucción de 18,875 dB.

La relevancia de esta ficha radica en que permite desplegar un agente de código multimodal en GPUs de consumo con 8 GB o más de VRAM, con soporte nativo en vLLM para Blackwell (W4A4), Ampere/Ada/Hopper (kernels Marlin W4A16) y GPUs AMD Instinct vía ROCm. Es, por tanto, una opción práctica para entornos de desarrollo locales y despliegues de borde donde el presupuesto de memoria es la restricción principal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención lineal Gated-DeltaNet y capas MTP de decodificación especulativa; multimodal imagen-texto |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | MXFP4 (OCP MXFP4, group_size=32, escalas E8M0 por bloque, búsqueda MSE de 3 candidatos); pesos en 4 bits con subsistemas protegidos en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (mxfp4-pack-quantized); 1 shard, 782 tensores |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-2B, sobre el que IteraCompute aplicó un ajuste fino en dos etapas: primero LoRA SFT y después ORPO, usando el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO. La arquitectura combina capas de atención estándar con atención lineal Gated-DeltaNet, lo que reduce el coste computacional en secuencias largas, e incorpora capas de decodificación especulativa MTP (multi-token prediction) para acelerar la generación. El pipeline es image-text-to-text, con un codificador visual de 27 bloques que en esta versión cuantizada se conserva íntegramente en BF16.

La cuantización MXFP4 se aplicó únicamente a 150 matrices lineales del modelo de lenguaje (0,68 GiB), dejando en BF16 nativo 1,68 GiB correspondientes al codificador visual, las compuertas de estado de Gated-DeltaNet (in_proj_a/b, conv1d, A_log, dt_bias), los embeddings, las normalizaciones y las capas MTP. El resultado es un checkpoint de 2,36 GiB con una SQNR media de reconstrucción lineal de 18,875 dB (mínima de 17,61 dB, RMSE relativo aproximado del 11,38 %). El ajuste fino incluye entrenamiento para razonamiento adaptativo, de modo que el modelo modula la longitud de su cadena de pensamiento según la tarea.

## Capacidades

- Generación de texto y razonamiento con modo adaptativo: ajusta la longitud de la cadena de pensamiento (etiquetas think) según la dificultad de la tarea.
- Generación y edición de código, con orientación específica a tareas de agente de software (swe-agent).
- Uso de herramientas y function calling, con parser qwen3_xml y razonamiento qwen3 en vLLM.
- Razonamiento multi-paso y flujos de agente con múltiples llamadas a herramientas.
- Capacidades multimodales imagen-texto gracias al codificador visual de 27 bloques conservado en BF16.
- Decodificación especulativa mediante capas MTP para reducir latencia.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con decodificación de razonamiento y tool calling nativos en vLLM.

## Casos de uso

- Agente de código local en estación de trabajo: con 2,36 GiB de pesos y despliegue en vLLM sobre una RTX 4090 o RTX 3090, el modelo puede ejecutar tareas de edición de código y llamadas a herramientas dentro de un IDE sin depender de la nube, gracias a sus 32.768 tokens de contexto.
- Automatización de revisiones de código en CI/CD: el soporte de tool calling y el modo de razonamiento adaptativo permiten integrar el modelo en pipelines que analizan diffs, consultan documentación y proponen parches, reduciendo el coste de tokens en tareas rutinarias.
- Asistente de terminal para operaciones de sistema: el modelo puede interpretar instrucciones en lenguaje natural, invocar comandos mediante function calling y razonar sobre la salida, con latencia reducida por las capas MTP.
- Procesamiento de capturas de pantalla y diagramas: la entrada imagen-texto permite extraer código o descripciones desde imágenes de interfaces, diagramas de arquitectura o fragmentos de pantalla, útil en herramientas de soporte técnico.
- Despliegue en GPUs AMD Instinct (MI300/MI350) vía ROCm: permite servir el modelo en infraestructura AMD con kernels compatibles, ampliando las opciones de hardware frente a soluciones dependientes solo de CUDA.
- Prototipado de agentes en entornos con VRAM limitada: con 8 GB o más de VRAM el modelo cabe en GPUs de consumo, lo que facilita experimentar con flujos de agente multi-paso antes de escalar a modelos mayores.
- Asistencia bilingüe inglés-chino en documentación técnica: el modelo puede generar y traducir contenido técnico entre ambos idiomas dentro de su ventana de contexto.

## Benchmarks y rendimiento

Los datos disponibles provienen del archivo eval_comparison.json del modelo base y se refieren al rendimiento heredado, no a una evaluación específica del checkpoint cuantizado.

| Metrica | IteraCoder-2B-Adaptive | Qwen/Qwen3.5-2B (base) | Diferencia |
|---|---|---|---|
| Pass@1 en benchmark determinista de 36 tareas | 30,6 % | 36,1 % | -5,5 pp |
| Sobrecoste medio de tokens think (global) | -2,6 % | referencia | mejora |
| Sobrecoste de tokens think en tareas rápidas de herramienta/código | -12,6 % | referencia | mejora |
| Latencia de completado en petición única | 0,96x | referencia | ~4 % más rápido |

Métricas de cuantización: SQNR media de reconstrucción lineal de 18,875 dB (mínima 17,61 dB), con un tamaño de exportación de 2,36 GiB frente a 4,24 GiB en BF16.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo requiere un mínimo de 8 GB de VRAM según la model card; el checkpoint ocupa 2,36 GiB, por lo que el margen restante cubre caché KV y overhead de runtime.
- GPUs recomendadas: NVIDIA Blackwell (SM100+) para W4A4 nativo; Ampere, Ada y Hopper (RTX 30/40-series, L4, A100, H100) mediante kernels Marlin W4A16; AMD Instinct MI300/MI350 con ROCm.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4060 Ti de 16 GB, RTX 4070 en adelante y RTX 4090, siempre con 8 GB o más de VRAM.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_xml`, `--reasoning-parser qwen3` y `--max-model-len 32768`. No se documentan opciones para llama.cpp u Ollama en la información disponible.
- Latencia y throughput: la model card indica una latencia de completado 0,96x respecto al modelo base en petición única, atribuida a la reducción del 2,6 % en tokens de razonamiento. No se publican cifras absolutas de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| IteraCoder-2B-Adaptive-MXFP4 | 2,27 B | 32.768 | MXFP4 (4 bits) | Apache 2.0 | Multimodal, tool calling, ROCm y Blackwell; 2,36 GiB |
| IteraCoder-2B-Adaptive-NVFP4 | 2,27 B | 32.768 | NVFP4 (4 bits) | Apache 2.0 | Variante gemela con +1,5 dB de SQNR en Blackwell; requiere hardware NVIDIA compatible |
| IteraCoder-2B-Adaptive (BF16) | 2,27 B | 32.768 | BF16 | Apache 2.0 | Modelo base sin cuantizar; 4,24 GiB |
| Qwen/Qwen3.5-2B | 2 B (aprox.) | no disponible | BF16 | no disponible | Modelo de partida; 36,1 % de Pass@1 en el benchmark de 36 tareas |

La comparativa con modelos de otras familias de tamaño similar no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino reduce el Pass@1 del benchmark determinista de 36 tareas en 5,5 puntos porcentuales respecto a Qwen/Qwen3.5-2B (30,6 % frente a 36,1 %), por lo que el modelo prioriza el comportamiento de agente sobre el rendimiento en tareas aisladas.
- La cuantización introduce un error de reconstrucción con SQNR media de 18,875 dB (mínima 17,61 dB); aunque los subsistemas sensibles se mantienen en BF16, las 150 matrices lineales cuantizadas pueden degradar tareas de precisión numérica alta.
- Idiomas soportados limitados a inglés y chino; no se documenta rendimiento en castellano ni en otras lenguas.
- Riesgo de alucinación inherente a los modelos de 2 B de parámetros, especialmente en razonamiento multi-paso y en la invocación de herramientas con argumentos complejos.
- El modo de razonamiento adaptativo reduce tokens en tareas simples, pero puede omitir pasos de verificación en tareas que requieren análisis profundo.
- El despliegue documentado se limita a vLLM; no se proporcionan instrucciones para llama.cpp, Ollama o TGI, lo que puede limitar entornos sin soporte de compressed-tensors.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones del modelo base Qwen/Qwen3.5-2B, cuyos términos específicos no se detallan en la información disponible.
- La fecha de creación del repositorio (2026-12-09) y el contador de descargas y likes a cero indican que el modelo no cuenta aún con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-MXFP4
- Modelo base BF16: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-2B-Adaptive-NVFP4
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Modelo de partida: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de código de entrenamiento y cuantización: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Sitio del desarrollador: https://iteracompute.com/
