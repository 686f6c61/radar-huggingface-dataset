# Nanthasit/sakthai-context-0.5b-tools-sft-v5

## Resumen

`sakthai-context-0.5b-tools-sft-v5` es un adaptador LoRA (rsLoRA) de 0,5 mil millones de parametros para llamada de funciones, desarrollado por el usuario Nanthasit dentro del proyecto House of Sak. Se construye sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct, al que se aplica un ajuste supervisado (SFT) con TRL sobre el dataset propio `Nanthasit/sakthai-cycle-suite-v1` (v1.4.0), en ingles y con verificacion de fugas de datos entre entrenamiento, validacion y benchmarks.

El modelo resuelve un problema concreto: dotar de capacidades fiables de tool calling y function calling a un modelo de 0,5B parametros que pueda ejecutarse en entornos de borde con muy poca memoria (el repositorio ocupa aproximadamente 0,1 GB al distribuirse como adaptador). Los resultados declarados por el autor son notables para su tamano en seleccion de herramientas (86,0 % de Overall Selection en `sakthai-bench-v2` y 77,12 % en BFCL v3 Non-Live Selection), aunque la generacion estricta de argumentos se queda en 35,7 % y 46,25 % respectivamente.

Es relevante ahora porque la model card lo marca explicitamente como **deprecado y sustituido** por `sakthai-context-0.5b-tools-sft-v8` (47,6 % BFCL v3 AST) y `sakthai-context-0.5b-merged-v8`. Quien evalue este modelo debe considerarlo como referencia historica de la familia 0.5B, no como candidato de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5) con adaptador LoRA rsLoRA sobre todas las proyecciones lineales de atencion y MLP (7 modulos) |
| Parametros totales | 0,5 mil millones (modelo base); adaptador de bajo rango con r=16 y lora_alpha=32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (adaptador PEFT en safetensors; no se publican GGUF ni cuantizaciones del autor para esta version) |
| Idiomas soportados | ingles (segun la model card); el campo de idiomas de Hugging Face no esta disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

Parte del modelo instructivo Qwen/Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5B parametros. Sobre el se entrena un adaptador LoRA en variante rsLoRA con rango 16, alpha 32 y dropout 0,05 aplicado a las siete proyecciones lineales de atencion y MLP. El ajuste utiliza TRL con `completion_only_loss=True`, seleccion de mejor checkpoint por `eval_mean_token_accuracy` a lo largo de 2 epocas y paridad de renderizado ChatML con la utilidad canonica `sakthai_render.py` (500/500 verificados).

Los datos de entrenamiento provienen de `Nanthasit/sakthai-cycle-suite-v1` v1.4.0, compuesta por `agentic_tools` y un suplemento `edge_function_calling` en ingles, con cero solapamiento entre train y validacion y cero fuga contra los benchmarks. El autor indica que esta version v5.3 mejora a la v5 previa (tambien v1.2.0) en todas las metricas: +3,4 puntos porcentuales en seleccion, +2,4 en strict y +6,0 en seleccion de llamadas paralelas, con 0 salidas degeneradas. No se documenta uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Seleccion de herramientas (tool selection) de alta precision relativa para su tamano: 86,0 % en `sakthai-bench-v2` y 77,12 % en BFCL v3 Non-Live Selection.
- Generacion de argumentos para llamadas a funciones: 35,7 % strict / 47,0 % parcial en bench-v2; 46,25 % AST macro en BFCL v3.
- Generalizacion a herramientas no vistas: 85,4 % en el subconjunto Held-Out Tools (n=41).
- Deteccion de irrelevancia (no llamada cuando la pregunta no requiere herramienta), evaluada dentro del conjunto BFCL v3 Non-Live AST + Irrelevance.
- Llamadas paralelas a multiples herramientas (mejora declarada de +6,0 pp en seleccion paralela frente a v5).
- Encaje en paradigma de agente de un solo paso; no se documentan capacidades de razonamiento multi-paso avanzado, vision, audio ni modo thinking.

