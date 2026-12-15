# loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom

## Resumen

`loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom` es un paquete de despliegue para el runtime Loom (ecosistema ROCm/hrx-system) generado a partir del checkpoint GGUF sin modificar `tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF`, en concreto el fichero `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`. No es un modelo nuevo: es un port del checkpoint a un formato propietario (`.loom` y `model.json`) orientado a GPUs AMD, con especial atencion a Strix Halo (gfx1151).

El paquete lo genera `loom-port` (commit `bbb57cca9b`) contra `ROCm/hrx-system` (commit `4804a0259e`) sin intervencion de ningun LLM en el proceso. Su relevancia es acotada pero concreta: permite servir un modelo Qwen3.5 de 2B parametros cuantizado en Q4_K_M sobre hardware AMD mediante una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por peticion y una concurrencia de 1 peticion simultanea.

El estado del paquete es de borrador: el propio autor advierte de que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo, y de que las mediciones de rendimiento y las puertas de correccion no se han vuelto a medir en Strix Halo. El modelo tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base Qwen3.5; la model card no detalla la arquitectura interna) |
| Parametros totales | 2B (segun el nombre del fichero GGUF de origen: `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf`) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete distribuye programas `.loom` y `weights.loom` generados a partir de ese checkpoint |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.loom` (`program/*.loom`, `weights.loom`) generados desde GGUF Q4_K_M; incluye `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion simultanea |
| API | `/v1/chat/completions` compatible con OpenAI |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo subyacente ni el proceso de entrenamiento del checkpoint original. Lo unico disponible es que el punto de partida es el GGUF `Qwen3.5-2B-Uncensored-HauhauCS-Aggressive-Q4_K_M.gguf` de `tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF`, un modelo de la familia Qwen3.5 con ajuste "uncensored" y etiqueta "Aggressive" en el nombre, cuantizado en Q4_K_M. No se especifican numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otra fase de alineamiento.

La innovacion tecnica del paquete no esta en el modelo sino en el runtime: `loom-port` traduce el checkpoint a programas `.loom` que se ejecutan sobre `hrx-system` con backends ROCm. El paquete declara soporte de API estilo OpenAI, gestion de contexto de 40.960 tokens y un preset de `max_tokens` de 4.096. Segun la tabla de caracteristicas, la decodificacion especulativa no aplica, el "reasoning effort" no aplica, y el soporte de tool calling, razonamiento con etiquetas think, audio y muestreo aparecen como "not determined". La entrada de imagen no esta soportada en Loom aunque el modelo original si la tenga.

## Capacidades

- Generacion de texto y conversacion multi-turno a traves de la API `/v1/chat/completions` compatible con OpenAI.
- Ventana de contexto de 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida por defecto.
- Tool calling y function calling: estado "not determined" en la model card; no hay evidencia registrada.
- Razonamiento con etiquetas think: estado "not determined"; el campo "reasoning effort" figura como no aplicable.
- Agentes y razonamiento multi-paso: no confirmado. Existe una puerta de correccion `agent` y `agent_think_off` definida, pero sin ejecucion registrada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Entrada de imagen: no soportada en Loom (el modelo original la tiene, segun la propia model card).
- Entrada y salida de audio: estado "not determined".
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined"; existe una puerta `sampling` definida pero sin medicion registrada.
- Decodificacion especulativa: no aplicable en este paquete.
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Inferencia local en equipos AMD con Strix Halo: el paquete esta pensado para servir el modelo en `gfx1151` mediante `loom-serve` o Lemonade, y es el escenario principal para el que se genera el port. Su utilidad depende de compilar `loom-serve` desde el commit de `loom-port` indicado, ya que la version publicada de `hrx-loom` 0.3.0 no sirve estos programas.
- Pruebas de integracion de la API compatible con OpenAI: al exponer `/v1/chat/completions` en `127.0.0.1:8080`, sirve para validar clientes y SDKs que esperan el esquema de OpenAI sin depender de un servicio en la nube.
- Evaluacion comparativa de runtimes: la model card define puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) que comparan la salida de Loom frente a llama.cpp sobre el mismo GGUF. Es util para quien quiera medir la fidelidad numerica de un backend ROCm frente a la referencia.
- Procesamiento de documentos largos en local: con 40.960 tokens de contexto por peticion es viable resumir o extraer informacion de documentos de decenas de miles de tokens, siempre que se acepte un unico request concurrente y un maximo de 4.096 tokens de salida.
- Chat de proposito general con modelo pequeno: un 2B en Q4_K_M ocupa poco espacio y puede ejecutarse en GPUs integradas o de gama media; adecuado para asistentes personales, borradores y tareas de baja exigencia de razonamiento.
- Banco de pruebas para portar checkpoints GGUF a Loom: el flujo `loom-fetch` mas `loom-serve` documentado sirve como plantilla reproducible para convertir otros GGUF en paquetes `.loom` y validarlos con las puertas de correccion.
- Experimentacion con modelos sin censura en entornos controlados: el checkpoint de origen es un ajuste "uncensored"; su uso en produccion exige politicas de filtrado propias, ya que el modelo no incorpora las salvaguardas habituales de un modelo alineado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "aun no se han vuelto a medir", y todas las puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) aparecen como "not yet re-measured". No hay datos de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Como referencia del checkpoint de origen, un modelo de 2B parametros en Q4_K_M ocupa del orden de 1,5-2 GB de pesos, pero el paquete Loom no publica su huella de memoria.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (`gfx1151`), segun la seccion de rendimiento de la model card.
- Compatibilidad con GPU consumer: no confirmada. El paquete esta etiquetado con `strix-halo` y se sirve con `--device=amdgpu://`, por lo que el soporte se limita a lo que cubra `hrx-system` sobre ROCm.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom`) y `loom-fetch` para descargar el paquete. Las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; hay que compilar `loom-serve` desde el commit `bbb57cca9bfc4f265a3c8a32208d6b870b5eb941` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Ajustes de ejecucion: `--pool_backing=fixed` reserva el pool de memoria al inicio en lugar de crecer de forma elastica; `completion_spin_ns=4294967295` activa espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo.
- Latencia y throughput: no disponibles. La model card no incluye mediciones para este paquete.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom` | 2B (segun nombre del GGUF de origen) | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Paquete de borrador para Loom sobre AMD; sin mediciones registradas |
| `tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF` | 2B (segun nombre del fichero) | no disponible | GGUF Q4_K_M | no disponible | Checkpoint de origen; ejecutable con llama.cpp y otros runtimes GGUF |
| Modelos Qwen3.5 de 2B en GGUF | 2B | no disponible | GGUF | no disponible | Alternativa generica del mismo tamano; no se dispone de datos concretos en la informacion proporcionada |

No hay datos de benchmarks que permitan comparar rendimiento entre estas opciones. La diferencia practica entre el paquete Loom y el GGUF de origen es el runtime: Loom apunta a ROCm/AMD con `gfx1151`, mientras que el GGUF puede servirse con llama.cpp en un abanico mas amplio de hardware.

## Limitaciones y advertencias

- Estado de borrador: la model card advierte de que `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde un commit concreto de `loom-port`.
- Sin mediciones: ninguna puerta de correccion ni metrica de rendimiento esta registrada para Strix Halo. No hay evidencia publicada de que la salida coincida con la referencia de llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento con etiquetas think, audio y muestreo figuran como "not determined". No deben asumirse en produccion.
- Sin soporte de imagen: el modelo original admite entrada de imagen, pero Loom no la soporta en este paquete.
- Concurrencia limitada a 1 peticion simultanea y salida maxima de 4.096 tokens por defecto, lo que restringe escenarios de alto trafico.
- Modelo "uncensored": el checkpoint de origen es un ajuste sin las salvaguardas habituales de un modelo alineado; requiere filtrado y politicas de uso propias antes de exponerlo a usuarios finales.
- Riesgo de alucinacion: no hay evaluaciones publicadas para un modelo de 2B en este paquete; el riesgo es el esperable en modelos de este tamano, sin datos que lo cuantifiquen.
- Idiomas: no se declaran idiomas soportados; el comportamiento multilingue no esta verificado.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint de origen figura como "no disponible" en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Dependencia de hardware: el paquete esta orientado a `amdgpu` y `gfx1151`; no hay evidencia de funcionamiento en GPUs NVIDIA ni en CPU.
- Cero adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el paquete.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/loom-draft/tripolskypetr-Qwen3.5-Uncensored-Aggressive-loom
- Checkpoint de origen: https://huggingface.co/tripolskypetr/Qwen3.5-Uncensored-Aggressive-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit de `loom-port` usado: https://github.com/loom-fun/loom-port/tree/bbb57cca9bfc4f265a3c8a32208d6b870b5eb941
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
