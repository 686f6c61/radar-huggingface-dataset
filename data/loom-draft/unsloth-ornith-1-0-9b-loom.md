# loom-draft/unsloth-Ornith-1.0-9B-loom

## Resumen

`loom-draft/unsloth-Ornith-1.0-9B-loom` es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) para el checkpoint GGUF `unsloth/Ornith-1.0-9B-GGUF`, concretamente la variante `Ornith-1.0-9B-UD-Q4_K_XL.gguf`. Lo publica el usuario `loom-draft` y esta orientado a dos familias de hardware AMD: el APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151) y las GPU Radeon gfx1201 de 16 GB (RX 9070 XT y RX 9070).

No es un modelo nuevo ni un fine-tune: es un artefacto de empaquetado generado con la herramienta `loom-port` (commit `c78994a957`) contra `ROCm/hrx-system` (`4804a0259e`), pensado para servirse con `loom-serve` o mediante Lemonade. Su relevancia es de infraestructura: permite ejecutar un modelo de 9B con contexto nativo de 262.144 tokens en hardware AMD de consumo y en APUs con memoria unificada, con mediciones publicadas frente a llama.cpp ROCm.

El pipeline declarado en Hugging Face es `image-text-to-text`, aunque la model card no documenta capacidades de vision; el checkpoint base es un GGUF de texto. El repo ocupa 0,0 GB, tiene 58 descargas y 0 likes, y se publico el 15 de diciembre de 2026 (actualizado el 18 de diciembre de 2026). Licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint base GGUF; arquitectura del modelo original no documentada en la informacion proporcionada) |
| Parametros totales | 9B (segun el nombre del modelo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens nativos; en gfx1201 16 GB con `--memory_bytes=15000000000` sirve hasta 224.256 tokens por peticion |
| Tipos de cuantizacion | Q4_K_XL (variante `UD-Q4_K_XL` de Unsloth); no se listan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF dentro de un paquete Loom (`.loom` + `model.json`); no se distribuyen safetensors |
| Modelo base | unsloth/Ornith-1.0-9B-GGUF |
| Runtime | hrx-loom 0.3.0 / `loom-serve` (build desde loom-port `c78994a957`), Lemonade |
| Hardware objetivo | AMD Strix Halo (gfx1151) y Radeon gfx1201 16 GB (RX 9070 XT, RX 9070) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo Ornith-1.0-9B: no se especifica si es un transformer denso, MoE o hibrido, ni el numero de capas, dimensiones de atencion o tipo de atencion. Tampoco se documenta el proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO) ni innovaciones tecnicas del modelo base.

Lo que si esta documentado es la capa de despliegue. El paquete incluye programas `.loom` generados automaticamente por `loom-port` (sin LLM en el bucle) a partir del GGUF sin modificar, y una tarjeta `model.json`. El runtime expone parametros de control relevantes: `completion_spin_ns=4294967295` (espera activa de finalizaciones de GPU, consume CPU mientras hay trabajo en vuelo), `--pool_backing=fixed` (reserva por adelantado el pool de memoria en lugar de crecimiento elastico), `--memory_bytes`, `--state_slab_bytes` y `--weight_slab_bytes`. En el GGUF no hay cabeza MTP ni drafter publicado para este modelo exacto, por lo que la decodificacion especulativa no esta disponible (`n/a` en las mediciones).

## Capacidades

- Generacion de texto conversacional via API compatible con OpenAI (`/v1/chat/completions`).
- Contexto largo: hasta 262.144 tokens nativos, con 224.256 tokens por peticion en GPU gfx1201 de 16 GB bajo el presupuesto de memoria indicado.
- Procesamiento de prompts extensos (prefill) medido hasta 32k tokens.
- Servicio multipeticion: se reportan mediciones con 4 streams en paralelo (agregado de decode).
- Capacidades de vision: el pipeline de Hugging Face figura como `image-text-to-text`, pero la model card no describe ni demuestra soporte multimodal; debe considerarse no confirmado.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible (el campo de idiomas del repo esta vacio).

## Casos de uso

