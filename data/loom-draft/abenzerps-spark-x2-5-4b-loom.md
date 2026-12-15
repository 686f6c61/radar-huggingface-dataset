# loom-draft/abenzerps-Spark-X2.5-4B-loom

## Resumen

`loom-draft/abenzerps-Spark-X2.5-4B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `abenzerps/Spark-X2.5-4B-GGUF`, en concreto la cuantizacion `Spark-X2.5-4B-Q4_K_M.gguf`. Lo publica el usuario `loom-draft` y se ha generado con la herramienta `loom-port` (solo el generador, sin LLM en el bucle), orientada al runtime Loom sobre GPUs AMD (ROCm/hrx-system). No es un modelo nuevo ni un fine-tune adicional: es un artefacto de portabilidad para servir el modelo base en el stack Loom.

El interes practico esta en el rendimiento medido frente a llama.cpp ROCm en hardware AMD Strix Halo a 85 W: el paquete reporta mejoras de entre +5 % y +36 % en decodificacion y prefill segun contexto, con hasta 66,7 tok/s en decodificacion corta y 1730-2259 tok/s en prefill de documentos de 1k a 32k tokens. Es relevante ahora porque demuestra un camino de despliegue alternativo para modelos GGUF en aceleradores AMD, aunque el runtime es un borrador y no esta integrado aun en versiones publicadas de hrx-loom ni en Lemonade.

El modelo base tiene 4B parametros en cuantizacion Q4_K_M, licencia MIT y una ventana de contexto servida de 40.960 tokens por peticion con concurrencia de 1. La informacion disponible sobre arquitectura interna, datos de entrenamiento e idiomas del modelo base es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 4B en formato GGUF; arquitectura interna no documentada en la informacion proporcionada) |
| Parametros totales | 4B (segun el nombre del modelo base Spark-X2.5-4B) |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la tarjeta del paquete Loom) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint base `Spark-X2.5-4B-Q4_K_M.gguf`); empaquetado como programas `.loom` + `model.json` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |
| Hardware objetivo | AMD Strix Halo (ROCm/hrx-system) |

## Arquitectura y entrenamiento

La informacion proporcionada no documenta la arquitectura interna del modelo base `abenzerps/Spark-X2.5-4B-GGUF`: no se indica si es un transformer denso, MoE, hibrido o SSM, ni el numero de capas, dimensiones de atencion o vocabulario. Tampoco hay datos sobre el corpus de entrenamiento, numero de tokens, composicion del dataset ni si se aplicaron tecnicas de alineacion como RLHF o DPO.

Lo que si describe la tarjeta es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` a partir del GGUF sin modificar, compilados contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime propios de loom-port. El paquete expone un preset con `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed`, que reserva el pool de memoria por adelantado en lugar de crecer de forma elastica. No hay cabezal MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por peticion y hasta 4.096 tokens de salida por defecto.
- Concurrencia de 1 peticion simultanea (sin batching multi-stream en el preset publicado).
- Tool calling / function calling: no determinado en la tarjeta del paquete.
- Razonamiento / modo thinking: no determinado en la tarjeta del paquete.
- Sampling: no determinado.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Decodificacion especulativa: no aplica (sin MTP head ni drafter).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en equipos con APU AMD Strix Halo: el paquete se sirve con `loom-serve` o Lemonade y expone un endpoint OpenAI, por lo que se puede conectar cualquier cliente compatible sin adaptar el codigo. El modelo de 4B en Q4_K_M cabe en memoria unificada y ofrece hasta 40.960 tokens de contexto, adecuado para sesiones de chat largas en local.
- Procesamiento de documentos extensos en local: con 40.960 tokens de contexto y un prefill medido de 1730-2259 tok/s en documentos de 1k a 32k tokens, resulta viable resumir, extraer informacion o responder preguntas sobre informes, contratos o articulos de decenas de miles de tokens en un equipo de escritorio con GPU AMD.
- Evaluacion de rendimiento de runtimes alternativos en AMD: el paquete incluye una comparativa reproducible frente a llama.cpp ROCm (`llamacpp-rocm/b1408`) con metodologia detallada (medianas de 3 sesiones, mismo runner DevLab, mismos prompts), util para equipos que quieran validar Loom como backend de inferencia en sus propias cargas.
- Prototipado de aplicaciones RAG en local: la combinacion de contexto de 40k tokens y API OpenAI permite montar pipelines de recuperacion y generacion sin salir del equipo, usando el modelo como generador final tras recuperar fragmentos de una base documental.
- Inferencia de baja latencia en entornos de desarrollo: 66,7 tok/s en decodificacion con prompt corto y 63,8 tok/s con 2k de contexto permiten iterar sobre prompts y flujos de agente de forma interactiva en una APU de 85 W.
- Banco de pruebas para portabilidad de modelos GGUF: al ser un paquete generado automaticamente con `loom-port`, sirve como referencia para evaluar el proceso de portado de otros GGUF a Loom y comparar fidelidad numerica frente a llama.cpp (pruebas `golden`, `compare`, `kl` descritas en la tarjeta).
- Integracion en pipelines de CI que validen artefactos de despliegue: el paquete incluye `model.json`, `info.json` y comandos reproducibles de `loom-fetch` y `loom-serve`, lo que facilita comprobar que un modelo empaquetado arranca y responde en un runner AMD antes de promoverlo.

