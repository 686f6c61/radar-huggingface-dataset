# BunkerOfficial/Fern-LS2

## Resumen

Fern-LS2 ("Fern Looping System 2") es un modelo de verificacion de memoria y recuperacion de evidencia desarrollado por BunkerOfficial, construido como un fine-tuning de ByteDance/Ouro-1.4B, un transformer con mecanismo de bucle (looped transformer) de 1.4B de parametros. El modelo actua como verificador de Tier-1 dentro del sistema Fern (`fern-memory`), un harness de memoria local para agentes de codigo. Su tarea principal no es generar texto libre, sino seguir hechos multi-salto a traves de codebases, documentos y sesiones previas de agentes indexadas, citar los pasajes exactos que respaldan una respuesta y devolver `UNKNOWN` cuando el archivo no contiene evidencia suficiente.

La relevancia de Fern-LS2 radica en su combinacion de tres propiedades poco frecuentes en modelos de este tamano: adaptadores LoRA por bucle (rank=12, 4 bucles) sobre las proyecciones q/v/o/gate/up/down, cabezas de memoria especializadas (d_fast=512, d_slow=256, choice, span, status, multi-evidence y halt con parada optima) y una abstenccion calibrada mediante `unk_bias`. Frente a Fern-LS1, mejora notablemente en consultas parafraseadas (40/48 frente a 26/48) y en resolucion de conflictos multi-salto sobre archivos largos (44% a 262k tokens frente a 38%), manteniendo una tasa de rechazo del 91.7% en preguntas sin respuesta.

El modelo se distribuye como un unico fichero `Fern-LS2.safetensors` de aproximadamente 2.8 GB (sin pickle), con licencia Apache-2.0, y se integra en el flujo de trabajo mediante el paquete `fern-memory` publicado en PyPI. Su ventana de contexto efectiva se evalua hasta 262k tokens en los benchmarks del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer (backbone ByteDance/Ouro-1.4B) con LoRA por bucle y cabezas de memoria |
| Parametros totales | 1.4B (backbone Ouro-1.4B) mas adaptadores LoRA y cabezas de memoria |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Evaluado hasta 262k tokens en benchmarks del autor; longitud nativa no disponible |
| Tipos de cuantizacion | no disponible (el checkpoint distribuido es safetensors; se menciona un fallback FP8 de ~1.6 GB en Fern-LS1) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (`Fern-LS2.safetensors` + `config.json`, sin pickle) |

## Arquitectura y entrenamiento

Fern-LS2 parte de ByteDance/Ouro-1.4B (commit fijado `574fa66cb8bf5abdc979642d01cf2b79b16bfab1`), un modelo de 1.4B de parametros con arquitectura de transformer en bucle, en el que las capas se reutilizan varias veces antes de producir la salida. Sobre ese backbone, el autor anade adaptadores LoRA por bucle (`rank=12`, `num_loops=4`) aplicados a las proyecciones `q/v/o/gate/up/down`, de modo que cada iteracion del bucle dispone de su propio conjunto de pesos adaptados. Ademas, se incorporan cabezas de memoria especificas: `d_fast=512`, `d_slow=256`, cabeza de eleccion (choice), de span, de estado (status), de multi-evidencia y una cabeza de parada con criterio de parada optima y sesgo de desconocimiento calibrado (`unk_bias`).

