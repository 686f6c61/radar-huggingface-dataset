# IteraCompute/IteraCoder-27B-v3-GGUF

## Resumen

IteraCoder-27B-v3-GGUF es la distribucion cuantizada en formato GGUF del modelo IteraCoder-27B-v3, un modelo de 27.320.697.856 parametros especializado en generacion de codigo, agentes y uso de herramientas, desarrollado por IteraCompute sobre el modelo base Qwen/Qwen3.8-27B. El modelo resuelve el problema de ejecutar un modelo de codigo de gama alta en hardware de consumo: la cuantizacion Q4_K_M ocupa 15,84 GiB y cabe en una GPU de 24 GB (RTX 4090/3090) o en un Mac de 32 GB, mientras que Q6_K ocupa 20,89 GiB.

La relevancia del lanzamiento reside en su ajuste fino: segun la model card, el modelo padre mejora al base Qwen3.8-27B en +19,44 puntos porcentuales de Pass@1 global (86,11% frente a 66,67%) y +50 puntos en tareas ejecutables de Python/SWE (75% frente a 25%), con una reduccion del 46,38% en tokens de razonamiento medio y una latencia 1,54 veces menor. El repositorio GGUF esta preparado para Ollama, LM Studio y llama.cpp, con sumas SHA-256 verificadas.

La licencia es Apache 2.0 y el soporte de idiomas declarado es ingles y chino, aunque al derivar de Qwen3.8 el modelo puede manejar otros idiomas sin garantia explicita en la documentacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible de forma oficial; el ejemplo de llama-server usa --ctx-size 32768 y la model card menciona "16K-32K context" como margen practico en 24 GB |
| Tipos de cuantizacion | GGUF Q4_K_M (15,84 GiB) y Q6_K (20,89 GiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo padre se distribuye en BF16 y FP8 E4M3 [128x128] |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen/Qwen3.8-27B, por lo que hereda una arquitectura transformer de 27,3B parametros. La model card no detalla la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion) ni el volumen total de tokens de entrenamiento.

El proceso de ajuste se apoya en tres tecnicas identificadas por las etiquetas del repositorio: rSLoRA (adaptadores de bajo rango escalados), ORPO (optimizacion de preferencias sin etapa de recompensa separada) y RLVR (aprendizaje por refuerzo con recompensa verificable), orientadas a mejorar la generacion de codigo ejecutable, el razonamiento cuantitativo y el uso estructurado de herramientas. La evaluacion del modelo padre se realizo con un conjunto propio de 36 tareas deterministas (IteraCoder-36-Deterministic-Eval-v1) con decodificacion greedy (do_sample=False, max_new_tokens=768), lo que permite comparar directamente con el base.

El modelo emplea etiquetas think para el razonamiento interno; la model card reporta una tasa de cierre limpio de esas etiquetas del 88,89% frente al 80,56% del base, y una reduccion sustancial del numero medio de tokens de razonamiento (177,8 frente a 331,6 en las 36 tareas).

## Capacidades

- Generacion de codigo en Python y tareas de ingenieria de software ejecutable (75% Pass@1 en las 12 tareas SWE del conjunto de evaluacion).
- Razonamiento algoritmico y matematico de sistemas (91,67% en 12 tareas).
- Uso estructurado de herramientas y function calling (91,67% en 12 tareas de tool-use).
- Modo de razonamiento con etiquetas think, con cierre limpio del 88,89% de los casos.
- Capacidades de agente y razonamiento multi-paso, segun las etiquetas agent y tool-use del repositorio.
- Soporte multilingue limitado a ingles y chino segun la documentacion.
- Compatibilidad con endpoints conversacionales y despliegue local via Ollama, LM Studio y llama.cpp.
- No se documentan capacidades de vision ni audio.

## Casos de uso

- Asistente de programacion local en estacion de trabajo: con Q4_K_M (15,84 GiB) el modelo cabe en una RTX 4090 o 3090 de 24 GB dejando margen para 16K-32K de contexto, lo que permite autocompletado, refactorizacion y explicacion de codigo sin enviar codigo propietario a la nube.
- Agente de resolucion de incidencias de software: el 75% de Pass@1 en tareas SWE ejecutables y el soporte de tool-use lo hacen adecuado para bucles agente que editan ficheros, ejecutan tests y corrigen errores en pipelines de CI/CD locales.
- Generacion de codigo cuantitativo y algoritmico: el 91,67% en tareas de matematicas de sistemas permite usarlo para implementar algoritmos numericos, simulaciones y scripts de analisis de datos.
- Servidor de API local compatible con OpenAI: llama-server con --ctx-size 32768 expone el modelo como endpoint local para herramientas internas, IDE o chatbots de equipo.
- Automatizacion de tareas con function calling: el 91,67% en tool-use estructurado lo hace apto para orquestar llamadas a APIs internas, consultas a bases de datos y operaciones de ficheros dentro de un agente.
- Razonamiento con coste controlado: la reduccion del 46,38% en tokens de razonamiento medio (177,8 frente a 331,6) y la latencia 1,54 veces menor permiten usar el modo think en produccion sin disparar el coste por consulta.
- Despliegue en portatil Apple Silicon: la variante Q4_K_M cabe en un Mac de 32 GB, habilitando un asistente de codigo offline para desarrolladores en movilidad.

## Benchmarks y rendimiento