- Analisis de documentos largos en local: con 224.256 tokens por peticion en una RX 9070 XT de 16 GB, el modelo puede ingerir contratos, informes o expedientes completos en una sola pasada sin troceado ni RAG, lo que simplifica pipelines de resumen y extraccion.
- Asistente conversacional autoalojado en un APU Strix Halo: al ejecutarse sobre memoria unificada con `loom-serve`, permite desplegar un chatbot interno en un mini-PC sin GPU dedicada, con 28,3 tok/s de decode en prompt corto y 27,9 tok/s con 2k de contexto.
- Procesamiento por lotes de prompts grandes: el prefill de 1.340,8 tok/s con documentos de 1k y 1.088,6 tok/s con 32k lo hace adecuado para tareas de clasificacion, extraccion estructurada o resumen sobre corpus de entrada voluminosos, donde el coste dominante es el prefill.
- Servicio multiusuario ligero: con 4 streams en paralelo y un presupuesto de memoria acotado (`--memory_bytes=15000000000`), puede atender a un equipo pequeno en una unica GPU de 16 GB.
- Evaluacion comparativa de runtimes AMD: el paquete incluye metodologia reproducible (mismo GGUF, mismo runner DevLab, mismos prompts) frente a llama.cpp ROCm `b1411`, util para decidir motor de inferencia en flotas AMD.
- Integracion en Lemonade: `lemonade pull loom-draft/unsloth-Ornith-1.0-9B-loom` permite incorporar el modelo a un entorno de servidor local gestionado, sin compilar el runtime a mano.
- Prototipado de agentes con contexto largo: la ventana de 262k tokens permite mantener historiales extensos de herramientas y observaciones, siempre que se confirme el soporte de tool calling en el modelo base (no documentado aqui).

## Benchmarks y rendimiento

Mediciones publicadas en la model card para AMD Strix Halo (gfx1151), runners AMD DevLab Dispatch a 85 W, frente a llama.cpp ROCm `llamacpp-rocm/b1411` con el mismo GGUF y los mismos prompts. Medianas de 3 sesiones; Loom cronometrado por el cliente, llama.cpp por su servidor. Sin drafting en ninguno de los dos motores.

| Metrica | Loom | Margen vs mejor llama.cpp |
|---|---|---|
| Decode tok/s, prompt corto | 28,3 | -24 % |
| Decode tok/s, contexto 2k | 27,9 | -24 % |
| Decode tok/s, contexto 32k | 24,3 | -21 % |
| Prefill tok/s, documento 1k | 1340,8 | +33 % |
| Prefill tok/s, documento 2k | 1375,5 | +31 % |
| Prefill tok/s, documento 8k | 1336,6 | +25 % |
| Prefill tok/s, documento 16k | 1251,0 | +22 % |
| Prefill tok/s, documento 32k | 1088,6 | +15 % |
| 4 streams, decode agregado | no medido | no medido |
| Decodificacion especulativa, tokens aceptados | n/a | n/a |

El margen se calcula como `(Loom / max(ROCm, Vulkan) - 1) x 100 %`. El roofline no se calculo. La seccion de rendimiento para Radeon gfx1201 16 GB aparece en la model card pero sin tabla de valores en la informacion proporcionada. No hay resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: el paquete esta dimensionado para 16 GB. En gfx1201 se sirve con `--memory_bytes=15000000000` (15 GB), `--state_slab_bytes=4mib` y `--weight_slab_bytes=64mib`. En Strix Halo se usa `--pool_backing=fixed`, que reserva el pool por adelantado.
- GPU objetivo: AMD Radeon RX 9070 XT y RX 9070 (gfx1201, 16 GB) y APU Ryzen AI Max+ 395 "Strix Halo" (gfx1151). No se mencionan GPU NVIDIA ni otras arquitecturas AMD.
- Consumer GPU: si, en las GPU AMD de 16 GB citadas; no hay datos para GPUs de menos memoria.
- Despliegue: `loom-serve` (hrx-loom 0.3.0, o build desde loom-port `c78994a957` con `bazel build -c opt --features=-thin_lto @hrx_system//loom/src/loom/tools/loom-serve`), y Lemonade. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Throughput: 28,3 tok/s de decode en prompt corto y hasta 1.375,5 tok/s de prefill en Strix Halo a 85 W. Latencia no reportada de forma explicita.
- Nota de compatibilidad: las versiones publicadas de hrx-loom 0.3.0 y Lemonade no pueden servir estos programas todavia; requieren el build con el commit indicado.

