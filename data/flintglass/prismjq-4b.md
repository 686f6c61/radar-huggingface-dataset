# flintglass/PrismJQ-4B

## Resumen

PrismJQ-4B es un adaptador LoRA de PEFT desarrollado por flintglass (denominado internamente "Wave 55") que especializa el modelo base Qwen/Qwen3.5-4B en la generación de filtros `jq 1.7` para transformación de JSON y tuberías de datos. El objetivo es convertir un modelo de propósito general de 4B en un especialista fiable de transformación JSON orientada a DevOps, CLI y automatización de pipelines, un dominio donde los modelos generalistas fallan con frecuencia por errores de sintaxis o semántica en filtros.

El adaptador se entrenó sobre el corpus sintético `flintglass/PrismJQ-Hard-Corpus` (3.200 ejemplos de entrenamiento, 300 de validación y 500 de test reservado), con verificación en vivo mediante `jq-1.7.1` sobre entradas JSON visibles y cargas adversarias ocultas (nulos, claves opcionales ausentes, arrays vacíos, empates y IDs duplicados). En el test reservado de 500 casos, el modelo pasa del 3,00% de Pass@1 del base idéntico al 18,80%, con una tasa de ejecución limpia del 84,4% y una reducción del 38,7% en tokens de salida medios.

Su relevancia radica en que un adaptador de 4B supera en precisión a modelos mucho mayores (27B, 31B, 35B-A3B y 120B) en esta tarea concreta, lo que lo hace desplegable en hardware de consumo. El repositorio distribuye únicamente el adaptador LoRA en `adapter_model.safetensors`; para inferencia autónoma se ofrece un GGUF `Q4_K_M` separado de 2,55 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT sobre transformer Qwen/Qwen3.5-4B |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; tamano del repo 8,6 GB) |
| Parametros activos | No aplica (no es MoE; el basemodel si podria serlo segun nomenclatura del autor, pero no se especifica) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador PEFT sin cuantizar; GGUF `Q4_K_M` disponible en repositorio separado (2,55 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `adapter_model.safetensors` (PEFT); GGUF en `flintglass/PrismJQ-4B-GGUF` |

## Arquitectura y entrenamiento

El modelo es un fine-tuning mediante LoRA (PEFT) sobre Qwen/Qwen3.5-4B, que actua como base congelada. El adaptador se entrenó sobre el dataset sintético `flintglass/PrismJQ-Hard-Corpus`, generado con `google/gemma-4-26b-a4b-it` y validado en vivo contra `jq-1.7.1`. Cada ejemplo consta de un filtro `jq` y su verificación sobre entradas visibles y cargas ocultas adversarias con nulos, claves opcionales ausentes, arrays vacíos, empates y duplicados de ID.

La seleccion de checkpoint fue estricta sobre validacion, con `best_epoch=2`. No se mencionan fases de RLHF, DPO ni innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) propias del adaptador. El foco del entrenamiento es single-filter: transformaciones JSON autocontenidas, sin cubrir `--stream` sobre NDJSON multi-GB ni modulos externos de `jq`.

## Capacidades

- Generacion de filtros `jq 1.7` para transformacion de JSON.
- Ejecucion correcta sobre entradas visibles y cargas ocultas con casos limite (nulos, arrays vacios, claves ausentes, IDs duplicados, empates).
- Reduccion de verbosidad en la salida (262 tokens medios frente a 427,6 del base).
- Soporte de cargas JSON dentro de flujos DevOps, CLI y procesamiento de datos.
- Capacidades multilingues limitadas: solo se documenta ingles.
- No se documentan tool calling, function calling, uso como agente, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Normalizacion de respuestas de APIs: el adaptador genera filtros `jq` que aplanan, renombran o filtran claves de un payload JSON, útil para pipelines que consumen APIs heterogeneas.
- Automatizacion en pipelines CI/CD: integrado en scripts que validan o transforman artefactos JSON (manifiestos, configuraciones) antes de desplegar; la tasa de ejecucion limpia del 84,4% reduce reintentos.
- Procesamiento de logs estructurados en formato JSON: filtros para extraer campos, agrupar por ID y aplicar condiciones; la baja verbosidad (262 tokens medios) acelera el pipeline.
- Generacion asistida de `jq` en entornos shell: un operador describe la transformacion en lenguaje natural y el adaptador devuelve el filtro, reduciendo la curva de aprendizaje de `jq`.
- Migracion y reformateo de datos entre esquemas: convertir colecciones JSON con valores nulos, arrays vacios y claves opcionales a un esquema destino, dominio expresamente entrenado.
- Validacion y limpieza de datasets antes de un ETL: filtros que descartan registros con IDs duplicados o campos faltantes y emiten un subconjunto limpio.
- Inferencia local en estaciones de trabajo: al ser un adaptador de 4B con GGUF Q4_K_M de 2,55 GB, encaja en entornos sin GPU de datacenter para tareas de transformacion repetitiva.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre `hard_test` (`n=500`), comparando base identico frente al adaptador entrenado y otros modelos:

