# loom-fun/unsloth-Qwen3.5-4B-loom

## Resumen

El repositorio `loom-fun/unsloth-Qwen3.5-4B-loom` es un paquete de despliegue para el runtime AMD Loom, no un modelo entrenado desde cero. Empaqueta el checkpoint GGUF sin modificar `Qwen3.5-4B-Q4_K_M.gguf` de `unsloth/Qwen3.5-4B-GGUF` junto con programas `.loom` y una tarjeta `model.json`, generados mediante el flujo de trabajo `loom-skills`. El objetivo es servir el modelo Qwen3.5-4B de forma optimizada sobre las GPU AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y Radeon AI PRO R9700 (gfx1201, 32 GB).

El interes practico del paquete reside en el motor de inferencia: Loom reporta mejoras de rendimiento frente a llama.cpp ROCm y Vulkan sobre el mismo GGUF, con decodificacion especulativa mediante el drafter DFlash y un modo de espera activa de finalizaciones de GPU. El modelo subyacente es multimodal (pipeline image-text-to-text), con plantilla de chat que permite activar o desactivar el razonamiento mediante etiquetas think.

La relevancia actual es acotada pero clara: ofrece una via de despliegue llave en mano para hardware AMD de gama alta con aceleracion integrada, con licencia MIT y compatible con el gestor Lemonade. El paquete registra 89 descargas y 2 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; el paquete es un runtime de despliegue) |
| Parametros totales | 4B (por el nombre del checkpoint) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 65536 tokens en la configuracion de referencia de llama.cpp; 36864 en Vulkan; el preset Loom no especifica valor |
| Tipos de cuantizacion | Q4_K_M (checkpoint empaquetado); drafter DFlash en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (Qwen3.5-4B-Q4_K_M.gguf) + programas `.loom` y `model.json` |

## Arquitectura y entrenamiento

