# clawconnect/au-frontdesk-4b-lora

## Resumen

AU Front Desk 4B (v0.1) es un adaptador LoRA en formato MLX de 4 bits ajustado sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por clawconnect (Yodalai Studio). Su objetivo es especializar un modelo denso de 4.000 millones de parametros en tareas de recepcion y atencion al cliente para pequenas empresas australianas, con enfasis en ingles australiano y soporte adicional de chino. El repositorio contiene unicamente el adaptador (`adapters.safetensors`), no los pesos completos, y ocupa aproximadamente 0,1 GB.

El modelo resuelve un problema concreto: que un LLM pequeno y desplegable en local (Mac con Metal, por la libreria MLX) gestione conversaciones de front desk con reglas de escalado, seguridad estricta y un tono adaptado al mercado australiano. La model card reporta mejoras sustanciales frente al Qwen3-4B base en validacion (96,0% frente a 82,5%), sondas escritas a mano (96,2% frente a 61,5%) y escalado directo (72,4% frente a 31,0%).

Es relevante ahora porque el autor ha publicado una version posterior, v0.3, en formato GGUF plug-and-play con soporte para `llama-server`/Ollama, un test de 500 filas de industrias no vistas y entrenamiento con GRPO. Este repositorio se conserva como referencia historica y de reproducibilidad del adaptador v0.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen/Qwen3-4B-Instruct-2507) con adaptador LoRA de 4 bits en formato MLX |
| Parametros totales | 4B (heredados del modelo base; el adaptador LoRA anade un numero no especificado de parametros) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | 4 bits (MLX); el adaptador se distribuye como `adapters.safetensors` |
| Idiomas soportados | Ingles (con especializacion en ingles australiano) y chino |
| Licencia | Apache-2.0 (con archivo NOTICE adicional) |
| Formato de pesos | Adaptador LoRA en safetensors para MLX (`adapters.safetensors`); no incluye pesos completos |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen/Qwen3-4B-Instruct-2507, un transformer denso de 4.000 millones de parametros. El adaptador se ha entrenado y exportado para MLX, la libreria de Apple para inferencia en silicio Apple (Metal), lo que lo hace directamente ejecutable en Mac. El repositorio no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO en la v0.1; la model card menciona que la version posterior v0.3 incorpora entrenamiento con GRPO.