| Modelo | All-JQ Pass@1 | Exec Rate | Visible Pass | Hidden Pass | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| flintglass/PrismJQ-4B (4B) | 18,80% | 84,4% | 32,0% | 18,8% | 262,0 |
| Qwen3.8-27B | 13,20% | 66,8% | 28,0% | 13,2% | 401,3 |
| DeepSeek-V3.2 | 11,80% | 50,6% | 21,6% | 11,8% | 226,4 |
| Qwen3.6-35B-A3B | 11,60% | 57,4% | 21,8% | 11,6% | 465,2 |
| Gemma-4-31B-IT | 11,40% | 50,8% | 22,6% | 11,4% | 324,7 |
| GPT-OSS-120B | 7,00% | 26,2% | 15,4% | 7,0% | 1795,9 |
| Base identico (Qwen/Qwen3.5-4B) | 3,00% | 22,0% | 5,2% | 3,0% | 427,6 |

Mejora del adaptador frente al base identico: +15,80 puntos de Pass@1, tasa de ejecucion del 22,0% al 84,4% y -38,7% en tokens de salida medios. No se publican resultados de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- No se incluyen cifras oficiales de VRAM en la informacion disponible; los pesos del adaptador requieren cargar el base Qwen/Qwen3.5-4B (no se detalla su tamano en pesos).
- El GGUF separado `flintglass/PrismJQ-4B-GGUF` ocupa 2,55 GB en cuantizacion `Q4_K_M`, lo que permite ejecucion autonoma en GPU de consumo.
- GPU de datacenter: el armado con base completo es compatible con A100/H100, aunque los requisitos exactos no estan documentados.
- GPU de consumo: el GGUF Q4_K_M esta pensado para `llama.cpp`/Ollama; encaja en GPUs de 8-12 GB con margen para KV cache, siempre que el contexto no sea muy extendido (longitud de contexto no disponible).
- Opciones de despliegue: `llama.cpp` y Ollama para el GGUF; PEFT + Transformers (`PeftModel.from_pretrained`) para el adaptador.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Pass@1 All-JQ | Exec Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flintglass/PrismJQ-4B | Adaptador LoRA sobre base 4B | 18,80% | 84,4% | Apache-2.0 | HF (adaptador + GGUF) |
| Qwen3.8-27B | 27B | 13,20% | 66,8% | No disponible | No disponible |
| DeepSeek-V3.2 | No disponible | 11,80% | 50,6% | No disponible | No disponible |
| Qwen3.6-35B-A3B | 35B (A3B MoE) | 11,60% | 57,4% | No disponible | No disponible |
| Gemma-4-31B-IT | 31B | 11,40% | 50,8% | No disponible | No disponible |
| GPT-OSS-120B | 120B | 7,00% | 26,2% | No disponible | No disponible |
| Qwen/Qwen3.5-4B (base) | 4B | 3,00% | 22,0% | Apache-2.0 (base) | HF |

La comparativa se limita al benchmark de la tarea `jq` del autor; no hay datos de MMLU, HumanEval o GSM8K para alinear modelos de proposito general.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos concretos; al entrenarse con corpus sintetico generado por gemma-4-26b-a4b-it, el adaptador hereda el sesgo distribucional de ese generador y de la distribucion del corpus.
- Alucinacion: al ser un especialista en `jq`, puede emitir filtros sintacticamente plausibles pero semanticamente erroneos; la tasa de exito real del 18,80% indica que en la mayoria de casos aun no genera un filtro ejecutable correcto.
- Cobertura limitada: solo se evalua single-filter sin `--stream` multi-GB NDJSON ni modulos externos de `jq`, explicitamente fuera de la distribucion de evaluacion.
- Idioma: solo se documenta ingles.
- Contexto: la longitud de contexto no esta disponible; conviene verificar en el modelo base antes de usos con entradas muy largas.
- Licencia: Apache-2.0 en el adaptador; verificar compatibilidad de la licencia de Qwen/Qwen3.5-4B para uso comercial conjunto.
- Recuento de parametros del repositorio no verificado: no inferir VRAM a partir del tamano del repo.
- Uso en produccion: la tasa de ejecucion limpia del 84,4% exige validacion previa del filtro generado antes de aplicarlo sobre datos reales.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/flintglass/PrismJQ-4B
- GGUF Q4_K_M: https://huggingface.co/flintglass/PrismJQ-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: `flintglass/PrismJQ-Hard-Corpus` (referenciado en la model card; no se proporciona URL)
