# loom-draft/unsloth-gemma-4-E2B-it-loom

## Resumen

`loom-draft/unsloth-gemma-4-E2B-it-loom` es un paquete de despliegue para la plataforma AMD Loom que empaqueta el checkpoint GGUF `gemma-4-E2B-it-UD-Q4_K_XL.gguf` de Unsloth (derivado de Gemma 4 E2B instruct de Google) en forma de programas `.loom` y una tarjeta `model.json`. No es un modelo nuevo ni un fine-tune: los pesos son los del GGUF original sin modificar, y lo que aporta el repositorio es un runtime precompilado y presets de ejecución optimizados para GPUs AMD concretas.

El objetivo es servir Gemma 4 E2B (variante eficiente de 2B parámetros) en hardware AMD de gama consumer y de clase Strix Halo sin pasar por llama.cpp. El repositorio declara compatibilidad con el AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y con GPUs Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070), e incluye mediciones comparativas frente a llama.cpp ROCm en el primer caso.

Su relevancia es acotada pero clara: demuestra una vía alternativa de inferencia en GPUs AMD con decodificación más rápida que llama.cpp a cambio de un prefill notablemente más lento, y lo hace con un runtime experimental que todavía no está integrado en la versión publicada de hrx-loom ni en Lemonade.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E2B, variante eficiente de 2B parámetros; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | No disponible (la nomenclatura "E2B" sugiere ~2B, dato no confirmado en la ficha) |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 64k tokens en la configuración de referencia de llama.cpp (`-c 65536`); el preset de Loom no especifica valor propio |
| Tipos de cuantizacion | GGUF Q4_K_XL (UD-Q4_K_XL, cuantización dinámica de Unsloth); no se listan otras variantes en este paquete |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF empaquetado como programas `.loom` + `model.json` (runtime Loom) |

## Arquitectura y entrenamiento

El paquete no introduce cambios en el modelo: los pesos corresponden al GGUF `gemma-4-E2B-it-UD-Q4_K_XL.gguf` publicado por Unsloth, que a su vez es una cuantización del Gemma 4 E2B instruct de Google. La información disponible no detalla la arquitectura interna de Gemma 4 E2B (número de capas, atención, mecanismos de eficiencia), el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO.

La innovación técnica del repositorio está en el runtime, no en el modelo. Los programas `.loom` se generan con `loom-port` (commit `85a695125d`) contra ROCm/hrx-system (`cffb8e5e85`) y se sirven con `loom-serve`, que expone una API compatible con `/v1/chat/completions`. El preset habilita espera activa en las finalizaciones de GPU (`completion_spin_ns=4294967295`), usa un pool de memoria de respaldo fijo (`--pool_backing=fixed`) en Strix Halo y, en gfx1201 de 16 GB, fija un presupuesto de memoria de 15 GB con slabs de 4 MiB para estado y 64 MiB para pesos. La decodificación especulativa no está activada en este paquete.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline declarado: `image-text-to-text`, lo que implica soporte de entrada de imagen en el modelo base, aunque el paquete no documenta su uso).
- Razonamiento y respuesta a instrucciones, heredados del checkpoint instruct de Gemma 4 E2B.
- Servicio mediante API HTTP compatible con OpenAI (`/v1/chat/completions`).
- Ejecución en GPUs AMD vía ROCm, con presets diferenciados para Strix Halo (gfx1151) y Radeon gfx1201 de 16 GB.
- Soporte de múltiples flujos concurrentes en el runtime (la metodología de benchmark menciona 4 streams en paralelo).
- Tool calling, modo de razonamiento explícito, capacidades de agente y multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en un Ryzen AI Max+ 395: el preset de Strix Halo sirve el modelo con 108,5 tok/s de decodificación en prompt corto y 83,9 tok/s con 32k de contexto, suficiente para un chatbot de uso personal o de oficina sin depender de la nube.
- Procesamiento de documentos largos en local: con hasta 64k de contexto configurable, el modelo puede resumir o responder preguntas sobre documentos extensos; conviene tener en cuenta que el prefill ronda los 2.700-4.260 tok/s, por lo que documentos de decenas de miles de tokens tardan varios segundos en procesarse.
- Evaluación de runtimes alternativos en GPUs AMD: el paquete incluye metodología y resultados frente a llama.cpp ROCm, lo que lo convierte en un banco de pruebas reproducible para comparar motores de inferencia en gfx1151 y gfx1201.
- Prototipado de aplicaciones con API OpenAI-compatible: al exponer `/v1/chat/completions`, se puede apuntar cualquier cliente compatible con OpenAI a `loom-serve` y cambiar después a otro backend sin reescribir código.
- Inferencia en estaciones de trabajo con RX 9070 XT o RX 9070: el preset `chat-16gb` con presupuesto de 15 GB permite ejecutar el modelo en GPUs de 16 GB de gama consumer AMD, un segmento con menos soporte de software que NVIDIA.
- Servicio multi-cliente ligero: el runtime soporta 4 flujos concurrentes, adecuado para un pequeño grupo de usuarios internos o para pipelines que envían peticiones en paralelo.
- Integración en Lemonade: el paquete se puede traer con `lemonade pull`, lo que facilita su uso dentro del ecosistema de servidores locales de AMD una vez que la versión publicada de hrx-loom incorpore la revisión necesaria.