Datos del modelo padre (IteraCoder-27B-v3 en BF16 fusionado) sobre IteraCoder-36-Deterministic-Eval-v1, decodificacion greedy, max_new_tokens=768. No se han publicado resultados especificos de las variantes GGUF en la informacion disponible.

| Metrica | Base Qwen3.8-27B | IteraCoder-27B-v3 | Delta |
|---|---|---|---|
| Pass@1 global (36 tareas) | 66,67% | 86,11% | +19,44 pp |
| Python / SWE ejecutable (12 tareas) | 25,00% | 75,00% | +50,00 pp |
| Matematicas algoritmicas / sistemas (12 tareas) | 83,33% | 91,67% | +8,34 pp |
| Tool-use estructurado (12 tareas) | 91,67% | 91,67% | +0,00 pp |
| Precision tier rapido (14 tareas) | 85,71% | 100,00% | +14,29 pp |
| Precision tier profundo (22 tareas) | 54,55% | 77,27% | +22,72 pp |
| Tasa de cierre limpio de etiquetas think | 80,56% | 88,89% | +8,33 pp |
| Tokens think medios, tier rapido | 184,5 | 55,4 | -69,99% |
| Tokens think medios, tier profundo | 425,2 | 255,7 | -39,86% |
| Tokens think medios, 36 tareas | 331,6 | 177,8 | -46,38% |
| Latencia media (BF16 fusionado) | 52,18 s | 33,84 s | 1,54x mas rapido |

## Requisitos de hardware

- VRAM para Q4_K_M: 15,84 GiB de pesos; con 16K-32K de contexto cabe en 24 GB de VRAM.
- VRAM para Q6_K: 20,89 GiB de pesos; recomendado para GPU de 24-32 GB (RTX 5090) o Mac de 32-48 GB.
- GPU de consumo: RTX 4090 y RTX 3090 (24 GB) para Q4_K_M; RTX 5090 para Q6_K.
- Apple Silicon: Mac de 32 GB para Q4_K_M; 32-48 GB para Q6_K.
- Modelo padre BF16: 51,75 GiB en 18 shards, requiere 1x GPU de 80 GB (A100, H100, PRO 6000).
- Modelo padre FP8: 29,10 GiB, para GPU de 32-48 GB (RTX 5090, L40S, H100).
- Despliegue: Ollama (ollama run hf.co/IteraCompute/IteraCoder-27B-v3-GGUF:Q4_K_M), LM Studio y llama.cpp (llama-server con --ctx-size 32768). El modelo padre soporta vLLM, SGLang y Transformers.
- Latencia: la model card reporta 33,84 s de latencia media en BF16 fusionado sobre el conjunto de 36 tareas, frente a 52,18 s del base; no se publican cifras de throughput en tokens por segundo para GGUF.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la informacion disponible. La unica comparacion documentada es frente a su propio modelo base:

| Modelo | Parametros | Contexto | Pass@1 (36 tareas) | Licencia | Formato |
|---|---|---|---|---|---|
| IteraCoder-27B-v3-GGUF (Q4_K_M) | 27,3B | 32K en ejemplo de despliegue | 86,11% (padre BF16) | Apache 2.0 | GGUF |
| Qwen/Qwen3.8-27B (base) | 27,3B | No disponible | 66,67% | No disponible en esta ficha | BF16, FP8 |
| IteraCoder-27B-v3 (BF16) | 27,3B | No disponible | 86,11% | Apache 2.0 | safetensors BF16 |
| IteraCoder-27B-v3-FP8 | 27,3B | No disponible | No disponible | Apache 2.0 | FP8 E4M3 |

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado ni evaluado.
- Sesgos: no se documentan analisis de sesgos en la informacion disponible.
- Alucinacion: el 25% de fallo en tareas Python/SWE ejecutables indica que el modelo puede generar codigo incorrecto o no ejecutable; se recomienda validacion con tests en produccion.
- Tasa de cierre limpio de etiquetas think del 88,89%: en torno a un 11% de las respuestas pueden no cerrar correctamente el bloque de razonamiento, lo que exige manejo defensivo en el parser.
- Benchmarks propios: las cifras provienen de un conjunto de evaluacion propio de 36 tareas (IteraCoder-36-Deterministic-Eval-v1), no de benchmarks estandar como MMLU o HumanEval, lo que limita la comparabilidad externa.
- Los resultados publicados corresponden al modelo padre en BF16; no hay mediciones de degradacion por cuantizacion Q4_K_M o Q6_K.
- Longitud de contexto oficial no disponible: el valor de 32768 aparece solo como ejemplo de despliegue y recomendacion practica, no como especificacion del modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las condiciones del modelo base Qwen3.8-27B no se detallan en la informacion disponible y conviene verificarlas antes de produccion.
- Repositorio con 111 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.

## Enlaces

- Repositorio GGUF: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF
- Modelo padre BF16: https://huggingface.co/IteraCompute/IteraCoder-27B-v3
- Variante FP8: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-FP8
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Coleccion IteraCoder Family: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-family-08b-2b-4b-9b-27b-6b18fca94c0b2c3f98c28deb
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
- Fichero Q4_K_M: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF/blob/main/IteraCoder-27B-v3-Q4_K_M.gguf
- Fichero Q6_K: https://huggingface.co/IteraCompute/IteraCoder-27B-v3-GGUF/blob/main/IteraCoder-27B-v3-Q6_K.gguf
