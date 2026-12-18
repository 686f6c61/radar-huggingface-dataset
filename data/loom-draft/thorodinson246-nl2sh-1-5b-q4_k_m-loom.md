# loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom

## Resumen

Este repositorio no contiene un modelo entrenado de forma independiente, sino un paquete de despliegue en formato Loom (`.loom` programs más una tarjeta `model.json`) generado a partir del checkpoint GGUF `ThorOdinson246/nl2sh-1.5b-Q4_K_M` (`nl2sh-1.5b-Q4_K_M.gguf`). El paquete lo publica el usuario `loom-draft` y lo produce la herramienta `loom-port`, que traduce el GGUF sin modificarlo a programas ejecutables por el runtime `hrx-loom`/`loom-serve` sobre GPUs AMD (ROCm), con foco declarado en el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El modelo base es un ajuste de 1.500 millones de parámetros orientado a la tarea nl2sh (traducción de lenguaje natural a shell), cuantizado en Q4_K_M. El interés del paquete es de infraestructura: permite servir ese GGUF con una API compatible con OpenAI (`/v1/chat/completions`) desde el stack Loom de AMD, sin depender de llama.cpp, con 32.768 tokens de contexto por petición, 4.096 tokens máximos de salida y 1 petición concurrente.

Conviene señalar que el propio autor lo etiqueta como runtime en borrador: los programas se generaron contra una revisión concreta de `hrx-system` y las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavía no pueden servirlos. Además, las mediciones de rendimiento y las puertas de corrección para Strix Halo aparecen como "not yet re-measured".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint GGUF de 1,5B; familia del modelo base no declarada) |
| Parametros totales | 1,5 mil millones (según el nombre del checkpoint, `nl2sh-1.5b`) |
| Parametros activos | no aplica (no es MoE, según la información disponible) |
| Longitud de contexto | 32.768 tokens por petición |
| Tipos de cuantizacion | Q4_K_M (única variante publicada en este paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF de origen; empaquetado como programas `.loom` + `weights.loom`, con `tokenizer.json`, `llm_config.json`, `model.json` y `model.json.lock` |
| Salida máxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 petición concurrente |
| Esquema de tarjeta | `loom-card/3` |
| Runtime | `hrx-loom` / `loom-serve` (ROCm), dispositivo `amdgpu://` |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base: no se indica si es un transformer decoder-only estándar, el número de capas, la dimensión oculta, el tipo de atención ni la composición del dataset. Lo único deducible del nombre del checkpoint es que se trata de un modelo de 1,5B parámetros ajustado para la tarea nl2sh y distribuido en cuantización Q4_K_M (bloques de 4 bits con escalas de 6 bits para algunos tensores, el esquema K-quant habitual de llama.cpp). Tampoco hay datos sobre si el ajuste empleó RLHF, DPO u otra técnica de alineamiento.

La aportación técnica de este repositorio no está en el entrenamiento sino en la traducción del grafo: `loom-port` (commit `c78994a957`, construido contra `ROCm/hrx-system` `4804a0259e`) genera kernels y programas Loom a partir del GGUF sin modificar los pesos, y el runtime los ejecuta sobre `amdgpu://`. El paquete incluye un conjunto de puertas de corrección (`kernel_tests`, `golden`, `compare`, `kl`, `vision`, `consistency`, `spec`, `agent`, `agent_think_off`, `sampling`, `logits`, `decision`) que comparan la salida de Loom con la referencia de llama.cpp sobre el mismo GGUF, incluyendo divergencias token a token y la distancia KL de las distribuciones de siguiente palabra frente a una ejecución en f32. En la tarjeta publicada, todas estas puertas figuran como "not yet re-measured" para Strix Halo, es decir, sin evidencia registrada en esta revisión.

## Capacidades

- Generación de texto mediante API compatible con OpenAI (`/v1/chat/completions`).
- Tarea específica del ajuste: nl2sh, conversión de instrucciones en lenguaje natural a comandos de shell.
- Contexto de 32.768 tokens por petición y hasta 4.096 tokens de salida.
- Tool calling: estado "not determined" en la tarjeta; no hay evidencia declarada.
- Modo de razonamiento o thinking: no aplica según la tarjeta.
- Decodificación especulativa: no aplica.
- Entrada de imagen: no aplica.
- Entrada o salida de audio: no aplica.
- Muestreo (temperature, top_k, seed, penalizaciones): estado "not determined".
- Multilingüismo: no disponible; no se declaran idiomas soportados.
- Concurrencia: 1 petición simultánea.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo recibe una descripción en lenguaje natural y devuelve un comando de shell; encaja en un plugin de CLI o en un chat de terminal que muestre el comando antes de ejecutarlo, aprovechando que el ajuste está especializado en nl2sh.
- Generación de scripts en pipelines de automatización: dado un objetivo operativo ("listar los ficheros modificados en las últimas 24 horas y empaquetarlos"), el modelo produce la línea de shell que se valida y ejecuta en un paso posterior del pipeline, con el comando siempre sujeto a revisión humana o a una lista blanca.
- Servicio local en un APU Strix Halo: el paquete está pensado para `loom-serve` sobre `amdgpu://` en Ryzen AI Max+ 395, de modo que se puede levantar un endpoint compatible con OpenAI en una máquina sin GPU discreta y consumirlo desde herramientas que ya hablan el protocolo de OpenAI.
- Documentación interactiva de operaciones: con 32.768 tokens de contexto se pueden pasar páginas de manual, fragmentos de `--help` o runbooks y pedir el comando equivalente, útil en portales internos de soporte a desarrolladores.
- Integración en Lemonade: el flujo documentado (`lemonade pull loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom`) permite incorporar el paquete a un servidor local ya existente, aunque con la caveat de que las versiones publicadas de Lemonade aún no pueden servirlo.
- Evaluación comparativa de runtimes: las puertas de corrección (`golden`, `compare`, `kl`, `agent`, `sampling`) convierten este paquete en un banco de pruebas para medir la fidelidad de Loom frente a llama.cpp sobre el mismo GGUF y el mismo hardware.
- Prototipado de agentes de shell con contexto largo: si se confirma el soporte de tool calling (hoy "not determined"), el contexto de 32k permitiría mantener el historial de una sesión de terminal y las salidas de comandos previos en la misma ventana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La tarjeta declara explícitamente que las mediciones de rendimiento frente a llama.cpp en Strix Halo (gfx1151) "are not yet re-measured", y todas las puertas de corrección figuran sin ejecución registrada. No hay datos de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por el tamaño del checkpoint (1,5B en Q4_K_M) el peso de los tensores ronda el orden de 1 GB, más la caché KV para 32.768 tokens, que no está cuantificada en la información proporcionada.
- GPU objetivo declarada: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), a través del backend ROCm de `hrx-loom`.
- Otras GPU: no se documentan; el paquete se describe únicamente para el dispositivo `amdgpu://`.
- GPU consumer: no hay confirmación de funcionamiento en GPUs NVIDIA ni en ROCm sobre tarjetas discretas; no disponible.
- Despliegue: `loom-serve` (instalable con `pipx install "hrx-loom[hf]==0.3.0"`) o Lemonade. Para este paquete en concreto hay que compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`, porque las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo.
- Opciones de ejecución documentadas: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa de finalizaciones en GPU, consume CPU mientras hay trabajo en vuelo; es el ajuste usado en las mediciones de la tarjeta) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado en lugar de crecimiento elástico).
- Latencia y throughput: no disponibles; no se han vuelto a medir en Strix Halo.

## Comparativa con modelos similares

No hay datos de rendimiento del modelo base en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad. El propio flujo de la tarjeta usa el identificador `Qwen2.5-Coder-1.5B-Instruct` como nombre de preset, lo que sugiere que el checkpoint deriva de esa familia, aunque no se afirma explícitamente.

| Modelo | Parámetros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| `loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom` (este paquete) | 1,5B | 32.768 tokens por petición | MIT | Paquete Loom (`.loom` + GGUF de origen), runtime en borrador |
| `ThorOdinson246/nl2sh-1.5b-Q4_K_M` (checkpoint base) | 1,5B | no disponible | no disponible en la información | GGUF Q4_K_M, consumible con llama.cpp |
| Qwen2.5-Coder-1.5B-Instruct | 1,5B | 32.768 tokens (referencia de la familia) | no disponible en la información | safetensors y GGUF, ampliamente soportado |

## Limitaciones y advertencias

- Runtime en borrador: los programas se generaron con `loom-port` `c78994a957` contra `hrx-system` `4804a0259e`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlos y hay que compilar `loom-serve` desde ese commit.
- Sin evidencia de corrección: todas las puertas (`kernel_tests`, `golden`, `compare`, `kl`, `agent`, `sampling`, `logits`, etc.) figuran como "not yet re-measured" para Strix Halo; no hay verificación publicada de que la salida coincida con llama.cpp.
- Sin mediciones de rendimiento: no hay comparativa de throughput ni latencia frente a llama.cpp en el hardware objetivo.
- Tool calling y muestreo sin determinar: la tarjeta marca ambos como "not determined", lo que impide asumir un bucle de agentes fiable en producción.
- Concurrencia limitada a 1 petición: no es adecuado para servir a varios usuarios simultáneos sin escalado horizontal.
- Contexto efectivo: aunque el límite declarado es de 32.768 tokens, no hay pruebas de calidad en ventanas largas para este modelo de 1,5B.
- Sesgos y alucinación: no hay información sobre sesgos del ajuste nl2sh; en una tarea que produce comandos de shell, el riesgo de alucinación tiene impacto directo (comandos destructivos o inexistentes), por lo que se recomienda validación previa a la ejecución.
- Idiomas: no se declaran idiomas soportados; el comportamiento en castellano no está verificado.
- Licencia: MIT según la tarjeta, lo que permite uso comercial, pero la licencia del checkpoint base y del modelo original no se detalla en la información disponible.
- Hardware: el paquete está documentado solo para `amdgpu://` (Strix Halo); no hay garantía de funcionamiento en otras GPU.
- Trazabilidad: el paquete fija el checkpoint de origen `ThorOdinson246/nl2sh-1.5b-Q4_K_M` en la revisión `f64d174`, con comprobación sha256 mediante `loom-fetch`.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/ThorOdinson246-nl2sh-1.5b-Q4_K_M-loom
- Checkpoint base: https://huggingface.co/ThorOdinson246/nl2sh-1.5b-Q4_K_M
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Documentación de Lemonade: https://lemonade-server.ai/docs/guide/install/