## Comparativa con modelos similares

No hay datos suficientes para comparar el modelo base Ornith-1.0-9B con alternativas de su categoria (no se documentan arquitectura, benchmarks de calidad ni idiomas). La comparativa disponible es de motor de inferencia sobre el mismo modelo y hardware:

| Aspecto | Loom (este paquete) | llama.cpp ROCm b1411 |
|---|---|---|
| Modelo y cuantizacion | Ornith-1.0-9B UD-Q4_K_XL | mismo GGUF |
| Hardware | Strix Halo gfx1151, 85 W | mismo runner y job |
| Decode, prompt corto | 28,3 tok/s | ~24 % superior |
| Decode, 32k contexto | 24,3 tok/s | ~21 % superior |
| Prefill, 1k | 1340,8 tok/s | ~33 % inferior |
| Prefill, 32k | 1088,6 tok/s | ~15 % inferior |
| Contexto servido | 262.144 nativo; 224.256 en 16 GB | `-c 65536` en la configuracion medida |
| Estado | runtime draft, build manual | release estable |

## Limitaciones y advertencias

- Runtime en estado draft: los programas provienen de loom-port `c78994a957` con backports; hrx-loom 0.3.0 publicado y Lemonade no los sirven todavia. En produccion obliga a compilar `loom-serve` desde ese commit.
- Rendimiento de decode inferior a llama.cpp ROCm en todas las filas medidas (-21 % a -24 %); la ventaja de Loom esta en prefill (+15 % a +33 %).
- Sin decodificacion especulativa: no hay cabeza MTP en el GGUF ni drafter publicado para este modelo.
- Contexto efectivo reducido en GPU de 16 GB: 224.256 tokens por peticion frente a los 262.144 nativos, por el limite de `--memory_bytes`.
- La configuracion de llama.cpp usada como referencia fija `-c 65536`, por lo que la comparacion de contexto no es equivalente a la ventana nativa del modelo.
- Mediciones en runners DevLab que varian entre sesiones; el margen de ruido declarado es de +-3 %. El roofline no se calculo.
- Soporte multimodal no confirmado pese al pipeline `image-text-to-text` declarado en el repo.
- Idiomas soportados no disponibles; no se puede asumir buen rendimiento en castellano sin evaluacion previa.
- Riesgo de alucinacion y sesgos: no hay informacion proporcionada sobre evaluaciones de seguridad, sesgos o tasas de alucinacion del modelo base.
- Licencia MIT en el paquete, pero conviene verificar la licencia y condiciones del checkpoint base `unsloth/Ornith-1.0-9B-GGUF` antes de uso comercial.
- Dependencia de hardware AMD especifico (gfx1151 y gfx1201); no hay soporte documentado para otras GPU.
- El paquete no incluye pesos safetensors ni permite fine-tuning; es solo inferencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/loom-draft/unsloth-Ornith-1.0-9B-loom
- Modelo base: https://huggingface.co/unsloth/Ornith-1.0-9B-GGUF
- Runtime hrx-system (ROCm): https://github.com/ROCm/hrx-system
- Generador loom-port: https://github.com/loom-fun/loom-port
- Commit de loom-port usado: https://github.com/loom-fun/loom-port/tree/c78994a9570a94d0da032681a66503a79bf138f7
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
- Ejecucion de referencia (DevLab Dispatch): https://github.com/loom-fun/loom-port/actions/runs/50314432778
- Nota: las busquedas web devolvieron unicamente resultados de Loom (la herramienta de grabacion de video) y de la marca textil Loom, sin relacion con este modelo; no se han incluido.
