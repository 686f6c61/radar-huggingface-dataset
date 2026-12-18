# loom-draft/lukey03-Qwen3.5-9B-abliterated-loom

## Resumen

`loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado por `loom-port` a partir del checkpoint GGUF sin modificar `lukey03/Qwen3.5-9B-abliterated-GGUF` (concretamente el archivo `Qwen3.5-9B-abliterated-Q4_K_M.gguf`). El modelo subyacente es un Qwen3.5 de 9.000 millones de parametros en version "abliterated", es decir, con las direcciones de rechazo suprimidas mediante la tecnica de abliteration, y cuantizado en Q4_K_M.

El paquete no contiene pesos nuevos ni un fine-tuning adicional: es un artefacto de portabilidad que traduce el GGUF original a un formato ejecutable sobre la pila de runtime Loom de ROCm (`hrx-system`), pensado para aceleradores AMD Strix Halo (APU con memoria unificada). Su relevancia radica en que demuestra un camino alternativo a llama.cpp para servir modelos GGUF en hardware AMD, con mejoras medidas de hasta el +45 % en prefill y +1-2 % en decodificacion en el mismo equipo.

Se trata de un artefacto en estado de borrador ("Draft runtime"): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. El repositorio ocupa 0,0 GB y no incluye los pesos, que se descargan por separado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen3.5-9B, detalles de arquitectura no disponibles en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 40.960 tokens por peticion (limite del preset Loom); el modelo base podria soportar mas, no disponible |
| Tipos de cuantizacion | Q4_K_M (unico checkpoint empaquetado) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (checkpoint de origen) empaquetado como programas `.loom` + `model.json`; no incluye los pesos en el repo |
| Modelo base | `lukey03/Qwen3.5-9B-abliterated-GGUF` |
| Salida maxima | 4.096 tokens (preset `max_tokens`) |
| Concurrencia | 1 peticion concurrente |
| API | OpenAI-style `/v1/chat/completions` |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.5-9B en variante "abliterated", un proceso de edicion de pesos que identifica y neutraliza las direcciones de activacion asociadas al rechazo, de modo que el modelo responde a peticiones que un modelo alineado rechazaria. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en el modelo base; la model card del paquete Loom no los detalla.

El componente diferencial de este repositorio no es el modelo sino el runtime: `loom-port` genera kernels y programas `.loom` especificos para el GGUF, compilados contra `ROCm/hrx-system` en el commit `4804a0259e`. El paquete se sirve con `loom-serve` sobre `amdgpu://` con `--pool_backing=fixed` (reserva fija del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de completaciones GPU, que consume CPU mientras hay trabajo en vuelo). No hay cabecera MTP en el GGUF ni drafter publicado para este modelo, por lo que la decodificacion especulativa no esta disponible.

## Capacidades

- Generacion de texto en formato chat mediante API compatible con OpenAI (`/v1/chat/completions`).
- Contexto de hasta 40.960 tokens por peticion, con un maximo de 4.096 tokens de salida.
- Tool calling: estado "no determinado" en la model card.
- Razonamiento / thinking: estado "no determinado"; el paquete no expone control de esfuerzo de razonamiento ("no aplicable").
- Entrada de imagen: no soportada por Loom, aunque el modelo upstream si la tiene.
- Entrada/salida de audio: no aplicable.
- Muestreo: estado "no determinado".
- Concurrencia: 1 peticion simultanea.
- Decodificacion especulativa: no aplicable (sin drafter).

## Casos de uso

- Inferencia local en APU AMD Strix Halo: el paquete esta disenado para ejecutarse sobre `amdgpu://` con `loom-serve`, aprovechando la memoria unificada del chip para cargar el Q4_K_M completo sin GPU discreta.
- Procesamiento de documentos largos: con 40.960 tokens de contexto y un prefill medido de 1.211,7 tok/s a 32k, es adecuado para resumir o extraer informacion de documentos extensos en una sola pasada.
- Evaluacion comparativa de runtimes: sirve como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y las mismas prompts, como hace la propia model card.
- Prototipado de asistentes conversacionales sin censura: la variante abliterated responde a peticiones que un modelo alineado rechazaria, util para investigacion sobre alineacion y seguridad.
- Integracion en Lemonade: se puede instalar con `lemonade pull loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` cuando el runtime sea compatible, dentro de un flujo de servidor local con API OpenAI.
- Generacion de codigo y texto tecnico en local: el modelo base Qwen3.5-9B es de proposito general y puede usarse para autocompletado o generacion de codigo en entornos sin conexion, siempre que se acepte la cuantizacion Q4_K_M.
- Benchmarking de kernels generados: los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) permiten validar la fidelidad numerica de los kernels Loom frente a la referencia de llama.cpp.

