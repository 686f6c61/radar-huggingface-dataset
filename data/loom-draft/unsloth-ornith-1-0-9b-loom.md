# loom-draft/unsloth-Ornith-1.0-9B-loom

## Resumen

`loom-draft/unsloth-Ornith-1.0-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) que empaqueta el checkpoint GGUF `Ornith-1.0-9B-UD-Q4_K_XL.gguf` de `unsloth/Ornith-1.0-9B-GGUF` sin modificar. Lo publica el usuario `loom-draft` y esta orientado a dos destinos de hardware AMD concretos: el SoC AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).

El paquete se genera con la herramienta `loom-port` (sin un LLM en el bucle) y se sirve mediante `loom-serve` o Lemonade. Su relevancia es de infraestructura mas que de modelado: permite ejecutar un modelo de 9B con cuantizacion Q4_K_XL sobre hardware AMD de gama consumer y APU, con mediciones publicadas frente a llama.cpp ROCm en el mismo equipo y con los mismos prompts.

La model card advierte de que el runtime es un borrador: los programas proceden de `loom-port` `85a695125d`, compilado contra `ROCm/hrx-system` `cffb8e5e85`, y ni `hrx-loom 0.3.0` publicado ni Lemonade pueden servirlos todavia; hay que compilar `loom-serve` desde ese mismo commit.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada del checkpoint base `Ornith-1.0-9B`; no se detalla en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos; con `--memory_bytes=15000000000` en gfx1201 de 16 GB sirve hasta 224.256 tokens por peticion |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (`Ornith-1.0-9B-UD-Q4_K_XL.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como paquete Loom (`.loom` + `model.json`); backend de ejecucion `loom-serve` / Lemonade |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, atencion lineal, decodificacion especulativa, etc.) ni sobre su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). La model card del paquete Loom no describe el modelo, solo el empaquetado y el rendimiento del runtime.

Lo que si se documenta es la capa de ejecucion: los programas `.loom` se generan con `loom-port` a partir del GGUF sin modificar, y se ejecutan sobre `ROCm/hrx-system`. El paquete incluye presets de memoria distintos por GPU (`--pool_backing=fixed` en Strix Halo; `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes` en gfx1201). La model card indica que no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto, por lo que las mediciones se hicieron sin drafting (decodificacion especulativa no aplicable). El parametro `completion_spin_ns=4294967295` activa espera activa de las finalizaciones de GPU (consume CPU mientras hay trabajo en vuelo) y es el ajuste usado en las mediciones de rendimiento.

## Capacidades

- Generacion de texto conversacional: el paquete expone un endpoint compatible con `/v1/chat/completions` y un preset `chat` / `chat-16gb`.
- Pipeline declarado en Hugging Face: `image-text-to-text`, lo que sugiere soporte multimodal de imagen y texto, aunque la model card no detalla las capacidades de vision.
- Contexto largo: ventana nativa de 262.144 tokens, con hasta 224.256 tokens por peticion en la configuracion de 16 GB.
- Servicio multi-peticion: la comparativa incluye una fila de 4 flujos en paralelo (agregado de tokens por segundo), por lo que el runtime soporta concurrencia.
- No se documentan en la informacion disponible: tool calling / function calling, modo de razonamiento o etiquetas think, soporte de agentes, capacidades de audio, ni lista de idiomas.

## Casos de uso

- Asistente conversacional local en un PC con Ryzen AI Max+ 395: el paquete se instala con `lemonade pull loom-draft/unsloth-Ornith-1.0-9B-loom` y sirve un endpoint OpenAI-compatible en `127.0.0.1:8080`, adecuado para un asistente personal que no depende de la nube.
- Procesamiento de documentos largos en local: con 262.144 tokens de contexto nativo (224.256 en la configuracion de 16 GB) se pueden pasar informes, contratos o bases de codigo completas en una sola peticion; el prefill medido en Strix Halo es de 1.372,2 tok/s con 1k de documento y 930,6 tok/s con 32k.
- Inferencia sobre GPU de gama consumer AMD: en RX 9070 XT / RX 9070 de 16 GB el preset `chat-16gb` fija un presupuesto de memoria de 15.000.000.000 bytes, lo que permite ejecutar un modelo de 9B en Q4_K_XL sin GPU de datacenter.
- Evaluacion comparativa de runtimes: el paquete incluye `info.json` con throughput bruto y techos de roofline, y la model card publica la metodologia frente a llama.cpp ROCm `b1413`, util para equipos que comparan motores de inferencia sobre el mismo hardware.
- Servicio de chat multi-cliente en una APU: el soporte de 4 flujos concurrentes permite atender varias sesiones simultaneas en un mismo equipo Strix Halo.
- Base para despliegues reproducibles: al ser un paquete `.loom` con `model.json` y presets de memoria por GPU, se puede versionar y distribuir como artefacto de despliegue en lugar de reconstruir argumentos de servidor a mano.
- Integracion en pipelines internos con cliente HTTP: cualquier cliente compatible con la API de OpenAI puede apuntar a `loom-serve` sin cambios de codigo, lo que facilita prototipos y pruebas de integracion.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (gfx1151), limite de potencia de 85 W, frente a llama.cpp ROCm `b1413` con el mismo GGUF, mismo runner y mismos prompts. Valores: mediana de 3 sesiones (mediana de 4 muestras para `decode_2k`; una muestra para el resto). Sin drafting en ninguno de los dos motores.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 37,2 | +1 % |
| Decode tok/s, contexto de 2k | 36,5 | -1 % |
| Decode tok/s, contexto de 32k | 30,6 | -1 % |
| Prefill tok/s, documento de 1k | 1372,2 | +35 % |
| Prefill tok/s, documento de 2k | 1377,1 | +30 % |
| Prefill tok/s, documento de 8k | 1307,8 | +22 % |
| Prefill tok/s, documento de 16k | 1175,9 | +14 % |
| Prefill tok/s, documento de 32k | 930,6 | -2 % |
| 4 flujos, decode agregado tok/s | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | no aplicable | no aplicable |

