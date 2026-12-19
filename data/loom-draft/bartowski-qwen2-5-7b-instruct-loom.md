# loom-draft/bartowski-Qwen2.5-7B-Instruct-loom

## Resumen

`loom-draft/bartowski-Qwen2.5-7B-Instruct-loom` es un paquete de despliegue para el runtime AMD Loom que empaqueta el checkpoint GGUF `Qwen2.5-7B-Instruct-Q4_K_M.gguf` de bartowski, sin modificar los pesos. Lo publica el usuario `loom-draft` y su proposito no es entrenar un modelo nuevo, sino ofrecer programas `.loom` y una tarjeta `model.json` listos para ejecutar Qwen2.5-7B-Instruct en GPUs AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y en la clase Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). Los programas se generaron con `loom-port`, sin ningun LLM en el bucle de generacion.

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer denso de 7.600 millones de parametros con 128K tokens de contexto nativo, cuantizado a Q4_K_M. La relevancia de este repositorio es de infraestructura: permite servir ese modelo en hardware AMD de consumo y semi-profesional con un rendimiento medido frente a llama.cpp ROCm, con mejoras de hasta el 29 % en decodificacion a 32k de contexto y del 24 % en prefill.

Es un paquete en estado de borrador (draft runtime): requiere compilar `loom-serve` desde un commit concreto de `loom-port`, ya que la version publicada de `hrx-loom` 0.3.0 y Lemonade todavia no pueden servirlo. Cuenta con 64 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), checkpoint GGUF Q4_K_M empaquetado como programas `.loom` |
| Parametros totales | 7.600 millones (modelo base Qwen2.5-7B-Instruct); no se indica el numero exacto en la informacion disponible |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K tokens en el modelo base; los benchmarks miden hasta 32k de contexto |
| Tipos de cuantizacion | Q4_K_M (unica incluida en el paquete) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (`Qwen2.5-7B-Instruct-Q4_K_M.gguf`) empaquetado en programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El checkpoint subyacente es Qwen2.5-7B-Instruct, un transformer denso con atencion por ventana deslizante y RoPE, entrenado por Alibaba Qwen con un corpus multilingue de gran escala y posteriormente alineado mediante instrucciones y preferencias. Este repositorio no modifica ni reentrena esos pesos: el autor indica explicitamente que el GGUF es "unmodified".

La aportacion tecnica del paquete es el formato Loom: programas `.loom` generados por `loom-port` (commit `c78994a957`) contra ROCm/hrx-system (`4804a0259e`), con backports de runtime propios. El paquete incluye dos presets de despliegue, uno para Strix Halo (gfx1151) y otro para gfx1201 de 16 GB, con parametros de memoria especificos (`--pool_backing=fixed`, `--memory_bytes=15000000000`, `--state_slab_bytes=4mib`, `--weight_slab_bytes=64mib`) y espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`). No hay decodificacion especulativa: el GGUF no tiene cabeza MTP y no hay drafter publicado para este modelo exacto.

## Capacidades

- Generacion de texto y razonamiento en modo instruct (chat multi-turno).
- Generacion de codigo y matematicas, capacidades propias de Qwen2.5-7B-Instruct.
- Soporte de tool calling y function calling heredado del modelo base (no verificado en la informacion disponible para este paquete).
- Razonamiento multi-paso y uso en agentes, sujeto a las capacidades del modelo base.
- Capacidades multilingues: el modelo base las tiene, pero la informacion disponible no detalla los idiomas soportados.
- Servidor compatible con la API OpenAI `/v1/chat/completions` mediante `loom-serve`.
- Sin vision, audio ni modo thinking documentados en la informacion disponible.

## Casos de uso

- Despliegue local en Strix Halo: un Ryzen AI Max+ 395 puede servir Qwen2.5-7B-Instruct en Q4_K_M con 47,5 tok/s de decodificacion en prompt corto y 28,1 tok/s a 32k de contexto, suficiente para asistentes personales y prototipos sin GPU dedicada.
- Radeon RX 9070 XT / RX 9070 (16 GB): el preset `chat-16gb` con presupuesto de memoria de 15 GB permite ejecutar el modelo integramente en GPU en equipos de escritorio con Linux.
- Procesamiento de documentos largos: el prefill de 1.733 tok/s en documentos de 1k y 1.084 tok/s en documentos de 32k lo hace apto para resumen y extraccion sobre contratos, informes o codigo de repositorios.
- Integracion en pipelines existentes: al exponer una API compatible con OpenAI en `127.0.0.1:8080`, se puede sustituir un backend remoto por inferencia local en herramientas que ya hablan el protocolo de chat completions.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia reproducible frente a llama.cpp ROCm `llamacpp-rocm/b1410`, util para equipos que validan rendimiento en hardware AMD.
- Atencion al cliente y chat multi-turno: la ventana de 128K del modelo base y la decodificacion estable a 32k permiten conversaciones largas con historial extenso.
- Generacion de codigo asistida en local: el modelo base Qwen2.5-7B-Instruct es competente en codigo y el paquete permite ejecutarlo sin salida a la nube en entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Rendimiento medido en AMD DevLab Dispatch Strix Halo (gfx1151), limite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1410` con el mismo GGUF y los mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 47,5 | +1 % |
| Decode tok/s, contexto 2k | 45,3 | +3 % |
| Decode tok/s, contexto 32k | 28,1 | +29 % |
| Prefill tok/s, documento 1k | 1733,2 | +24 % |
| Prefill tok/s, documento 2k | 1727,3 | +24 % |
| Prefill tok/s, documento 8k | 1529,9 | +20 % |
| Prefill tok/s, documento 16k | 1355,2 | +19 % |
| Prefill tok/s, documento 32k | 1084,5 | +18 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa | no aplica | no aplica |

