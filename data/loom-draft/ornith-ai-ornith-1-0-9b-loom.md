# loom-draft/ornith-ai-Ornith-1.0-9B-loom

## Resumen

Ornith-1.0-9B-loom es un paquete de despliegue para AMD Loom generado a partir del checkpoint GGUF `ornith-ai/Ornith-1.0-9B-GGUF` (concretamente el archivo `ornith-1.0-9b-Q4_K_M.gguf`), publicado por el usuario `loom-draft`. No es un modelo entrenado desde cero, sino una conversión del GGUF original a programas `.loom` y una tarjeta `model.json` que permiten servir el modelo en el runtime Loom sobre GPUs AMD (orientado a Strix Halo). La generación se realizo con la herramienta `loom-port` (commit `c78994a957`), sin intervención de un LLM en el proceso.

El modelo base tiene 9.000 millones de parametros en cuantizacion Q4_K_M y una ventana de contexto configurada de 40.960 tokens por petición en el preset de Loom. Su relevancia es de nicho: ofrece una alternativa de inferencia sobre ROCm/hrx-system para hardware AMD integrado (Strix Halo), con soporte de API compatible con OpenAI y mejoras de throughput de prefill frente a llama.cpp ROCm en las mediciones publicadas.

Advertencia importante: el paquete se publica como runtime en borrador. Los programas generados requieren una revision concreta de `hrx-loom` (compilada desde el commit de `loom-port` indicado) y no funcionan con la version publicada `hrx-loom 0.3.0` ni con Lemonade en el momento de la publicación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base GGUF de 9B; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.000 millones (segun nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por petición (preset de Loom) |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint referenciado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (base) empaquetado como programas `.loom` + `model.json` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| API | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base `ornith-ai/Ornith-1.0-9B-GGUF` (tipo de transformer, atencion, datos de entrenamiento, tokens vistos, tecnicas de alineamiento como RLHF o DPO). La model card de este paquete no describe el entrenamiento del modelo, solo el proceso de empaquetado.

Lo que si se documenta es la capa de despliegue: `loom-port` compila el GGUF a programas `.loom` ejecutables por el runtime `hrx-loom` sobre ROCm. El preset incluye ajustes de rendimiento como `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, que consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva fija del pool de memoria). Las mediciones de rendimiento se realizaron con estos ajustes activados.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Ventana de contexto de 40.960 tokens por petición, suficiente para documentos largos.
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado.
- Decodificacion especulativa: no aplicable (no hay cabecera MTP en el GGUF ni drafter publicado para este modelo).
- Entrada de imagen: no soportada por Loom (el modelo upstream si la soportaria, segun la model card).
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 petición simultanea.
- Muestreo (sampling): no determinado.

## Casos de uso

- Servicio de chat local en hardware AMD Strix Halo: el paquete permite levantar un endpoint compatible con OpenAI con `loom-serve` o Lemonade, adecuado para prototipos y entornos de desarrollo con GPU AMD integrada.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por petición, el modelo puede resumir o responder preguntas sobre documentos extensos (hasta ~32k tokens de prompt medidos en los benchmarks de prefill).
- Evaluacion comparativa de runtimes AMD: el paquete incluye datos de throughput frente a llama.cpp ROCm, util para equipos que deciden entre motores de inferencia sobre ROCm.
- Entornos de desarrollo con licencia permisiva: la licencia MIT permite integrar el paquete en herramientas internas o distribuibles sin restricciones de uso comercial.
- Prototipado de asistentes conversacionales: la API estilo OpenAI simplifica la integracion con clientes y SDK existentes sin cambios de codigo.
- Investigacion en inferencia sobre iGPU: util para medir rendimiento de prefill y decode en Strix Halo a 85 W, con metodologia reproducible documentada (runners DevLab Dispatch).

## Benchmarks y rendimiento

Mediciones publicadas en la model card frente a llama.cpp ROCm `llamacpp-rocm/b1411` (mismo GGUF, mismo runner AMD DevLab Dispatch Strix Halo a 85 W, mediana de 3 sesiones, 2026-12-18):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,7 | +1 % |
| Decode tok/s, contexto 2k | 38,8 | +1 % |
| Decode tok/s, contexto 32k | 32,5 | +0 % |
| Prefill tok/s, documento 1k | 1.599,7 | +55 % |
| Prefill tok/s, documento 2k | 1.638,7 | +52 % |
| Prefill tok/s, documento 8k | 1.566,9 | +45 % |
| Prefill tok/s, documento 16k | 1.469,3 | +40 % |
| Prefill tok/s, documento 32k | 1.248,3 | +30 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplicable | no aplicable |

Notas de metodologia: los margenes dentro de ±3 % se consideran empate; no se realizo barrido de ajustes en ningun motor; el roofline no se calculo. En la seccion de correccion no hay evidencia registrada para los gates `kernel_tests`, `golden`, `compare` ni `kl` (el texto de la model card se corta en este ultimo).

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (iGPU con ROCm), segun los runners DevLab Dispatch usados en los benchmarks.
- VRAM estimada: no disponible en la informacion proporcionada; el checkpoint Q4_K_M de 9B suele requerir del orden de 6-7 GB, pero no hay dato publicado en la model card.
- GPUs recomendadas: AMD Strix Halo; no se mencionan otras GPU compatibles.
- Compatibilidad con GPU consumer: solo se documenta Strix Halo; no hay datos para RTX 4090 ni otras.
- Motores de despliegue: `loom-serve` (hrx-loom) y Lemonade; requiere compilar `loom-serve` desde el commit `c78994a957` de loom-port porque la version publicada `hrx-loom 0.3.0` no sirve estos programas.
- Throughput medido: ~39,7 tok/s de decode en prompt corto y hasta ~1.638 tok/s de prefill (documento 2k) en Strix Halo a 85 W.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ornith-1.0-9B-loom (este) | 9B (Q4_K_M) | 40.960 tokens (preset Loom) | MIT | Hugging Face, runtime en borrador |
| ornith-ai/Ornith-1.0-9B-GGUF (base) | 9B | no disponible | no disponible | Hugging Face |
| llama.cpp ROCm (motor, no modelo) | n/a | configurable (`-c 65536` en el benchmark) | MIT (proyecto) | Ampliamente disponible |

No se dispone de datos de benchmarks de calidad ni de especificaciones completas del modelo base para comparar con alternativas de la misma categoria; no disponible.

## Limitaciones y advertencias

- Runtime en borrador: los programas `.loom` no funcionan con `hrx-loom 0.3.0` publicado ni con Lemonade; es necesario compilar `loom-serve` desde el commit indicado de loom-port.
- Sin evidencia de correccion: los gates `kernel_tests`, `golden`, `compare` y `kl` aparecen como "no evidence", por lo que no hay verificacion publicada de que la salida coincida con la referencia de llama.cpp.
- Concurrencia limitada a 1 petición simultanea; no apto para cargas con multiples usuarios concurrentes sin escalado adicional.
- Sin soporte de entrada de imagen en Loom, aunque el modelo upstream la tendria.
- Tool calling, modo razonamiento y muestreo no determinados: no se puede asumir su funcionamiento en produccion.
- Sesgos conocidos y riesgo de alucinacion: no documentados en la informacion disponible.
- Idiomas soportados: no disponibles.
- Licencia MIT: permisiva para uso comercial, pero conviene verificar la licencia del modelo base `ornith-ai/Ornith-1.0-9B-GGUF`, no indicada.
- Medido unicamente en Strix Halo a 85 W; el rendimiento en otro hardware no esta documentado.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/ornith-ai-Ornith-1.0-9B-loom
- Modelo base GGUF: https://huggingface.co/ornith-ai/Ornith-1.0-9B-GGUF
- Repositorio loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Run de benchmarks DevLab Dispatch: https://github.com/loom-fun/loom-port/actions/runs/50220262910