Notas de metodologia: el margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`; un margen dentro de +-3 % se considera empate (ruido del mismo runner). Argumentos del servidor llama.cpp ROCm: `-ngl 99 -cram 0 -c 65536 -np 1`. Medido el 2026-12-20 en el runner `X2-LA03-S03-D07`, Linux, con `loom-serve` de `loom-port 85a695125d` y `hrx-system cffb8e5`. La seccion de rendimiento para Radeon gfx1201 de 16 GB aparece truncada en la informacion disponible, por lo que no hay cifras para esa GPU.

## Requisitos de hardware

- Strix Halo (gfx1151): preset por defecto del paquete con `--pool_backing=fixed`; no se especifica el presupuesto de memoria en la informacion disponible.
- Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070): preset `chat-16gb` con `--memory_bytes=15000000000`, `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`; sirve hasta 224.256 tokens por peticion.
- VRAM estimada para inferencia: no disponible de forma explicita; el presupuesto declarado para gfx1201 es de 15 GB.
- GPU recomendadas: AMD Ryzen AI Max+ 395 "Strix Halo" y AMD Radeon gfx1201 de 16 GB. No se documenta soporte para A100, H100 ni RTX 4090.
- Despliegue: `loom-serve` (instalado con `pipx install "hrx-loom[hf]==0.3.0"`), descarga con `loom-fetch`, o Lemonade con `lemonade pull loom-draft/unsloth-Ornith-1.0-9B-loom`. En la version actual hay que compilar `loom-serve` desde el commit `85a695125d` de `loom-port` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`.
- Throughput estimado: 37,2 tok/s de decode en prompt corto y 1.372,2 tok/s de prefill con 1k en Strix Halo a 85 W (ver tabla de benchmarks). Latencia no publicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `loom-draft/unsloth-Ornith-1.0-9B-loom` | 9B | 262.144 (224.256 en gfx1201 de 16 GB) | 37,2 tok/s decode y 1.372,2 tok/s prefill a 1k en Strix Halo | MIT | Paquete Loom para Strix Halo y gfx1201 de 16 GB |
| `unsloth/Ornith-1.0-9B-GGUF` | 9B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| llama.cpp ROCm `b1413` sobre el mismo GGUF | 9B | 65.536 en la configuracion medida (`-c 65536`) | Referencia de la comparativa: hasta 35 % menos en prefill a 1k | no aplica (runtime) | Runtime generico |

No se dispone de datos de otros modelos de 9B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El runtime es un borrador: los programas `.loom` no los pueden servir `hrx-loom 0.3.0` publicado ni Lemonade; es necesario compilar `loom-serve` desde el commit `85a695125d` de `loom-port`.
- El paquete esta restringido a hardware AMD concreto (Strix Halo gfx1151 y Radeon gfx1201 de 16 GB); no se documenta funcionamiento en otras GPU.
- El tamano del repositorio en Hugging Face figura como 0.0 GB, lo que sugiere que los pesos no se alojan completos en el repo o que la medicion no esta disponible.
- La seccion de rendimiento para gfx1201 aparece truncada en la informacion disponible; no hay cifras para esa GPU.
- No se documentan sesgos, tasas de alucinacion ni limitaciones por idioma del modelo base.
- La licencia MIT se declara a nivel de paquete; no se detalla si aplica igual al checkpoint base `unsloth/Ornith-1.0-9B-GGUF`.
- El parametro `completion_spin_ns=4294967295` consume CPU durante la espera activa de la GPU; en equipos compartidos conviene revisarlo.
- La cuantizacion Q4_K_XL implica perdida de precision frente a pesos de mayor bit; no se publican evaluaciones de calidad para esta cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/loom-draft/unsloth-Ornith-1.0-9B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Ornith-1.0-9B-GGUF
- Repositorio `loom-port`: https://github.com/loom-fun/loom-port
- Commit del generador: https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Repositorio `ROCm/hrx-system`: https://github.com/ROCm/hrx-system
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50666102756