## Benchmarks y rendimiento

Mediciones en AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151), límite de potencia de 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1413` con el mismo GGUF y los mismos prompts. Mediana de 3 sesiones; margen calculado como `(Loom / max(ROCm, Vulkan) - 1) × 100 %`.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 108,5 | +13 % |
| Decode tok/s, contexto 2k | 105,5 | +15 % |
| Decode tok/s, contexto 32k | 83,9 | +17 % |
| Prefill tok/s, documento 1k | 3971,2 | -48 % |
| Prefill tok/s, documento 2k | 3960,9 | -50 % |
| Prefill tok/s, documento 8k | 4260,8 | -42 % |
| Prefill tok/s, documento 16k | 3532,5 | -41 % |
| Prefill tok/s, documento 32k | 2716,8 | -36 % |
| 4 streams, decode agregado | No medido | No medido |
| Decodificación especulativa | No aplica | No aplica |

En Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070) la model card indica que el paquete funciona, pero la sección de rendimiento para esa GPU aparece truncada en la información disponible. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM: el preset para gfx1201 fija un presupuesto de 15 GB (`--memory_bytes=15000000000`), lo que indica que el modelo cuantizado en Q4_K_XL cabe en GPUs de 16 GB. En Strix Halo (memoria unificada) no se especifica presupuesto, pero el preset usa pool de respaldo fijo.
- GPUs soportadas: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon gfx1201 de 16 GB (RX 9070 XT, RX 9070). No se mencionan GPUs NVIDIA ni otras AMD.
- Cabe en GPU consumer: sí, en las Radeon gfx1201 de 16 GB citadas; no hay datos para GPUs de menos VRAM.
- Despliegue: `loom-serve` (runtime Loom sobre ROCm/hrx-system) o Lemonade con `lemonade pull`. La model card advierte de que la versión publicada hrx-loom 0.3.0 y Lemonade todavía no pueden servir estos programas: hay que compilar `loom-serve` desde el commit `85a695125d` de loom-port.
- Rendimiento: 108,5 tok/s de decodificación en prompt corto y 83,9 tok/s a 32k de contexto en Strix Halo; prefill entre 2.716 y 4.260 tok/s según longitud. No hay cifras de latencia publicadas para gfx1201.

## Comparativa con modelos similares

| Aspecto | gemma-4-E2B-it (Loom) | gemma-4-E2B-it (llama.cpp ROCm) | Gemma 4 E2B vía Lemonade |
|---|---|---|---|
| Parametros | ~2B (no confirmado) | ~2B (no confirmado) | ~2B (no confirmado) |
| Contexto | Hasta 64k en la referencia de llama.cpp | Hasta 64k (`-c 65536`) | No disponible |
| Decode (Strix Halo, prompt corto) | 108,5 tok/s | ~96 tok/s (inferido del margen +13 %) | No disponible |
| Prefill (Strix Halo, 1k) | 3971,2 tok/s | ~7637 tok/s (inferido del margen -48 %) | No disponible |
| Licencia | MIT | MIT (mismo GGUF) | MIT (mismo GGUF) |
| Estado del runtime | Experimental (requiere compilar loom-serve) | Estable (`llamacpp-rocm/b1413`) | No puede servir este paquete según la model card |

La comparativa con otros modelos de tamaño similar (por ejemplo, otros modelos de ~2B de la familia Gemma o Qwen) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Runtime en estado de borrador: los programas se generaron con loom-port `85a695125d` y requieren compilar `loom-serve` desde ese commit; hrx-loom 0.3.0 y Lemonade no los sirven todavía.
- El prefill es entre un 36 % y un 50 % más lento que llama.cpp ROCm, lo que penaliza casos de uso con documentos largos o muchas peticiones con prompts extensos.
- La decodificación especulativa no está activada en este paquete, por lo que no se aprovechan posibles ganancias adicionales de ese mecanismo.
- Compatibilidad limitada a GPUs AMD concretas (gfx1151 y gfx1201 de 16 GB); no hay soporte documentado para NVIDIA ni para otras Radeon.
- Las mediciones de rendimiento proceden de runners de AMD DevLab y pueden variar entre sesiones; la model card indica que los runners difieren entre sesiones y que el margen de ruido es de ±3 %.
- La model card no documenta sesgos, tasas de alucinación ni comportamiento multilingüe del modelo base; al ser un checkpoint Gemma 4 E2B cuantizado a Q4, se heredan las limitaciones del modelo original, no detalladas aquí.
- La licencia del paquete es MIT, pero el uso comercial debe verificar también los términos del modelo base Gemma 4 de Google, no incluidos en la información proporcionada.
- El repositorio tiene un tamaño declarado de 0,0 GB y 72 descargas, lo que sugiere que los pesos no están alojados en el propio repositorio sino resueltos vía `loom-fetch` desde el GGUF base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-gemma-4-E2B-it-loom
- GGUF base de Unsloth: https://huggingface.co/unsloth/gemma-4-E2B-it-GGUF
- ROCm/hrx-system: https://github.com/ROCm/hrx-system
- loom-port (commit de referencia): https://github.com/loom-fun/loom-port/tree/85a695125d5336f3c8181ad08d9732ee4263f94f
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecución de benchmark (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50664482751