## Benchmarks y rendimiento

La tarjeta publica una comparativa de rendimiento frente a llama.cpp ROCm en AMD DevLab Dispatch Strix Halo a 85 W. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decodificacion tok/s, prompt corto | 66,7 | +5 % |
| Decodificacion tok/s, contexto 2k | 63,8 | +15 % |
| Decodificacion tok/s, contexto 32k | 48,0 | +13 % |
| Prefill tok/s, documento 1k | 2237,3 | +36 % |
| Prefill tok/s, documento 2k | 2259,4 | +31 % |
| Prefill tok/s, documento 8k | 2206,4 | +28 % |
| Prefill tok/s, documento 16k | 1992,1 | +24 % |
| Prefill tok/s, documento 32k | 1730,4 | +26 % |
| 4 streams, decodificacion agregada | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplica | no aplica |

Metodologia resumida: comparacion contra llama.cpp ROCm `llamacpp-rocm/b1408` con el mismo GGUF, mismo runner y mismos prompts; Loom con espera activa; medianas de 3 sesiones; sin barrido de ajuste en ninguno de los dos motores; llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Margenes dentro de +-3 % se consideran empate. Roofline no calculado. Medicion del 2026-12-15 en runner X2-LA03-S02-D02, Linux, hrx-loom desde loom-port `40c6eb6cf9` (hrx-system `4804a02`).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo es de 4B en Q4_K_M, lo que en la practica ronda los 2,5-3 GB de pesos, pero la tarjeta no publica cifra de memoria reservada ni del pool fijo.
- GPU recomendadas: AMD Strix Halo (APU con memoria unificada) es el hardware de referencia de las mediciones; no se documentan resultados en NVIDIA ni en GPUs AMD discretas.
- GPU de consumo: el modelo de 4B en Q4_K_M cabe en GPUs de consumo con 6-8 GB de VRAM en teoria, pero el runtime Loom esta orientado a AMD (ROCm/hrx-system) y no hay evidencia de soporte en RTX 4090 u otras.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/abenzerps-Spark-X2.5-4B-loom`) y `loom-serve` via `hrx-loom[hf]==0.3.0`. Importante: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de loom-port con Bazel.
- Latencia y throughput: 66,7 tok/s en decodificacion corta, 63,8 tok/s a 2k y 48,0 tok/s a 32k; prefill entre 1730 y 2259 tok/s segun tamano de documento, medido en Strix Halo a 85 W.
- Notas de configuracion: `completion_spin_ns=4294967295` activa espera activa (consume CPU mientras la GPU trabaja); `--pool_backing=fixed` compromete el pool de memoria por adelantado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-draft/abenzerps-Spark-X2.5-4B-loom | 4B (Q4_K_M) | 40.960 tokens | 66,7 tok/s decodificacion corta en Strix Halo; sin benchmarks de calidad | MIT | Paquete Loom en HF; runtime en borrador |
| abenzerps/Spark-X2.5-4B-GGUF | 4B (Q4_K_M) | no disponible | no disponible | no disponible en la informacion proporcionada | GGUF en HF; ejecutable con llama.cpp |
| llama.cpp ROCm (motor, no modelo) | n/a | 65.536 en la configuracion medida | Referencia base de la comparativa (Loom supera entre +5 % y +36 %) | MIT (llama.cpp) | Ampliamente disponible |

No se dispone de datos de otros modelos de 4B comparables (por ejemplo, familias Qwen, Llama o Gemma de tamano similar) en la informacion proporcionada, por lo que no se incluye comparacion de calidad.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron contra una revision concreta de hrx-system (`4804a0259e`) con backports; hrx-loom 0.3.0 publicado y Lemonade no pueden servirlos todavia. Hay que compilar `loom-serve` desde el commit de loom-port indicado.
- Fidelidad numerica no verificada: las puertas `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence" en la tarjeta; no hay evidencia publicada de que las salidas coincidan token a token con la referencia de llama.cpp.
- Concurrencia limitada a 1 peticion simultanea, lo que descarta cargas con multiples usuarios concurrentes sin cambios en el preset.
- Sin decodificacion especulativa: no hay cabezal MTP en el GGUF ni drafter publicado, por lo que no se puede acelerar la decodificacion con esa tecnica.
- Tool calling, modo razonamiento y estrategia de sampling figuran como "no determinado"; no se debe asumir soporte de function calling en produccion sin validarlo.
- Idiomas soportados no disponibles: no se puede garantizar calidad multilingue ni en castellano.
- Sesgos y riesgo de alucinacion: no hay informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base; al ser un modelo de 4B, el riesgo de alucinacion en tareas factuales es relevante y debe mitigarse con RAG y validacion.
- Licencia MIT declarada en el paquete, pero la licencia del modelo base `abenzerps/Spark-X2.5-4B-GGUF` no se detalla en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Rendimiento medido en un unico tipo de hardware (Strix Halo a 85 W) con runners que varian entre sesiones; no hay datos en NVIDIA ni en GPUs AMD discretas.
- El paquete tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de adopcion ni mantenimiento comunitario.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/abenzerps-Spark-X2.5-4B-loom
- Modelo base GGUF: https://huggingface.co/abenzerps/Spark-X2.5-4B-GGUF
- Repositorio ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch run 49466689090): https://github.com/loom-fun/loom-port/actions/runs/49466689090
