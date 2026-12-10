# Coldstack/json-repair-v1-9b

## Resumen

`Coldstack/json-repair-v1-9b` es un adaptador LoRA en formato GGUF de 64,5 MB, publicado bajo licencia Apache-2.0, que se aplica sobre el modelo base `Qwen/Qwen3.5-9B`. No es un modelo autónomo: es un «cartucho» (ColdCartridge) que se carga junto al modelo base en `llama-server` mediante el flag `--lora` y cuya única función es reparar payloads JSON malformados, truncados, doblemente codificados o envueltos en markdown, forzando la salida a un JSON válido según RFC 8259 y conforme a un JSON Schema proporcionado por el usuario.

El problema que resuelve es muy concreto: en pipelines de extracción de datos, los LLM generan con frecuencia JSON inválido (comas finales, sintaxis tipo Python, texto conversacional alrededor del objeto, truncamientos por límite de tokens). Este adaptador convierte esa salida defectuosa en JSON estricto sin inventar valores, sin preámbulo y sin bucles de razonamiento. Es relevante por su tamaño mínimo (64,5 MB frente a los ~9B del base) y porque funciona con la configuración por defecto de `llama-server`, sin necesidad de desactivar el modo razonamiento ni de system prompt.

Técnicamente es un adaptador de rango 16 y alpha 32, con 32.243.712 parámetros entrenables, entrenado con QLoRA en dos etapas (SFT + DPO) sobre el modelo base Qwen3.5-9B. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-10.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, rango 16, alpha 32) sobre transformer Qwen3.5-9B |
| Parametros totales | 32.243.712 (adaptador); el modelo base Qwen3.5-9B no se distribuye en este repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en el adaptador; el ejemplo de despliegue usa `-c 4096` sobre el base |
| Tipos de cuantizacion | Adaptador en GGUF; el base se usa en Q4_K_M en los ejemplos y evaluaciones |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (`commercial_safe: true` segun el autor) |
| Formato de pesos | GGUF (`json-repair-v1-9b.adapter.gguf`, 304 tensores) y bundle firmado `.cold.tar.gz` |

## Arquitectura y entrenamiento

El adaptador se monta sobre `Qwen/Qwen3.5-9B` (SHA-256 del base fijado por el autor: `03b74727a860a56338e042c4420bb3f04b2fec5734175f4cb9fa853daf52b7e8`). El entrenamiento es un QLoRA en 4 bits con rango 16 y alpha 32, en dos etapas: primero SFT (150 pasos, `best_step=150`, `dev_nll` de 0,15239 a 0,00018, 690 s) y después DPO (40 pasos, `beta=2.0`, `lr=1.2e-5`, `dev_dpo_acc` 100 %, 546,5 s), todo en formato de chat de doble modo (con y sin modo razonamiento).

El dataset es sintético y Apache-2.0: 300 pares de entrenamiento SFT y 32 de desarrollo, más 160 pares DPO y 24 de desarrollo, con 230.424 tokens de entrenamiento y 0 truncados, cubriendo seis clases de fallo (sintaxis tipo Python y comas finales, markdown y doble codificación, coerción de tipos contra schema, mapeo de claves sin invención, arrays anidados con texto escapado y recuperación de streams truncados). La innovación destacable no es arquitectónica sino de comportamiento: el adaptador suprime el modo razonamiento del base por defecto, de modo que la salida es JSON crudo inmediato sin etiquetas think ni texto conversacional.

## Capacidades

- Reparación de JSON malformado: comas finales, comillas simples, sintaxis tipo Python (diccionarios con `None`/`True`), claves sin comillas y objetos envueltos en markdown.
- Coerción de tipos contra un JSON Schema proporcionado: convierte cadenas numéricas a números, normaliza booleanos y ajusta estructuras anidadas.
- Recuperación de streams truncados: cierra objetos y arrays cortados a mitad de valor (categoría más difícil, 5/7 en la evaluación del autor).
- Mapeo de claves sin invención de valores: renombra claves al esquema objetivo sin fabricar datos.
- Descodificación de payloads doblemente codificados (JSON dentro de string JSON).
- Salida estricta: JSON RFC 8259 sin fences de markdown, sin preámbulo de chat y sin etiquetas think.
- Funciona con `llama-server` por defecto, sin `--reasoning off` y con system prompt vacío.
- No soporta tool calling, agentes, visión ni audio: es un adaptador especializado en una única tarea.
- Multilingüe: no; declarado únicamente para inglés.

## Casos de uso

- Limpieza de salidas LLM en pipelines de extracción: se envía el JSON roto junto al schema objetivo y el adaptador devuelve un objeto válido listo para insertar en base de datos, eliminando la necesidad de parsers tolerantes o reintentos costosos.
- Normalización de respuestas de APIs de terceros: cuando un proveedor devuelve JSON con comas finales o tipos inconsistentes, el adaptador lo coercion a un schema interno antes de la validación.
- Recuperación de streams truncados en producción: si una generación se corta por límite de tokens, el adaptador cierra la estructura y rellena solo lo que puede inferirse del payload, con validación posterior obligatoria.
- Preprocesado en pipelines ETL: conversión de payloads heterogéneos (logs, webhooks, exports) a un esquema canónico antes de cargarlos en el almacén de datos.
- Capa de reparación en agentes y orquestadores: intercalado entre la salida del LLM y el parser de herramientas, reduce fallos de formato en llamadas a funciones que esperan JSON estricto.
- Migración de esquemas: remapeo de claves de un JSON legado al nuevo schema sin inventar valores, útil en integraciones entre sistemas con contratos distintos.
- Evaluación y test de robustez: como baseline ligero para medir la calidad de parsers y validadores propios frente a payloads deliberadamente corruptos.