## Benchmarks y rendimiento

Rendimiento medido en runners AMD DevLab Dispatch Strix Halo a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y las mismas prompts (mediana de 3 sesiones, 2026-12-17):

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 39,8 | +1 % |
| Decode tok/s, contexto 2k | 39,0 | +1 % |
| Decode tok/s, contexto 32k | 33,1 | +2 % |
| Prefill tok/s, documento 1k | 1.546,8 | +45 % |
| Prefill tok/s, documento 2k | 1.583,5 | +42 % |
| Prefill tok/s, documento 8k | 1.499,4 | +34 % |
| Prefill tok/s, documento 16k | 1.417,8 | +32 % |
| Prefill tok/s, documento 32k | 1.211,7 | +23 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los gates de correctitud (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence" en la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de un modelo de 9B ocupa del orden de 5-6 GB, aunque la model card no lo confirma.
- GPU objetivo: AMD Strix Halo (APU con memoria unificada), medido en runners DevLab Dispatch (X2-LA03-S01-D02) a 85 W.
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas por este paquete, que apunta a `amdgpu://`.
- Despliegue: `loom-serve` (compilado desde el commit `c78994a957` de `loom-port`), `loom-fetch` para descargar el paquete, y Lemonade (`lemonade pull`) cuando el runtime sea compatible.
- Latencia y throughput: decode de 33,1-39,8 tok/s y prefill de 1.211,7-1.583,5 tok/s segun la longitud del contexto, en el hardware de referencia.
- Concurrencia limitada a 1 peticion simultanea en el preset actual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/lukey03-Qwen3.5-9B-abliterated-loom` | 9B | 40.960 tokens (preset Loom) | Decode 33-40 tok/s, prefill 1,2-1,6k tok/s en Strix Halo | MIT | Paquete Loom, requiere `loom-serve` de borrador |
| `lukey03/Qwen3.5-9B-abliterated-GGUF` | 9B | no disponible | Referencia frente a la que se mide Loom | MIT (heredada) | GGUF estandar, ejecutable en llama.cpp |
| llama.cpp ROCm `b1411` con el mismo GGUF | 9B | 65.536 tokens (`-c 65536`) | Base de comparacion: hasta un 45 % mas lento en prefill | MIT | Runtime estable y ampliamente usado |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Estado de borrador: el paquete requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port`; las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servirlo todavia.
- Sin evidencia de correctitud: los gates `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida token a token con llama.cpp.
- Variante abliterated: la supresion de direcciones de rechazo elimina salvaguardas de seguridad del modelo original; no es adecuada para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: inherente a los modelos de 9B cuantizados en Q4_K_M; no hay evaluaciones de calidad publicadas.
- Contexto limitado a 40.960 tokens por peticion y salida maxima de 4.096 tokens en el preset.
- Concurrencia de 1 peticion: no apta para cargas de servidor con multiples usuarios simultaneos.
- Sin soporte de imagen en Loom, aunque el modelo upstream si la tiene.
- Tool calling, razonamiento y muestreo sin determinar en la model card.
- Idiomas soportados no disponibles; no se puede confirmar cobertura multilingue.
- Licencia MIT: permite uso comercial, pero el modelo base y la variante abliterated pueden estar sujetos a las condiciones de Qwen3.5, no detalladas aqui.
- El repositorio no incluye los pesos (0,0 GB); hay que descargarlos por separado con `loom-fetch`.
- Los resultados de rendimiento se midieron en runners concretos de DevLab Dispatch y pueden variar entre sesiones.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/lukey03-Qwen3.5-9B-abliterated-loom
- Modelo base GGUF: https://huggingface.co/lukey03/Qwen3.5-9B-abliterated-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50163526055
