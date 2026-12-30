# IteraCompute/IteraCoder-4B-v6

## Resumen

IteraCoder-4B-v6 es un modelo derivado de Qwen/Qwen3.5-4B mediante un pipeline de ajuste finos en tres etapas (SFT, ORPO y KL-GRPO-RLVR) desarrollado por IteraCompute. Se presenta como un finetune de codigo y uso de herramientas sobre la base multimodal Qwen3.5-4B, preservando de forma bit-exact el codificador de vision (`model.visual.*`) y la cabeza de decodificacion especulativa MTP (`mtp.*`) heredados de la version anterior IteraCoder-4B-v5.

El modelo tiene 4.659.865.088 parametros (aproximadamente 4,6 mil millones), un tamaño de repositorio de 9,3 GB en safetensors, soporte para ingreso de imagen y texto, y esta orientado a tareas de programacion, razonamiento con modo de pensamiento y llamada de funciones. Su relevancia principal estriba en que el ajuste reduce drasticamente el presupuesto de razonamiento: en HumanEval+ pasa de 2.185,8 tokens think en la base a 631,7 tokens en la candidata (una reduccion del 71,1%), mejorando la tasa de cierre de la etiqueta de cierre think del 62,8% al 97,0%.

La plusvalia mas llamativa es el salto en generacion de codigo: +34,14 puntos porcentuales en HumanEval+ (de 53,66% a 87,80%) sin degradar la capacidad de llamada de herramientas (BFCL v3 sube de 86,45% a 87,66%). El modelo se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (cabeza MTP de decodificacion especulativa y codificador de vision) |
| Parametros totales | 4.659.865.088 (aprox. 4,6B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible de forma explicita; se cita vllm_half (FP16/BF16) en la evaluacion; el repo aloja safetensors |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (libreria transformers) |
| Pipeline | image-text-to-text |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B, IteraCompute/IteraCoder-4B-v5 |
| Fecha de creacion | 2026-12-30 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5-4B, un transformer multimodal con entrada de texto e imagen. Sobre esta base se encadenan dos ajustes: primero IteraCompute/IteraCoder-4B-v5 y despues IteraCoder-4B-v6. La receta declarada es `tpu_s44_scaled_a0.60`, ronda 8, con un dataset llamado `ds_v5_compact_balanced` y una fase de refuerzo verificable KL-GRPO-RLVR con evaluacion disjunta respecto al conjunto de entrenamiento. El entrenamiento completo combina SFT, seguido de ORPO (preferencias) y por ultimo refuerzo tipo GRPO con recompensa verificable (RLVR) y penalizacion de divergencia KL.

Una decision de ingenieria destacable es la preservacion bit-exact de todos los tensores del codificador de vision (`model.visual.*`) y de la cabeza MTP (`mtp.*`), copiados sin modificacion desde IteraCoder-4B-v5. Es decir, el entrenamiento de texto/codigo no altera la rama visual ni la decodificacion especulativa. El efecto observable del pipeline es una compresion fuerte del modo de pensamiento (menos tokens think por respuesta) y un incremento notable en precision de codigo, manteniendo el rendimiento en tool calling.

## Capacidades

- Generacion de codigo: resolucion de ejercicios y funciones a partir de especificaciones, con mejora de +34,14 pp en HumanEval+ sobre la base.
- Razonamiento con modo de pensamiento (thinking) controlable: reduce el numero de tokens think de 2.185,8 a 631,7 en HumanEval+ y eleva la tasa de cierre de la etiqueta de cierre think al 97,0%.
- Llamada de funciones y uso de herramientas: BFCL v3 con 87,66% de precision AST; cubre splits simple, multiple, parallel, parallel_multiple e irrelevance.
- Razonamiento de varios pasos y comportamiento de agente: orientado a tool-use y tareas agenticas.
- Multimodalidad de entrada (imagen y texto), gracias al codificador de vision heredado, compatible con el pipeline image-text-to-text.
- Multilingue limitado: ingles y chino.
- Decodificacion especulativa disponible via la cabeza MTP `mtp.*`, lo que reduce costes de generacion con aceptacion de tokens.
- Compatibilidad con endpoints y despliegue mediante vLLM.

## Casos de uso

- Generacion de codigo en produccion: el modelo resolvio el 87,80% de HumanEval+, lo que lo hace util en pipelines asistidos de autocompletado y revision de funciones. Su reduccion de tokens think acelera la latencia de respuesta en estos flujos.
- Asistente de programacion en IDE: soporta tool calling y puede integrarse en extensiones que invocan funciones de ficheros o ejecucion de pruebas, manteniendo contextos multi-turno si el servidor dispone de ventana suficiente (contexto del modelo no disponible en la informacion).
- Agentes de automatizacion con herramientas: BFCL v3 de 87,66% indica robustez en invocacion de funciones, util en orquestacion de workflows con APIs externas, busquedas o lecturas de sistemas.
- Procesamiento de capturas y diagramas: gracias al codificador de vision, admite imagenes en entrada y su uso tipico es extraer texto de tablas o esquemas y convertirlo en codigo.
- Correccion y refuerzo de tareas de programacion: el modo thinking con cierre de etiqueta del 97,0% reduce salidas truncadas, utiles en correccion automatica o pipelines de generacion de tests.
- Clasificacion y agentes de codigo multietapa: util en flujos que requieren comprender intencion (simple/irrelevancia; el split irrelevance sube a 85,4%) antes de llamar a una herramienta.
- Generacion bilingue ingles-chino: soporta desarrollo con interfaces y documentacion en ambos idiomas.
- Despliegue en GPU comodas: al ser 4,6B en cuantizacion de 16 bits (~9,3 GB ponderados sin overhead), cabe en GPUs consumidoras de 12-16 GB y es viable en la Tesla T4 de 15 GB que se cito en evaluacion (vllm_half).

## Benchmarks y rendimiento

| Benchmark | Tareas | Qwen/Qwen3.5-4B (base) | IteraCoder-4B-v6 | Delta | Tokens think (base -> cand) | Cierre think |
|---|---:|---:|---:|---:|---:|---:|
| EvalPlus HumanEval+ | 164 | 53,66% | 87,80% | +34,14 pp | 2185,8 -> 631,7 (-71,1%) | 62,8% -> 97,0% |
| BFCL v3 Tool-Use AST | 1240 | 86,45% | 87,66% | +1,21 pp | 160,0 -> 127,6 (-20,3%) | 99,8% -> 99,8% |

Desglose BFCL v3 por split (base -> candidata): simple 90,2% -> 89,8% (-0,5 pp); multiple 92,0% -> 92,0% (+0,0 pp); parallel 84,0% -> 86,0% (+2,0 pp); parallel_multiple 82,5% -> 83,5% (+1,0 pp); irrelevance 80,8% -> 85,4% (+4,6 pp).

Condiciones de evaluacion: decodificacion greedy deterministica (`do_sample=False`), `max_new_tokens=4096`, backend `vllm_half` en Tesla T4 y `enable_thinking=True` por defecto. Los splits multi-turno y LiveCodeBench no estan publicados aun.

## Requisitos de hardware

- VRAM estimada: en precision de 16 bits (safetensors, ~9,3 GB de pesos) el uso de memoria ronda los 10-12 GB incluyendo overhead de servidor y cache KV. Cuantizaciones a 8 bits o 4 bits reducirian el consumo a aproximadamente 5-6 GB y 3-4 GB respectivamente, aunque los formatos concretos de cuantizacion no estan detallados en la informacion disponible.
- GPU recomendadas: por el tamano, es viable en GPUs de 12-16 GB como Tesla T4, RTX 3060 12GB, RTX 4070 Ti/4080, y es una carga ligera en A100/H100. La evaluacion publicada se hizo en Tesla T4 con `vllm_half`.
- Cabe en GPU consumidora: si, en 12-16 GB a 16 bits; en 8 GB podria caber solo cuantizado (no confirmado en la model card).
- Opciones de despliegue: transformers; vLLM (`vllm_half`); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI; no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia/throughput: el incremento de reduccion de tokens think ronda el -71,1% en HumanEval+, implicando un factor de ~1/x de aceleracion, pero no se publican cifras absolutas de tokens por segundo. No disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval+ | BFCL v3 | Licencia |
|---|---:|---:|---:|---:|---|
| Qwen/Qwen3.5-4B (base) | ~4,6B | no disponible | 53,66% | 86,45% | Apache-2.0 |
| IteraCoder-4B-v5 | no disponible | no disponible | no disponible | no disponible | Apache-2.0 |
| IteraCoder-4B-v6 | 4,66B | no disponible | 87,80% | 87,66% | Apache-2.0 |
| IteraCoder-9B-v3 | 9B | no disponible | no disponible | no disponible | Apache-2.0 (no confirmado) |

Comparativa adicionales: IteraCoder-9B-v3 y IteraCoder-27B-v4 se citan en el ecosistema del autor como alternativas de mayor tamano orientadas a la misma tarea de codigo y tool-use. En relacion a modelos de 4B de terceros como Llama-3-4B o Gemma-4B, no parece haber datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; el modelo se entrena sobre datos en ingles y chino, por lo que el rendimiento y los sesgos linguisticos en otros idiomas no estan evaluados.
- Riesgo alucinacion: no existe una evaluacion publicada de veracidad ni de tasas de alucinacion; como todo modelo generativo de codigo, puede producir APIs inexistentes.
- Limitaciones de contexto e idioma: la longitud de contexto no esta disponible; solo los idiomas ingles y chino estan soportados de forma explicita.
- Restricciones de licencia: Apache-2.0 permite uso comercial, redistribucion y modificacion con obligaciones de atribucion y de transmision de la misma licencia en derivados. Como derivado de Qwen3.5-4B tambien bajo Apache-2.0, la compatibilidad esta declarada por el autor.
- Cobertura de evaluacion sesgada: solo dos benchmarks terceros principales (HumanEval+ y BFCL v3), sin datos de LiveCodeBench ni de los splits multi-turno de BFCL; tampoco hay resultados en tareas generales de lenguaje ni en razonamiento matematico.
- Preservacion bit-exact de la rama de vision y MTP implica que no se ha mejorado la lectura de imagenes; la modalidad visual queda como la base original.
- Avisos de despliegue: requiere transformers reciente; no se confirma soporte de cuantizacion GGUF para este checkpoint; ratios de rendimiento en tokens/s no disponibles.
- No se garantiza comportamiento seguro frente a prompts maliciosos, inyeccion de prompt en tool calling, ni uso de herramientras no confiables.

## Enlaces

- Hugging Face: https://huggingface.co/IteraCompute/IteraCoder-4B-v6
- Modelo previo: https://huggingface.co/IteraCompute/IteraCoder-4B-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Plataforma: https://iteracompute.com/
- Catalogo: https://iteracompute.com/models/
- API docs: https://iteracompute.com/docs.html
- Producto: https://iteracompute.com/harness/
- Repositorio de benchmark: https://github.com/IteraCompute/iteracoder-4b-adaptive
- Repositorio de cuantizacion: https://github.com/IteraCompute/qwen4-35b-a3b-quant
- Agentes: https://github.com/IteraCompute/agent-skills-mcp
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- BFCL: https://github.com/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- Otros modelos: https://huggingface.co/IteraCompute/IteraCoder-27B-v4