Metodologia: mediana de 3 sesiones, mismo runner y job de DevLab, Loom con espera activa y llama.cpp con `-ngl 99 -cram 0 -c 65536 -np 1`; sin barrido de ajuste en ninguno de los dos motores. Medicion del 2026-12-17 en el runner X2-LA03-S04-D07. Los resultados para Radeon gfx1201 de 16 GB aparecen truncados en la informacion disponible y no se pueden reproducir aqui. No hay datos de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- VRAM: el preset de gfx1201 fija un presupuesto de memoria de 15.000.000.000 bytes (aproximadamente 14 GB) para el modelo Q4_K_M; en Strix Halo se usa memoria unificada con `--pool_backing=fixed`.
- GPU compatibles: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070).
- GPU de consumo: si, en las dos clases AMD citadas; no hay soporte documentado para NVIDIA en este paquete.
- Despliegue: `loom-serve` (runtime Loom) o Lemonade mediante `lemonade pull loom-draft/bartowski-Qwen2.5-7B-Instruct-loom`; requiere compilar `loom-serve` desde el commit `c78994a957` de `loom-port` con Bazel.
- Throughput estimado: 47,5 tok/s de decode en prompt corto y 1.733 tok/s de prefill en 1k en Strix Halo a 85 W; el resto de cifras en la tabla de benchmarks.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct (GGUF Q4_K_M, bartowski) | 7,6B | 128K | Referencia base; llama.cpp ROCm como comparador en los benchmarks de este paquete | MIT (segun este repositorio) | Hugging Face, ampliamente soportado |
| Este paquete Loom | 7,6B | 128K | +1 % a +29 % frente a llama.cpp ROCm en Strix Halo segun la tabla anterior | MIT | Solo runtime Loom en borrador |
| Llama 3.1 8B Instruct | 8B | 128K | No disponible en la informacion proporcionada | Licencia Llama 3.1 | Amplia |
| Mistral 7B Instruct v0.3 | 7,2B | 32K | No disponible en la informacion proporcionada | Apache 2.0 | Amplia |

La comparativa de rendimiento con Llama 3.1 8B y Mistral 7B no se puede establecer con datos de la informacion disponible; la unica comparacion medida es contra llama.cpp ROCm sobre el mismo checkpoint.

## Limitaciones y advertencias

- Runtime en borrador: los programas provienen de `loom-port` `c78994a957` y no los sirven la version publicada de `hrx-loom` 0.3.0 ni Lemonade; hay que compilar `loom-serve` desde ese commit.
- Solo hardware AMD: no hay soporte documentado para GPUs NVIDIA ni para CPU.
- Cuantizacion unica Q4_K_M: no se ofrecen variantes Q8, Q5 o Q6 en este paquete, lo que limita el equilibrio calidad/velocidad.
- Riesgo de alucinacion y sesgos: inherentes a Qwen2.5-7B-Instruct; la informacion disponible no documenta evaluaciones de sesgo para este empaquetado.
- Idiomas soportados no documentados en la ficha del paquete; hay que consultar la model card del modelo base.
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo exacto.
- Los resultados de rendimiento para gfx1201 estan truncados en la informacion disponible; no se deben extrapolar las cifras de Strix Halo.
- Licencia MIT declarada en el repositorio; conviene verificar los terminos del modelo base Qwen2.5-7B-Instruct antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-draft/bartowski-Qwen2.5-7B-Instruct-loom
- Modelo base GGUF: https://huggingface.co/bartowski/Qwen2.5-7B-Instruct-GGUF
- Runtime Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmarks (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50007874186