## Casos de uso

- Enrutado de herramientas en asistentes de borde: con 0,5B parametros y 86,0 % de seleccion en bench-v2, el modelo puede decidir que funcion invocar en un asistente local sin depender de la nube, delegando la ejecucion real a APIs externas.
- Despacho de funciones en agentes con herramientas cambiantes: el 85,4 % en herramientas no vistas (n=41) sugiere que tolera esquemas no vistos durante el entrenamiento, util en catalogos que evolucionan con frecuencia.
- Preprocesado en pipelines RAG: usar el modelo como clasificador rapido para decidir si la consulta requiere busqueda externa o es una pregunta irrelevante (parte del conjunto BFCL de irrelevancia), antes de invocar un modelo mayor.
- Prototipado de agentes en portatil o Raspberry Pi: al distribuirse como adaptador de 0,1 GB sobre Qwen2.5-0.5B, permite experimentar con function calling en hardware sin GPU dedicada.
- Generacion de llamadas paralelas en automatizacion de tareas (por ejemplo, consultar varios endpoints a la vez), aprovechando la mejora documentada en seleccion paralela.
- Linea base interna de evaluacion: por estar marcado como deprecado y tener resultados medidos frente a BFCL v3 y bench-v2, sirve como punto de comparacion reproducible para validar adaptadores propios de 0,5B.
- Clasificacion de intenciones en ingles para asistentes de codigo donde solo se necesita identificar la herramienta y no producir texto largo.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados externamente).

| Benchmark | Metrica | Valor |
|---|---|---|
| SakThai Bench v2 (multiset-selection-v2) | Overall Selection | 86,0 |
| SakThai Bench v2 (multiset-selection-v2) | Overall Strict / Args | 35,7 |
| SakThai Bench v2 (multiset-selection-v2) | Partial Arguments | 47,0 |
| SakThai Bench v2 (multiset-selection-v2) | Held-Out Tools (n=41) | 85,4 |
| BFCL v3 Non-Live (n=1240) | Non-Live Selection | 77,12 |
| BFCL v3 Non-Live (n=1240) | Non-Live AST | 46,25 |
| BFCL v3 Non-Live (n=1240) | Overall AST | 49,03 |

Contexto de la familia segun la propia model card: el modelo insignia `3b-merged-v8.1` obtiene 86,5 % BFCL v3 AST y 86,0 % en bench-v2 selection; el `1.5b-tools-sft-v7` alcanza 65,6 % BFCL v3 AST y 90,6 % en bench-v2 selection; el sustituto recomendado `0.5b-merged-v8` registra 47,6 % BFCL v3 AST con 84,4 % selection y 32,0 % strict.

## Requisitos de hardware

- El modelo base Qwen2.5-0.5B-Instruct ocupa aproximadamente 1 GB en punto flotante de 16 bits; el adaptador pesa unos 0,1 GB. Con cuantizacion del base a 4 u 8 bits (no publicada por el autor para esta version) el conjunto puede caber en menos de 1 GB.
- Cabe en cualquier GPU de consumo, incluida una RTX 3060/4060 de 8 GB o incluso en tarjetas integradas, y ejecuta en CPU con llama.cpp/Ollama tras obtener una version cuantizada del modelo base (no hay GGUF del adaptador en este repositorio).
- Despliegue habitual: PEFT para cargar el adaptador sobre el base en PyTorch/Transformers; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren merge previo del adaptador o usar la version merged recomendada.
- Latencia y throughput: no disponibles en la informacion proporcionada. A 0,5B parametros se esperan decenas de tokens por segundo en consumer GPU y varios tokens por segundo en CPU, pero no hay mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Tamano | Tipo | BFCL v3 AST | bench-v2 selection | Licencia | Estado |
|---|---|---|---|---|---|---|
| sakthai-context-0.5b-tools-sft-v5 (este) | 0,5B | Adaptador LoRA | 46,25 % | 86,0 % | Apache 2.0 | Deprecado |
| sakthai-context-0.5b-tools-sft-v8 | 0,5B | Adaptador LoRA | 47,6 % | 84,4 % | Apache 2.0 | Recomendado 0.5B |
| sakthai-context-0.5b-merged-v8 | 0,5B | Pesos completos/GFF | 47,6 % | 84,4 % | Apache 2.0 | Recomendado 0.5B |
| sakthai-context-1.5b-tools-sft-v7 | 1,5B | Adaptador LoRA | 65,6 % | 90,6 % | Apache 2.0 | Recomendado 1.5B |
| sakthai-context-3b-merged-v8.1 | 3B | Pesos completos + GGUF | 86,5 % | 86,0 % | Apache 2.0 | Insignia |