El entrenamiento se orienta a una tarea de verificacion con abstenccion: el modelo debe localizar uno o varios pasajes que respalden una afirmacion, citarlos de forma exacta y decidir cuando la evidencia es insuficiente. Los benchmarks del autor se ejecutan sobre el checkpoint calibrado de 4 bucles, emparejado con un sistema de recuperacion hibrido (denso + lexico), lo que indica que el modelo no opera aislado sino como verificador dentro de un pipeline de retrieval. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Verificacion de hechos multi-salto sobre archivos indexados de codigo, documentos y sesiones previas de agentes.
- Citacion de pasajes exactos que respaldan la respuesta (citation grounding).
- Abstenccion calibrada: devuelve `UNKNOWN` cuando el archivo carece de evidencia (11/12 rechazos correctos en la sonda de abstenccion).
- Resolucion de conflictos temporales: los hechos mas recientes sobrescriben a los antiguos (42/48 en la sonda de sobrescritura temporal).
- Manejo de consultas parafraseadas: 40/48 correctas y citadas en la sonda de parafraseo de 41k tokens.
- Razonamiento multi-evidencia: recuperacion de dos hechos en 34/48 en la sonda principal de 2 saltos.
- Parada optima (optimal-stopping halt head) para decidir cuando dejar de iterar el bucle.
- Soporte de contexto largo: evaluado hasta 262k tokens.
- Integracion con MCP (Model Context Protocol) a traves del harness `fern-memory`.
- Capacidad de generacion libre de texto: no es el objetivo principal; el modelo esta especializado en verificacion y QA extractivo.

## Casos de uso

- Verificacion de respuestas de agentes de codigo: Fern-LS2 actua como Tier-1 verifier en `fern-memory`; antes de que un agente responda sobre el estado del repositorio, el modelo comprueba la afirmacion contra el archivo indexado y cita el pasaje exacto, reduciendo alucinaciones en tareas de mantenimiento.
- Recuperacion de hechos en codebases grandes: con evaluacion hasta 262k tokens, el modelo puede seguir cadenas de dependencias entre ficheros y funciones (por ejemplo, "que modulo define la configuracion que consume este endpoint") citando las lineas relevantes.
- Memoria persistente entre sesiones de agente: al indexar transcripciones de sesiones anteriores, Fern-LS2 resuelve preguntas del tipo "que decision tomamos sobre la migracion de base de datos" y devuelve la cita de la sesion concreta.
- Auditoria y trazabilidad documental: en flujos de compliance o revision de contratos, el modelo localiza el pasaje que respalda una clausula y lo cita, permitiendo que un humano valide la fuente.
- Resolucion de conflictos de informacion: cuando dos documentos del archivo contradicen un hecho (por ejemplo, una version antigua y otra nueva de una politica), la sonda de sobrescritura temporal (42/48) muestra que el modelo prioriza el hecho mas reciente.
- Atencion al cliente con base de conocimiento: el modelo puede responder consultas parafraseadas sobre documentacion interna (40/48 en la sonda de parafraseo) y abstenerse cuando la base no cubre la pregunta (91.7% de rechazo correcto), evitando respuestas inventadas.
- Agentes MCP en local: al integrarse via `fern-memory` y el protocolo MCP, el modelo puede servir como memoria de un agente que opera en la maquina del desarrollador sin enviar datos a la nube, con un checkpoint de 2.8 GB.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el checkpoint calibrado de 4 bucles, emparejado con recuperacion hibrida densa + lexica. Cada celda de la tabla de conflict resolution cubre 50 preguntas por longitud de archivo.

### MemoryAgentBench conflict resolution

| Longitud del archivo | Precision single-hop | Precision multi-hop |
|---|---:|---:|
| 6k tokens | 94% (47/50) | 68% (34/50) |
| 32k tokens | 94% (47/50) | 58% (29/50) |
| 64k tokens | 92% (46/50) | 52% (26/50) |
| 262k tokens | 90% (45/50) | 44% (22/50) |
| **Media** | **92.5%** | **55.5%** |

### Sondas de citacion, sobrescritura temporal, parafraseo y abstenccion

