# Chargezen/Chargezen-PatentClaim-Lint-4B-GGUF

## Resumen

Chargezen-PatentClaim-Lint-4B-GGUF es un modelo de generacion de texto de 4.205.751.296 parametros (Qwen/Qwen3.5-4B como base) ajustado mediante LoRA y exportado a GGUF para auditar reivindicaciones de patentes estadounidenses frente a defectos formales de la seccion 112 de la ley de patentes (35 U.S.C. §112) y a solapamientos lexicos de novedad (§102). Lo desarrolla Chargezen y esta orientado a redes de I+D con air-gap que necesitan ejecutar la inferencia en local con Ollama o llama.cpp sin enviar borradores de reivindicaciones a servidores externos.

El modelo incorpora un post-entrenamiento sobre 480 auditorias de reivindicaciones del corpus USPTO, disjuntas por patente, y produce salidas JSON verificables. Segun la model card, la combinacion del adaptador LoRA y el hook de hechos formales precalculados (`[COMPUTED_USPTO_112_FORMAL_FACTS]`) eleva la precision conjunta en cuatro campos del 10,00 % al 98,33 % en un conjunto de evaluacion de 60 reivindicaciones disjuntas.

Su relevancia es practica: distribuye dos cuantizaciones verificadas con digest SHA-256 (`Q4_K_M` de 2.614,3 MB y `Q8_0` de 4.274,8 MB), corrige la corrupcion de pesos RMSNorm y Conv1D que produce exportar directamente desde MLX y se lanza con un unico comando de Ollama. Es una herramienta de linting formal, no asesoramiento legal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.5-4B; sin detalles adicionales del autor) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (2.614,3 MB, recomendada) y Q8_0 (4.274,8 MB, casi sin perdida) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no publicado; el adaptador LoRA se fusiona y despu传媒s se cuantiza) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ajusta mediante LoRA sobre 480 auditorias de reivindicaciones del USPTO disjuntas por patente. El adaptador se fusiona y se de-cuantiza a un checkpoint autonomous en bfloat16, y antes de la conversion a GGUF se aplica una rutina de des-sanitizacion (`unsanitize_mlx_for_hf_gguf`) que resta 1,0 a 81 vectores RMSNorm y transpone 24 tensores de convolucion 1D para restaurar el layout exacto de Hugging Face.

La pipeline posterior incluye conversion a F16 GGUF, cuantizacion con `llama-quantize` a Q4_K_M y Q8_0, y verificacion dual con `llama-simple` tanto de retencion de conocimiento general (prueba con la respuesta "Paris") como de produccion JSON de dominio. Los datos de entrenamiento y evaluacion provienen de dos corpus: USPTO Public Domain (CC0-1.0, 1549 filas, via `baber/USPTO`) y BIGPATENT (CC-BY-4.0, 262 filas, `NortheasternUniversity/big_patent`), con variantes de auditoria para §112(b), MPEP §608.01(m), §112(d) y §102 (anticipacion lexical) agrupadas por identificador de registro de patente.

## Capacidades

- Generacion de texto en ingles orientada a auditoria formal de reivindicaciones de patente.
- Cumplimiento de §112(b) (claridad y antecedente), MPEP §608.01(m) (formato), §112(d) (dependencias) y deteccion lexica de §102 (anticipacion).
- Produccion estructurada en JSON con esquema valido (100 % en el conjunto de evaluacion de la model card).
- Razonamiento multi-paso sobre defectos de reivindicacion: conteo exacto de errores de antecedente y comprobaciones de oraciones individuales usando `[COMPUTED_USPTO_112_FORMAL_FACTS]` precalculado.
- Recuperacion de conocimiento general (verificada en la exportacion con la pregunta de "Paris").
- Compatibilidad con tool calling / function calling: no disponible.
- Modo de pensamiento (etiquetas think): no disponible en la model card.
- Capacidades de vision, audio o multimodal: no disponibles.
- Capacidades multilingues: solo ingles segun el metadato `language: en`.

## Casos de uso

- Auditoria provisional de borradores antes de redactar una respuesta a una Office Action: el modelo detecta de forma automatica faltas de antecedente, dependencias mal referenciadas y uso de "said" sin antecedente, permitiendo al abogado priorizar el trabajo sin bucear en la reivindicacion completa.
- Revision de reivindicaciones en un buzon de I+D con air-gap: al ejecutarse con `ollama run` o `llama-cli` sobre una estacion Linux, Windows o macOS, evita enviar borradores no publicados a APIs externas de terceros.
- Triaje de solapamiento lexical §102 frente a referencias cercanas: los campos JSON que produce el modelo senalan coincidencias de terminos con el texto de referencia para que un examinador humano confirme la anticipacion.
- Generacion de formularios de reporte internos para equipos de gestion de propiedad intelectual: el 100 % de validez de esquema JSON permite consumir la salida de forma programatica sin parsers ad-hoc.
- Pre-lint en un pipeline CI de documentacion tecnica de patentes: al correr en local con la cuantizacion Q4_K_M (2,6 GB), se puede invocar desde un job que revise las reivindicaciones anadidas en una pull request antes del envio al registro.
- Formacion interna de abogados junior: el modelo explica en JSON por que una clausula viola §112(b) o §608.01(m), sirviendo como primera pasada autoasistida antes de la revision por un agente registrado del USPTO.
- Prototipado de asistentes de redaccion de reivindicaciones: su salida estructurada se puede encadenar con otros modelos para proponer reescrituras, manteniendo las restricciones formales como check.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a una ablacion a tres bandas sobre un conjunto de 60 reivindicaciones disjuntas por patente, con temperatura `0.0`.

