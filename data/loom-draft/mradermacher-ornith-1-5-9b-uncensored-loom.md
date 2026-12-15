# loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom

## Resumen

`loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF `mradermacher/Ornith-1.5-9B-uncensored-GGUF`, en su cuantizacion `Q4_K_M`. No es un modelo entrenado desde cero: es un artefacto de empaquetado que traduce un GGUF existente de 9.000 millones de parametros (aproximadamente, segun el nombre) a un formato ejecutable por el runtime `loom-serve` sobre GPUs AMD, con especial atencion a los aceleradores integrados Strix Halo (gfx1151).

El modelo subyacente es un fine-tune "uncensored" de 9B, lo que sugiere un transformer denso con capacidad de vision heredada del modelo original, aunque el runtime Loom no soporta entrada de imagenes. La relevancia de este repositorio es de infraestructura: demuestra un pipeline de portabilidad de GGUF a un runtime alternativo a llama.cpp para hardware AMD, con verificacion de correctitud mediante puertas de prueba (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`).

El paquete se publica bajo licencia MIT, con 0 descargas y 0 likes en el momento de la consulta, y el propio autor lo marca como "draft runtime": la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo sin compilar `loom-serve` desde un commit concreto de `loom-port`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferido del checkpoint GGUF base; no detallado en la informacion disponible) |
| Parametros totales | 9B (segun el nombre del modelo; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` y `weights.loom` |
| Tokens maximos de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | Estilo OpenAI `/v1/chat/completions` |
| Entrada de imagen | No soportada por Loom (el modelo upstream si la tiene) |
| Tool calling | No determinado |
| Razonamiento / thinking | No determinado |
| Decodificacion especulativa | No aplica |
| Entrada/salida de audio | No aplica |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `Ornith-1.5-9B-uncensored` mas alla de su tamano (9B) y de que el checkpoint upstream soporta entrada de imagenes, lo que implica un modelo multimodal con proyector de vision. El paquete Loom no modifica los pesos: genera programas `.loom` a partir del GGUF `Ornith-1.5-9B-uncensored.Q4_K_M.gguf` mediante `loom-port` (commit `40c6eb6cf9`), construido contra `ROCm/hrx-system` (commit `4804a0259e`) con backports de runtime.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El sufijo "uncensored" indica que el fine-tune elimina o reduce las capas de rechazo del modelo original, pero no se documenta el procedimiento. La innovacion tecnica relevante de este repositorio no esta en el modelo sino en el runtime: compilacion de kernels para AMD gfx1151, espera activa de finalizacion en GPU (`completion_spin_ns=4294967295`) y asignacion fija del pool de memoria (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno extensas.
- Generacion de hasta 4.096 tokens de salida por peticion.
- Tool calling: estado no determinado en la informacion disponible.
- Razonamiento o modo thinking: estado no determinado.
- Capacidades multilingues: no disponible.
- Entrada de imagen: no soportada en Loom, aunque el modelo upstream si la tiene.
- Audio: no aplica.
- Decodificacion especulativa: no aplica.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Asistente conversacional local en hardware AMD Strix Halo: el paquete esta disenado para ejecutarse en Ryzen AI Max+ 395 (gfx1151) con `loom-serve`, ofreciendo una alternativa a llama.cpp para quien quiera un stack ROCm nativo con API OpenAI.
- Procesamiento de documentos largos: los 40.960 tokens de contexto permiten resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos en una sola peticion.
- Generacion de texto sin filtros de contenido: el fine-tune "uncensored" es adecuado para investigacion sobre seguridad, red teaming o analisis de contenido sensible donde los modelos alineados rechazan peticiones legitimas.
- Prototipado de aplicaciones de chat: la compatibilidad con `/v1/chat/completions` permite conectar clientes existentes (SDKs de OpenAI, interfaces web) sin adaptar el codigo.
- Evaluacion de runtimes alternativos: el repositorio incluye puertas de correctitud (`golden`, `compare`, `kl`, `sampling`) que sirven para validar la fidelidad numerica de Loom frente a llama.cpp en el mismo GGUF.
- Despliegue en entornos con GPU AMD integrada: al no requerir GPU dedicada de gran VRAM, encaja en estaciones de trabajo con Strix Halo para inferencia local de un modelo de 9B cuantizado a Q4_K_M.
- Generacion de codigo y matematicas: no hay evidencia documentada de rendimiento en estas tareas en la informacion disponible, por lo que su uso en produccion para estos fines requeriria evaluacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correctitud figuran como "not yet re-measured".

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 9B en Q4_K_M ocupa aproximadamente 5-6 GB de pesos, mas overhead de contexto y pool de memoria (el paquete usa `--pool_backing=fixed`, que reserva el pool por adelantado).
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), segun la model card.
- Compatibilidad con GPU consumer: no se documenta soporte para RTX 4090 u otras GPU NVIDIA; el runtime es ROCm/AMD.
- Opciones de despliegue: `loom-serve` (compilado desde el commit `40c6eb6cf9625d77c28349cc395771493739cc54` de `loom-port` con Bazel), Lemonade (`lemonade pull loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom`), y `loom-fetch` para descargar el paquete.
- Latencia y throughput: no disponibles; las mediciones en Strix Halo no se han vuelto a realizar.
- Concurrencia: 1 peticion simultanea, lo que limita el throughput en escenarios de servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom` | 9B | 40.960 tokens | Loom (`.loom`) | MIT | Paquete de despliegue para AMD Strix Halo; runtime draft |
| `mradermacher/Ornith-1.5-9B-uncensored-GGUF` | 9B | No disponible | GGUF | MIT (segun el paquete) | Checkpoint de origen; ejecutable con llama.cpp |
| Otros modelos 9B Q4_K_M | ~9B | Variable | GGUF | Variable | No se dispone de comparativa concreta en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion disponible.

## Limitaciones y advertencias

- Runtime en estado draft: los programas se generaron con `loom-port` `40c6eb6cf9` y no pueden servirse con `hrx-loom` 0.3.0 publicado ni con Lemonade sin compilar `loom-serve` desde ese commit.
- Todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured" en Strix Halo: no hay evidencia registrada de fidelidad numerica frente a llama.cpp.
- Tool calling, razonamiento/thinking y muestreo figuran como "not determined": no se recomienda su uso en produccion para flujos agente o function calling sin validacion previa.
- Concurrencia limitada a 1 peticion: no apto para servidores con multiples usuarios simultaneos.
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream si la tiene.
- El fine-tune "uncensored" elimina filtros de seguridad: riesgo de generar contenido danino, sesgado o inapropiado; requiere supervision y politicas de uso claras.
- Riesgo de alucinacion no cuantificado: no hay benchmarks de fidelidad factual en la informacion disponible.
- Idiomas soportados no documentados: no se puede garantizar calidad multilingue.
- Licencia MIT declarada en el paquete, pero conviene verificar la licencia del checkpoint base `Ornith-1.5-9B-uncensored` antes de uso comercial.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria ni evidencia de uso en produccion.
- Tamano del repo 0.0 GB en los metadatos, lo que sugiere que los pesos se descargan por referencia desde el checkpoint de origen y no se almacenan en el repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/mradermacher-Ornith-1.5-9B-uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Ornith-1.5-9B-uncensored-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
