# IteraCompute/IteraCoder-27B-v3

## Resumen

IteraCoder-27B-v3 es un ajuste fino (fine-tune) del modelo base Qwen/Qwen3.8-27B desarrollado por IteraCompute, orientado a generacion de codigo, razonamiento algoritmico, uso de herramientas (tool use) y flujos de trabajo agente. El modelo parte de los pesos completos del base, con 27.781.427.952 parametros (~27,8 mil millones) y se distribuye en formato nativo BF16 fusionado, con variantes oficiales en FP8 y GGUF para despliegue en hardware mas modesto.

La propuesta del modelo es resolver un problema concreto detectado en su predecesor (IteraCoder-27B-v2): una parte importante de los fallos en tareas de Python y SWE se debia a que las etiquetas think alcanzaban el limite de 768 tokens sin cerrarse. La version v3 se entrena con ORPO de cierre (closure) y GRPO-RLVR en linea de 18 pasos para reducir el consumo de tokens de razonamiento y mejorar la tasa de cierre, manteniendo intactos los tensores de vision (333) y MTP (15).

Es relevante ahora porque ofrece, segun los datos del autor, un 86,11 % de Pass@1 en un benchmark determinista de 36 tareas, con una mejora de +50 puntos porcentuales en Python/SWE ejecutable respecto al base, y porque la variante GGUF Q4_K_M cabe en 15,84 GiB, lo que permite ejecutar un modelo de 27B en una GPU consumer de 24 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.8-27B), multimodal image-text-to-text |
| Parametros totales | 27.781.427.952 (~27,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo, FP8 (E4M3, bloques 128x128), GGUF Q4_K_M y Q6_K |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 18 shards, 51,75 GiB), FP8, GGUF |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.8-27B y conserva su arquitectura multimodal image-text-to-text, incluyendo tensores de vision y de MTP (multi-token prediction). El ajuste se realiza en BF16 nativo sobre NVIDIA A100-SXM4-80GB con rsLoRA (r=32, rsLoRA+ con factor 4x), sin QLoRA, lo que segun el autor evita ruido de cuantizacion durante el entrenamiento.

El proceso de entrenamiento consta de tres fases: una fase SFT sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO, una fase Stage-2 Closure ORPO (con 100,0 % de precision de preferencias y margen +3,0178) y una fase Stage-3 de GRPO-RLVR en linea de 18 pasos (95,83 % de tasa de acierto en linea, 98,61 % de cierre, KL medio de 0,00474). La innovacion destacable es el mecanismo de "adaptive thinking" orientado a forzar el cierre correcto de las etiquetas think y reducir su longitud, lo que se traduce en una aceleracion de 1,54x en latencia media con los pesos fusionados.

## Capacidades

- Generacion de codigo y resolucion de tareas de ingenieria de software (SWE), con evaluacion en pruebas unitarias ejecutables en subproceso aislado.
- Razonamiento algoritmico y matematico (Algo/Math), con un 91,67 % de acierto en el benchmark del autor.
- Modo de razonamiento adaptativo ("adaptive thinking") con etiquetas think de longitud variable segun la dificultad de la tarea.
- Soporte de tool calling y function calling estructurado.
- Capacidades de agente y razonamiento multi-paso, orientadas a flujos agenticos.
- Capacidades multimodales de vision (pipeline image-text-to-text, 333 tensores de vision preservados).
- Multilingue limitado a ingles y chino.
- Compatible con vLLM y SGLang para despliegue de alto rendimiento.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD para generar parches y pruebas, con soporte de tool calling y un 75 % de Pass@1 en tareas Python/SWE ejecutables segun el benchmark del autor.
- Asistentes de programacion en IDE: su modo de razonamiento adaptativo reduce los tokens de pensamiento en tareas faciles (55,4 tokens de media en el nivel rapido), lo que baja la latencia en autocompletado y sugerencias interactivas.
- Agentes autonomos de resolucion de incidencias: el soporte de multi-step reasoning y tool calling permite encadenar busquedas, edicion de ficheros y ejecucion de pruebas en un bucle agentico.
- Analisis de capturas y diagramas tecnicos: al ser un modelo image-text-to-text, puede interpretar imagenes junto con texto para tareas como revision de interfaces o extraccion de informacion de diagramas.
- Razonamiento matematico y algoritmico asistido: su 91,67 % en Algo/Math lo hace adecuado para explicar y verificar algoritmos o resolver problemas cuantitativos.
- Despliegue local en estacion de trabajo: la variante GGUF Q4_K_M (15,84 GiB) permite ejecutar el modelo en una RTX 4090/3090 de 24 GB o en un Mac con Apple Silicon de 32 GB mediante Ollama o llama.cpp.
- Servicio de API de alto rendimiento: la variante FP8 (29,10 GiB) con tensor cores FP8 nativos encaja en GPU de 32-48 GB (RTX 5090, L40S, H100) con vLLM o SGLang.