El paquete no define arquitectura propia: sirve el GGUF de Qwen3.5-4B, un transformer de 4B parametros en cuantizacion Q4_K_M. La capa tecnica anadida por Loom es el motor de ejecucion: `loom-serve` con `--pool_backing=fixed` (reserva anticipada del pool de memoria) y `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consumiendo CPU mientras hay trabajo en vuelo). Ademas integra decodificacion especulativa con el drafter DFlash (`magnitudedev/Qwen3.5-4B-DFlash-GGUF`, Q8_0) con profundidad de borrador 3.

No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni fases de RLHF/DPO del modelo base en la informacion proporcionada. El paquete se genero con el flujo `loom-skills` y esta pensado para dos destinos concretos de hardware AMD; la model card documenta la metodologia de medida (medianas de 3 sesiones, comparacion contra llama.cpp ROCm b1374 y Vulkan b12211 sobre el mismo GGUF y los mismos prompts).

## Capacidades

- Generacion de texto y conversacion multi-turno mediante API compatible con `/v1/chat/completions`.
- Capacidades multimodales de entrada imagen-texto (pipeline image-text-to-text del modelo base).
- Modo de razonamiento opcional, controlable mediante `chat_template_kwargs` con `enable_thinking` (etiquetas think).
- Decodificacion especulativa con drafter DFlash para acelerar la generacion.
- Servicio concurrente: la model card reporta pruebas con 4 streams en paralelo.
- Compatibilidad con Lemonade (`lemonade pull`) y con `loom-serve` directo.
- Capacidades de tool calling, agentes y multilingues del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones AMD Strix Halo: el paquete permite servir Qwen3.5-4B en un Ryzen AI Max+ 395 con un solo comando (`loom-fetch` + `loom-serve`), sin compilar llama.cpp ni ajustar flags de offload.
- Servicio en GPU de 32 GB: en la Radeon AI PRO R9700 (gfx1201) el preset reserva el pool de memoria de forma fija, lo que evita crecimiento elastico impredecible en entornos de produccion.
- Asistentes conversacionales de baja latencia: con 87,7 tok/s de decodificacion en contexto corto y 85,4 tok/s tras 2k tokens, es adecuado para chat interactivo con respuesta casi inmediata.
- Procesamiento de documentos largos: el prefill sostenido de unos 2900 tok/s entre 1k y 8k tokens y 2373,9 tok/s a 32k permite indexar o resumir documentos extensos en pocos segundos.
- Pipelines por lotes con concurrencia: 229,7 tok/s agregados con 4 streams lo hacen util para clasificacion, extraccion o generacion masiva en un unico nodo.
- Prototipado de aplicaciones multimodales: al ser image-text-to-text, sirve para describir imagenes o responder preguntas sobre capturas en flujos de soporte o documentacion.
- Evaluacion comparativa de motores de inferencia: al incluir metodologia y cifras frente a llama.cpp, es una referencia para medir el impacto de Loom en hardware AMD.

## Benchmarks y rendimiento

Rendimiento de inferencia reportado por el autor en Strix Halo (gfx1151), Loom frente al mejor llama.cpp:

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 87,7 | +57 % | 53 % |
| Decode tok/s, contexto 2k | 85,4 | +45 % | 45 % |
| Decode tok/s, contexto 32k | 64,5 | +32 % | 48 % |
| Prefill tok/s, documento 1k | 2908,3 | +73 % | 48 % |
| Prefill tok/s, documento 2k | 2955,9 | +66 % | 49 % |
| Prefill tok/s, documento 8k | 2964,8 | +68 % | 52 % |
| Prefill tok/s, documento 16k | 2735,1 | +69 % | 51 % |
| Prefill tok/s, documento 32k | 2373,9 | +76 % | 50 % |
| 4 streams, decode agregado | 229,7 | +38 % | 70 % |
| Decodificacion especulativa, tokens aceptados | 70 % | n/a | n/a |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son de rendimiento del motor, no del modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el checkpoint Q4_K_M de 4B ocupa del orden de 2,5-3 GB de pesos, mas overhead del pool fijo y del drafter Q8_0.
- GPU soportadas oficialmente: AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y AMD Radeon AI PRO R9700 (gfx1201, 32 GB).
- GPU consumer NVIDIA (RTX 4090, etc.): no soportadas por este paquete, que depende de `hrx-loom` y del backend AMD.
- Despliegue: `hrx-loom[hf]==0.3.0` con `loom-fetch` y `loom-serve`, o Lemonade (`lemonade pull loom-fun/unsloth-Qwen3.5-4B-loom`).
- Contexto de referencia: 65536 tokens con 1 slot en llama.cpp ROCm; 36864 en Vulkan; el preset Loom no documenta el valor.
- Latencia y throughput: ver tabla de benchmarks; medidos con espera activa y pool fijo, medianas de 3 sesiones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| loom-fun/unsloth-Qwen3.5-4B-loom | 4B (Q4_K_M) | no disponible en el preset | 87,7 tok/s decode corto (Strix Halo) | MIT | Hugging Face + Lemonade |
| Qwen3.5-4B-GGUF (unsloth) | 4B | no disponible | no disponible | MIT (heredada) | Hugging Face |
| Mismo GGUF en llama.cpp ROCm b1374 | 4B | 65536 | ~56 tok/s decode corto (derivado del margen +57 %) | MIT | llama.cpp |

La comparativa de calidad frente a otros modelos de 4B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete esta atado a hardware AMD especifico (gfx1151 y gfx1201); no funciona en GPU NVIDIA ni en otras arquitecturas AMD sin adaptacion.
- Las cifras de rendimiento provienen del autor y de sesiones distintas para Loom y llama.cpp (runners del mismo tipo pero jobs diferentes); llama.cpp no se re-midio para este paquete.
- El margen de +-3 % se considera empate por ruido del mismo runner; no se aporta intervalo de confianza completo.
- El drafter DFlash de `magnitudedev` no carga en llama.cpp b1374/b12211; la comparacion usa la conversion `AtomicChat`, lo que introduce una variable adicional.
- No hay datos publicados de calidad (benchmarks academicos), sesgos, tasas de alucinacion ni cobertura idiomatica.
- La licencia MIT aplica al paquete; conviene verificar la licencia del modelo base Qwen3.5-4B para uso comercial.
- El modo de espera activa (`completion_spin_ns`) consume CPU durante la inferencia; en nodos con pocos nucleos puede degradar el throughput.
- El pool de memoria fijo (`--pool_backing=fixed`) reserva VRAM por adelantado; hay que dimensionarlo para evitar fallos por falta de memoria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-fun/unsloth-Qwen3.5-4B-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Runtime Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Drafter DFlash (magnitudedev): https://huggingface.co/magnitudedev/Qwen3.5-4B-DFlash-GGUF
- Run de referencia llama.cpp: https://github.com/loom-fun/loom-skills/actions/runs/43400168275/job/131800803214
- Run de referencia Loom: https://github.com/loom-fun/loom-skills/actions/runs/46502052087
