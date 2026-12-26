# Chargezen/Chargezen-PatentClaim-Lint-4B-LoRA

## Resumen

Chargezen-PatentClaim-Lint-4B-LoRA es un adaptador LoRA de rango 24 entrenado sobre el modelo base Qwen/Qwen3.5-4B para la revision formal de reivindicaciones de patentes estadounidenses. Lo desarrolla Chargezen y su proposito es acotado: detectar defectos mecanicos de redaccion bajo 35 U.S.C. §112(b), §112(d) y MPEP §608.01(m), y realizar una triage lexica de solapamiento con el estado de la tecnica bajo §102.

El adaptador se condiciona con un bloque simbolico denominado [COMPUTED_USPTO_112_FORMAL_FACTS], generado por un parser determinista que extrae recuentos exactos de referencias antecedentes del tipo "said <noun>", comprobaciones de punto final y ratios de solapamiento con [PRIOR_ART]. Segun la model card, esa combinacion eleva la precision conjunta de cuatro campos (clase de reivindicacion, accion del examinador, numero exacto de errores antecedentes y validez de oracion unica) del 10,00 % al 98,33 % sobre un conjunto de prueba de 60 reivindicaciones disjuntas por patente.

Su relevancia practica radica en el despliegue local: el adaptador pesa bfloat16 y se distribuye tanto en formato PEFT como en formato MLX para Apple Silicon, lo que permite ejecutar el linting en equipos aislados de red y preservar confidencialidad de secretos comerciales. El entrenamiento completo requirio 120 iteraciones sobre 480 ejemplos en 10,06 minutos con 27,48 GB de memoria Metal pico en un Apple M5 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3.5-4B; rango 24, alpha 48,0, aplicado a las 2 capas superiores |
| Parametros totales | No disponible (adaptador LoRA de rango 24 sobre modelo base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en el adaptador PEFT; existe variante MLX 4-bit y variante GGUF como repositorios companeros |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | adapter_model.safetensors (PEFT, bfloat16) y mlx/adapters.safetensors (MLX, bfloat16); equivalente con max_abs_diff = 0,00e+00 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen3.5-4B, un modelo de lenguaje instruction-tuned de aproximadamente 4.000 millones de parametros. El LoRA emplea rango 24 y alpha 48,0 y se inserta unicamente en las 2 capas superiores del transformer, lo que mantiene el coste de entrenamiento y el tamano del artefacto muy reducidos. Ambos formatos de pesos, PEFT y MLX, estan verificados como lineales equivalentes.

El entrenamiento consistio en 120 iteraciones sobre 480 ejemplos disjuntos por patente, ejecutadas en un Apple M5 Pro en 10,06 minutos con 27,48 GB de memoria Metal pico. Los datos proceden de dos corpus: el corpus publico de dominio de USPTO (CC0-1.0, 1.549 filas, via baber/USPTO) y BIGPATENT (CC-BY-4.0, 262 filas, NortheasternUniversity/big_patent). A partir de ellos se derivaron candidatos de reivindicacion en oracion unica y variantes de auditoria agrupadas estrictamente por identificador de registro de patente, con el objetivo de evitar fuga entre entrenamiento y prueba. El adaptador se entreno para consumir el bloque [COMPUTED_USPTO_112_FORMAL_FACTS] y producir una salida JSON con los cuatro campos evaluados.

## Capacidades

- Generacion de texto en ingles orientada a la revision formal de reivindicaciones de patentes.
- Clasificacion de reivindicaciones en la taxonomia de prosecution (campos claim_class y examiner_action).
- Recuento exacto de errores de antecedente (antecedent_errors) a partir de referencias del tipo "said <noun>".
- Comprobacion de reglas de forma de MPEP §608.01(m), incluida la validacion de oracion unica (single_sentence_valid).
- Triage lexico de solapamiento con estado de la tecnica bajo §102, mediante el bloque [PRIOR_ART].
- Salida estructurada conforme a un esquema JSON estricto (100,00 % de validez de esquema en las tres ramas del ablation).
- Notas concisas de enmienda de reivindicacion integradas en la respuesta.
- Ejecucion local sin egress de red, en PyTorch/PEFT o en Apple Silicon via mlx_lm.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Revision previa de redaccion de reivindicaciones en despachos de propiedad industrial: el modelo marca errores de referencia antecedente y defectos de oracion unica antes de que el abogado registrado revise la solicitud, reduciendo ciclos de correccion formal.
- Triage de respuestas a Office Actions: clasifica cada reivindicacion segun claim_class y examiner_action para priorizar las que requieren enmienda sustantiva frente a las que solo tienen defectos mecanicos.
- Auditoria masiva de carteras: procesar lotes de reivindicaciones de patentes concedidas o pendientes para detectar patrones recurrentes de defectos §112 en un portafolio completo.
- Flujos air-gapped en equipos de I+D: ejecutar el linter en estaciones sin conexion para revisar borradores internos sin exponer secretos comerciales a servicios en la nube.
- Integracion en pipelines de presentacion de solicitudes: automatizar una comprobacion formal previa al envio a la USPTO, documentando el recuento exacto de defectos por reivindicacion.
- Investigacion sobre automatizacion de prosecution: usar el adaptador junto con PatentClaimLintBench-2027 como baseline reproducible de linting formal para comparar tecnicas de post-entrenamiento.
- Demostracion interactiva en navegador: el espacio WASM companion permite probar el linter sobre reivindicaciones de ejemplo sin instalacion local.

## Benchmarks y rendimiento

Los datos de la model card corresponden a un ablation de tres ramas sobre n = 60 reivindicaciones disjuntas por patente, con decodificacion greedy (temp = 0,0) sobre Chargezen/PatentClaimLintBench-2027:

| Rama del ablation | Esquema JSON valido | Precision conjunta de 4 campos | Lift frente a Arm A (IC bootstrap 95 %) | McNemar exacto p |
|---|---:|---:|---:|---:|
| Arm A: Qwen/Qwen3.5-4B sin adaptar, reivindicacion cruda sin hook formal | 100,00 % | 10,00 % | — | — |
| Arm B: Qwen/Qwen3.5-4B sin adaptar + [COMPUTED_USPTO_112_FORMAL_FACTS] | 100,00 % | 95,00 % | +85,00 pp | — |
| Arm C: Chargezen-PatentClaim-Lint-4B LoRA + [COMPUTED_USPTO_112_FORMAL_FACTS] | 100,00 % | 98,33 % | +88,33 pp ([+80,00 %, +96,67 %]) | 2,220e-16 |

La diferencia entre Arm B y Arm C es de +3,33 puntos porcentuales con IC 95 % de [-3,33 %, +10,00 %] y McNemar exacto p = 6,250e-01, es decir, no significativa frente al parser simbolico por si solo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el modelo base en bfloat16: aproximadamente 8 GB para pesos de 4B mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU con 12-16 GB o mas, como RTX 4090, L40S, A100 o H100; el modelo base de 4B cabe con holgura en GPU consumer de gama media-alta.
- Entrenamiento del adaptador: documentado en Apple M5 Pro con 27,48 GB de memoria Metal pico y 10,06 minutos para 120 iteraciones sobre 480 ejemplos.
- Opciones de despliegue: PEFT con transformers (modelo base Qwen/Qwen3.5-4B y PeftModel); mlx_lm en Apple Silicon con el adaptador en subcarpeta mlx y modelo base en cuantizacion 8-bit (por ejemplo mlx-community/Qwen3.5-4B-MLX-8bit); existen repositorios companeros en MLX 4-bit y GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos frente a otros modelos de linting de reivindicaciones. La unica referencia comparable en la informacion es el propio modelo base Qwen/Qwen3.5-4B sin adaptar y con el parser simbolico inyectado, cuyos resultados figuran en la tabla de benchmarks.

| Modelo | Parametros | Contexto | Precision conjunta (bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chargezen-PatentClaim-Lint-4B-LoRA | No disponible (LoRA r=24 sobre 4B) | No disponible | 98,33 % (Arm C) | Apache 2.0 | Hugging Face, con variantes MLX y GGUF |
| Qwen/Qwen3.5-4B (sin adaptar, sin hook) | ~4B | No disponible | 10,00 % (Arm A) | No disponible | Hugging Face |
| Qwen/Qwen3.5-4B + [COMPUTED_USPTO_112_FORMAL_FACTS] | ~4B | No disponible | 95,00 % (Arm B) | No disponible | Requiere parser simbolico externo |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; el modelo se entrena exclusivamente con corpus de patentes estadounidenses y solo idioma ingles.
- Riesgo de alucinacion: la salida es JSON estructurado con cuatro campos, pero la model card no aporta tasas de error fuera del conjunto de prueba patent-disjoint utilizado.
- Limitaciones de contexto o idioma: el adaptador esta restringido al ingles y las tags solo declaran en; no se publica longitud de contexto del modelo base.
- Alcance legal acotado: la propia model card excluye la evaluacion de §112(a) descripcion escrita, la construccion de reivindicacion y las combinaciones §103; el modelo no es una opinion de patentabilidad ni una opinion de libertad de operacion.
- Licencia Apache 2.0: permite uso comercial del adaptador; el modelo base Qwen/Qwen3.5-4B tiene su propia licencia, que debe verificarse antes de produccion.
- Aviso no legal: la model card incluye una advertencia explicita de que el modelo no constituye asesoramiento legal ni crea relacion abogado-cliente; las salidas deben revisarse por un abogado o agente de patentes registrado ante la USPTO.
- Dependencia del parser simbolico: la ganancia principal frente al modelo base proviene del bloque [COMPUTED_USPTO_112_FORMAL_FACTS]; sin el, la precision cae al 10,00 % segun el ablation.
- Remoto: el adaptador ha publicado con 0 descargas y 0 likes en la fecha de consulta, sin comunidad que reporte incidencias en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-LoRA
- Dataset de evaluacion: https://huggingface.co/datasets/Chargezen/PatentClaimLintBench-2027
- Variante MLX 4-bit: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-MLX-4bit
- Variante GGUF: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-GGUF
- Modelo companero ONNX: https://huggingface.co/Chargezen/Chargezen-ClaimScope-12M-ONNX
- Demo WASM: https://huggingface.co/spaces/Chargezen/USPTO-Patent-Claim-112-Linter-and-PriorArt-Mapper
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Corpus USPTO: https://huggingface.co/datasets/baber/USPTO
- Corpus BIGPATENT: https://huggingface.co/datasets/NortheasternUniversity/big_patent
