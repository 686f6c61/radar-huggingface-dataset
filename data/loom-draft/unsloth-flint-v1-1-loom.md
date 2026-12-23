# loom-draft/unsloth-flint-v1.1-loom

## Resumen

`loom-draft/unsloth-flint-v1.1-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF sin modificar `unsloth/flint-v1.1-GGUF`, en su variante de cuantizacion `flint-v1.1-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y se genera con la herramienta `loom-port` (sin LLM en el bucle), orientada al ecosistema Loom de AMD sobre ROCm/hrx-system.

Su relevancia no esta en el modelo en si, sino en el runtime: es un paquete experimental para servir el GGUF en GPUs AMD Strix Halo mediante `loom-serve` y Lemonade, con una API compatible con OpenAI (`/v1/chat/completions`). La model card incluye mediciones propias frente a llama.cpp ROCm en runners AMD DevLab Dispatch a 85 W.

El repositorio ocupa 0,1 GB, tiene 139 descargas y 0 likes, y se publico el 15 de diciembre de 2026 (actualizado el 20 de diciembre de 2026). La licencia declarada es MIT. No se dispone de datos sobre arquitectura, parametros ni idiomas del modelo base en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 40.960 tokens por peticion (segun la model card) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF del modelo base `unsloth/flint-v1.1-GGUF`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como `.loom` + `model.json`) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base `unsloth/flint-v1.1-GGUF`: la model card de este repositorio solo describe el empaquetado Loom, no la red neuronal. Tampoco hay datos sobre tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

Lo que si se documenta es la capa de runtime: los programas `.loom` se generan con `loom-port` (commit `85a695125d`) compilado contra `ROCm/hrx-system` (`cffb8e5e85`) con backports de runtime. Es un runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlos, y hay que compilar `loom-serve` desde ese mismo commit con Bazel (`bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`). El preset expone 40.960 tokens de contexto, 1 peticion concurrente y un maximo de 4.096 tokens de salida. No hay decodificacion especulativa: el GGUF no incluye cabeza MTP y no existe drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto mediante API estilo OpenAI (`/v1/chat/completions`).
- Contexto de 40.960 tokens por peticion, con concurrencia limitada a 1 peticion simultanea.
- Maximo de 4.096 tokens de salida por defecto (preset `max_tokens`).
- Tool calling: no determinado en la model card.
- Razonamiento / modo thinking: no determinado en la model card.
- Esfuerzo de razonamiento: no aplicable.
- Decodificacion especulativa: no aplicable.
- Entrada de imagen: no aplicable.
- Entrada o salida de audio: no aplicable.
- Muestreo: no determinado.
- Capacidades multilingues: no disponible.

## Casos de uso

- Servicio local de chat en GPU AMD Strix Halo: desplegar `loom-serve` o Lemonade en un equipo con iGPU Strix Halo y exponer un endpoint compatible con OpenAI para integrarlo en aplicaciones existentes sin cambiar el cliente.
- Evaluacion comparativa de runtimes: usar el paquete como banco de pruebas para medir Loom frente a llama.cpp ROCm con el mismo GGUF y los mismos prompts, tal como hace la propia model card.
- Procesado de documentos largos de hasta 40.960 tokens: el prefill medido alcanza 1.211 tok/s con un documento de 32k tokens, lo que permite resumir o extraer informacion de documentos extensos en una sola peticion.
- Prototipado de asistentes conversacionales de un solo usuario: con 1 peticion concurrente y 4.096 tokens de salida, encaja en escenarios de uso personal o de escritorio donde no se necesita escalado horizontal.
- Desarrollo de kernels y validacion de portabilidad: el paquete sirve para probar el generador `loom-port` y los kernels generados sobre un checkpoint real, antes de que `hrx-loom` publique una version estable.
- Integracion en pipelines de investigacion sobre inferencia en hardware de consumo: permite reproducir las mediciones de decode y prefill (64,2 tok/s en prompt corto, 1.582 tok/s de prefill en 1k) en runners AMD DevLab Dispatch.

## Benchmarks y rendimiento