| Evaluacion | Resultado (4 pasadas) |
|---|---|
| Sonda de citacion multi-salto parafraseada (41k tokens) | 40/48 (83.3%) correctas y citadas (frente a 26/48 en Fern-LS1) |
| Sonda de sobrescritura temporal (41k tokens) | 42/48 (87.5%) correctas y citadas |
| Sonda principal de citacion 2-hop (41k tokens) | 32/48 correctas y citadas (ambos hechos recuperados en 34/48) |
| Sonda de abstenccion | 11/12 (91.7%) sin respuesta rechazadas; 12/12 (100.0%) con respuesta retenidas |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors ocupa aproximadamente 2.8 GB en disco; en precision completa (fp16/bf16) el modelo de 1.4B requiere del orden de 3-4 GB de VRAM, mas overhead de contexto KV para ventanas largas (hasta 262k tokens en evaluacion, lo que puede incrementar sustancialmente el consumo).
- El autor menciona un fallback FP8 de aproximadamente 1.6 GB en Fern-LS1 (`FERN_VERIFIER=ls1`), pero no detalla cuantizaciones para Fern-LS2.
- GPU recomendadas: no disponibles de forma explicita; por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8-12 GB de VRAM para contextos moderados.
- Opciones de despliegue: `fern-memory` (PyPI) como harness principal, con descarga automatica del checkpoint; descarga manual via `hf download` y variable de entorno `FERN_LS2_CKPT`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Fern-LS2 | 1.4B (backbone Ouro-1.4B) | Hasta 262k tokens evaluados | Verificador de memoria con citacion y abstenccion | Apache-2.0 | Hugging Face + `fern-memory` (PyPI) |
| Fern-LS1 | ~1.6 GB en FP8 | No disponible | Version anterior del mismo sistema; fallback de menor VRAM | Apache-2.0 | Hugging Face |
| Fern-LS3 | No disponible | No disponible | Iteracion mas reciente con harness para bases de conocimiento | No disponible | Hugging Face |
| ByteDance/Ouro-1.4B | 1.4B | No disponible | Backbone looped transformer base | No disponible | Hugging Face |

Fern-LS2 supera a Fern-LS1 en parafraseo (40/48 frente a 26/48) y en multi-hop a 262k tokens (44% frente a 38%). Fern-LS3 se presenta como la iteracion mas reciente, pero no se detallan sus especificaciones en la informacion disponible.

## Limitaciones y advertencias

- El modelo solo esta entrenado y evaluado en ingles (`en`); no hay soporte multilingue documentado.
- La precision multi-hop cae con la longitud del archivo: del 68% a 6k tokens al 44% a 262k tokens, por lo que en archivos muy largos la fiabilidad de cadenas de varios saltos es limitada.
- La sonda principal de citacion 2-hop obtiene 32/48 correctas y citadas, lo que indica que en un tercio de los casos la respuesta o la cita no son correctas.
- Riesgo de alucinacion mitigado pero no eliminado: la abstenccion rechaza 11/12 preguntas sin respuesta, pero 1/12 se responde incorrectamente.
- Dependencia de un sistema de retrieval hibrido (denso + lexico) y del harness `fern-memory`; los resultados publicados no se obtienen con el modelo aislado.
- La carga del modelo base Ouro-1.4B requiere codigo remoto; el autor indica que `FERN_TRUST_REMOTE_CODE=0` desactiva la carga, lo que puede impedir su uso en entornos restringidos.
- El checkpoint ocupa 2.8 GB y el contexto largo hasta 262k tokens puede consumir VRAM adicional por la cache KV; no se documentan cuantizaciones oficiales para Fern-LS2.
- No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K), lo que dificulta comparar su rendimiento general frente a modelos de proposito general.
- El proyecto tiene un numero muy bajo de descargas (52) y likes (2), lo que sugiere un ecosistema pequeno y poca validacion externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BunkerOfficial/Fern-LS2
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B
- Fern-LS1: https://huggingface.co/BunkerOfficial/Fern-LS1
- Fern-LS3: https://huggingface.co/BunkerOfficial/Fern-LS3
- Sitio del proyecto Fern: https://www.coelfern.com
- Paquete `fern-memory` en PyPI: https://pypi.org/project/fern-memory/