El modelo solo supera a su propia version v5 previa y a los ultimos 0.5B (v9 y v10, alrededor de 44 % en BFCL v3 AST), pero queda por debajo del sustituto v8 del mismo tamano. No se dispone de comparativa frente a modelos externos a la familia.

## Limitaciones y advertencias

- **Deprecado**: la model card indica explicitamente que este adaptador esta sustituido por `sakthai-context-0.5b-tools-sft-v8` y que la version `v10` fue rechazada a ese tamano. No usar en nuevos despliegues.
- **Ingles unicamente** en el entrenamiento (v1.4.0) y en la model card; no hay declaracion de soporte multilingue y el campo de idiomas de HF esta vacio.
- **Muy baja exactitud en argumentos**: 35,7 % strict y 46,25 % AST macro implican que casi dos tercios de las llamadas generadas tienen errores en el formato o los parametros. En produccion es imprescindible una capa de validacion estricta de esquema antes de ejecutar la herramienta.
- **Riesgo de alucinacion en nombres de herramientas o parametros** derivado del tamano del modelo base (0,5B) y de su tendencia a completar esquemas mal recordados.
- **Capacidad de razonamiento limitada**: no es adecuado para tareas multi-paso complejas ni para planificacion de agentes; su punto optimo es la seleccion de una o varias herramientas y la generacion de argumentos simples.
- **Resultados no verificados**: las metricas son declaradas por el autor (`verified: false` en el model-index) y provienen de un benchmark propio y de una ejecucion de BFCL v3 no-live; la comparacion rigurosa con otros modelos requiere reproducir la evaluacion.
- **Licencia Apache 2.0** del adaptador (compatible con uso comercial), pero los terminos del modelo base Qwen2.5-0.5B-Instruct deben cumplirse por separado al redistribuir.
- **Repositorio muy pequeno y poco probado**: 411 descargas y 1 like en el momento de la consulta; baja evidencia empirica externa.
- **Formato de despliegue**: al ser solo un adaptador PEFT, requiere cargar el base de aproximadamente 1 GB; no existe GGUF propio en el repositorio, por lo que no funciona directamente en Ollama o llama.cpp sin fusion de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/Nanthasit/sakthai-cycle-suite-v1
- Benchmark propio: https://huggingface.co/datasets/Nanthasit/sakthai-bench-v2
- Leaderboard de la familia: https://huggingface.co/spaces/Nanthasit/sakthai-leaderboard
- Sustituto recomendado 0.5B (adaptador): https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v8
- Sustituto recomendado 0.5B (pesos fusionados): https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v8
- Version rechazada v10: https://huggingface.co/Nanthasit/sakthai-context-0.5b-tools-sft-v10
- Version fusionada v9: https://huggingface.co/Nanthasit/sakthai-context-0.5b-merged-v9
- Modelo 1.5B de la familia: https://huggingface.co/Nanthasit/sakthai-context-1.5b-tools-sft-v7
- Modelo insignia 3B: https://huggingface.co/Nanthasit/sakthai-context-3b-merged-v8.1