La model card publica mediciones de throughput frente a llama.cpp ROCm `llamacpp-rocm/b1413` en AMD DevLab Dispatch Strix Halo a 85 W. No hay benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros).

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 64,2 | +9 % |
| Decode tok/s, contexto 2k | 60,6 | +6 % |
| Decode tok/s, contexto 32k | 42,4 | -10 % |
| Prefill tok/s, documento 1k | 1582,1 | +1 % |
| Prefill tok/s, documento 2k | 1639,0 | +6 % |
| Prefill tok/s, documento 8k | 1608,0 | +2 % |
| Prefill tok/s, documento 16k | 1388,2 | -3 % |
| Prefill tok/s, documento 32k | 1211,4 | -3 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Metodologia: mediana de 3 sesiones, mismo GGUF, mismo runner y mismos prompts; Loom con espera activa (`completion_spin_ns=4294967295`) y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`. Un margen dentro de +-3 % se considera empate. Medicion del 20 de diciembre de 2026 en un runner X2-LA03-S01-D07. La model card indica que el techo roofline no se calculo.

En la seccion de correctitud, las cuatro puertas (`kernel_tests`, `golden`, `compare`, `kl`) figuran como "no evidence", es decir, sin evidencia publicada de que los kernels generados coincidan con la implementacion de referencia.

## Requisitos de hardware

- GPU objetivo: AMD Strix Halo (iGPU Radeon con memoria unificada), sobre ROCm/hrx-system.
- VRAM estimada: no disponible; el checkpoint es una cuantizacion Q4_K_XL y el repo pesa 0,1 GB, pero no se publica el consumo de memoria del preset.
- GPU recomendadas: no disponible. Las mediciones se hicieron en runners AMD DevLab Dispatch Strix Halo a 85 W.
- Compatibilidad con GPU de consumo: no disponible. El runtime es especifico de AMD (dispositivo `amdgpu://`); no se menciona soporte para NVIDIA ni para CPU.
- Opciones de despliegue: Lemonade (`lemonade pull loom-draft/unsloth-flint-v1.1-loom`) y `loom-serve` instalado con `pipx install "hrx-loom[hf]==0.3.0"`, aunque la model card advierte que la version publicada 0.3.0 no puede servir estos programas y hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Ajustes del preset: `--device=amdgpu://?completion_spin_ns=4294967295` (espera activa, consume CPU mientras hay trabajo en GPU) y `--pool_backing=fixed` (reserva el pool de memoria por adelantado).
- Latencia y throughput: 64,2 tok/s de decode con prompt corto y 1.639 tok/s de prefill con documento de 2k, segun las mediciones de la model card.

## Comparativa con modelos similares

No se dispone de datos de arquitectura ni de parametros del modelo base, por lo que no es posible compararlo con alternativas de la misma categoria en terminos de tamano o calidad. La unica comparacion publicada es de runtime, no de modelo:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1413 |
|---|---|---|
| Mismo GGUF | Si (`flint-v1.1-UD-Q4_K_XL.gguf`) | Si |
| Decode, prompt corto | 64,2 tok/s | referencia (-9 %) |
| Decode, contexto 32k | 42,4 tok/s | referencia (+10 %) |
| Prefill, documento 2k | 1639,0 tok/s | referencia (-6 %) |
| Prefill, documento 32k | 1211,4 tok/s | referencia (+3 %) |
| Estado | Borrador, requiere compilar `loom-serve` | Version estable publicada |

## Limitaciones y advertencias

- Runtime en estado de borrador: las versiones publicadas de `hrx-loom` 0.3.0 y Lemonade no pueden servir estos programas; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- Sin evidencia de correctitud: las puertas `kernel_tests`, `golden`, `compare` y `kl` figuran como "no evidence", por lo que no hay garantia publicada de que la salida coincida con la implementacion de referencia de llama.cpp.
- Concurrencia de 1 peticion: no es adecuado para cargas con multiples usuarios simultaneos.
- Maximo de 4.096 tokens de salida por peticion, inferior al contexto de 40.960 tokens.
- Rendimiento inferior a llama.cpp en contexto largo: -10 % en decode con 32k de contexto y -3 % en prefill con 16k y 32k.
- La espera activa (`completion_spin_ns=4294967295`) consume CPU mientras hay trabajo en GPU; es el ajuste usado en las mediciones y puede no ser deseable en equipos compartidos.
- Especifico de AMD: el dispositivo es `amdgpu://` y no se documenta soporte para NVIDIA, CPU u otros backends.
- Tool calling, razonamiento y muestreo figuran como "no determinado": no se debe asumir su funcionamiento en produccion sin validacion previa.
- Sesgos y riesgo de alucinacion: no disponible; no hay informacion sobre el modelo base ni sobre evaluaciones de seguridad.
- Idiomas soportados: no disponible.
- Licencia MIT: permite uso comercial, pero el modelo base y el runtime tienen sus propias condiciones que deben revisarse por separado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-flint-v1.1-loom
- Modelo base GGUF: https://huggingface.co/unsloth/flint-v1.1-GGUF
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Runtime ROCm/hrx-system: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50659465983
