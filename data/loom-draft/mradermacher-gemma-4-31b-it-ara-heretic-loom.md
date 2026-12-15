# loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom

## Resumen

`loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF `mradermacher/gemma-4-31B-it-ARA-heretic-GGUF`, concretamente el fichero `gemma-4-31B-it-ARA-heretic.Q4_K_M.gguf`. No es un modelo entrenado desde cero, sino un artefacto de portabilidad que traduce un GGUF de terceros a un runtime especifico de AMD (ROCm/hrx-system) para su ejecucion en GPUs integradas Strix Halo (gfx1151).

El autor del repositorio es `loom-draft`, y el modelo subyacente es un derivado de la familia Gemma 4 de 31B en variante instruct, modificada por `mradermacher` (sufijo "heretic") y cuantizada en Q4_K_M. El paquete se publica bajo licencia MIT y expone una API compatible con OpenAI (`/v1/chat/completions`) a traves de `loom-serve` o Lemonade.

Su relevancia es acotada y experimental: se trata de un runtime en estado de borrador ("draft runtime") que no puede servirse con las versiones publicadas de `hrx-loom` 0.3.0 ni con Lemonade sin recompilar `loom-serve` desde un commit concreto, y cuyas mediciones de rendimiento y correctitud aun no se han vuelto a medir en Strix Halo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4; detalles de atencion no disponibles) |
| Parametros totales | 31B (segun nombre del checkpoint) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado en programas `.loom` y `weights.loom` |
| Tamano del repo | 0,0 GB (no refleja el peso real del checkpoint) |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente pertenece a la familia Gemma 4 en variante de 31B e instruct (`gemma-4-31B-it`). El checkpoint intermedio `mradermacher/gemma-4-31B-it-ARA-heretic-GGUF` es una cuantizacion Q4_K_M de ese modelo, con el sufijo "heretic" que en la practica de `mradermacher` suele indicar una variante con restricciones de seguridad relajadas o modificadas; no se documenta en la informacion disponible el procedimiento exacto de ese ajuste ni los datos de entrenamiento originales.

El paquete Loom en si no aporta entrenamiento nuevo: es una traduccion del GGUF a programas `.loom` generados con `loom-port` (commit `40c6eb6cf9`), compilados contra ROCm/hrx-system `4804a0259e` con backports del runtime. La generacion se hizo "sin LLM en el bucle", es decir, de forma determinista a partir del grafo y los pesos. El modelo conserva la multimodalidad de imagen del original, pero Loom no la soporta actualmente.

## Capacidades

- Generacion de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, adecuado para documentos largos y conversaciones multi-turno.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "no determinado" en la tarjeta.
- Razonamiento / modo thinking: estado "no determinado"; el campo `reasoning effort` figura como "no aplicable".
- Entrada de imagen: no soportada por Loom (el modelo original si la tiene).
- Entrada/salida de audio: no determinada.
- Muestreo (temperatura, top_k, semilla): no determinado.
- Decodificacion especulativa: no aplicable en este paquete.
- Multilingue: no disponible (no se declaran idiomas).
- Concurrencia: 1 peticion simultanea.

## Casos de uso

- Despliegue local en equipos con AMD Strix Halo (Ryzen AI Max+ 395, gfx1151): el paquete esta pensado para ejecutarse sobre la GPU integrada via ROCm/hrx-system, lo que permite inferencia de un modelo de 31B en Q4_K_M sin GPU discreta.
- Evaluacion de runtimes alternativos a llama.cpp: util para comparar la fidelidad de Loom frente a la referencia de llama.cpp sobre el mismo GGUF, mediante las puertas de correctitud (`golden`, `compare`, `kl`).
- Integracion en pipelines con API OpenAI-compatible: al exponer `/v1/chat/completions`, puede conectarse a clientes y orquestadores que ya hablan ese protocolo sin cambios de codigo.
- Procesamiento de documentos largos: con 40.960 tokens de contexto por peticion, admite resumen, extraccion y preguntas sobre documentos extensos en una sola llamada.
- Prototipado de asistentes conversacionales: el limite de 1 peticion concurrente lo hace apto para uso personal o entornos de desarrollo, no para atencion al cliente con trafico concurrente.
- Banco de pruebas de cuantizacion Q4_K_M: permite medir la degradacion de calidad frente al modelo en f32 mediante la puerta `kl`, que compara las probabilidades de siguiente palabra con la matematica exacta del GGUF.
- Investigacion sobre variantes "heretic": sirve para estudiar el comportamiento de checkpoints con restricciones de seguridad modificadas en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta indica explicitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "no se han vuelto a medir", y que todas las puertas de correctitud (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) figuran como "no re-medidas". Una puerta sin ejecucion registrada no aporta evidencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; un modelo de 31B en Q4_K_M suele requerir del orden de 18-20 GB de memoria, pero la tarjeta no publica cifra propia.
- GPU objetivo: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con ROCm/hrx-system.
- GPU recomendadas: no se listan A100, H100 ni RTX; el paquete esta orientado a AMD integrada.
- Cabe en GPU de consumo: no confirmado; el runtime es especifico de ROCm y de la arquitectura gfx1151.
- Opciones de despliegue: `loom-serve` (via `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull ...`) y compilacion manual con Bazel desde el commit `40c6eb6cf9` de `loom-port`.
- Ajustes de ejecucion: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; no hay mediciones registradas en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Estado |
|---|---|---|---|---|---|
| `loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom` | 31B | 40.960 tokens | Loom (`.loom`) sobre ROCm/hrx-system | MIT | Borrador; sin mediciones |
| `mradermacher/gemma-4-31B-it-ARA-heretic-GGUF` | 31B | no disponible | GGUF (Q4_K_M) | MIT (segun este repo) | Checkpoint de origen |
| Gemma 4 31B-it (original) | 31B | no disponible | Safetensors / GGUF | Licencia de Gemma (no confirmada aqui) | Modelo base de la familia |

La comparativa con alternativas de la misma categoria (otros modelos de 30B en Q4_K_M para GPU integrada) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `40c6eb6cf9` de `loom-port`.
- Sin evidencia de correctitud: ninguna puerta de correctitud tiene ejecucion registrada en Strix Halo, por lo que no hay garantia medida de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay datos de latencia ni throughput.
- Concurrencia limitada a 1 peticion, lo que descarta cargas de produccion con trafico paralelo.
- Sin soporte de vision en Loom, aunque el modelo original si la tiene.
- Tool calling, modo thinking, muestreo y audio figuran como "no determinado".
- La variante "heretic" implica restricciones de seguridad potencialmente relajadas; debe evaluarse el riesgo de generar contenido inapropiado antes de cualquier uso publico.
- Riesgo de alucinacion propio de un modelo de lenguaje de 31B; no hay evaluaciones publicadas que lo cuantifiquen.
- Idioma: no se declaran idiomas soportados; el comportamiento en castellano no esta verificado.
- Licencia MIT declarada en este repositorio, pero la licencia del modelo Gemma subyacente puede imponer condiciones adicionales que no se detallan aqui.
- El tamano del repositorio figura como 0,0 GB, lo que no refleja el peso real del checkpoint y sugiere metadatos incompletos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/mradermacher-gemma-4-31B-it-ARA-heretic-loom
- Checkpoint de origen: https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/

Nota: los resultados de busqueda web devueltos corresponden a Loom (la herramienta de grabacion de video) y a la marca de ropa Loom, y no guardan relacion con este paquete de modelos; se han descartado por no ser relevantes.
