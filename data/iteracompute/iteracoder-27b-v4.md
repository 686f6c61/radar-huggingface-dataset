# IteraCompute/IteraCoder-27B-v4

## Resumen

IteraCoder-27B-v4 es un ajuste fino orientado a tareas de ingenieria de software, uso de herramientas y razonamiento adaptativo del modelo base Qwen/Qwen3.8-27B, desarrollado por IteraCompute. Mantiene la arquitectura multimodal del base (pipeline image-text-to-text) y se distribuye bajo licencia Apache-2.0.

El modelo aborda el problema del gasto excesivo de tokens de razonamiento (etiquetas think) en tareas simples: segun la model card, reduce el consumo medio de tokens think un 61,4 % respecto al base (de 348,5 a 134,5 tokens) y un 70,9 % en tareas de la capa "fast", mientras mejora la precision en tareas ejecutables de Python y SWE bug-fix del 16,7 % al 91,7 % en la evaluacion determinista del autor.

Su relevancia actual reside en que conserva de forma bit-exacta el codificador de vision (333 tensores model.visual.*) y la cabeza de decodificacion especulativa Multi-Token Prediction (15 tensores mtp.*) del modelo base, algo que los scripts habituales de merge_and_unload().save_pretrained() eliminan silenciosamente. El repositorio ocupa 55,6 GB en formato safetensors BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen/Qwen3.8-27B, con codificador de vision y cabeza Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 27B (segun denominacion del modelo; recuento sin verificar por parte del autor) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (principal); NVFP4 W4A16 (variante -FP8); OCP MXFP4 4-bit (variante -GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (51,75 GiB, 1199 tensores); GGUF en la variante cuantizada |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura multimodal de Qwen/Qwen3.8-27B: un backbone de lenguaje con proyecciones de atencion y MLP, codificador de vision (333 tensores model.visual.*) y una cabeza MTP de decodificacion especulativa (15 tensores mtp.*). El ajuste fino aplica LoRA con rango r=8 y alpha=16, restringido exclusivamente a las 300 proyecciones del backbone de lenguaje. Los deltas del LoRA se fusionan directamente sobre los shards safetensors originales en lugar de usar merge_and_unload().save_pretrained(), lo que permite conservar intactos los tensores de vision y de MTP (1199 tensores totales, 51,75 GiB).

El post-entrenamiento consta de dos etapas: un SFT con LoRA seguido de ORPO monolitico, sobre el dataset IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO (1369 ventanas de SFT y 505 pares contrastivos ORPO orientados a eficiencia de longitud). El punto de partida es el commit 37561816e66b5b9153b1b64c10968c18c1e6f4a0 del modelo base. La innovacion principal es la disciplina adaptativa de las etiquetas think: con enable_thinking=True en la plantilla de chat de Qwen3.5, el modelo cierra la etiqueta think rapidamente en invocaciones de herramienta de un solo paso y despliega razonamiento estructurado en tareas de SWE y algoritmia con multiples restricciones. No se indica el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de las cifras citadas.

## Capacidades

- Generacion de texto y razonamiento adaptativo con control del presupuesto de tokens think (capa fast y capa deep).
- Ingenieria de software: correccion de bugs y resolucion de tareas SWE evaluadas mediante unit tests ejecutados en subproceso.
- Generacion de codigo Python ejecutable.
- Razonamiento matematico cuantitativo aplicado a sistemas y algoritmia.
- Tool calling y function calling con esquema OpenAI (tareas tool_call).
- Comportamiento orientado a agentes SWE (etiqueta swe-agent) y uso de herramientas en varios pasos.
- Capacidades multimodales de entrada image-text-to-text gracias al codificador de vision preservado.
- Decodificacion especulativa mediante la cabeza MTP preservada.
- Soporte multilingue limitado a ingles y chino.

## Casos de uso

- Agentes de reparacion de bugs en produccion: el modelo recibe un repositorio, un informe de fallo y ejecuta cambios verificados con tests; su Pass@1 del 91,7 % en tareas ejecutables lo hace apto para pipelines de CI con validacion automatica.
- Asistentes de codigo integrados en IDE: la capa fast reduce tokens think un 70,9 %, lo que acelera completados simples sin perder precisión en tareas complejas.
- Revision de pull requests con function calling: genera llamadas a herramientas con esquema OpenAI (91,7 % de precision en la evaluacion) para consultar diffs, ejecutar linters o abrir issues.
- Automatizacion de atencion al desarrollador: soporta conversaciones multi-turno con tool calling; la latencia media de una peticion pasa de 84,41 s del base a 43,30 s, aproximadamente 1,95 veces mas rapida.
- Analisis de documentacion tecnica con imagenes: el codificador de vision intacto permite procesar capturas de error, diagramas de arquitectura o pantallas de consola en tareas de depuracion (pipeline image-text-to-text).
- Servicio de inferencia especulativa autoalojado: la cabeza MTP conservada permite desplegar decodificacion especulativa con aceleracion nativa en servidores con GPU Blackwell usando la variante NVFP4 o en entornos heterogeneos con la variante MXFP4 GGUF.
- Resolucion de problemas matematicos de sistemas: 91,7 % de precision en las 12 tareas cuantitativas de la evaluacion del autor.

## Benchmarks y rendimiento

Resultados publicados por el autor en IteraCoder-36-Deterministic-Eval-v1 (do_sample=False, max_new_tokens=512, enable_thinking=True, 36 tareas held-out):

| Metrica | Qwen3.8-27B (base) | IteraCoder-27B-v4 | Cambio |
|---|---:|---:|---:|
| Pass@1 / precision global (36 tareas) | 63,9 % | 91,7 % | +27,8 pp |
| Precision en tool-use estructurado (12 tareas) | 91,7 % | 91,7 % | +0,0 pp |
| Pass@1 en Python y SWE bug-fix ejecutable (12 tareas) | 16,7 % | 91,7 % | +75,0 pp |
| Precision en matematicas de sistemas y algoritmia (12 tareas) | 83,3 % | 91,7 % | +8,3 pp |
| Media de tokens think (todas las tareas) | 348,5 | 134,5 | -61,4 % |
| Media de tokens think (capa fast) | 207,7 | 60,5 | -70,9 % |
| Media de tokens think (capa deep) | 438,1 | 181,6 | No disponible en porcentaje |
| Latencia media por peticion | 84,41 s | 43,30 s | 1,95x mas rapido |

No se han publicado resultados en benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores proceden exclusivamente de la evaluacion interna del autor.

## Requisitos de hardware

- Pesos BF16 completos: 51,75 GiB en 1199 tensores; requieren de 2 a 4 GPU de 80 GB (A100/H100) para inferencia con vLLM o TGI, o al menos 64 GB de VRAM combinada si se reparte el modelo.
- Variante NVFP4 W4A16: orientada a GPU NVIDIA Blackwell; el tamano exacto de los pesos no se especifica en la informacion disponible.
- Variante OCP MXFP4 GGUF (4-bit): disenada para ejecucion cross-vendor; no cabe en una GPU de consumo individual con 24 GB si el modelo completo supera ese tamano, dato no confirmado en la informacion disponible.
- No se proporciona una estimacion de VRAM para inferencia mas alla del tamano de los pesos; cualquier proyeccion adicional no esta disponible.
- Opciones de despliegue citadas: transformers (libreria principal), endpoints compatibles, vLLM/llama.cpp/Ollama/TGI no confirmados explicitamente en la informacion disponible salvo la variante GGUF, que implica soporte en runners GGUF.
- Latencia: 43,30 s de media por peticion en la evaluacion determinista del autor con el modelo BF16; no se publica throughput en tokens por segundo.
- La decodificacion especulativa MTP preservada puede reducir latencia adicional en hardware compatible, aunque no se cuantifica en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IteraCoder-27B-v4 | 27B (sin verificar) | No disponible | 91,7 % en eval interna IteraCoder-36 | Apache-2.0 | BF16, NVFP4, MXFP4 GGUF |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | 63,9 % en la misma eval; 16,7 % en SWE ejecutable | Apache-2.0 | Solo BF16 con vision y MTP |
| IteraCoder-27B-v4-FP8 | 27B (sin verificar) | No disponible | No disponible | Apache-2.0 | Variante NVFP4 W4A16 del mismo modelo |
| IteraCoder-27B-v4-GGUF | 27B (sin verificar) | No disponible | No disponible | Apache-2.0 | Variante OCP MXFP4 4-bit del mismo modelo |

La familia de lanzamiento incluye tambien variantes de menor tamano (se citan modelos de 2B, 4B y 6B en la coleccion de Hugging Face), pero no se aportan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- Evaluacion propia del autor: los 36 benchmarks internos no son comparables directamente con MMLU, HumanEval o benchmarks publicos; los resultados de terceros deben obtenerse por separado.
- Riesgo de alucinacion: el modelo puede inventar APIs, rutas o argumentos en tool calls; el uso en produccion debe validar las llamadas con esquemas estrictos.
- Idiomas: solo ingles y chino; no se garantiza calidad en castellano ni en otros idiomas.
- Sesgos: no se publica analisis de sesgos ni composicion detallada del dataset de SFT/ORPO.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribucion tanto a Qwen como a IteraCompute.
- Exportacion: los scripts habituales de merge_and_unload().save_pretrained() eliminan los tensores mtp.* y pueden corromper el codificador de vision; debe usarse la exportacion publicada o replicar la fusion manual sobre los shards.
- Longitud de contexto no documentada: debe verificarse en la model card de Qwen3.8-27B antes de planificar casos con ventanas largas.
- No se ha publicado informacion sobre cuantizaciones fuera de BF16, NVFP4 y MXFP4 (por ejemplo, GGUF Q4_K_M o AWQ) ni sobre latencia en hardware de consumo.
- Recuento de parametros sin verificar por parte del autor; no debe inferirse tamano de pesos alternativo a partir de las cifras de descargas o likes.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de entrenamiento: https://huggingface.co/datasets/IteraCompute/IteraCoder-Adaptive-Agent-SFT-ORPO
- Variante NVFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-FP8
- Variante GGUF MXFP4: https://huggingface.co/IteraCompute/IteraCoder-27B-v4-GGUF
- Coleccion de la familia: https://huggingface.co/collections/IteraCompute/iteracoder-adaptive-release-family-08b-2b-4b-6b18fca94c0b2c3f98c28deb
- Repositorio GitHub con codigo de entrenamiento y evaluacion: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Web de IteraCompute: https://iteracompute.com/models/
- IteraBot Desktop: https://iteracompute.com/harness/