## Benchmarks y rendimiento

Evaluación del autor sobre 40 tareas de reparación de JSON rotos en dominios no vistos, con un grader determinista de 7 puertas, `temperature=0.0`, `cache_prompt=false` y system prompt vacío, usando `Qwen3.5-9B-Q4_K_M`:

| Modelo y modo | 7 puertas | JSON RFC 8259 válido | Schema estricto válido | Cero valores inventados | Tokens medios | Palabras de razonamiento |
|---|---:|---:|---:|---:|---:|---:|
| `json-repair-v1-9b` (por defecto, sys vacío) | 38/40 (95,0 %) | 40/40 (100 %) | 40/40 (100 %) | 39/40 (97,5 %) | 155,6 | 0 |
| `json-repair-v1-9b` (`--reasoning off`) | 36/40 (90,0 %) | 40/40 (100 %) | 39/40 (97,5 %) | 38/40 (95,0 %) | 152,5 | 0 |
| Qwen3.5-9B stock (`--reasoning off`) | 29/40 (72,5 %) | 40/40 (100 %) | 33/40 (82,5 %) | 32/40 (80,0 %) | 239,6 | 0 |
| Qwen3.5-9B stock (por defecto, sys vacío) | 0/40 (0,0 %) | 0/40 (0,0 %) | 0/40 (0,0 %) | 0/40 (0,0 %) | 768,0 | 12.743 |

Desglose por categoría (7 puertas, adaptador por defecto frente a stock con `--reasoning off`): recuperación de streams truncados 5/7 frente a 1/7; arrays anidados y texto escapado 6/6 frente a 3/6; coerción de tipos 7/7 frente a 6/7; mapeo de claves 6/6 frente a 5/6; sintaxis tipo Python 7/7 en ambos; markdown y doble codificación 7/7 en ambos.

## Requisitos de hardware

- El adaptador ocupa 64,5 MB en disco; el consumo real lo determina el modelo base Qwen3.5-9B.
- VRAM estimada para el base en Q4_K_M: en torno a 6-7 GB, por lo que cabe en GPU de consumo con 8 GB o más (RTX 3060 Ti, 4060 Ti, 4070, 4080, 4090).
- Para el base en FP16 se necesitan aproximadamente 18-20 GB de VRAM (A100 40 GB, H100, L40S, RTX 4090 24 GB).
- Despliegue verificado con `llama-server` y el flag `--lora`; también puede cargarse con llama.cpp. No hay soporte documentado para vLLM ni TGI con este adaptador GGUF.
- El ejemplo del autor fija `-c 4096` de contexto; no se documentan latencias ni throughput medidos.
- Existe un loader propio (`pip install "git+https://github.com/ColdStack-dev/coldstack.git#subdirectory=loader"` y `cold-cartridge try`) que levanta una interfaz web local con el base en Q4_K_M.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Coldstack/json-repair-v1-9b` | LoRA GGUF sobre Qwen3.5-9B | 32,2 M (adaptador) | no disponible (ejemplo a 4096) | Reparación de JSON guiada por schema | Apache-2.0 | Hugging Face, 0 descargas |
| Qwen3.5-9B stock | Modelo base completo | ~9B | no disponible | Propósito general | según el base | Amplia |
| Adaptadores JSON repair genéricos | LoRA sobre modelos varios | variable | variable | Reparación de formato | variable | no disponible en la información consultada |

No se dispone de datos de benchmarks de alternativas específicas de reparación de JSON en la información proporcionada; la única comparación cuantitativa disponible es contra el modelo base stock, recogida en la sección de benchmarks.

## Limitaciones y advertencias

- Diseñado exclusivamente para reparación guiada por schema: requiere que se proporcione un JSON Schema junto al payload roto y produce un único objeto o array JSON.
- La recuperación de streams severamente truncados es la categoría más débil (5/7); conviene ejecutar siempre un validador de JSON Schema local tras la reparación.
- Solo inglés declarado; el rendimiento en payloads con texto en otros idiomas no está documentado.
- Riesgo de invención de valores: la evaluación reporta 39/40 en cero invención, es decir, un fallo en 40 tareas; no debe usarse como única garantía de integridad de datos.
- No soporta tool calling, agentes, visión ni audio; no es un sustituto del modelo base para tareas generales.
- El adaptador está atado a la versión concreta del base (SHA-256 fijado); usar otra revisión de Qwen3.5-9B puede degradar el comportamiento.
- El repositorio presenta 0 descargas y 0 likes, y fue publicado el 2026-12-10: no hay validación independiente de los resultados del autor.
- La licencia Apache-2.0 del adaptador no exime de comprobar la licencia del modelo base Qwen3.5-9B para uso comercial.
- El autor publica un bundle firmado con Ed25519 y un escaneo de seguridad estático limpio; verificar las sumas SHA-256 antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Coldstack/json-repair-v1-9b
- Página del proyecto: https://coldstack.dev
- Loader y repositorio ColdStack: https://github.com/ColdStack-dev/coldstack
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