## Benchmarks y rendimiento

Datos del benchmark determinista del autor (IteraCoder-36-Deterministic-Eval-v1, BF16 fusionado, do_sample=False, max_new_tokens=768):

| Metrica | Base Qwen3.8-27B | IteraCoder-27B-v3 | Delta |
|---|---|---|---|
| Pass@1 global (36 tareas) | 66,67 % | 86,11 % | +19,44 pp |
| Python / SWE ejecutable (12 tareas) | 25,00 % | 75,00 % | +50,00 pp |
| Algo / Math (12 tareas) | 83,33 % | 91,67 % | +8,34 pp |
| Tool-use estructurado (12 tareas) | 91,67 % | 91,67 % | +0,00 pp |
| Precision nivel rapido (14 tareas) | 85,71 % | 100,00 % | +14,29 pp |
| Precision nivel profundo (22 tareas) | 54,55 % | 77,27 % | +22,72 pp |
| Tasa de cierre limpio de etiquetas think | 80,56 % | 88,89 % | +8,33 pp |
| Tokens think medios nivel rapido | 184,5 | 55,4 | -69,99 % |
| Tokens think medios nivel profundo | 425,2 | 255,7 | -39,86 % |
| Tokens think medios globales | 331,6 | 177,8 | -46,38 % |
| Latencia media (BF16 fusionado) | 52,18 s | 33,84 s | 1,54x mas rapido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores corresponden a un benchmark propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia: ~51,75 GiB en BF16 (18 shards), ~29,10 GiB en FP8, 20,89 GiB en GGUF Q6_K y 15,84 GiB en GGUF Q4_K_M.
- GPU recomendadas: 1x A100/H100/PRO 6000 de 80 GB para BF16; RTX 5090, L40S o H100 de 32-48 GB para FP8; RTX 4090/3090 de 24 GB para GGUF Q4_K_M.
- Cabe en GPU consumer: si, en RTX 4090/3090 de 24 GB con GGUF Q4_K_M, y en Apple Silicon de 32 GB.
- Opciones de despliegue: vLLM, SGLang y Transformers para BF16/FP8; Ollama, LM Studio y llama.cpp para GGUF.
- Latencia y throughput: latencia media de 33,84 s en el benchmark del autor con BF16 fusionado (1,54x mas rapido que el base). No se dispone de cifras de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v3 | ~27,8B | no disponible | 86,11 % Pass@1 (benchmark propio) | Apache 2.0 | HF (BF16, FP8, GGUF) |
| Qwen3.8-27B (base) | ~27,8B | no disponible | 66,67 % Pass@1 (mismo benchmark) | no disponible en la informacion | HF |
| IteraCoder-9B-v2 | ~9B | no disponible | 83,33 % en Algo/Math (benchmark propio) | no disponible en la informacion | HF (coleccion IteraCoder) |

No se dispone de datos de otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Riesgo de alucinacion: no se proporcionan datos especificos; como modelo de codigo y agentes, conviene validar la salida ejecutando pruebas y no confiar ciegamente en el codigo generado.
- Limitaciones de contexto o idioma: el soporte multilingue se limita a ingles y chino; la longitud de contexto no esta disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B tiene su propia licencia que debe verificarse antes de redistribuir o desplegar.
- Caveats para produccion: los benchmarks son propios del autor (36 tareas deterministas) y no equivalen a evaluaciones independientes; el modelo cuenta con muy pocas descargas (7) y 0 likes en el momento de la consulta, por lo que su validacion por la comunidad es practicamente inexistente. La variante FP8 y la GGUF son repositorios separados que deben descargarse por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v3
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-FP8
- Variante GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Coleccion IteraCoder: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Sitio del autor: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
