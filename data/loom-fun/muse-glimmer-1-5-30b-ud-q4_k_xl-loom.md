# loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom

## Resumen

Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) publicado por loom-fun para el checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, en su variante de cuantizacion `UD-Q4_K_XL`. No es un modelo entrenado desde cero, sino un artefacto de distribucion que empaqueta el GGUF original con una configuracion optimizada para el motor `loom-serve` sobre GPUs integradas AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151).

El paquete incorpora decodificacion especulativa mediante un drafter DFlash (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`) y una configuracion de memoria fija (`--pool_backing=fixed`) pensada para maximizar el rendimiento en ese hardware concreto. Su relevancia es practica: ofrece una via reproducible para servir un modelo de 30B en cuantizacion Q4 sobre una APU con memoria unificada, con benchmarks publicados frente a llama.cpp ROCm.

El modelo subyacente, Muse-Glimmer-1.5-30B, no dispone de informacion detallada en la documentacion proporcionada sobre arquitectura, datos de entrenamiento o capacidades; esta ficha se limita a lo verificable en el repositorio y en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 30B; tipo de transformer no especificado en la informacion) |
| Parametros totales | 30B (segun el nombre del checkpoint; cifra exacta no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | 65 536 tokens (configurado en el benchmark con `-c 65536` en llama.cpp) |
| Tipos de cuantizacion | Q4_K_XL (Unsloth Dynamic); drafter en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado como paquete Loom con `model.json` y programas `.loom`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se documenta es la infraestructura de inferencia: el paquete Loom ejecuta el GGUF `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf` sin modificaciones sobre `loom-serve` (hrx-loom 0.3.0), con decodificacion especulativa DFlash y profundidad de borrador de 7 tokens.

La innovacion tecnica destacable es el propio empaquetado: un preset de memoria fija, espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y una puerta de drafting que decide dinamicamente cuando aplicar decodificacion especulativa, incluido el caso de 4 flujos concurrentes. El paquete se genera con el flujo `loom-skills` sobre un Ryzen AI Max+ 395.

## Capacidades

- Generacion de texto conversacional mediante API compatible con OpenAI (`/v1/chat/completions`).
- Parametro `reasoning_effort` (valores como `low`) para controlar el esfuerzo de razonamiento.
- Decodificacion especulativa con drafter DFlash: 52 % de tokens propuestos aceptados en la medicion publicada.
- Servicio multi-flujo: 4 peticiones concurrentes con 54,8 tok/s agregados.
- Contexto largo: rendimiento medido hasta 32k tokens de contexto y 65 536 configurados.
- Capacidades de codigo, matematicas, vision, tool calling o agentes: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con APU Strix Halo: el paquete se instala con `lemonade pull` o `loom-fetch` y sirve un endpoint compatible con OpenAI, adecuado para prototipos de chat sin GPU dedicada.
- Procesamiento de documentos largos: el prefill medido a 16k y 32k tokens (522 y 497 tok/s) permite analizar documentos extensos con un modelo de 30B en memoria unificada.
- Razonamiento con esfuerzo configurable: el parametro `reasoning_effort` permite ajustar el coste computacional por peticion en tareas de razonamiento moderado.
- Servicio multiusuario ligero: con 4 flujos concurrentes y 54,8 tok/s agregados, es viable para equipos pequenos que comparten una unica maquina.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y datos brutos (`info.json`) para reproducir la comparacion Loom frente a llama.cpp ROCm.
- Despliegue reproducible en CI: el flujo `loom-skills` y los runners DevLab permiten regenerar y validar el paquete de forma automatizada.

## Benchmarks y rendimiento

Rendimiento medido en AMD Ryzen AI Max+ 395 "Strix Halo" a 85 W, Loom 0.3.0 frente a llama.cpp ROCm b1414, mismo GGUF y mismos prompts:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 35,8 | +27 % | 71 % |
| Decode tok/s, contexto 2k | 35,6 | +8 % | 59 % |
| Decode tok/s, contexto 32k | 25,8 | -2 % | 49 % |
| Prefill tok/s, documento 1k | 498,1 | +32 % | 58 % |
| Prefill tok/s, documento 2k | 517,4 | +47 % | 60 % |
| Prefill tok/s, documento 8k | 530,6 | +40 % | 64 % |
| Prefill tok/s, documento 16k | 522,2 | +52 % | 64 % |
| Prefill tok/s, documento 32k | 496,8 | +58 % | 62 % |
| 4 flujos, decode agregado tok/s | 54,8 | +18 % | 90 % |
| Tokens de borrador aceptados | 52 % | n/a | n/a |

Roofline calculado para 228 GB/s de ancho de banda y 44 TFLOP/s sostenidos a 85 W. Mediciones del 2026-12-21 en runners DevLab Dispatch. No se han publicado benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware de referencia: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) con memoria unificada; el paquete esta optimizado para `amdgpu://` en ese entorno.
- VRAM estimada: no disponible de forma explicita; un GGUF Q4_K_XL de 30B ocupa del orden de 17-18 GB, aunque la cifra exacta no figura en la informacion.
- GPU recomendadas: APU Strix Halo; no se documenta compatibilidad con A100, H100 ni RTX 4090.
- Despliegue: `loom-serve` (hrx-loom 0.3.0) o Lemonade (`lemonade pull loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom`). No se mencionan vLLM, Ollama ni TGI.
- Throughput: 35,8 tok/s en decode corto, 25,8 tok/s a 32k de contexto, 496-531 tok/s en prefill; latencia no publicada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; la unica comparacion documentada es de motor de inferencia (Loom frente a llama.cpp ROCm sobre el mismo GGUF), no de modelo.

## Limitaciones y advertencias

- El paquete esta orientado y medido exclusivamente en AMD Strix Halo con `loom-serve`; el rendimiento en otras GPU o backends no esta documentado.
- El margen frente a llama.cpp a 32k de contexto es ligeramente negativo (-2 %), dentro del ruido de medicion de +-3 %.
- Los benchmarks provienen de una unica sesion por metrica (medianas de 3 a 6 muestras) y runners que varian entre sesiones.
- El repositorio figura con 0,0 GB y 0 descargas en el momento de la consulta; la disponibilidad de los artefactos no esta verificada.
- No hay informacion sobre sesgos, alucinacion, idiomas o calidad del modelo base.
- Licencia MIT, sin restricciones comerciales conocidas, pero el modelo base y el drafter provienen de `unsloth/Muse-Glimmer-1.5-30B-GGUF`, cuyos terminos no se detallan.
- El parametro `completion_spin_ns=4294967295` consume CPU mientras hay trabajo en GPU; en equipos compartidos puede ser problematico.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/loom-fun/Muse-Glimmer-1.5-30B-UD-Q4_K_XL-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Loom (ROCm/hrx-system): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-skills/actions/runs/50884871495/job/157065859854
- Medicion de aceptacion del drafter: https://github.com/loom-fun/loom-skills/actions/runs/50884871495/job/157065859807
