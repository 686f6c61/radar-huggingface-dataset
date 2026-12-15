# loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom

## Resumen

`loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom` es un paquete de despliegue en formato Loom (`.loom` y `model.json`) generado por la herramienta `loom-port` a partir del checkpoint GGUF `AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF` en cuantizacion Q8_0. No se trata de un modelo entrenado de nuevo, sino de una reempaquetadura del GGUF original para el runtime `loom-serve` sobre GPU AMD (objetivo declarado: Strix Halo, gfx1151).

El repositorio lo publica el usuario `loom-draft` bajo licencia MIT, con fecha de creacion y actualizacion el 15 de diciembre de 2026. El tamano del repositorio es de 0.0 GB, no tiene descargas ni likes, y no declara pipeline ni idiomas soportados. La model card lo etiqueta como borrador de runtime: los programas se generaron con `loom-port` commit `40c6eb6cf9` contra `ROCm/hrx-system` `4804a0259e`, y ni `hrx-loom` 0.3.0 ni Lemonade pueden servirlos todavia sin compilar `loom-serve` desde ese mismo commit.

Su relevancia es acotada: sirve como artefacto experimental para probar la ejecucion de un GGUF tipo FLUX 3 Image Klein en el stack Loom sobre hardware AMD, y como ejemplo de empaquetado reproducible con verificacion sha256 de los ficheros fuente. No hay datos publicados de rendimiento ni de correccion para esta variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el paquete no describe la arquitectura interna del checkpoint base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | Q8_0 (checkpoint GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Paquete Loom (`program/*.loom`, `weights.loom`) derivado de GGUF Q8_0; incluye `tokenizer.json`, `llm_config.json`, `model.json`, `info.json` y `REPORT.md` |
| Maximo de tokens de salida | 4.096 (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API expuesta | `/v1/chat/completions` estilo OpenAI |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura del modelo base en la documentacion proporcionada: la model card no indica si es transformer denso, MoE u otra variante, ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. El nombre del checkpoint sugiere un modelo de la familia FLUX 3 Image Klein con una variante "Uncensored", pero no se aportan detalles tecnicos verificables.

Lo que si se documenta es el proceso de empaquetado: `loom-port` (commit `40c6eb6cf9`) genera los programas `.loom` a partir del GGUF sin intervencion de un LLM en el bucle, contra `ROCm/hrx-system` `4804a0259e` con backports de runtime. Los ficheros fuente se descargan con `loom-fetch` y se verifican por sha256 mediante `model.json.lock`. El paquete incluye un `REPORT.md` con la metodologia de medida, pero los resultados de las puertas de correccion no estan registrados.

## Capacidades

- Generacion de texto mediante API compatible con OpenAI (`/v1/chat/completions`), con una ventana de contexto de 40.960 tokens por peticion.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / modo thinking: estado "no determinado"; el campo de esfuerzo de razonamiento figura como "no aplicable".
- Decodificacion especulativa: "no aplicable" en este paquete.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la admite segun la model card.
- Entrada y salida de audio: no aplicable.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "no determinado".
- Capacidades multilingues: no disponible.
- Concurrencia: limitada a 1 peticion simultanea.

## Casos de uso

- Pruebas de integracion del runtime Loom sobre AMD: el paquete permite validar que `loom-serve` carga correctamente un GGUF Q8_0 y responde en `/v1/chat/completions` en hardware Strix Halo (gfx1151), antes de adoptar el stack en produccion.
- Evaluacion comparativa frente a llama.cpp: el propio paquete define puertas de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `sampling`, `logits`, `decision`) pensadas para medir la fidelidad del runtime respecto a la referencia de llama.cpp sobre el mismo GGUF.
- Reproduccion de despliegues con verificacion de integridad: `loom-fetch` y `model.json.lock` permiten fijar los sha256 de los ficheros fuente, util en entornos donde se exige trazabilidad del artefacto desplegado.
- Experimentacion con modelos de la familia FLUX 3 Image Klein en modo texto: al exponer una API de chat, el paquete sirve para explorar respuestas de chat con 40.960 tokens de contexto, siempre que se acepte la limitacion de una sola peticion concurrente.
- Banco de pruebas de cuantizacion Q8_0 en GPU AMD: util para medir consumo de VRAM, latencia y throughput de una cuantizacion de 8 bits en gfx1151 frente a otras configuraciones.
- Integracion con Lemonade: la model card documenta `lemonade pull loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom` como via de despliegue, aunque advierte de que la version publicada de Lemonade todavia no puede servir estos programas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que los resultados para Strix Halo (gfx1151) "no se han vuelto a medir" y que todas las puertas de correccion aparecen como "not yet re-measured", por lo que no hay evidencia registrada de rendimiento ni de fidelidad numerica.

## Requisitos de hardware

- VRAM estimada: no disponible. El checkpoint es Q8_0, pero no se publica el numero de parametros ni el tamano de pesos, por lo que no se puede calcular.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151). El paquete se genera para `amdgpu://` via ROCm/hrx-system.
- Compatibilidad con GPU consumer: no disponible; el stack Loom esta orientado a AMD y no se documenta soporte para NVIDIA ni para GPUs consumer concretas.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`) y Lemonade (`lemonade pull ...`), con la advertencia de que la version publicada de `hrx-loom` 0.3.0 no sirve estos programas y hay que compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Parametros de ejecucion recomendados en la model card: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo) y `--pool_backing=fixed` (reserva el pool de memoria al arranque en lugar de crecimiento elastico).
- Latencia y throughput: no disponibles; no hay mediciones registradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| `loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom` | no disponible | 40.960 tokens | MIT | Paquete Loom sobre GGUF Q8_0 | Borrador de runtime, sin mediciones |
| `AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF` | no disponible | no disponible | no disponible | GGUF Q8_0 | Checkpoint base del que deriva este paquete |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada es frente a llama.cpp como referencia de correccion, pero no se aportan cifras. No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y requieren compilar `loom-serve` desde ese mismo commit; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos.
- Sin evidencia de correccion: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "not yet re-measured"; una puerta sin ejecucion registrada no aporta evidencia.
- Sin datos de rendimiento: no hay mediciones de latencia ni throughput para Strix Halo.
- Capacidades sin determinar: tool calling, razonamiento/thinking y muestreo aparecen como "not determined".
- Entrada de imagen no soportada por Loom, pese a que el modelo upstream si la admite; esto invalida el uso del paquete para tareas de vision.
- Concurrencia limitada a una peticion simultanea, lo que restringe su uso en servicios con trafico paralelo.
- Contexto de 40.960 tokens por peticion, con maximo de 4.096 tokens de salida segun el preset.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta; el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos no estan alojados en el propio repositorio y se resuelven via `loom-fetch`.
- Licencia MIT declarada en el paquete, pero la licencia del checkpoint base no se detalla en la informacion disponible; conviene verificar las condiciones del modelo upstream antes de un uso comercial.
- El nombre incluye la etiqueta "Uncensored", lo que puede implicar ausencia de filtros de seguridad y un mayor riesgo de generar contenido inapropiado; no se documentan sesgos conocidos ni tasas de alucinacion.
- Idiomas soportados no disponibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/AtomicChat-FLUX-3-Image-Klein-pup-Uncensored-loom
- Checkpoint base GGUF: https://huggingface.co/AtomicChat/FLUX-3-Image-Klein-pup-Uncensored-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Los resultados de busqueda web devueltos corresponden a Loom (loom.com) y Loom (loom.fr), que no guardan relacion con el runtime Loom de este modelo y no se incluyen como referencias.