| Brazo | Esquema JSON valido | Precision conjunta 4 campos | Lift vs. brazo A (IC 95 % bootstrap) | McNemar exacto p |
|---|---:|---:|---:|---:|
| A: Qwen/Qwen3.5-4B sin adaptar, reivindicacion cruda sin hook formal | 100,00 % | 10,00 % | — | — |
| B: Qwen/Qwen3.5-4B sin adaptar + `[COMPUTED_USPTO_112_FORMAL_FACTS]` | 100,00 % | 95,00 % | +85,00 pp | — |
| C: Chargezen-PatentClaim-Lint-4B LoRA + `[COMPUTED_USPTO_112_FORMAL_FACTS]` | 100,00 % | 98,33 % | +88,33 pp (`[+80,00 %, +96,67 %]`) | 2,220e-16 |

Comparativa entre brazo B y brazo C (ganancia del post-entrenamiento LoRA sobre el parser formal): +3,33 pp, IC 95 % `[-3,33 %, +10,00 %]`, McNemar exacto `p = 6,250e-01`.

No se han publicado resultados de benchmarks generales (MMLU, GSM8K, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,6 GB en Q4_K_M y 4,3 GB en Q8_0 para los pesos, mas overhead de contexto y de la KV cache (no publicado).
- GPU recomendadas: no disponibles de forma explicita. Por tamano y cuantizacion, cualquier GPU consumer moderna con 6-8 GB de VRAM (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB, RTX 4070 12 GB) es suficiente para Q4_K_M; Q8_0 encaja con comodidad en 8 GB en adelante. GPUs de centro de datos (A100, H100) no son necesarias pero pueden utilizarse.
- Despliegue: Ollama (un solo comando `ollama run hf.co/Chargezen/Chargezen-PatentClaim-Lint-4B-GGUF:Q4_K_M`) y llama.cpp (`llama-cli`). Tambien es compatible con endpoints de inferencia estandar segun el metadato `endpoints_compatible`. No hay soporte documentado de vLLM o TGI especificamente para el GGUF.
- Latencia y throughput: no disponibles. El autor menciona haber ejecutado la inferencia localmente en estaciones Linux, Windows y macOS, pero no publica numeros.

## Comparativa con modelos similares

La informacion disponible no identifica modelos de linting de reivindicaciones de patentes comparables de forma directa. Como referencia al modelo base y a herramientas de la misma casa, se puede comparar con:

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Chargezen-PatentClaim-Lint-4B-GGUF | 4.205.751.296 | No disponible | Linting §112 / §102 en JSON | Apache 2.0 | GGUF (Q4_K_M, Q8_0) en Hub |
| Qwen/Qwen3.5-4B (base) | ~4B (no detallado) | No disponible | Proposito general | No indicada en la informacion | Hugging Face |
| Chargezen-ClaimScope-12M-ONNX | No disponible | No disponible | Mencionado como herramienta auxiliar de linting | No indicada | ONNX segun la model card |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos; el modelo esta entrenado solo con corpus de patentes de EE. UU. (USPTO) y BIGPATENT, por lo que puede presentar sesgos propios de ese dominio y de esas fuentes.
- Riesgo de alucinacion: aunque las salidas son JSON validas en el 100 % de los casos evaluados, la validez de esquema no garantiza la correccion semantica. El autor recomienda revisar manualmente los dictamenes.
- Dependencia de un hook externo: las cifras de precision alta (98,33 %) se obtienen junto con `[COMPUTED_USPTO_112_FORMAL_FACTS]` precalculado mediante `facts_hook.py` o el Space de Chargezen. Sin ese hook, la precision baja al 10 %. No se ha publicado el rendimiento del modelo LoRA solo, sin hook.
- Idioma: solo ingles. La model card declara `language: en`; no hay validacion de rendimiento en otros idiomas.
- Contexto: no se especifica la longitud de contexto soportada. Para reivindicaciones largas o patentes completas puede requerir truncado o segmentacion.
- Restricciones de licencia: pesos bajo Apache 2.0, con la atribucion correspondiente a los corpus de origen (CC0-1.0 para USPTO y CC-BY-4.0 para BIGPATENT). Las salidas no constituyen asesoramiento legal, opinion de patentabilidad ni libertad de operacion, y no crean relacion abogado-cliente. Las reivindicaciones y respuestas a Office Action deben revisarse por un abogado o agente registrado del USPTO.
- Advertencia de produccion: la model card indica que formal §112 linting es una ayuda de ingenieria y no asesoramiento legal. El repo pesa 7,2 GB por incluir las dos cuantizaciones, por lo que conviene descargar solo la variante necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-GGUF
- Repositorio base del adaptador LoRA: https://huggingface.co/Chargezen/Chargezen-PatentClaim-Lint-4B-LoRA
- Space de linting §112 y mapeo de prior art: https://huggingface.co/spaces/Chargezen/USPTO-Patent-Claim-112-Linter-and-PriorArt-Mapper
- Blog tecnico (walkthrough con MLX y MacBook): https://chargezen.com/blog/uspto-patent-claim-112-linter-macbook-mlx
- Espacio de trabajo Chargezen con egress cero: https://chargezen.com/one
- Corpus USPTO (CC0-1.0): https://huggingface.co/datasets/baber/USPTO
- Corpus BIGPATENT (CC-BY-4.0): https://huggingface.co/datasets/NortheasternUniversity/big_patent
