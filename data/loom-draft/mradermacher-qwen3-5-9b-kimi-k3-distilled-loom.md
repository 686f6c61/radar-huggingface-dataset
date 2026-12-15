# loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom

## Resumen

`loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF`, en su variante cuantizada `Q4_K_M`. No es un modelo entrenado por el autor de este repositorio: es una conversión de formato para el runtime Loom sobre hardware AMD, con soporte declarado para Strix Halo (gfx1151).

El modelo subyacente, según el nombre del checkpoint base, corresponde a una destilación de Qwen3.5 de 9.000 millones de parámetros con datos de Kimi k3, distribuida en GGUF por `mradermacher`. El paquete Loom expone una API compatible con OpenAI (`/v1/chat/completions`), con un contexto declarado de 40.960 tokens por petición y un máximo de 4.096 tokens de salida.

Su relevancia es acotada: se trata de un borrador de runtime (los programas provienen de un commit concreto de `loom-port` y requieren compilar `loom-serve` desde esa misma revisión, ya que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavía no pueden servirlos). El repositorio tiene 0 descargas y 0 likes, tamaño 0,0 GB y fecha de creación 2026-12-15.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada del checkpoint base Qwen3.5-9B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del checkpoint base; no confirmado en la ficha) |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion |
| Tipos de cuantizacion | Q4_K_M (GGUF de origen); el paquete Loom incluye `weights.loom` generado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (origen) y `.loom` / `weights.loom` (paquete Loom) |

## Arquitectura y entrenamiento

La ficha del paquete no describe la arquitectura del modelo subyacente ni su proceso de entrenamiento. Por el nombre del checkpoint base (`Qwen3.5-9B-Kimi-k3-Distilled`) se infiere una destilacion de un modelo Qwen3.5 de 9B usando datos o senales de Kimi k3, pero no hay en la informacion proporcionada datos de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF, DPO u otras etapas de alineamiento.

La innovacion tecnica de este repositorio no esta en el modelo sino en el runtime: `loom-port` (commit `40c6eb6cf9`) genera programas `.loom` contra ROCm/hrx-system (`4804a0259e`) sin intervencion de un LLM en el bucle. El paquete declara soporte de API estilo OpenAI, concurrencia de 1 peticion simultanea, `max_tokens` de 4.096 como preset, y marca como no aplicables la decodificacion especulativa y el "reasoning effort". Las capacidades de tool calling, razonamiento (etiquetas think) y muestreo figuran como "not determined".

## Capacidades

- Generacion de texto via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, adecuado para documentos largos.
- Salida maxima de 4.096 tokens por respuesta (preset `max_tokens`).
- Tool calling: estado "not determined" en la ficha del paquete.
- Razonamiento / modo thinking: estado "not determined"; existen gates especificos (`agent_think_off`) para el bucle de tool calling con thinking desactivado, pero sin mediciones registradas.
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene segun la propia ficha.
- Entrada/salida de audio: no aplicable.
- Concurrencia: 1 peticion concurrente.
- Multilingue: no disponible (idiomas no declarados).

## Casos de uso

- Inferencia local en equipos AMD Strix Halo: el paquete esta pensado para ejecutarse con `loom-serve` sobre `amdgpu://` en un Ryzen AI Max+ 395 (gfx1151), lo que permite servir un modelo de 9B cuantizado en Q4_K_M sin GPU discreta.
- Servicio de chat compatible con OpenAI: al exponer `/v1/chat/completions`, puede conectarse a clientes y frameworks que ya hablan el protocolo OpenAI sin adaptadores adicionales, con 1 peticion concurrente.
- Procesamiento de documentos de hasta 40k tokens: el contexto declarado permite resumir, extraer informacion o responder preguntas sobre documentos largos en una sola peticion.
- Evaluacion de runtimes alternativos: util para comparar el rendimiento y la correccion de Loom frente a llama.cpp sobre el mismo GGUF, mediante los gates `golden`, `compare` y `kl` descritos en la ficha (aunque aun sin mediciones registradas).
- Pruebas de integracion con Lemonade: el flujo `lemonade pull` esta documentado, si bien la ficha advierte que las versiones publicadas de hrx-loom 0.3.0 y Lemonade todavia no pueden servir estos programas.
- Prototipado de agentes con tool calling: existe un gate `agent` para bucles multi-turno de tool calling, pero el soporte efectivo esta marcado como "not determined", por lo que solo es adecuado en fase exploratoria.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT del paquete facilita su redistribucion y uso comercial, sujeto a la licencia del checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La ficha del paquete indica explicitamente que los resultados para Strix Halo "not yet re-measured" y que todos los gates de correccion (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) carecen de ejecucion registrada. Tampoco hay comparativa de rendimiento frente a llama.cpp con valores medidos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; para un modelo de 9B en Q4_K_M cabe esperar del orden de 5-6 GB de pesos, pero la ficha no lo confirma.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), con memoria unificada.
- Otras GPU: no disponible; el runtime Loom apunta a `amdgpu://`.
- Cabe en GPU de consumo: no confirmado; el unico objetivo documentado es Strix Halo.
- Opciones de despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"` o compilado desde el commit `40c6eb6cf9` de `loom-port` con Bazel), y Lemonade mediante `lemonade pull`.
- Parametros de ejecucion recomendados: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU) y `--pool_backing=fixed` (reserva fija del pool de memoria).
- Latencia y throughput: no disponibles; las mediciones de rendimiento no se han vuelto a realizar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom | 9B (segun nombre) | 40.960 tokens | `.loom` (desde GGUF Q4_K_M) | MIT | Borrador, 0 descargas |
| mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF | 9B (segun nombre) | no disponible | GGUF | no disponible | Checkpoint base |
| Otros modelos de 9B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay en la informacion proporcionada datos de rendimiento ni de otros modelos comparables mas alla del checkpoint base del que deriva este paquete.

## Limitaciones y advertencias

- Estado de borrador: los programas provienen de un commit concreto de `loom-port` y requieren compilar `loom-serve` desde esa revision; hrx-loom 0.3.0 y Lemonade publicados no pueden servirlos.
- Sin evidencia de correccion: ninguno de los gates (`golden`, `compare`, `kl`, `agent`, `sampling`, etc.) tiene mediciones registradas, por lo que no hay garantia documentada de que la salida coincida con llama.cpp.
- Capacidades sin determinar: tool calling, razonamiento (etiquetas think) y muestreo figuran como "not determined".
- Sin soporte de imagen en Loom, pese a que el modelo upstream si la tiene.
- Concurrencia limitada a 1 peticion simultanea.
- Salida maxima de 4.096 tokens por respuesta, lo que puede ser insuficiente para tareas generativas largas.
- Idiomas no declarados; no se puede asumir cobertura multilingue sin verificar.
- Licencia MIT del paquete, pero la licencia del checkpoint base no aparece en la informacion proporcionada; conviene verificarla antes de uso comercial.
- Riesgo de alucinacion y sesgos: no evaluados ni documentados en la ficha.
- El repositorio tiene tamano 0,0 GB y 0 descargas, lo que sugiere que los archivos pueden no estar materializados o que el paquete es meramente de borrador.

## Enlaces

- Repositorio del paquete: https://huggingface.co/loom-draft/mradermacher-Qwen3.5-9B-Kimi-k3-Distilled-loom
- Checkpoint base GGUF: https://huggingface.co/mradermacher/Qwen3.5-9B-Kimi-k3-Distilled-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/40c6eb6cf9625d77c28349cc395771493739cc54
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentacion de Lemonade: https://lemonade-server.ai/docs/guide/install/