La model card de la v0.1.1 documenta de forma explicita varios problemas conocidos del entrenamiento: colapso de plantilla (template collapse), fuga de validacion (validation leakage) y cadenas fabricadas como `$99` o `tomorrow morning`, corregidas en la v0.3. El dataset asociado esta publicado en `clawconnect/au-frontdesk-4b-data`. No se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto orientada a conversaciones de recepcion y atencion al cliente para pequenas empresas.
- Especializacion en ingles australiano (tono, expresiones y convenciones locales).
- Soporte multilingue limitado a ingles y chino; la validacion en chino pasa de 0,0% (0/15) en el base a 93,3% (14/15) con el LoRA.
- Gestion de escalado a humanos: la validacion de escalado directo mejora de 31,0% a 72,4%, y las sondas de escalado directo de 0,0% a 100,0%.
- Comportamiento de seguridad estricta (la v0.3 reporta 94,6% de seguridad estricta y 0,0% de escalados falsos).
- Razonamiento y codigo generales heredados del modelo base Qwen3-4B-Instruct-2507, aunque no son el foco del ajuste.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este adaptador (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (el modelo base Qwen3 soporta etiquetas think, pero no se confirma su uso en este adaptador).

## Casos de uso

- Recepcion virtual de pequenas empresas australianas: el adaptador esta entrenado especificamente para gestionar conversaciones de front desk con tono local y reglas de escalado, lo que reduce la necesidad de ingenieria de prompts.
- Atencion al cliente en local sin nube: al ser un LoRA MLX de 4 bits sobre un modelo de 4B, puede ejecutarse en un Mac con Metal, lo que permite desplegar atencion al cliente sin enviar datos a terceros.
- Gestion de escalados a personal humano: las metricas de escalado directo (72,4% en validacion, 100% en sondas) lo hacen adecuado para flujos donde el bot debe derivar casos sensibles a un operador.
- Soporte bilingue ingles-chino para comercios con clientela china: la mejora en validacion china (de 0,0% a 93,3%) permite atender consultas en ambos idiomas con un unico modelo.
- Prototipado rapido de asistentes de recepcion: el adaptador se carga sobre el Qwen3-4B-Instruct-2507 base con MLX, lo que facilita iterar sobre el comportamiento sin reentrenar desde cero.
- Evaluacion de seguridad en produccion: los resultados auditados de v0.1.1 (con disclosure de fallos) sirven como referencia para disenar baterias de pruebas de seguridad y escalado antes de desplegar.
- Base para versiones posteriores: el repositorio documenta el salto a v0.3 (GGUF, webhook, GRPO), por lo que es util como punto de partida reproducible para quien quiera adaptar el enfoque a otro mercado o industria.

## Benchmarks y rendimiento

Resultados auditados de la v0.1.1 (historicos), comparando Qwen3-4B base frente al adaptador LoRA v0.1:

| Split | Base Qwen3-4B | + LoRA (v0.1) |
|---|---:|---:|
| Validacion (200) | 82,5% (165/200) | 96,0% (192/200) |
| Validacion deduplicada (118) | 83,9% (99/118) | 96,6% (114/118) |
| Sondas escritas a mano (26) | 61,5% (16/26) | 96,2% (25/26) |
| Escalado directo, validacion (29) | 31,0% (9/29) | 72,4% (21/29) |
| Escalado directo, sondas (6) | 0,0% (0/6) | 100,0% (6/6) |
| Validacion en chino (15) | 0,0% (0/15) | 93,3% (14/15) |

La model card tambien cita cifras de la version posterior v0.3 (no de este repositorio): 66,4% raw / 71,2% con humanizer en un test de 500 filas de industrias no vistas, frente a 21,8% del base 4B; 94,6% de seguridad estricta; 0,0% de escalados falsos; y 6/6 en readiness de Mac Metal. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al ser un adaptador LoRA de 4 bits sobre un modelo base de 4B, la huella depende del modelo base cuantizado en MLX (tipicamente unos pocos GB, pero no se confirma en la informacion proporcionada).
- GPU recomendadas: Apple Silicon con Metal (el adaptador es MLX); la v0.3 reporta 6/6 en readiness de Mac Metal. No se indican GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se confirma compatibilidad con GPU NVIDIA consumer para este adaptador MLX concreto.
- Opciones de despliegue: MLX (libreria del repositorio); la v0.3 ofrece GGUF con `llama-server` y Ollama, pero este repositorio v0.1 es solo MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AU Front Desk 4B v0.1 (este) | 4B + LoRA | No disponible | 96,0% validacion; 96,2% sondas; 93,3% chino | Apache-2.0 | Adaptador MLX en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 82,5% validacion; 61,5% sondas; 0,0% chino | Apache-2.0 | Pesos completos en Hugging Face |
| AU Front Desk 4B v0.3 GGUF | 4B + LoRA | No disponible | 66,4% raw / 71,2% +humanizer en 500 filas no vistas; 94,6% seguridad | Apache-2.0 | GGUF plug-and-play en Hugging Face |

No se dispone de datos de otros modelos comparables de atencion al cliente en la informacion proporcionada.

## Limitaciones y advertencias

- La model card reconoce explicitamente problemas en la v0.1: colapso de plantilla, fuga de validacion y cadenas fabricadas (`$99`, `tomorrow morning`), corregidos en la v0.3. No se recomienda usar la v0.1 en produccion sin esas correcciones.
- El repositorio contiene solo el adaptador LoRA, no los pesos completos; es necesario descargar el modelo base Qwen/Qwen3-4B-Instruct-2507 y cargarlo con MLX.
- Formato exclusivo MLX: no es directamente compatible con vLLM, TGI, llama.cpp u Ollama; para esos entornos hay que usar la v0.3 en GGUF.
- Cobertura linguistica limitada a ingles (australiano) y chino; no se garantiza comportamiento en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a un modelo de 4B, agravado en la v0.1 por las cadenas fabricadas documentadas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe respetarse el archivo NOTICE incluido.
- El numero de descargas es 0 y el modelo tiene 1 like, lo que indica un uso muy limitado y poca validacion externa.
- La model card recomienda la v0.3 como version plug-and-play; este repositorio se mantiene solo por reproducibilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/clawconnect/au-frontdesk-4b-lora
- Version recomendada v0.3 (GGUF): https://huggingface.co/clawconnect/au-frontdesk-4b-v0.3-GGUF
- Dataset: https://huggingface.co/datasets/clawconnect/au-frontdesk-4b-data
- Codigo y webhook: https://github.com/EzAuto399/au-frontdesk-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Sitio del autor: https://yodalai.xyz
